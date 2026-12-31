#include <immintrin.h>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cassert>
#include <algorithm>
#include <array>
#include <vector>
#include <set>
#include <cstring>

using namespace std;
using B=uint64_t;
using V=__m512i;
using H=__m256i;

constexpr int N=392,D=40,DEPTH=256;
constexpr unsigned SLOT_MASK=(1u<<28)-1;
constexpr unsigned MAX_STATES=224000000;
int x[N],y[N],image[N][4],site[D];
bool collinear(int p,int q,int r){
    return (x[p]-x[q])*(y[r]-y[q])==(y[p]-y[q])*(x[r]-x[q]);
}

struct Mask{
    union{V bits; B word[8];};
    void add(int p){word[p/64]|=B(1)<<(p%64);}
    int pop(){
        for(int i=0;i<7;i++)if(word[i]){
            int p=i*64+__builtin_ctzll(word[i]);
            word[i]&=word[i]-1;
            return p;
        }
        return -1;
    }
};
inline bool anybit(V a){return _mm512_test_epi64_mask(a,a);}
inline int cardinality(V a){return _mm512_reduce_add_epi64(_mm512_popcnt_epi64(a));}
Mask full,occupied,unit[N],star[D],line[N][N];
V counts[5];

// Each column has at most two occupied sites. Store their indices
// within the column in two sorted nibbles, with 15 for a vacancy.
struct Board{
    unsigned char column[28];
    int unpack(int *p)const{
        int m=0;
        for(int i=0;i<28;i++){
            int a=column[i]>>4,b=column[i]&15;
            if(a!=15)p[m++]=14*i+a;
            if(b!=15)p[m++]=14*i+b;
        }
        return m;
    }
};
Board actual[4],*stored;
unsigned char toggle[256][14];
inline void flip(Board &b,int p){b.column[p/14]=toggle[b.column[p/14]][p%14];}

uint32_t *slots;
unsigned nboards;
H key,salt[N];
B seed=31939;
B rand64(){
    B a=seed;
    a^=a>>12;a^=a<<25;a^=a>>27;seed=a;
    return a*2685821657736338717ULL;
}
void setup(){
    B tag[N];
    for(int p=0;p<N;p++){
        x[p]=p/14;y[p]=p%14*2+x[p]%2;
        int t=14*y[p]+x[p]/2;
        image[p][0]=p;image[p][1]=391-p;
        image[p][2]=t;image[p][3]=391-t;
        full.add(p);unit[p].add(p);tag[p]=rand64();
    }
    for(int p=0;p<N;p++)for(int h=0;h<4;h++)salt[p][h]=tag[image[p][h]];
    for(int i=2;i<N;i++)for(int j=1;j<i;j++)for(int k=0;k<j;k++)if(collinear(i,j,k)){
        line[i][j].add(k);line[j][i].add(k);
        line[i][k].add(j);line[k][i].add(j);
        line[j][k].add(i);line[k][j].add(i);
    }
    for(int p=0;p<14;p++){
        int one=16*p+15;
        toggle[255][p]=one;
        toggle[one][p]=255;
        for(int q=0;q<14;q++)if(q!=p){
            int two=16*min(p,q)+max(p,q);
            toggle[one][q]=two;
            toggle[two][q]=one;
        }
    }
}

// Hash tags choose an orbit representative and a starting slot.
// Full board comparisons resolve all collisions, including hash ties
// between two images of the same board.
inline unsigned enter(H hashes,int out=-1,int in=-1){
    H low=_mm256_min_epu64(hashes,_mm256_permute4x64_epi64(hashes,0x4e));
    low=_mm256_min_epu64(low,_mm256_permute4x64_epi64(low,0xb1));
    unsigned ties=_mm256_cmpeq_epi64_mask(low,hashes);
    B hash=low[0];
    int p=__builtin_ctz(ties);
    Board tmp=actual[p];
    if(out>=0){flip(tmp,image[out][p]);flip(tmp,image[in][p]);}
    for(ties&=ties-1;ties;ties&=ties-1){
        int q=__builtin_ctz(ties);
        Board b=actual[q];
        if(out>=0){flip(b,image[out][q]);flip(b,image[in][q]);}
        if(memcmp(&b,&tmp,sizeof b)<0)tmp=b;
    }
    unsigned at=hash&SLOT_MASK;
    unsigned stamp=unsigned(hash>>32)&~SLOT_MASK;
    while(slots[at]){
        unsigned w=slots[at];
        if((w&~SLOT_MASK)==stamp&&!memcmp(&stored[w&SLOT_MASK],&tmp,sizeof tmp))return 0;
        at=(at+1)&SLOT_MASK;
    }
    if(nboards>=MAX_STATES){fprintf(stderr,"Storage limit reached. Incomplete.\n");exit(2);}
    stored[++nboards]=tmp;slots[at]=stamp|nboards;
    return nboards;
}
inline int orbit_size(){
    int stabilizer=1;
    for(int h=1;h<4;h++)
        if(key[h]==key[0]&&!memcmp(actual,actual+h,sizeof(Board)))stabilizer++;
    return 4/stabilizer;
}

// For each vacant site count the selected pairs collinear with it.
// With a legal selection such pairs form a matching.
template<int SIGN> inline void vary(V where){
    for(auto &c:counts){
        V prior=c;c^=where;
        where&=(SIGN>0?prior:~prior);
    }
    assert(!anybit(where));
}
inline void start(const int *s){
    key=H{};occupied.bits=V{};for(auto &c:counts)c=V{};
    memset(actual,255,sizeof actual);
    for(int i=0;i<D;i++){
        int p=site[i]=s[i];
        key^=salt[p];occupied.add(p);
        for(int h=0;h<4;h++)flip(actual[h],image[p][h]);
        V partners={};
        for(int j=0;j<i;j++){
            V w=line[p][s[j]].bits;
            partners|=w;star[j].bits|=w;
        }
        star[i].bits=partners;vary<1>(partners);
    }
}
inline void replace_site(int i,int p){
    int old=site[i];vary<-1>(star[i].bits);
    V partners={};
    for(int j=0;j<D;j++)if(j!=i){
        int q=site[j];V w=line[p][q].bits;
        partners|=w;star[j].bits^=w^line[old][q].bits;
    }
    star[i].bits=partners;vary<1>(partners);site[i]=p;
    occupied.bits^=unit[p].bits^unit[old].bits;key^=salt[p]^salt[old];
    for(int h=0;h<4;h++){
        flip(actual[h],image[old][h]);flip(actual[h],image[p][h]);
    }
}

using Row=array<int,42>;
set<Row> obtained;
Row canonical(Row s){
    Row best;
    for(int h=0;h<4;h++){
        Row t;
        for(int i=0;i<42;i++)t[i]=image[s[i]][h];
        sort(t.begin(),t.end());
        if(!h||t<best)best=t;
    }
    return best;
}
B visited,labels,n41,n42,steps,components,record[7];
vector<unsigned> pending;
void emit(int a,int b){
    Row row;copy(site,site+D,row.begin());row[40]=a;row[41]=b;
    row=canonical(row);
    if(!obtained.insert(row).second)return;
    printf("42 0");for(int p:row)printf(" %d",p);puts("");fflush(stdout);
}
inline bool compatible(int p,int q){return !anybit(occupied.bits&line[p][q].bits);}
void extensions(Mask free,int size){
    for(int p=free.pop();p>=0;p=free.pop()){
        Mask v=free;
        for(int q=v.pop();q>=0;q=v.pop())if(compatible(p,q)){
            emit(p,q);n42+=size;
            Mask w=v;
            for(int r=w.pop();r>=0;r=w.pop())
                if(compatible(p,r)&&compatible(q,r)&&!collinear(p,q,r)){
                    printf("43 0");for(int j:site)printf(" %d",j);
                    printf(" %d %d %d\n",p,q,r);exit(42);
                }
        }
    }
}
void explore(int depth){
    visited++;
    if(visited%1000000==0)fprintf(stderr,"processed %lu stored %u 42 %zu roots %lu time %.2f\n",visited,nboards,obtained.size(),components,clock()/1e6);
    int size=orbit_size();labels+=size;
    V low=full.bits&~(counts[4]|counts[3]|counts[2]|counts[1]|occupied.bits);
    Mask free;free.bits=low&~counts[0];V one=low&counts[0];
    int n=cardinality(free.bits);
    n41+=size*n;steps+=size*(n*D+2*cardinality(one));record[min(n,6)]+=size;
    if(n>=2)extensions(free,size);
    if(!anybit(low))return;
    for(int i=0;i<D;i++){
        int old=site[i];Mask choices;choices.bits=free.bits|(one&star[i].bits);
        if(!anybit(choices.bits))continue;
        for(int p=choices.pop();p>=0;p=choices.pop()){
            unsigned id=enter(key^salt[p]^salt[old],old,p);
            if(!id)continue;
            if(depth==DEPTH){pending.push_back(id);continue;}
            replace_site(i,p);explore(depth+1);replace_site(i,old);
        }
    }
}
void descend(const int *s){
    start(s);
    if(!enter(key))return;
    components++;explore(0);
    while(!pending.empty()){
        int u[D];int m=stored[pending.back()].unpack(u);assert(m==D);
        pending.pop_back();start(u);explore(0);
    }
    assert(nboards==visited);
}
int main(){
#ifdef NDEBUG
    return 2;
#endif
    setup();
    slots=new uint32_t[1ULL<<28]();
    stored=new Board[MAX_STATES+1];
    Row row;int inputs=0;
    while(scanf("%d",&row[0])==1){
        for(int j=1;j<42;j++){int n=scanf("%d",&row[j]);assert(n==1);}
        for(int i=0;i<42;i++){
            assert(row[i]>=0&&row[i]<N);
            for(int j=0;j<i;j++){
                assert(row[j]!=row[i]);
                for(int k=0;k<j;k++)assert(!collinear(row[i],row[j],row[k]));
            }
        }
        ++inputs;
        int u[D],m=0;
        for(int i=0;i<D;i++)u[m++]=row[i];
        descend(u);
        fprintf(stderr,"input %d processed %lu found %zu time %.2f\n",inputs,visited,obtained.size(),clock()/1e6);
    }
    assert(nboards==visited&&!(n41%41)&&!(n42%861));
    printf("seeds %d components %lu orbits40 %lu directed %lu\n",inputs,components,visited,steps);
    printf("labeled %lu %lu %lu classes42 %zu\n",labels,n41/41,n42/861,obtained.size());
    printf("extensions");for(auto k:record)printf(" %lu",k);puts("");
}
