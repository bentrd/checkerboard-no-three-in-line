#include<immintrin.h>
#include<cstdio>
#include<cstdlib>
#include<algorithm>
#include<ctime>
#include<cassert>
#include<cstdint>
using namespace std;
using B=uint64_t;
using V=__m512i;
constexpr int N=392,M=44;
struct alignas(64)Mask{
 union{V v;B a[8];};
 void add(int p){a[p/64]|=1ull<<(p%64);}
 int pop(){for(int j=0;j<7;j++)if(a[j]){int i=j*64+__builtin_ctzll(a[j]);a[j]&=a[j]-1;return i;}return -1;}
};
Mask all,unit[N],line[N][N],star[M],occ;
int x[N],y[N],S[M],m,did[M],U[M],n,r,c,d;
bool on(int i,int j,int k){return (x[i]-x[j])*(y[i]-y[k])==(x[i]-x[k])*(y[i]-y[j]);}
bool any(V v){return _mm512_test_epi64_mask(v,v);}
int count(V v){return _mm512_reduce_add_epi64(_mm512_popcnt_epi64(v));}
long long spread[64],leaves[12],out[64],steps;
void setup(){
 for(int i=0;i<N;i++){x[i]=i/14;y[i]=i%14*2+x[i]%2;unit[i].add(i);all.add(i);}
 for(int i=0;i<N;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)if(on(i,j,k)){
    line[i][j].add(k);line[j][i].add(k);line[i][k].add(j);
    line[k][i].add(j);line[j][k].add(i);line[k][j].add(i);
 }
}
void report(int k,V v){
 Mask t;t.v=v;int u[48],h=0;
 for(int p=t.pop();p>=0;p=t.pop())u[h++]=p;
 assert(h==k);
 for(int i=0;i<h;i++)for(int j=0;j<i;j++)for(int g=0;g<j;g++)assert(!on(u[i],u[j],u[g]));
 printf("%d %d %d %d %d %d",k,n,r,c,d,m);for(int p=0;p<h;p++)printf(" %d",u[p]);puts("");fflush(stdout);
 out[k]++;
 if(k>=43)exit(43);
}
void extend(int k,Mask add,V base){
 if(k>=41)report(k,base);
 while(count(add.v)>=max(1,41-k)){
    int p=add.pop();V bad={};Mask t;t.v=base;
    for(int q=t.pop();q>=0;q=t.pop())bad|=line[p][q].v;
    Mask rest;rest.v=add.v&~bad;
    extend(k+1,rest,base|unit[p].v);
 }
}
template<int cap,int h> void scan(int lo,V a,V b,V f,V base){
    int need=41-m+h+1;
    V low=~(b|f);
    if constexpr(h+1==cap)if(count(low)<need)return;
    for(int j=lo;j<m;j++){
       V q=star[j].v;
       for(int i=0;i<h;i++)q&=~line[S[j]][S[did[i]]].v;
       did[h]=j;
       Mask add;add.v=low&(~a|q);
       V w=base^unit[S[j]].v;
       if(count(add.v)>=need){leaves[h+1]++;extend(m-h-1,add,w);}
       if constexpr(h+1<cap){V z=q&~a;scan<cap,h+1>(j+1,a^q,b^z,f^(z&~b),w);}
    }
}
template<int cap>void solve(){
 occ.v=V{};V a={},b={},f={},skip=~all.v;
 for(int i=0;i<m;i++){
   int p=S[i];assert(p>=0&&p<N&&!any(occ.v&unit[p].v));occ.add(p);
   V q={};
   for(int j=0;j<i;j++){
     V z=line[p][S[j]].v;
     q|=z;
     if constexpr(cap>0)star[j].v|=z;
   }
   if constexpr(cap==0)a|=q;
   else{
     star[i].v=q;
     V r=a&q,t=b&r;skip|=t&f;a^=q;b^=r;f^=t;
   }
 }
 assert(!any((a|b|f|(skip&all.v))&occ.v));
 skip|=occ.v;
 Mask z;z.v=~(skip|a|b|f);
 if(count(z.v)>=41-m){leaves[0]++;extend(m,z,occ.v);}
 if constexpr(cap>0)scan<cap,0>(0,a|skip,b|skip,f|skip,occ.v);
}
int main(){
 setup();
 while(scanf("%d%d%d%d%d",&m,&n,&r,&c,&d)==5){
   for(int j=0;j<m;j++)assert(scanf("%d",S+j)==1);
   ++steps;spread[m]++;
   if(steps%100000==0)fprintf(stderr,"seen %lld m %d n %d 41 %lld 42 %lld time %.2f\n",steps,m,n,out[41],out[42],clock()/1e6);
   switch(m){case 35:solve<0>();break;case 36:solve<1>();break;case 37:solve<2>();break;case 38:solve<3>();break;case 39:solve<4>();break;case 40:solve<5>();break;default:abort();}
 }
 fprintf(stderr,"finish %lld time %.2f\n",steps,clock()/1e6);
 for(int i=35;i<=43;i++)fprintf(stderr,"%d donors %lld outcomes %lld calls %lld\n",i,spread[i],out[i],leaves[i-35]);
}
