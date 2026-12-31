#ifdef NDEBUG
#error Assertions must be enabled.
#endif
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <cstdlib>
using namespace std;
using I=long long;
using W=__int128;
// All tabulated function values are in units of 1/10000.
int K,H,J,target;
I h[35][195],u[130],v[130],prefix[35][195];
I lipschitz,curve;
I count_tests=0,worst=1000000000,upper=0;
I ceil_ratio(I a,I d){assert(a>=0&&d>0);return (a+d-1)/d;}
// Signed integral from 0 to x/d, multiplied by 2 H d^2 and the height scale.
W primitive(int k,I x,I d){
 if(k==K)return 0;
 auto y=llabs(x)*H;
 int b=min<I>(H,y/d);
 I z=y-b*d;
 W a=(W)d*d*prefix[k][b]+(W)2*d*z*h[k][b]+(W)z*z*(h[k][b+1]-h[k][b]);
 return x<0?-a:a;
}
I linear(const I f[],int n,I x,I d){
 // Numerator with denominator d. Constant extension.
 I y=clamp(x,0LL,d)*n;
 int b=min<I>(n-1,y/d);
 return f[b]*d+(y-b*d)*(f[b+1]-f[b]);
}
I integral(I r,I s,I n){
 // Floor in units of 1/10000 of the two terms with denominators s.
 if(!s){
   I z=0;
   for(int k=0;k<K;k++)z+=linear(h[k],H,r,n);
   return z/(2*K*n);
 }
 W a=0;
 for(int k=0;k<K;k++){
   I l=K*r-k*s,b=K*r+k*s;
   I c=l-s,d=b+s;
   a+=primitive(k,d,K*n)-primitive(k,b,K*n)+primitive(k,l,K*n)-primitive(k,c,K*n);
 }
 assert(a>=0);
 return a/(8LL*H*K*K*n*s);
}
I endpoint(I i,I j,I n,bool middle,I &high){
 I z=linear(u,J,i,n)+linear(u,J,j,n)+linear(v,J,i+j,n);
 if(!middle)z+=linear(v,J,i-j,n);
 I ceiling=z>0?ceil_ratio(z,n):z/n;
 I value=integral(i,j,n)+integral(j,i,n);
 high=max(high,value+2);
 return value-ceiling;
}
I error(I i,I n){
 I q=i?min(lipschitz,ceil_ratio(curve,i)):lipschitz;
 return ceil_ratio(q,n);
}
bool possible(I i,I j,I n,bool middle){
 // Scaled parameters rounded outwards in units of 1/1000000.
 constexpr I T=1000000;
 I r=i*T,s=j*T;
 if(j>i)return false;
 if(middle){
   if(s+T<330700*n||r>457712*n)return false;
   if(r+s+2*T<756658*n||r+s>820165*n)return false;
 }else{
   if(r+T<457710*n||r>788412*n||s>330702*n)return false;
   if(r-s+T<275092*n||r+s>n*T)return false;
   if(r+s>756661*n&&r+s+2*T<820163*n)return false;
   if(r-s-T>756661*n&&r-s+T<820163*n)return false;
 }
 return true;
}
bool visit(I i,I j,I n,bool middle){
 if(!possible(i,j,n,middle))return true;
 count_tests++;
 I high=0;
 I q=endpoint(2*i+1,2*j+1,2*n,middle,high);
 for(int a=0;a<2;a++)for(int b=0;b<2;b++)
   q=min(q,endpoint(i+a,j+b,n,middle,high));
 auto low=q-error(i,n)-error(j,n);
 high+=error(i,n)+error(j,n);
 if(low>=target&&(K!=20||high<=30000)){worst=min(worst,low);upper=max(upper,high);return true;}
 if(n>=J*2048){
   printf("failed %lld %lld %lld type %d endpoint %lld low %lld\n",i,j,n,(int)middle,q,low);
   return false;
 }
 for(int a=0;a<2;a++)for(int b=0;b<2;b++)if(!visit(2*i+a,2*j+b,2*n,middle))return false;
 return true;
}
int main(){
 assert(scanf("%d%d%d%d",&K,&H,&J,&target)==4);
 assert(1<=K&&K<=24&&H==112&&J==56&&-1000000<=target&&target<=1000000);
 I L=0,D=0;
 for(int i=0;i<K;i++){
  for(int j=0;j<=H;j++)assert(scanf("%lld",&h[i][j])==1&&0<=h[i][j]&&h[i][j]<=200000);
  h[i][H+1]=h[i][H];
  I a=0;
  for(int j=0;j<H;j++){
   prefix[i][j+1]=prefix[i][j]+h[i][j]+h[i][j+1];
   a=max(a,H*llabs(h[i][j+1]-h[i][j]));
  }
  L+=a;
 }
 for(int k=1;k<=K;k++){
  I a=0;
  for(int j=0;j<H;j++)
   a=max(a,H*llabs(h[k-1][j+1]-h[k-1][j]-h[k][j+1]+h[k][j]));
  D+=a;
 }
 lipschitz=ceil_ratio(L,K);
 curve=ceil_ratio(lipschitz+D,4);
 for(int i=0;i<=J;i++)assert(scanf("%lld",&u[i])==1&&-200000<=u[i]&&u[i]<=200000);
 for(int i=0;i<=J;i++)assert(scanf("%lld",&v[i])==1&&-200000<=v[i]&&v[i]<=200000);
 printf("L %lld curvature %lld\n",lipschitz,curve);
 for(int i=0;i<J;i++)for(int j=0;j<=i;j++)for(bool mid:{false,true})
   if(!visit(i,j,J,mid))return 1;
 printf("boxes %lld certified minimum %lld upper %lld\n",count_tests,worst,upper);
}
