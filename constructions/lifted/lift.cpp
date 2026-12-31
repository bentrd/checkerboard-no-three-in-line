#include<bits/stdc++.h>
using namespace std;
struct P{int x,y;};
int rec[180][2],f[180][2],row;
P src[180],dst[180],carry[180];
int main(){
 int m;FILE *fp=fopen("base","r");while(fscanf(fp,"%d",&m)==1){for(int e=0;e<2;e++)assert(fscanf(fp,"%d",rec[m]+e)==1);}fclose(fp);
 string abc="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,.";
 string line;ios::sync_with_stdio(false);
 while(getline(cin,line)){
    row++;int k=line.size()-1,n=k/2;if(n<2)continue;
    int x[180],cnt[90]={};
    for(int i=0;i<k;i++){int a=i/2,b=abc.find(line[i+1]);assert(b>=0&&b<n);src[i]={a+b,a-b};x[i]=a+b;cnt[b]++;}
    for(int a=0;a<n;a++)assert(cnt[a]==2);
    sort(src,src+k,[](P a,P b){return a.y<b.y;});sort(x,x+k);
    for(int m=171;m>=6;m--){
       int need=1+min(rec[m][0],rec[m][1]);
       if(need>k)continue;
       for(int l=0;l+need<=k;l++){
          if(l&&x[l]==x[l-1])continue;
          if(x[l+need-1]-x[l]>=m)continue;
          int K=0;
          for(int i=0;i<k;i++)if((unsigned)(src[i].x-x[l])<m)dst[K++]=src[i];
          assert(K>=need);
          int p=0;
          for(int i=0;i+need<=K;i++){
             if(dst[i+need-1].y-dst[i].y>=m)continue;
             p=max(p,i+need);
             while(p<K&&dst[p].y-dst[i].y<m)p++;
             int X0=x[l],Y0=dst[i].y,high=0;for(int z=i;z<p;z++)high=max(high,dst[z].x-X0);
             for(int e=0;e<2;e++)if(p-i>rec[m][e]){
                int a=X0,b=Y0;
                if(((a+b)&1)!=e){
                   if(high+1<m)--a;
                   else if(dst[p-1].y-b+1<m)--b;
                   else if(m%2)continue;
                }
                bool mirror=((a+b)&1)!=e;
                rec[m][e]=p-i;
                printf("%d %d %d %d %d %d %d %d",m,e,p-i,n,row,a,b,int(mirror));
                for(int z=i;z<p;z++){
                   int X=dst[z].x-a,Y=dst[z].y-b;if(mirror)Y=m-1-Y;
                   assert((unsigned)X<m&&(unsigned)Y<m&&((X+Y)&1)==e);
                   printf(" %d",X*m+Y);
                }
                puts("");fflush(stdout);
             }
             need=1+min(rec[m][0],rec[m][1]);
          }
       }
    }
    if(row%20000==0)fprintf(stderr,"seen %d n %d time %.2f\n",row,n,clock()/1e6);
 }
 fprintf(stderr,"finish %d time %.2f\n",row,clock()/1e6);
}
