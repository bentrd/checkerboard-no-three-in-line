#include<bits/stdc++.h>
using namespace std;
struct P{int x,y;};
constexpr int N=28;
int freq[96][200],sup[96][200];
int main(int argc,char**argv){
 int alphabet[256];fill(alphabet,alphabet+256,-1);
 string chars="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,.";
 for(int i=0;i<chars.size();i++)alphabet[chars[i]]=i;
 int need=atoi(argv[1]);string t;
 int r=0,ct=0;
 while(getline(cin,t)){
  ++r;int n=t.size()/2;
  if(n*2<need||n>90)continue;
  if(t.size()!=2*n+1)continue;
  int m=2*n;P z[190];int X[190],Y[190],f[190]={};
  for(int i=0;i<m;i++){
   int a=i/2,c=t[i+1],b=alphabet[c];assert(b>=0&&b<n);f[b]++;
   z[i]={a+b,a-b};X[i]=a+b;Y[i]=a-b;
  }
  for(int j=0;j<n;j++)assert(f[j]==2);
  sort(X,X+m);sort(Y,Y+m);
  int best=0;
  sort(z,z+m,[](P a,P b){return a.y<b.y;});
  for(int c=-X[m-need];c<N-X[need-1];c++){
    int u[190],t=0;
    for(int i=0;i<m;i++)if((unsigned)(z[i].x+c)<N)u[t++]=i;
    if(t<need)continue;
    int last=-999;
    for(int i=0;i+need<=t;i++){
      int lo=max(last+1,z[u[i+need-1]].y-(N-1)),hi=z[u[i]].y;
      if(lo>hi)continue;
      last=hi;
      for(int neg=lo;neg<=hi;neg++){
        int k=0,T[180];
        for(int h=0;h<t;h++){
          int x=z[u[h]].x+c,y=z[u[h]].y-neg;
          if((unsigned)y<N)T[k++]=14*x+(((x+y)&1)?N-1-y:y)/2;
        }
        best=max(best,k);assert(k>=need);
        sup[n][k]++;ct++;
        printf("%d %d %d %d %d",k,n,r,c,-neg);
        for(int i=0;i<k;i++)printf(" %d",T[i]);puts("");
      }
    }
  }
  freq[n][best]++;
 }
 fprintf(stderr,"scanned %d listed %d time %.2f\n",r,ct,clock()/1e6);
 for(int n=need/2;n<=90;n++){fprintf(stderr,"%d ",n);for(int j=need;j<=64;j++)if(freq[n][j]||sup[n][j])fprintf(stderr,"%d:%d/%d ",j,freq[n][j],sup[n][j]);fprintf(stderr,"\n");}
}
