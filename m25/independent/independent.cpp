#include <bits/stdc++.h>
using namespace std;
struct Bits{
 uint64_t z[5]={};
 void add(int i){z[i/64]|=1ull<<(i%64);}
 void remove(int i){z[i/64]&=~(1ull<<(i%64));}
 int count()const{int s=0; for(auto w:z)s+=__builtin_popcountll(w);return s;}
 Bits operator&(const Bits &b)const{Bits t;for(int i=0;i<5;i++)t.z[i]=z[i]&b.z[i];return t;}
 void exclude(const Bits &b){for(int i=0;i<5;i++)z[i]&=~b.z[i];}
 int first()const{for(int i=0;i<5;i++)if(z[i])return 64*i+__builtin_ctzll(z[i]);return -1;}
};
struct Site{int x,y,w;int line[4];};
int p,n,d,budget,wt[25],t[25],target[2],Q;
int mn[100],mx[100],chosen[100],placed[39],nc;
Bits line[100],cheap[25000];
int price[100],cap;
Site c[320];
Bits bad[320][320];
long long nodes,limit;
struct Group{
 int cost=999;
 int fill[25][3];
 Group(){for(auto &u:fill)for(auto &v:u)v=999;}
};
Group g[2][250][12];
int slot[25];
int minSq[26][12][265];
void setup(){
 for(auto &a:minSq)for(auto &s:a)for(int &v:s)v=999;
 minSq[25][0][132]=0;
 for(int i=24;i>=0;i--)for(int n=0;n<=11;n++)for(int s=-132;s<=132;s++)for(int k=0;k<=min(2,n);k++){
  int r=s-(i-12)*k;if(abs(r)>132)continue;
  int &v=minSq[i][n][s+132];v=min(v,minSq[i+1][n-k][r+132]+k*(i-12)*(i-12));
 }
}
void gen(int a,int i,int n,int s,int q,int o,int cost){
 if(cost>budget||abs(s)>132||q+minSq[i][n][132+s]+minSq[0][11][132+target[1-a]]>Q)return;
 if(i==25){
  Group &m=g[a][q][o];m.cost=min(m.cost,cost);
  for(int j=0;j<25;j++)m.fill[j][2-slot[j]]=min(m.fill[j][2-slot[j]],cost);
  return;
 }
 for(int z=0;z<=min(n,2);z++){
  slot[i]=z;
  gen(a,i+1,n-z,s-z*(i-12),q+z*(i-12)*(i-12),o+z*(i%2),cost+z*wt[i]);
 }
}
int init(string m,string k){
 int sx=0,sy=0;
 Q=5200;
 for(int i=0;i<n;i++){
  int u=-24+p+2*i;
  int a=m[i]-'0',b=k[i]-'0';
  sx-=u*(a+b);sy-=u*(a-b);Q-=u*u/2*(a+b);
  mn[50+i]=mx[50+i]=a;mn[75+i]=mx[75+i]=b;
 }
 if(p)Q-=39;
 target[0]=sx/2;target[1]=sy/2;assert(Q<250 && Q>=0);
 for(auto &a:g)for(auto &s:a)for(auto &m:s)m=Group();
 for(int i=0;i<50;i++)mn[i]=3,mx[i]=-1;
 for(int a:{0,1})gen(a,0,11,target[a],0,0,0);
 int mincost=999;
 for(int q=0;q<=Q;q++)for(int o=0;o<=11;o++){
  int j=p?9-o:o;if(j<0)continue;
  Group &x=g[0][q][o],&y=g[1][Q-q][j];
  if(x.cost+y.cost>budget)continue;
  mincost=min(mincost,x.cost+y.cost);
  for(int a:{0,1})for(int i=0;i<25;i++)for(int v=0;v<=2;v++){
   if((a?y:x).fill[i][v]+(a?x:y).cost<=budget){
    int l=25*a+i;mn[l]=min(mn[l],v);mx[l]=max(mx[l],v);
   }
  }
 }
 if(mincost>budget)return -1;
 budget-=mincost;
 int check=0;
 for(int i=0;i<100;i++){
   if(i<50){assert(price[i]>=0);if(price[i]>cap)mn[i]=2;}
   check+=price[i]*(i<50?2:mx[i]);
   if(mn[i]>mx[i])return -1;
 }
 assert(check==cap && cap<25000);
 if(cap<0)return -1;
 int budget=cap;
 for(auto &l:line)l=Bits();
 for(auto &l:cheap)l=Bits();
 nc=0;
 for(int x=-12;x<=12;x++)for(int y=-12;y<=12;y++)if((x+y+24)%2==p){
  int u=(x+y+24-p)/2,v=(x-y+24-p)/2,w=wt[x+12]+wt[y+12]+t[u]+t[v]-d;
  assert(w>=0);
  if(!mx[50+u]||!mx[75+v]||!mx[x+12]||!mx[37+y])continue;
  if(w>::budget)continue;
  w=price[50+u]+price[75+v]+price[x+12]+price[y+37];
  assert(w>=0);
  if(w>budget)continue;
  c[nc]={x,y,w,{x+12,37+y,50+u,75+v}};
  for(int l:c[nc].line)line[l].add(nc);
  for(int f=w;f<=budget;f++)cheap[f].add(nc);
  ++nc;
 }
 for(int i=0;i<nc;i++)for(int j=0;j<i;j++){
  Bits s;
  for(int f=0;f<nc;f++)if((c[i].x-c[j].x)*(c[f].y-c[j].y)==(c[i].y-c[j].y)*(c[f].x-c[j].x))s.add(f);
  bad[i][j]=bad[j][i]=s;
 }
 return nc;
}
bool visit(Bits avail,int depth,int b){
 if(++nodes>limit)return true;
 if(depth==39){
  cout<<"FOUND ";for(auto i:placed)cout<<c[i].x<<','<<c[i].y<<' ';cout<<endl;return true;
 }
 int best=999,L=-1,active[100],loss=0;
 for(int i=0;i<100;i++){
  int need=mn[i]-chosen[i];
  if(need<=0 && (i>=50||!price[i]||chosen[i]==2)){active[i]=40;continue;}
  int have=(line[i]&avail).count();
  if(have<need)return false;
  if(i<50){
    loss+=price[i]*max(0,2-chosen[i]-have);
    if(loss>b)return false;
    if(price[i]>b-loss)need=min(have,2-chosen[i]);
  }
  if(need<=0){active[i]=40;continue;}
  active[i]=have-need;
  int val=2*(have-need)+(need==1);
  if(val<best)best=val,L=i;
 }
 assert(L>=0);
 Bits cand=line[L]&avail&cheap[b-loss];
 int need=max(1,mn[L]-chosen[L]);
 while(true){
  int idx=-1,score=INT_MAX;
  for(int f=0;f<5;f++){
   for(auto z=cand.z[f];z;z&=z-1){
    int i=f*64+__builtin_ctzll(z);
    int val=0;
    for(int l:c[i].line)val+=min(16,active[l]);
    if(val<score)score=val,idx=i;
   }
  }
  if(idx<0)break;
  avail.remove(idx);cand.remove(idx);
  Bits child=avail&cheap[b-loss-c[idx].w];
  for(int l:c[idx].line)if(++chosen[l]==mx[l])child.exclude(line[l]);
  for(int j=0;j<depth;j++)child.exclude(bad[idx][placed[j]]);
  placed[depth]=idx;
  bool stop=visit(child,depth+1,b-c[idx].w);
  for(int l:c[idx].line)chosen[l]--;
  if(stop)return true;
  if(cand.count()<need)break;
 }
 return false;
}
int main(int argc,char **argv){
 if(argc<3)return 1;
 p=atoi(argv[1]);int req=atoi(argv[2]);limit=argc>3?atoll(argv[3]):LLONG_MAX;
 ifstream in("profiles"+to_string(p)+".txt");
 int np; if(!(in>>n>>d>>np))return 2;
 for(int &v:wt)in>>v;
 for(int i=0;i<n;i++)in>>t[i];
 setup();
 int id;string m,k;
 ifstream weights("weights"+to_string(p)+".txt");
 while(in>>id>>budget>>m>>k){
  int ix;weights>>ix>>cap;assert(ix==id);
  for(int z=0;z<50+n;z++)weights>>price[z];
  for(int z=0;z<n;z++)weights>>price[75+z];
  assert(weights);

  if(req>=0&&id!=req)continue;
  auto start=clock();
  nodes=0;
  int nc=init(m,k);
  bool stop=nc>=0&&visit(cheap[cap],0,cap);
  cout<<p<<" "<<id<<" "<<(stop?(nodes>limit?"TIMEOUT":"FOUND"):"UNSAT")<<" "<<nodes<<" "<<double(clock()-start)/CLOCKS_PER_SEC<<" sites "<<nc<<" budget "<<budget<<endl;
 }
}
