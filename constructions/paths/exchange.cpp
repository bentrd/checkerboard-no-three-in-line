// Enumerate legal replacements of at most eight sites in each input placement.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <immintrin.h>
using namespace std;

using U = uint64_t;
using V = __m512i;
constexpr int N = SIDE*SIDE/2, M = SIDE==28 ? 42 : 45, K = 8;
static_assert(SIDE==28 || SIDE==30);

struct alignas(64) Set {
    union { V bits; U word[8]; };
    void add(int v){word[v/64]|=U(1)<<(v%64);}
    int pop(){
        for(int i=0;i<8;i++)if(word[i]){
            int b=__builtin_ctzll(word[i]);
            word[i]&=word[i]-1;
            return 64*i+b;
        }
        return -1;
    }
};
inline int size_of(V v){
    return _mm512_reduce_add_epi64(_mm512_popcnt_epi64(v));
}
int x[N],y[N],site[M],drop[K],additions[K],number;
Set line[N][N],release_one[M],both[M][M];

bool collinear(int i,int j,int k){
    return (x[i]-x[j])*(y[i]-y[k])==(x[i]-x[k])*(y[i]-y[j]);
}

// 'avail' already accounts for all pairs retained from the input.
void extend(int k,Set avail,int n){
    if(n==k){
        printf("%d %d",number,k);
        for(int i=0;i<k;i++)printf(" %d",site[drop[i]]);
        for(int i=0;i<k;i++)printf(" %d",additions[i]);
        puts("");
        return;
    }
    while(size_of(avail.bits)>=k-n){
        int p=avail.pop();
        assert(p>=0 && p<N);
        V blocked={};
        for(int j=0;j<M;j++)
            if(!binary_search(drop,drop+k,j))blocked|=line[p][site[j]].bits;
        for(int j=0;j<n;j++)blocked|=line[p][additions[j]].bits;
        additions[n]=p;
        Set rest;
        rest.bits=avail.bits&~blocked;
        extend(k,rest,n+1);
    }
}

// One bit per board site in each binary digit of the conflict count.
// Dropping j removes at most one conflict per outside site.
template<int k>
void enumerate(int lower,V a,V b,V c,V d){
    const V one_or_zero=~(b|c|d);
    const V zero=one_or_zero&~a;
    if constexpr(k==K-1){
        if(size_of(one_or_zero)<K)return;
    }
    for(int j=lower;j<M;j++){
        V lost=release_one[j].bits;
        for(int h=0;h<k;h++)lost&=~both[j][drop[h]].bits;
        Set opts;
        opts.bits=zero|(one_or_zero&lost);
        drop[k]=j;
        if(size_of(opts.bits)>=k+1)extend(k+1,opts,0);
        if constexpr(k+1<K){
            V u=lost&~a,w=u&~b;
            enumerate<k+1>(j+1,a^lost,b^u,c^w,d^(w&~c));
        }
    }
}

int main(){
#ifdef NDEBUG
    return 2;
#endif
    for(int i=0;i<N;i++){
        x[i]=i/(SIDE/2);
        y[i]=2*(i%(SIDE/2))+x[i]%2;
    }
    for(int i=0;i<N;i++)for(int j=0;j<i;j++)
        for(int p=0;p<N;p++)if(p!=i && p!=j && collinear(i,j,p)){
            line[i][j].add(p);
            line[j][i].add(p);
        }
    while(scanf("%d",site)==1){
        for(int i=1;i<M;i++)assert(scanf("%d",site+i)==1);
        assert(site[0]>=0 && site[M-1]<N);
        for(int i=1;i<M;i++)assert(site[i-1]<site[i]);
        for(int i=0;i<M;i++){
            release_one[i]=Set{};
            for(int j=0;j<M;j++)if(j!=i){
                both[i][j]=line[site[i]][site[j]];
                release_one[i].bits|=both[i][j].bits;
            }
        }
        Set hit[4]={};
        for(int p=0;p<512;p++){
            int q=15;
            if(p<N && !binary_search(site,site+M,p)){
                q=0;
                for(int i=0;i<M;i++)for(int j=0;j<i;j++)
                    q+=collinear(p,site[i],site[j]);
                assert(q>0); // Every input is maximal.
                if(q>K)q=15;
            }
            for(int t=0;t<4;t++)if((q>>t)&1)hit[t].add(p);
        }
        enumerate<0>(0,hit[0].bits,hit[1].bits,hit[2].bits,hit[3].bits);
        number++;
    }
    printf("inputs %d\n",number);
}
