// 28 by 28, 43 points of one checkerboard color.
// Exhaust all sets with at least 19 reflection pairs across x = 13.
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

#ifdef __AVX512F__
#include <immintrin.h>
#endif
using namespace std;
constexpr int N = 392, H = 69, MaxPairs = 182;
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
int single[5], chosen[21], extra, target;
long long trials, searches, visits;

bool collinear(int p,int q,int r) {
    return (x[p]-x[r])*(y[q]-y[r]) == (y[p]-y[r])*(x[q]-x[r]);
}

constexpr int NumPrices=15;
int prices[NumPrices][H], scales[NumPrices];

void setup() {
    countPairs=MaxPairs;
    for (int p=0;p<N;p++) {
        x[p]=p/14;
        y[p]=(p%14)*2+x[p]%2;
        flip[p]=(x[p]==27 ? -1 : (26-x[p])*14+p%14);
    }
    for (int p=0;p<countPairs;p++) {
        int i=x[p], j=y[p];
        label[p][0]=i;
        label[p][1]=13+j;
        label[p][2]=41+(i+j)/2;
        label[p][3]=41+(26-i+j)/2;
        for (int h:label[p]) {
            assert(h>=0 && h<H);
            line[h].add(p);
        }
        for (int r=0;r<NumPrices;r++) {
            int sum=0;
            for (int h:label[p]) sum+=prices[r][h];
            assert(sum>=scales[r]);
        }
    }
    // A bit represents the pair {r,flip[r]}. A repeated endpoint cannot be
    // selected again because the horizontal label of its pair is already closed.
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

// A mirror pair consumes one slot on each side of its vertical label,
// one full horizontal line, and its two folded diagonal labels.
void capacities(const int *s,int size) {
    int xc[28]{}, plus[28]{}, minus[28]{};
    fill(room,room+13,2);
    fill(room+13,room+41,1);
    fill(room+41,room+69,2);
    for (int i=0;i<size;i++) {
        int p=s[i], a=x[p], b=y[p];
        xc[a]++;
        room[13+b]=0;
        plus[(a+b)/2]++;
        minus[(26-a+b)/2]++;
    }
    for (int i=0;i<13;i++) room[i]-=max(xc[i],xc[26-i]);
    for (int i=0;i<28;i++) room[41+i]-=max(plus[i],minus[i]);
}

int bill(int r) {
    int v=0;
    for (int h=0;h<H;h++) v+=prices[r][h]*room[h];
    return v;
}

void test() {
    trials++;
    for (int i=0;i<extra;i++) for (int j=0;j<i;j++)
        for (int k=0;k<j;k++)
            if (collinear(single[i],single[j],single[k])) return;
    capacities(single,extra);
    for (int h=0;h<H;h++) assert(room[h]>=0);
    int budget=INT32_MAX, choice=-1;
    for (int r=0;r<NumPrices;r++) {
        int b=bill(r)-target*scales[r];
        if (b<0) return;
        if (b<budget) {
            budget=b;
            choice=r;
        }
    }
    scale=scales[choice];
    copy(prices[choice],prices[choice]+H,price);
    for (int p=0;p<countPairs;p++) {
        cost[p]=-scale;
        for (int h:label[p]) cost[p]+=price[h];
    }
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

// With five unpaired sites, use a pairwise lower bound on the loss
// of capacity to avoid enumerating every possible fifth site.
alignas(64) int loss[400], discount[N][400];
int budget0;
void prepare_sieve() {
    capacities(single,0);
    int full=bill(0);
    budget0=full-19*scales[0];
    for (int a=0;a<N;a++) {
        capacities(&a,1);
        loss[a]=full-bill(0);
    }
    for (int a=0;a<N;a++) for (int b=0;b<N;b++) {
        const int s[2]={a,b};
        capacities(s,2);
        discount[a][b]=loss[a]+loss[b]-(full-bill(0));
        assert(discount[a][b]>=0);
    }
}

void five(int border) {
    // At most two unpaired sites can lie in the outside column x=27.
    // The pair i,j contains all the outside sites. The remaining three
    // are interior sites in increasing order.
    int imin=border==2 ? 378 : 0;
    int imax=border==2 ? 392 : 378;
    for (int i=imin;i<imax;i++) {
        int jmin=border==1 ? 378 : i+1;
        int jmax=border==0 ? 378 : 392;
        for (int j=jmin;j<jmax;j++) {
            if (flip[i]==j) continue;
            single[0]=i; single[1]=j;
            int two=budget0-loss[i]-loss[j]+discount[i][j];
            int amin=border==0 ? j+1 : border==1 ? i+1 : 0;
            for (int a=amin;a<376;a++) {
                if (flip[a]==i || flip[a]==j) continue;
                single[2]=a;
                int three=two-loss[a]+discount[a][i]+discount[a][j];
                for (int b=a+1;b<377;b++) {
                    if (flip[b]==a || flip[b]==i || flip[b]==j) continue;
                    single[3]=b;
                    int four=three-loss[b]+discount[b][a]+discount[b][i]+discount[b][j];
                    for (int off=(b+1)&~15;off<378;off+=16) {
#ifdef __AVX512F__
                        __m512i d=_mm512_load_si512(loss+off);
                        d=_mm512_sub_epi32(d, _mm512_load_si512(discount[i]+off));
                        d=_mm512_sub_epi32(d, _mm512_load_si512(discount[j]+off));
                        d=_mm512_sub_epi32(d, _mm512_load_si512(discount[a]+off));
                        d=_mm512_sub_epi32(d, _mm512_load_si512(discount[b]+off));
                        unsigned mask=_mm512_cmple_epi32_mask(d,_mm512_set1_epi32(four));
#else
                        unsigned mask=0;
                        for (int t=0;t<16;t++) {
                            int z=off+t;
                            int d=loss[z]-discount[i][z]-discount[j][z]
                                 -discount[a][z]-discount[b][z];
                            if (d<=four) mask|=1u<<t;
                        }
#endif
                        for (;mask;mask&=mask-1) {
                            int z=off+__builtin_ctz(mask);
                            if (z<=b || z>=378) continue;
                            if (flip[z]==i || flip[z]==j || flip[z]==a || flip[z]==b)
                                continue;
                            single[4]=z;
                            test();
                        }
                    }
                }
            }
        }
    }
}

void report(int border) {
    cout<<"singles "<<extra<<" exterior "<<border<<" patterns "<<trials
        <<" trees "<<searches<<" nodes "<<visits<<" hits 0"<<endl;
    trials=searches=visits=0;
}

int main() {
    ifstream in("prices.txt");
    for (int i=0;i<NumPrices;i++) {
        in>>scales[i];
        assert(in && 0<scales[i] && scales[i]<=100000);
        for (int &a:prices[i]) {
            in>>a;
            assert(in && 0<=a && a<=100000);
        }
    }
    setup();
    extra=1; target=21;
    for (int i=0;i<N;i++) {
        single[0]=i;
        test();
    }
    report(-1);
    extra=3; target=20;
    for (int i=0;i<N;i++) for (int j=i+1;j<N;j++)
        for (int k=j+1;k<N;k++) {
            if (flip[i]==j || flip[i]==k || flip[j]==k) continue;
            single[0]=i; single[1]=j; single[2]=k;
            test();
        }
    report(-1);
    extra=5; target=19;
    prepare_sieve();
    for (int border=2;border>=0;border--) {
        five(border);
        report(border);
    }
}
