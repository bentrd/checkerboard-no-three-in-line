#include<cstdint>
#include<cstdio>
#include<cstdlib>
#include<cmath>
#include<cassert>
#include<algorithm>
#include<ctime>
#include<iostream>
#include<string>
#include<array>
#include<vector>
#include<numeric>
using namespace std;
using B=uint64_t;
using V=__uint128_t;
inline int pop(V v){return __builtin_popcountll(v)+__builtin_popcountll(v>>64);}
inline int first(V &v){int j=(B)v?__builtin_ctzll(v):64+__builtin_ctzll(v>>64);v&=v-1;return j;}
constexpr int N=392,H=28,L=8000;
int X[N],Y[N],U[N],W[N],idx[N][N],lineCount;
bool col(int p,int q,int r){return (X[q]-X[p])*(Y[r]-Y[p])==(Y[q]-Y[p])*(X[r]-X[p]);}
void setup(){
 for(int i=0;i<N;i++){int x=X[i]=i/14,y=Y[i]=i%14*2+x%2;U[i]=(x+y)/2;W[i]=13+(x-y)/2;}
 for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(!idx[i][j]){
   int s[H],m=0;s[m++]=i;s[m++]=j;
   for(int k=0;k<N;k++)if(k!=i&&k!=j&&col(i,j,k))s[m++]=k;
   if(m==2)continue;
   ++lineCount;assert(lineCount<L);
   for(int a=0;a<m;a++)for(int b=0;b<a;b++)idx[s[a]][s[b]]=idx[s[b]][s[a]]=lineCount;
 }
}
struct Stats{
 B rows,trans,large,pass,nodes,launch,found;
 int maxraw,maxcut;
} stats[90],*z;
int n,row,rot,c,d,m,T,low,high,Bd;
int price[4][28],cost0[N];
void init_prices(){
 int s[83]={240,198,160,126,96,70,48,30,16,6,0,0,0,0,0,0,0,0,6,16,30,48,70,96,126,160,198,240,-160,-76,0,68,128,180,224,260,294,328,360,384,400,408,408,400,384,360,328,294,260,224,180,128,68,0,-76,-160,-152,-72,0,64,120,168,208,240,274,310,338,358,370,374,370,358,338,310,274,240,208,168,120,64,0,-72,-152};
 for(int g=0;g<28;g++){
   price[0][g]=price[1][g]=s[g];
   price[2][g]=max(0,s[28+g]);price[3][g]=g==27?0:max(0,s[56+g]);
 }
 for(int p=0;p<N;p++){
    cost0[p]=price[0][X[p]]+price[1][Y[p]]+price[2][U[p]]+price[3][W[p]]-694;
    assert(cost0[p]>=0);
 }
}
int pos[H][90][8],len[H][90],xlo[H],xhi[H],site[128];
struct Rule{V mask;int size;};
Rule active[L];V seen[L];int dirty[L],countd,nactive;
bool pass_price(V remain,V req,int budget){
 int ct[4][28]={},s=0;
 int val[128],k=0;
 while(remain){
   int i=first(remain),p=site[i];
   ct[0][X[p]]++;ct[1][Y[p]]++;ct[2][U[p]]++;ct[3][W[p]]++;
   if((V(1)<<i)&req)s+=cost0[p];else val[k++]=cost0[p];
 }
 int total=0;
 for(int f=0;f<4;f++){
   int top[56],u=0;
   for(int g=0;g<28;g++){
      if(ct[f][g])top[u++]=price[f][g];
      if(ct[f][g]>1)top[u++]=price[f][g];
   }
   if(u<T)return false;
   nth_element(top,top+T,top+u,greater<int>());
   for(int j=0;j<T;j++)total+=top[j];
 }
 if(k<=budget)return true;
 nth_element(val,val+k-budget,val+k);
 for(int j=0;j<k-budget;j++)s+=val[j];
 return total>=694*T+s;
}
inline bool branch(V remain,V req,int budget){
 z->nodes++;if(budget<0)return false;
 int deg[128]={},high=0,w=-1,lb=0;
 V used=0,kill=0;int total=0;
 for(int h=0;h<nactive;h++){
   V g=active[h].mask&remain;
   int t=pop(g)-2;if(t<=0)continue;
   V free=g&~req;
   int f=pop(free);if(f<t)return false;
   if(f==t){kill|=free;continue;}
   if(int gain=n<12?t-pop(free&used):(free&used?0:t);gain>0){
      used|=free;lb+=gain;if(lb>budget)return false;
   }
   total+=t;
   while(free){int i=first(free);if(++deg[i]>high)high=deg[i],w=i;}
 }
 if(kill)return branch(remain^kill,req,budget-pop(kill));
 if(w<0){
    int g=pop(remain);assert(g>=T);z->found++;
    printf("%d %d %d %d %d %d %d",g,n,row,rot,c,d,m);
    int pi[128],l=0;
    while(remain)pi[l++]=site[first(remain)];
    for(int i=0;i<l;i++){
       for(int j=0;j<i;j++)for(int k=0;k<j;k++)assert(!col(pi[i],pi[j],pi[k]));
       printf(" %d",pi[i]);
    }
    puts("");fflush(stdout);
    if(g>=43)exit(43);
    return true;
 }
 if(high*budget<total)return false;
 if(n<12&&!pass_price(remain,req,budget))return false;
 V v=V(1)<<w;
 if(branch(remain^v,req,budget-1))return true;
 return branch(remain,req|v,budget);
}
inline bool consider(){
 z->pass++;
 V full=(V(1)<<m)-1;
 countd=0;nactive=0;
 for(int i=1;i<m;i++){
   const int *tab=idx[site[i]];
   for(int j=0;j<i;j++){
     int g=tab[site[j]];if(!g)continue;
     if(!seen[g])dirty[countd++]=g;
     seen[g]|=(V(1)<<i)|(V(1)<<j);
   }
 }
 int check=0;
 for(int i=0;i<countd;i++){
    int g=dirty[i],k=pop(seen[g]);
    if(k>2){active[nactive++]={seen[g],k};check+=k-2;}
    seen[g]=0;
 }
 sort(active,active+nactive,[](Rule a,Rule b){return a.size>b.size;});
 return branch(full,0,m-T);
}
inline void build(int (*Q)[2]){
 m=0;
 for(int u=0;u<H;u++){
   int a=(u-c+n)%n;
   for(int g=0;g<2;g++){
      int b=Q[a][g]+d;if(b>=n)b-=n;
      for(int h=0;h<len[u][b];h++)site[m++]=pos[u][b][h];
   }
 }
 assert(m<128);
}
inline int cap(int *proj){
 unsigned char cnt[28]={};int total=0;
 for(int i=0;i<m;i++)total+=cnt[proj[site[i]]]++<2;
 return total;
}
inline void search(int (*Q)[2]){
 z->trans+=n*n;
 int lo[H][2],hi[H][2],offset=0;
 for(int u=0;u<H;u++)offset+=2*((xhi[u]-xlo[u]+1)/n);
 for(c=0;c<n;c++){
   int v[90]={};
   for(int u=0;u<H;u++){
      int a=(u-c+n)%n;
      int r=(xhi[u]-xlo[u]+1)%n;if(!r)continue;
      int h=xlo[u]%n;
      for(int j=0;j<2;j++){
          int b=h-Q[a][j];if(b<0)b+=n;
          int e=b+r;
          ++v[b];
          if(e>=n){++v[0];e-=n;}
          --v[e];
      }
   }
   int q=offset;
   for(d=0;d<n;d++){
      q+=v[d];z->maxraw=max(z->maxraw,q);
      if(q<T)continue;
      z->large++;build(Q);assert(m==q);
      int cap0=min(cap(X),cap(Y));
      if(cap0<T)continue;
      int k=min(cap0,min(cap(U),cap(W)));
      z->maxcut=max(z->maxcut,k);
      if(k<T)continue;
      consider();
   }
 }
}
int main(int argc,char **argv){
 setup();init_prices();T=atoi(argv[1]);low=atoi(argv[2]);high=atoi(argv[3]);assert(low>=9&&high<=86);
 int alph[256];fill(alph,alph+256,-1);
 string chars="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,.";
 for(int i=0;i<chars.size();i++)alph[chars[i]]=i;
 ios::sync_with_stdio(false);string s;
 while(getline(cin,s)){
   n=s.size()/2;row++;
   if(n<low||n>high)continue;
   z=stats+n;
   if(z->rows++==0){
      for(auto &k:len)fill(k,k+90,0);
      fill(xlo,xlo+28,28);fill(xhi,xhi+28,-1);
      for(int p=0;p<N;p++){
         int u=U[p],v=W[p];
         xlo[u]=min(xlo[u],v);xhi[u]=max(xhi[u],v);
         v%=n;pos[u][v][len[u][v]++]=p;
      }
   }
   int P[90][2],Q[90][2],f[90]={};
   for(int i=0;i<2*n;i++){
      int b=alph[s[i+1]];assert(b>=0&&b<n&&f[b]<2);
      P[i/2][i%2]=b;Q[b][f[b]++]=i/2;
   }
   rot=0;search(P);rot=1;search(Q);
   if(row%10000==0)fprintf(stderr,"seen %d n %d large %lu pass %lu nodes %lu found %lu time %.2f\n",row,n,z->large,z->pass,z->nodes,z->found,clock()/1e6);
 }
 fprintf(stderr,"finish %d time %.2f\n",row,clock()/1e6);
 for(int j=low;j<=high;j++)if(stats[j].rows){auto r=stats[j];fprintf(stderr,"%d %lu %lu %lu %lu %lu %lu %d %d\n",j,r.rows,r.trans,r.large,r.pass,r.nodes,r.found,r.maxraw,r.maxcut);}
}
