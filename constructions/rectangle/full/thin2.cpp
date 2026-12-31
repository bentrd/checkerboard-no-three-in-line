#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <numeric>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <immintrin.h>
using namespace std;
using U=uint32_t;
using B=uint64_t;
struct alignas(64) Bits {
 union { unsigned short row[32]; __m512i v; };
 void add(int p){row[p>>4]|=1u<<(p&15);}
};
constexpr int L=512;
int m,n,c,X[L],Y[L],cost[L],ans[64],budget;
Bits base,block[L][L],ban[64][34];
B nodes,leaves,limits[32];
int order0[32],weight[32][65536];
int index0(int x,int y){return 16*x+y/2;}
inline int bit(U &t){int i=__builtin_ctz(t);t&=t-1;return i;}
int sq(int x){return x*x;}
int val[3][32],def[3][4][256],sl[3][32];
U priceMask[3];
void prep(){
 for(int l=0;l<3;l++)for(int j=0;j<32;j++)val[l][j]=0;
 for(int x=0;x<m;x++){
    int ny=(x+c)%2;
    sl[0][x]=ny*16;sl[1][x]=(x+ny)/2;sl[2][x]=(m-1-x+ny)/2;
    weight[x][0]=200000;
    int first[65536]={};
    first[0]=100000;
    for(int u=1;u<=base.row[x];u++){
      int j=__builtin_ctz(u),v=u&(u-1);
      first[u]=min(first[v],cost[16*x+j]);
      weight[x][u]=min(weight[x][v],cost[16*x+j]+first[v]);
    }
    for(U t=base.row[x];t;){
      int j=bit(t),a=2*x-(m-1),b=2*(2*j+ny)-(n-1);
      val[0][sl[0][x]+j]=2*max(0,sq(b)-sq(n-m));
      val[1][sl[1][x]+j]=max(0,sq(2*m)-sq(a+b));
      val[2][sl[2][x]+j]=max(0,sq(2*m)-sq(a-b));
    }
 }
 for(int l=0;l<3;l++){
    priceMask[l]=0;
    for(int j=0;j<32;j++)if(val[l][j])priceMask[l]|=1u<<j;
    for(int j=0;j<4;j++)for(U s=1;s<256;s++)
       def[l][j][s]=def[l][j][s&(s-1)]+val[l][j*8+__builtin_ctz(s)];
 }
}
inline int price(int l,U mask){
 return def[l][0][mask&255]+def[l][1][(mask>>8)&255]+def[l][2][(mask>>16)&255]+def[l][3][mask>>24];
}
inline int forced(const Bits &a){
 U p0=0,p1=0,p2=0,q0=0,q1=0,q2=0;
 for(int x=0;x<m;x++){
   U r=a.row[x],y=r<<sl[0][x],u=r<<sl[1][x],v=r<<sl[2][x];
   q0|=p0&y;p0|=y;q1|=p1&u;p1|=u;q2|=p2&v;p2|=v;
 }
 return price(0,~q0)+price(0,~p0)+price(1,~q1)+price(1,~p1)+price(2,~q2)+price(2,~p2);
}
bool ready(){
 base.v=_mm512_setzero_si512();
 int d=2*m,h=n-m;
 int u[128]={},v[128]={},r[48]={};
 budget=4*m*h*h-4*m*d*d;
 int loc[512],cnt=0;
 for(int x=0;x<m;x++){
    int a=2*x-(m-1);budget+=4*a*a;
    for(int y=(x+c)%2;y<n;y+=2){
      int p=index0(x,y),b=2*y-(n-1);
      ++u[48+x+y];++v[48+x-y];++r[y];
      cost[p]=max(0,sq(a+b)-d*d)+max(0,sq(a-b)-d*d)+2*max(0,h*h-b*b);
      X[p]=x;Y[p]=y;loc[cnt++]=p;base.add(p);
    }
    if(__builtin_popcount(base.row[x])<2)return false;
 }
 for(int y=0;y<n;y++)budget+=2*min(2,r[y])*max(0,sq(2*y-(n-1))-h*h);
 for(int j=0;j<128;j++){
   if(u[j])budget+=min(2,u[j])*max(0,d*d-sq(2*(j-48)-m-n+2));
   if(v[j])budget+=min(2,v[j])*max(0,d*d-sq(2*(j-48)-m+n));
 }
 if(budget<0)return false;
 for(int i=0;i<cnt;i++)for(int j=0;j<i;j++){
    int p=loc[i],q=loc[j];Bits b;b.v=_mm512_setzero_si512();
    int dx=X[p]-X[q],dy=Y[p]-Y[q],g=gcd(dx,dy);
    if((dx/g+dy/g)&1)g/=2;dx/=g;dy/=g;
    if(dx)for(int e:{-1,1})for(int x=X[p]+e*dx,y=Y[p]+e*dy;(unsigned)x<m&&(unsigned)y<n;x+=e*dx,y+=e*dy)b.add(index0(x,y));
    b.row[X[q]]&=~(1u<<(q&15));block[p][q]=b;block[q][p]=b;
 }
 prep();budget+=forced(base);return true;
}
bool go(U active,Bits a,int left,int level){
 nodes++;limits[level]++;
 if(!active)return true;
 int col=-1,best=100,need=0;
 for(U mask=active;mask;){
    int i=bit(mask),k=__builtin_popcount(a.row[i]);
    if(k<2)return false;
    if(k<best)best=k,col=i;
    need+=weight[i][a.row[i]];if(need>left)return false;
 }
 if(need+forced(a)>left)return false;
 int points[16],count=0;
 for(U t=a.row[col];t;)points[count++]=col*16+bit(t);
 int nold=2*level;
 for(int i=0;i<count;i++){
   int p=points[i];__m512i mask=_mm512_setzero_si512();
   for(int j=0;j<nold;j++)mask|=block[p][ans[j]].v;
   ban[level][i].v=mask;
 }
 U rest=active^(1u<<col);
 for(int i=1;i<count;i++)for(int j=0;j<i;j++){
   int p=points[i],q=points[j],price=cost[p]+cost[q];
   if(price>left)continue;
   if(!level&&(n&1)&&Y[p]+Y[q]>n-1)continue;
   Bits b;b.v=a.v&~(ban[level][i].v|ban[level][j].v);
   b.row[col]=(1u<<(p&15))|(1u<<(q&15));ans[nold]=p;ans[nold+1]=q;
   if(go(rest,b,left-price,level+1))return true;
 }
 return false;
}
int main(int argc,char**argv){
 int lo=atoi(argv[1]),hi=atoi(argv[2]);
 for(m=lo;m<=hi;m++){
   for(n=m;n<=31;n++){
     if(3*(m*n-m%2)*(n-m)<2*m*(m*m-1))continue;
     int k=0;
     for(c=0;c<=((m&n)&1);c++){
       nodes=0;fill(limits,limits+32,0);double st=clock();
       bool ok=ready()&&go((1u<<m)-1,base,budget,0);
       printf("%d %d %d %d %llu %d",m,n,c,ok,(unsigned long long)nodes,budget);
       if(ok)for(int i=0;i<2*m;i++)printf(" %d",X[ans[i]]*100+Y[ans[i]]);
       puts("");fflush(stdout);
       fprintf(stderr,"%d %d %d nodes %llu ok %d time %.3f\n",m,n,c,(unsigned long long)nodes,ok,(clock()-st)/CLOCKS_PER_SEC);
       if(ok){k=1;break;}
     }
     if(k)break;
   }
 }
}
