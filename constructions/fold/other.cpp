#include<algorithm>
#include<array>
#include<vector>
#include<string>
#include<cmath>
#include<cstdio>
#include<iostream>
#include<cstdint>
#include<cassert>
#include<numeric>
#include<ctime>
using namespace std;
struct P{int x,y;};
struct Mat{int a,b,c,d;};
constexpr int N=28, M=35;
int row,n,m,freq[90][190],sum[90],used[90],hist[90][400];
P source[180];
vector<Mat> matrices[90];long long tested,valid,shown;
inline bool acceptable(int p,int q,int n){
 if(p<=0 || gcd(p,q)*17>n-1)return false;
 P w[1600];int k=0;
 for(int u=-27;u<=27;u++)for(int v=-27+abs(u);v<=27-abs(u);v++)
    if(abs(p*u+q*v)<n)w[k++]={u,v};
 for(int a=0;a<=7;a++)for(int b=-7;b<=7;b++)if(gcd(a,b)==1){
   bool good=false;for(int z=0;z<k;z++)if(w[z].x*a+w[z].y*b>=17){good=true;break;}
   if(!good)return false;
 }
 return true;
}
void setup(int n){
 vector<P> first,second;
 for(int p=1;p<=20*(n-1)/58;p++)for(int q=0;q<=p;q++)if(acceptable(p,q,n)){
    first.push_back({p,q});
    for(int a:{-p,p})for(int b=-q;b<=q;b+=2*max(1,q)){
       second.push_back({a,b});if(p!=q)second.push_back({b,a});
    }
 }
 for(auto [a,b]:first)for(auto [c,d]:second){
    if(!b && d<=0)continue;
    if(a==b && c<=d)continue;
    if(a*d==b*c)continue;
    if(a==1&&b==0&&c==0&&d==1)continue;
    matrices[n].push_back({a,b,c,d});
 }
 cerr<<"n "<<n<<" matrices "<<matrices[n].size()<<endl;
}
int heads[25000],cnt[25000],nextid[190],res[190],unique0[190];
int mod(int a,int b){int q=a%b;return q<0?q+b:q;}
inline bool trymap(Mat B){
 tested++;
 auto [a,b,c,d]=B;
 int det=a*d-b*c,D=abs(det),distinct=0,large=0;
 assert(D*D<=25000);
 int u[190],v[190];
 if(D==1){
   large=1;distinct=1;cnt[0]=m;unique0[0]=0;heads[0]=0;
   for(int i=0;i<m;i++)u[i]=source[i].x*d-source[i].y*b,v[i]=source[i].y*a-source[i].x*c,nextid[i]=i+1;
   nextid[m-1]=-1;
 }else{
   for(int i=0;i<m;i++){
     u[i]=source[i].x*d-source[i].y*b;v[i]=source[i].y*a-source[i].x*c;
     int k=mod(u[i],D)*D+mod(v[i],D);
     if(!cnt[k])unique0[distinct++]=k,heads[k]=-1;
     nextid[i]=heads[k];heads[k]=i;
     if(++cnt[k]==M)large++;
     if(!large && i>m-M+6 && (i%12==11)){
         int maxc=0;for(int g=0;g<distinct;g++)maxc=max(maxc,cnt[unique0[g]]);
         if(maxc+m-1-i<M)break;
     }
   }
 }
 bool success=false;
 for(int g=0;g<distinct;g++){
   int k=unique0[g],size=cnt[k];cnt[k]=0;
   if(size<M)continue;
   valid++;
   P z[180];int X[180],t=0,seed=heads[k];
   for(int i=seed;i!=-1;i=nextid[i]){
     int x=(u[i]-u[seed])/det,y=(v[i]-v[seed])/det;
     z[t]={x+y,x-y};X[t++]=x+y;
   }
   assert(t==size);
   sort(X,X+t);
   bool allow=false;
   for(int i=0;i+M<=t;i++)if(X[i+M-1]-X[i]<N){allow=true;break;}
   if(!allow)continue;
   sort(z,z+t,[](P a,P b){return a.y<b.y;});
   allow=false;for(int i=0;i+M<=t;i++)if(z[i+M-1].y-z[i].y<N){allow=true;break;}
   if(!allow)continue;
   int issued=-100000;
   for(int h=0;h+M<=t;h++){
    int lo=max(issued+1,X[h+M-1]-(N-1)),hi=X[h];
    if(lo>hi)continue;issued=hi;
    for(int nx=lo;nx<=hi;nx++){
      int sub[180],l=0;
      for(int i=0;i<t;i++)if((unsigned)(z[i].x-nx)<N)sub[l++]=i;
      assert(l>=M);
      int issued2=-100000;
      for(int i=0;i+M<=l;i++){
        int lo2=max(issued2+1,z[sub[i+M-1]].y-(N-1)),hi2=z[sub[i]].y;
        if(lo2>hi2)continue;issued2=hi2;
        for(int ny=lo2;ny<=hi2;ny++){
          int count=0,T[180];
          for(int e=0;e<l;e++){
            int x=z[sub[e]].x-nx,y=z[sub[e]].y-ny;
            if((unsigned)y<N)T[count++]=14*x+(((x+y)&1)?N-1-y:y)/2;
          }
          assert(count>=M);
          success=true;shown++;freq[n][count]++;hist[n][D]++;
          printf("%d %d %d %d %d",count,n,row,-nx,-ny);
          for(int j=0;j<count;j++)printf(" %d",T[j]);puts("");
          if(count>=39)fprintf(stderr,"high %d n %d row %d basis %d %d %d %d seed %d\n",count,n,row,a,b,c,d,seed);
        }
      }
    }
   }
 }
 return success;
}
int main(){
 int alphabet[256];fill(alphabet,alphabet+256,-1);
 string chars="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,.";
 for(int i=0;i<chars.size();i++)alphabet[chars[i]]=i;
 string s;ios::sync_with_stdio(false);
 while(getline(cin,s)){
   n=s.size()/2;m=2*n;row++;if(m<M)continue;
   assert(s.size()==m+1 && n<=86);
   int f[90]={};
   for(int i=0;i<m;i++){int b=alphabet[s[i+1]];assert(b>=0&&b<n);source[i]={i/2,b};f[b]++;}
   for(int i=0;i<n;i++)assert(f[i]==2);
   if(!sum[n]++)setup(n);
   bool good=false;
   for(auto B:matrices[n])good|=trymap(B);
   if(good)used[n]++;
   if(row%10000==0)fprintf(stderr,"seen %d n %d tried %lld cosets %lld emitted %lld time %.2f\n",row,n,tested,valid,shown,double(clock())/1e6);
 }
 fprintf(stderr,"finish %d tried %lld cosets %lld lines %lld time %.2f\n",row,tested,valid,shown,double(clock())/1e6);
 for(int i=0;i<=86;i++)if(sum[i]){
   fprintf(stderr,"%d %d %d %zu sizes ",i,sum[i],used[i],matrices[i].size());
   for(int j=M;j<190;j++)if(freq[i][j])fprintf(stderr,"%d:%d ",j,freq[i][j]);
   fprintf(stderr,"det ");for(int j=0;j<400;j++)if(hist[i][j])fprintf(stderr,"%d:%d ",j,hist[i][j]);fprintf(stderr,"\n");
 }
}
