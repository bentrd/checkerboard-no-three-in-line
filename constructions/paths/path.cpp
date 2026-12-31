// Enumerate bounded-triple paths. On side 30, three replacements require
// at most three triples at both endpoints. Smaller moves allow four.
// The table uses complete 512-bit set comparisons. Hash collisions are harmless.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <immintrin.h>
#include <unordered_set>
#include <vector>

using U = uint64_t;
using V = __m512i;
using namespace std;

#ifndef SIDE
#define SIDE 28
#endif
constexpr int side=SIDE, N=side*side/2, M=(side==28 ? 43 : 46);
constexpr int limit=(side==28 ? 3 : 4);
#ifdef SINGLE30
constexpr int degree=1;
static_assert(side==30);
#else
constexpr int degree=3;
#endif
static_assert(side==28 || side==30);

struct alignas(64) Set {
    union { V bits; U word[8]; };
    void add(int i) { word[i/64] |= U(1)<<(i%64); }
    int has(int i) const { return (word[i/64]>>(i%64)) & 1; }
    bool operator==(const Set &z) const {
        return !_mm512_cmpneq_epi64_mask(bits,z.bits);
    }
    int list(int *out) const {
        int n=0;
        for(int j=0;j<8;++j)
            for(U a=word[j];a;a&=a-1)
                out[n++]=64*j+__builtin_ctzll(a);
        return n;
    }
};
struct Hash {
    size_t operator()(const Set &z) const {
        U h=0;
        for(U a:z.word) h=(h^a)*0x9e3779b97f4a7c15ULL+(h>>31);
        return h;
    }
};

inline bool anybit(V a){return _mm512_test_epi64_mask(a,a);}
inline int countbits(V a){return _mm512_reduce_add_epi64(_mm512_popcnt_epi64(a));}
inline int list(V a,int *out){Set t;t.bits=a;return t.list(out);}

int X[N],Y[N],line[N][N];
Set unit[N],all;
vector<Set> lines(1); // Empty mask for lines with only two sites of this color.
unordered_set<Set,Hash> seen;
vector<Set> states;
unordered_set<Set,Hash> starts;

void add_images(Set a,unordered_set<Set,Hash> &result){
    Set r={},t={},u={};
    int q[N],n=a.list(q);
    for(int i=0;i<n;++i){
        int p=q[i],v=(side/2)*Y[p]+X[p]/2;
        r.add(N-1-p);
        t.add(v);
        u.add(N-1-v);
    }
    result.insert(a);result.insert(r);result.insert(t);result.insert(u);
}
U edges[4],hist[5];

bool col(int p,int q,int r){
    return (X[q]-X[p])*(Y[r]-Y[p])==(Y[q]-Y[p])*(X[r]-X[p]);
}
void initialize(){
    for(int p=0;p<N;p++){
        X[p]=p/(side/2);
        Y[p]=2*(p%(side/2))+X[p]%2;
        unit[p].add(p);
        all.add(p);
    }
    for(int i=1;i<N;i++)for(int j=0;j<i;j++){
        if(line[i][j])continue;
        Set l={};
        for(int r=0;r<N;r++)if(col(i,j,r))l.add(r);
        int p[N],n=l.list(p);
        if(n<3)continue;
        int id=lines.size();
        lines.push_back(l);
        for(int a=1;a<n;a++)for(int b=0;b<a;b++)
            line[p[a]][p[b]]=line[p[b]][p[a]]=id;
    }
}
inline V wall(int a,int b){return lines[line[a][b]].bits;}
inline void admit(V v,int k){
    ++edges[k];
    Set s;s.bits=v;
    if(seen.insert(s).second)states.push_back(s);
}

// The candidate masks A[t] allow at most t triples with two retained points.
inline int cost(int p,V *A,int upper){
    for(int t=0;t<upper;t++)if(anybit(unit[p].bits&A[t]))return t;
    return upper;
}
inline int paircost(int a,int b,V core){
    V t=wall(a,b)&core;
    return anybit(t)?countbits(t):0;
}
template<int k>
inline void append(V core,V *A,int budget){
    int q[N],r[N],s[N];
    // Choose a point of cost <= floor(budget/k) first. Remove already
    // tried choices to give each unordered completion exactly one visit.
    int n=list(A[budget/k],q);
    V usable=A[budget];
    for(int i=0;i<n;++i){
        int a=q[i];
        if constexpr(k==1){
            admit(core|unit[a].bits,1);
        } else {
            usable &= ~unit[a].bits;
            int left=budget-cost(a,A,budget/k);
            V rest=usable;
            int nr=list(rest&A[left/(k-1)],r);
            for(int j=0;j<nr;++j){
                int b=r[j];
                rest &= ~unit[b].bits;
                int u=left-cost(b,A,left/(k-1))-paircost(a,b,core);
                if(u<0)continue;
                V two=core|unit[a].bits|unit[b].bits;
                if constexpr(k==2)admit(two,2);
                else {
                    int ns=list(rest&A[u],s);
                    for(int t=0;t<ns;++t){
                        int c=s[t];
                        int w=cost(c,A,u)+paircost(a,c,core)+paircost(b,c,core)+col(a,b,c);
                        if(w<=u)admit(two|unit[c].bits,3);
                    }
                }
            }
        }
    }
}

// Lower all insertion costs by one on U1 and by a second unit on U2.
// At limit four, a single deletion may release a third pair at U3.
inline V reduced(V *A,int t,V U1,V U2){
    return A[t]|(A[t+1]&U1)|(A[t+2]&U2);
}
void expand(const Set state,int size){
    int p[N];int n=state.list(p);
    assert(n==size);
    V active=state.bits,empty=all.bits&~active;
    V one[M]={},two[M]={},three[M]={};
    V b0={},b1={},b2={},b3={},big={};
    for(int i=1;i<n;i++)for(int j=0;j<i;j++){
        int a=p[i],b=p[j];
        int l=line[a][b];
        if(!l)continue;
        V t=lines[l].bits&~(unit[a].bits|unit[b].bits);
        if constexpr(limit==4){
            three[i]|=two[i]&t;
            three[j]|=two[j]&t;
        }
        two[i]|=one[i]&t;
        two[j]|=one[j]&t;
        one[i]|=t;
        one[j]|=t;
        // Bit-sliced count, with a persistent overflow flag.
        V c=t&b0,d=c&b1,e=d&b2;
        big|=e&b3;
        b0^=t;b1^=c;b2^=d;b3^=e;
    }
    int charge[M]={},triples=0;
    for(int i=0;i<n;i++){
        V t=unit[p[i]].bits;
        int v=anybit(t&b0)+2*anybit(t&b1)+4*anybit(t&b2);
        assert(!anybit(t&(b3|big)) && v<=limit);
        triples+=v;
        charge[i]=v;
    }
    assert(triples%3==0);
    triples/=3;
    assert(triples<=limit);
    if(n==M){
        ++hist[triples];
        if(!triples){
            printf("FOUND");
            for(int i=0;i<n;i++)printf(" %d",p[i]);
            puts("");
            exit(42);
        }
    }
    V A[12];
    for(int t=0;t<12;t++){
        V v=empty&~big;
        v&=(t&1)?b0:~b0;
        v&=(t&2)?b1:~b1;
        v&=(t&4)?b2:~b2;
        v&=(t&8)?b3:~b3;
        A[t]=t?v|A[t-1]:v;
    }
    if(n==M-1){
        assert(!triples);
        int q[N],len=list(A[limit],q);
        for(int i=0;i<len;i++)admit(active|unit[q[i]].bits,0);
        return;
    }
    for(int i=0;i<M;i++)if(charge[i]==triples){
        Set subset;
        subset.bits=active^unit[p[i]].bits;
        if(!starts.count(subset)){
            printf("NEW");
            int q[N],len=subset.list(q);
            for(int j=0;j<len;j++)printf(" %d",q[j]);
            puts("");
            exit(41);
        }
    }
    int touched[M][M]={};
    if constexpr(degree>1){
        // The number of triples containing both endpoints can reach two.
        for(int i=1;i<M;i++)if(charge[i])
            for(int j=0;j<i;j++)if(charge[j])
                touched[i][j]=countbits(wall(p[i],p[j])&active&~(unit[p[i]].bits|unit[p[j]].bits));
    }
    for(int i=0;i<M;i++){
        int a=p[i],bi=limit-triples+charge[i];
        V ai=active^unit[a].bits;
        V B[9];
        if constexpr(degree==1){
            B[bi]=reduced(A,bi,one[i],two[i])|(A[bi+3]&three[i]);
        } else {
            for(int t=0;t<9;t++)B[t]=reduced(A,t,one[i],two[i])|(A[t+3]&three[i]);
        }
        append<1>(ai,B,bi);
        if constexpr(degree==1)continue;
        for(int j=0;j<i;j++){
            int b=p[j],bj=bi+charge[j]-touched[i][j];
            V aj=ai^unit[b].bits;
            V w=wall(a,b),C[6];
            // Subtract the pair ab only once, even on a line of four.
            V d1=one[j]&(~w|two[j]),d2=two[j]&(~w|three[j]),d3=three[j]&~w;
            for(int t=0;t<6;t++)C[t]=reduced(B,t,d1,d2)|(B[t+3]&d3);
            if(anybit(C[bj/2])&&countbits(C[bj])>=2)append<2>(aj,C,bj);
            // For a three-site move, require at most three triples
            // in the original state and adjust the target budget to three.
            if(triples>3)continue;
            for(int k=0;k<j;k++){
                int c=p[k],bk=bj-(limit-3)+charge[k]-touched[i][k]-touched[j][k]+col(a,b,c);
                V u=wall(a,c),v=wall(b,c);
                // Only pairs with a still retained partner are released.
                V r1=one[k]&~(u&v)&(~(u|v)|two[k]);
                V r2=two[k]&~(u|v);
                if(!anybit(reduced(C,bk/3,r1,r2)))continue;
                if(countbits(reduced(C,bk,r1,r2))<3)continue;
                V D[4];
                for(int t=0;t<=bk;t++)D[t]=reduced(C,t,r1,r2);
                append<3>(aj^unit[c].bits,D,bk);
            }
        }
    }
}

int main(){
    initialize();
    int a,parents=0;
    while(scanf("%d",&a)==1){
        Set s={};
        for(int i=0;i<M-1;i++){
            if(i){int read=scanf("%d",&a);assert(read==1);}
            assert(a>=0&&a<N);
            s.add(a);
        }
        ++parents;
        add_images(s,starts);
        expand(s,M-1);
    }
    printf("sources %d initial %zu\n",parents,states.size());
    size_t boundary=states.size(),level=0;
    for(size_t h=0;h<states.size();h++){
        expand(states[h],M);
        if(h+1==boundary){
            printf("%zu %zu %zu\n",level++,boundary,states.size());
            fflush(stdout);
            boundary=states.size();
        }
    }
    unordered_set<Set,Hash> expanded;
    for(const Set &s:states)add_images(s,expanded);
    printf("images %zu %zu\n",starts.size(),expanded.size());
    printf("counts");
    for(int i=1;i<=limit;i++)printf(" %llu",(unsigned long long)hist[i]);
    printf("\nedges");
    for(int i=1;i<=degree;i++)printf(" %llu",(unsigned long long)edges[i]);
    puts("");
}
