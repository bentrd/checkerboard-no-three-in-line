// 28 by 28, 43 points of one checkerboard color.
// Exhaust all sets with at least 20 reflection pairs across x = y.
// Coordinates and all certificate checks use integer arithmetic.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>

#ifdef NDEBUG
#error Run the verifier with assertions enabled.
#endif

using namespace std;
constexpr int N = 392, H = 70, MaxPairs = 196;
using Word = uint64_t;
struct Mask {
    array<Word,4> w{};
    void add(int p) { w[p/64] |= Word(1) << (p%64); }
    void remove(int p) { w[p/64] &= ~(Word(1) << (p%64)); }
    void unite(const Mask &b) { for (int i=0;i<4;i++) w[i] |= b.w[i]; }
    void subtract(const Mask &b) { for (int i=0;i<4;i++) w[i] &= ~b.w[i]; }
    void intersect(const Mask &b) { for (int i=0;i<4;i++) w[i] &= b.w[i]; }
    int size() const {
        int n = 0;
        for (auto v: w) n += __builtin_popcountll(v);
        return n;
    }
};

int x[N], y[N], flip[N], countPairs;
int label[MaxPairs][4], room[H], price[H], scale, cost[MaxPairs];
Mask line[H], conflict[MaxPairs][MaxPairs], twoSingles[N][N];
Mask oneSingle[N][MaxPairs], ban[MaxPairs];
int single[3], chosen[21], extra, target;
long long trials, searches, visits;

bool collinear(int p,int q,int r) {
    return (x[p]-x[r])*(y[q]-y[r]) == (y[p]-y[r])*(x[q]-x[r]);
}

void setup(int parity) {
    int index[28][28], n = 0;
    for (int upper: {1,0}) {
        for (int i=0;i<28;i++) for (int j=0;j<28;j++) {
            if ((i<j)!=upper || (i+j)%2!=parity) continue;
            x[n]=i; y[n]=j; index[i][j]=n++;
        }
        if (upper) countPairs=n;
    }
    assert(n==N && countPairs==(parity ? 196 : 182));
    for (int p=0;p<N;p++) flip[p]=index[y[p]][x[p]];
    for (int p=0;p<countPairs;p++) {
        int i=x[p], j=y[p];
        label[p][0]=i;
        label[p][1]=j;
        label[p][2]=28+(i+j)/2;
        label[p][3]=56+(j-i-1)/2;
        cost[p]=-scale;
        for (int h:label[p]) {
            assert(h>=0 && h<H);
            line[h].add(p);
            cost[p]+=price[h];
        }
        assert(cost[p]>=0);
    }
    // A bit represents the pair {r,flip[r]}. A repeated endpoint cannot be
    // selected again because the sum label of its pair is already closed.
    for (int i=0;i<N;i++) for (int j=0;j<i;j++) {
        Mask bad;
        for (int r=0;r<countPairs;r++)
            if (collinear(i,j,r) || collinear(i,j,flip[r])) bad.add(r);
        twoSingles[i][j]=twoSingles[j][i]=bad;
    }
    for (int i=0;i<N;i++) for (int p=0;p<countPairs;p++) {
        oneSingle[i][p]=twoSingles[i][p];
        oneSingle[i][p].unite(twoSingles[i][flip[p]]);
    }
    for (int p=0;p<countPairs;p++) for (int q=0;q<countPairs;q++) {
        conflict[p][q]=oneSingle[p][q];
        conflict[p][q].unite(oneSingle[flip[p]][q]);
    }
}

[[noreturn]] void show(int depth) {
    int p[43], n=0;
    for (int i=0;i<extra;i++) p[n++]=single[i];
    for (int i=0;i<depth;i++) {
        p[n++]=chosen[i];
        p[n++]=flip[chosen[i]];
    }
    assert(n==43);
    for (int i=0;i<n;i++) {
        for (int j=0;j<i;j++) {
            assert(p[i]!=p[j]);
            for (int k=0;k<j;k++) assert(!collinear(p[i],p[j],p[k]));
        }
        cout<<"("<<x[p[i]]<<","<<y[p[i]]<<") ";
    }
    cout<<"\n";
    exit(1);
}

void search(Mask open,int budget,int depth) {
    visits++;
    if (depth==target) show(depth);
    int slack=open.size()+depth-target;
    if (slack<0) return;
    // At least room[h]-free[h] unused positions remain on label h if positive.
    int spare=budget, free[H];
    for (int h=0;h<H;h++) if (room[h] && price[h]) {
        Mask m=line[h]; m.intersect(open);
        free[h]=m.size();
        if (free[h]<room[h]) spare-=(room[h]-free[h])*price[h];
        if (spare<0) return;
    }
    int best=10000, force=-1, branch=-1, rank=0, ways=0;
    for (int h=0;h<H;h++) if (room[h] && price[h] && free[h]) {
        int possible=min(free[h],room[h]);
        int need=possible-spare/price[h];
        if (need>0) {
            int v=2*(free[h]-need)-need;
            if (v<best) {
                best=v;
                force=h;
                ways=free[h]-need+1;
            }
        } else if (possible*price[h]>rank) {
            rank=possible*price[h];
            branch=h;
        }
    }
    Mask choices=open;
    if (force>=0) choices.intersect(line[force]);
    else if (branch>=0) {
        choices.intersect(line[branch]);
        ways=choices.size();
    } else ways=slack+1;

    // Branch on the first new member of the chosen label in index order.
    // If the label is optional, also branch on choosing none of its members.
    for (int h=0;h<4;h++) for (Word z=choices.w[h];z;z&=z-1) {
        int p=64*h+__builtin_ctzll(z);
        open.remove(p);
        if (cost[p]<=spare) {
            Mask deleted=ban[p];
            for (int i=0;i<depth;i++) deleted.unite(conflict[p][chosen[i]]);
            for (int k:label[p]) {
                assert(room[k]>0);
                if (--room[k]==0) deleted.unite(line[k]);
            }
            Mask next=open;
            next.subtract(deleted);
            chosen[depth]=p;
            search(next,budget-cost[p],depth+1);
            for (int k:label[p]) ++room[k];
        }
        if (--slack<0) return;
        if (--ways==0) {
            if (force<0 && branch>=0) search(open,budget,depth);
            return;
        }
    }
    abort();
}

// single[] is the exact set of points outside full reflection pairs.
void test() {
    trials++;
    if (extra==3 && collinear(single[0],single[1],single[2])) return;
    int xcount[28]{}, ycount[28]{}, plus[14]{}, minus[14]{};
    fill(room,room+28,2);
    fill(room+28,room+56,1);
    fill(room+56,room+70,2);
    for (int i=0;i<extra;i++) {
        int p=single[i], a=x[p], b=y[p];
        xcount[a]++; ycount[b]++;
        if (a<b) plus[(b-a-1)/2]++;
        if (a>b) minus[(a-b-1)/2]++;
        room[28+(a+b)/2]=0;
    }
    for (int i=0;i<28;i++) room[i]-=max(xcount[i],ycount[i]);
    for (int i=0;i<14;i++) room[56+i]-=max(plus[i],minus[i]);
    int budget=-target*scale;
    for (int i=0;i<H;i++) {
        assert(room[i]>=0);
        budget+=price[i]*room[i];
    }
    if (budget<0) return;
    Mask open, deleted;
    for (int i=0;i<H;i++) if (!room[i]) deleted.unite(line[i]);
    for (int j=0;j<extra;j++) for (int i=0;i<j;i++)
        deleted.unite(twoSingles[single[i]][single[j]]);
    for (int p=0;p<countPairs;p++) if (cost[p]<=budget) {
        open.add(p);
        ban[p]=oneSingle[single[0]][p];
        for (int i=1;i<extra;i++) ban[p].unite(oneSingle[single[i]][p]);
    }
    open.subtract(deleted);
    searches++;
    search(open,budget,0);
}

int main(int argc,char **argv) {
    if (argc!=2) {cerr<<"Usage: ./search 0 or ./search 1\n"; return 2;}
    int parity=atoi(argv[1]);
    assert(parity==0 || parity==1);
    ifstream in("prices.txt");
    for (int i=0;i<=parity;i++) {
        in>>scale;
        assert(in && 0<scale && scale<=100000);
        for (int &a:price) {
            in>>a;
            assert(in && 0<=a && a<=100000);
        }
    }
    setup(parity);
    for (extra=1;extra<=3;extra+=2) {
        target=(43-extra)/2;
        trials=searches=visits=0;
        if (extra==1) {
            for (int i=0;i<N;i++) {
                single[0]=i;
                test();
            }
        } else {
            for (int i=0;i<N;i++) for (int j=i+1;j<N;j++)
                for (int k=j+1;k<N;k++) {
                    if (flip[i]==j || flip[i]==k || flip[j]==k) continue;
                    single[0]=i; single[1]=j; single[2]=k;
                    test();
                }
        }
        cout<<"parity "<<parity<<" singles "<<extra<<" patterns "<<trials
            <<" trees "<<searches<<" nodes "<<visits<<" hits 0"<<endl;
    }
}
