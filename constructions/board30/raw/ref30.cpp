// Adapted from the sibling n=28 half-turn search. Requires AVX-512BW.
#include <iostream>
#include <cassert>
#include <algorithm>
#include <numeric>
#include <cstdlib>
#include <cstdint>
#include <ctime>
using namespace std;
using B=uint64_t;
struct Mask{
 B w[4];
 void add(int i){w[i/64]|=1ull<<(i%64);}
 void operator|=(const Mask &b){for(int j=0;j<4;j++) w[j]|=b.w[j];}
 void sub(const Mask &b){for(int j=0;j<4;j++) w[j]&=~b.w[j];}
 int card(const Mask &b)const {int n=0;for(int j=0;j<4;j++)n+=__builtin_popcountll(w[j]&b.w[j]);return n;}
};
constexpr int V=210;
Mask axis[30][V],block[V][V],lines[74],unit[V],cheap[120];
int u[V],v[V],pr[V],N,li[V][4],placed[23],L[74],toll[74],a,b,K;
int priceX(int x){ static int A[15]={65,54,44,35,27,20,14,9,5,2,0,0,0,0,0};return A[min(x,29-x)]; }
int priceU(int x){ static int P[15]={-60,-38,-18,0,16,30,42,52,60,69,79,87,93,97,99};return P[min(x,29-x)]; }
int priceV(int x){ static int Q[15]={-40,-19,0,17,32,45,56,65,74,83,92,99,104,107,108};return Q[14-x]; }
int Xslot(int x){return x<10?36+x:x>=20?46+x-20:56+x-10;}
int Uslot(int t){return t<4?66+t:t>=26?70+t-26:14+t-4;}
B calls,hits;int cur;
bool ok(int i,int j,int k){
 int p=(u[j]-u[k])*v[i], q=(u[k]-u[i])*v[j], r=(u[i]-u[j])*v[k];
 return !(p+q+r==0||p+q-r==0||p-q+r==0||p-q-r==0);
}
#include <immintrin.h>
__m512i incidence[V],limits;
void dfs(Mask avail,int depth,int budget,__m512i f,__m512i d){
 calls++;
 if(depth==K){
   hits++;
   cout<<"n=30 color=0 target=46 step="<<calls<<" bad=0 :";
   if(a>=0)cout<<" "<<a<<","<<a<<" "<<b<<","<<b;
   for(int j=0;j<depth;j++){int t=placed[j];for(int r:{1,-1})cout<<" "<<u[t]+r*v[t]<<","<<u[t]-r*v[t];}
   cout<<'\n'<<flush;
   exit(0);
 }

 auto zero=_mm512_setzero_si512();
 auto two=_mm512_set1_epi8(2);
 auto one=_mm512_set1_epi8(1);
 auto inf=_mm512_set1_epi8(127);
 const B diag=(1ull<<14)-1;
 B lost=_mm512_cmplt_epu8_mask(f,d);
 if(lost&diag)return;
 int remain=budget;
 __m512i room=d;
 if(lost){
  room=_mm512_min_epu8(f,d);
  auto must=_mm512_sub_epi8(d,room);
  auto bills=_mm512_maddubs_epi16(limits,must);
  remain-=_mm512_reduce_add_epi32(_mm512_madd_epi16(bills,_mm512_set1_epi16(1)));
  if(remain<0)return;
 }
 B hard=diag|_mm512_cmpgt_epu8_mask(limits,_mm512_set1_epi8(min(remain,255)));
 B half=_mm512_cmpgt_epu8_mask(limits,_mm512_set1_epi8(min(remain/2,255)));
 auto need=_mm512_mask_mov_epi8(_mm512_maskz_subs_epu8(half,room,one),hard,room);
 auto diff=_mm512_sub_epi8(f,need);
 auto score=_mm512_mask_sub_epi8(inf,_mm512_cmpgt_epu8_mask(need,zero),_mm512_add_epi8(_mm512_add_epi8(diff,diff),two),need);
 auto half1=_mm256_min_epu8(_mm512_castsi512_si256(score),_mm512_extracti64x4_epi64(score,1));
 auto half2=_mm_min_epu8(_mm256_castsi256_si128(half1),_mm256_extracti128_si256(half1,1));
 half2=_mm_min_epu8(half2,_mm_srli_epi16(half2,8));
 int cost=_mm_extract_epi16(_mm_minpos_epu16(half2),0);
 int k=__builtin_ctzll(_mm512_cmpeq_epu8_mask(score,_mm512_set1_epi8(cost)));
 int ways=1+cost/2;
 for(int j=0;j<4;j++)for(B m=lines[k].w[j]&avail.w[j];m;m&=m-1){
  if(!ways--)return;
  int i=64*j+__builtin_ctzll(m);avail.w[j]^=1ull<<(i%64);
  f=_mm512_sub_epi8(f,incidence[i]);
  if(pr[i]>remain)continue;
  Mask gone=unit[i];
  for(int l=0;l<depth;l++)gone|=block[i][placed[l]];
  for(int h:li[i])if(--L[h]==0)gone|=lines[h];
  placed[depth]=i;
  Mask v=avail;gone|=cheap[remain-pr[i]];
  __m512i F=f;
  for(int m=0;m<4;m++){
   B lost=gone.w[m]&avail.w[m];
   v.w[m]^=lost;
   while(lost){ F=_mm512_sub_epi8(F,incidence[64*m+__builtin_ctzll(lost)]);lost&=lost-1; }
  }
  dfs(v,depth+1,budget-pr[i],F,_mm512_sub_epi8(d,incidence[i]));
  for(int h:li[i])L[h]++;
 }
}
int main(int argc,char**argv){

 for(int x=0;x<30;x++)for(int y=x+2;y<30;y+=2){
  int i=N++, w=u[i]=(x+y)/2,r=v[i]=(y-x)/2;
  li[i][0]=14-r;li[i][1]=Uslot(w);
  li[i][2]=Xslot(x);li[i][3]=Xslot(y);
  toll[li[i][1]]=max(0,priceU(w));
  toll[Xslot(x)]=priceX(x);toll[Xslot(y)]=priceX(y);
  pr[i]=priceX(x)+priceX(y)+priceV(r)+max(0,priceU(w))-178;
  assert(pr[i]>=0);
  for(int h:li[i])lines[h].add(i);
  for(int j=0;j<=110&&j<pr[i];j++)cheap[j].add(i);
 }
 assert(N==V);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  if(u[i]==u[j])unit[i].add(j);
  for(int s=0;s<30;s++)if(abs((u[i]-s)*v[j])==abs((u[j]-s)*v[i]))axis[s][i].add(j);
  for(int k=0;k<N;k++)if(!ok(i,j,k))block[i][j].add(k);
 }
 for(int i=0;i<N;i++)for(int h:li[i])if(h<56)((uint8_t*)&incidence[i])[h]=1;
 for(int h=14;h<56;h++)((uint8_t*)&limits)[h]=toll[h];
 int budget;
 while(cin>>budget>>a>>b){
  cur++;
  for(int i=0;i<14;i++)cin>>L[i];
  if(argc>1&&cur<atoi(argv[1]))continue;
  if(argc>2&&cur>atoi(argv[2]))break;
  for(int i=0;i<30;i++){L[Xslot(i)]=2;L[Uslot(i)]=1;}
  K=23;
  if(a>=0){
    K=22;
    for(int s:{a,b}){ L[Xslot(s)]--; L[Uslot(s)]=0; }
    for(int i=0;i<N;i++){unit[i]=lines[Uslot(u[i])];unit[i]|=axis[a][i];unit[i]|=axis[b][i];}
  }else for(int i=0;i<N;i++)unit[i]=lines[Uslot(u[i])];
  assert(accumulate(L,L+14,0)==K);
  assert(budget>=0&&budget<=110);
  Mask avail={};
  for(int i=0;i<N;i++)if(pr[i]<=budget&&L[li[i][0]]&&L[li[i][1]])avail.add(i);
  B start=calls;double tim=clock();
  __m512i f={},d={};
  for(int i=0;i<N;i++)if((avail.w[i/64]>>(i%64))&1)f=_mm512_add_epi8(f,incidence[i]);
  for(int h=0;h<56;h++)((uint8_t*)&d)[h]=L[h];
  dfs(avail,0,budget,f,d);
  cerr<<cur<<" "<<budget<<" "<<(calls-start)<<" "<<calls<<" "<<hits<<" "<<(clock()-tim)/CLOCKS_PER_SEC<<endl;
 }
}
