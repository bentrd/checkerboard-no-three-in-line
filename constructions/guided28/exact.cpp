// Fixed diagonal counts, 16 integral prices, no node limit.
#include <algorithm>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <immintrin.h>
#ifdef NDEBUG
#error Keep assertions enabled
#endif
using namespace std;
using V = __m512i;
using U = uint64_t;
using Mask = bitset<392>;
struct Site {
    int x, y, h[4];
} pt[392];
Mask line[111], blocked[392][392];
V inc[2][392], fee[392], vacancy[56];
int chosen[43];
U visits;
const auto zero = _mm512_setzero_si512();
const auto one = _mm512_set1_epi8(1);
const auto inf = _mm512_set1_epi8(127);
struct Bucket {
    Mask banned;
    U oneTooMuch, twoTooMuch;
};
Bucket table[16][256];
int shiftBy[16];

inline V add(V x,V y) { return _mm512_add_epi8(x,y); }
inline V sub(V x,V y) { return _mm512_sub_epi8(x,y); }
inline V debit(V x,V y) { return _mm512_sub_epi32(x,y); }
inline int lane(V const &x,int j) { return reinterpret_cast<const unsigned char*>(&x)[j]; }
inline void subtract(Mask m,V &f,V &g) {
    for (int i=m._Find_first(); i<392; i=m._Find_next(i)) {
        f=sub(f,inc[0][i]); g=sub(g,inc[1][i]);
    }
}
inline Mask forbidden(int i, int dep,V d,V a) {
    Mask del;
    for (int k=0;k<dep;k++) del |= blocked[i][chosen[k]];
    for (int h:pt[i].h)
        if ((h<55 ? lane(d,h) : lane(a,h-55))==1) del |= line[h];
    return del;
}
inline V score(V n,V d) {
    V t=sub(n,d);
    return _mm512_mask_sub_epi8(inf,_mm512_cmpgt_epi8_mask(d,zero),
                 add(add(t,t),_mm512_set1_epi8(2)),d);
}
inline int smallest(V t) {
    auto a=_mm256_min_epu8(_mm512_castsi512_si256(t),_mm512_extracti64x4_epi64(t,1));
    auto b=_mm_min_epu8(_mm256_castsi256_si128(a),_mm256_extracti128_si256(a,1));
    b=_mm_min_epu8(b,_mm_srli_epi16(b,8));
    return _mm_extract_epi16(_mm_minpos_epu16(b),0);
}
inline int choices(int n,int d) { return d==2?n*(n-1)/2:d==1?n:1; }

// Branch ordering only. Simulate each child and score its estimated
// fraction of remaining choices across all 55 diagonal levels.
int extra;
#include <cstdlib>
alignas(64) unsigned char entropy[64];
int tailweight[8193];
// Rounded values for log2(binomial(n,k)) times 29, and the
// exponential score, used only to order the search.
void setup(){
    for(int q=1;q<=2;q++)for(int n=q;n<29;n++){
        const unsigned char values[]={0,0,29,46,58,67,75,81,87,92,96,100,104,107,110,113,116,119,121,123,125,127,129,131,133,135,136,138,139,0,0,0,46,75,96,113,127,139,150,159,168,175,182,189,195,200,206,210,215,220,224,228,232,235,239,242,245,248};
        entropy[n+(q-1)*32]=values[n+29*(q-1)];
    }
    const unsigned samples[116]={536870912,533672455,530493054,527332594,524190963,521068049,517963739,514877924,511810492,508761336,505730344,502717411,499722427,496745286,493785881,490844107,487919860,485013034,482123525,479251231,476396049,473557877,470736613,467932158,465144410,462373271,459618641,456880421,454158515,451452825,448763255,446089707,443432088,440790302,438164254,435553851,432959000,430379608,427815583,425266834,422733268,420214797,417711330,415222777,412749050,410290061,407845721,405415944,403000642,400599730,398213121,395840731,393482474,391138267,388808026,386491667,384189109,381900268,379625062,377363412,375115236,372880453,370658985,368450751,366255672,364073671,361904670,359748590,357605356,355474890,353357117,351251960,349159345,347079197,345011442,342956005,340912814,338881795,336862877,334855986,332861051,330878002,328906767,326947275,324999457,323063244,321138566,319225354,317323541,315433057,313553837,311685811,309828915,307983082,306148245,304324340,302511300,300709062,298917561,297136733,295366514,293606842,291857652,290118884,288390475,286672363,284964487,283266785,281579198,279901665,278234126,276576521,274928792,273290879,271662724,270044269};
    for(int t=0;t<=1740;t++){
        int sh=15+t/116;
        tailweight[t]=(samples[t%116]+(1u<<(sh-1)))>>sh;
    }
}
inline V logs(V f,V d) {
    auto ix=_mm512_mask_add_epi8(f,_mm512_cmpeq_epi8_mask(d,_mm512_set1_epi8(2)),f,_mm512_set1_epi8(32));
    return _mm512_maskz_permutexvar_epi8(_mm512_cmpgt_epi8_mask(d,zero),ix,_mm512_load_si512(entropy));
}
inline int dist(V p,V q) {
    return _mm512_reduce_add_epi64(_mm512_sad_epu8(p,q));
}
int mode;
int probe(Mask av,int dep,V f,V g,V d,V a,V req,int &ways,V bill){
    int best=-1, bound=1000000, count=0;
    V diag0=logs(f,d),ax0=logs(g,req);
    auto maxscore=_mm512_set1_epi8(2*(ways+extra)-1);
    U m1=_mm512_cmple_epu8_mask(score(f,d),maxscore);
    U m2=_mm512_cmple_epu8_mask(score(g,req),maxscore);
    for(;m1||m2;) {
        int h;
        if(m1){h=__builtin_ctzll(m1);m1&=m1-1;}else{h=55+__builtin_ctzll(m2);m2&=m2-1;}
        int wanted=h<55?lane(d,h):lane(req,h-55);
        int k=(h<55?lane(f,h):lane(g,h-55))-wanted+1;
        int sum=0;
        Mask opts=av&line[h],free=av;
        V F=f,G=g;
        int i=opts._Find_first();
        for (int l=0;l<k;l++,i=opts._Find_next(i)) {
            assert(i<392);
            free.reset(i); F=sub(F,inc[0][i]);G=sub(G,inc[1][i]);
            auto lost=forbidden(i,dep,d,a);
            if(mode&1){
                auto cash=debit(bill,fee[i]);
                if(_mm512_movepi32_mask(cash))continue;
                alignas(64) int b[16];
                _mm512_store_si512(b,cash);
                U changed=_mm512_cmpgt_epi32_mask(fee[i],zero);
                for(;changed;changed&=changed-1){
                    int j=__builtin_ctzll(changed);
                    int ix=b[j]?min(255,max(1,b[j]>>shiftBy[j])):0;
                    lost|=table[j][ix].banned;
                }
            }
            V left=F,rem=sub(d,inc[0][i]),room=G,due=_mm512_subs_epu8(req,inc[1][i]);
            lost&=free;
            subtract(lost,left,room);
            if (_mm512_cmplt_epu8_mask(left,rem)||_mm512_cmplt_epu8_mask(room,due)) continue;
            int delta=dist(diag0,logs(left,rem));
            if(mode&2) delta+=dist(ax0,logs(room,due))/2;
            if(mode&4) delta+=dist(ax0,logs(room,due));
            if(mode&8) delta+=int(lost.count())*3;
            int z=tailweight[min(8192,delta)];
            sum+=z;
            if(sum>=bound)break;
        }
        if (sum<bound) { best=h; count=k; bound=sum; }
    }
    assert(best>=0 && count>0);
    ways=count;
    return best;
}
// f,g count free sites. d gives required diagonal populations remaining,
// a gives unused axial capacities. credit charges only selected sites.
int probelev;
void visit(Mask av,int dep,V f,V g,V d,V a,V credit) {
    ++visits;
#ifdef PROGRESS
    if (!(visits&((U(1)<<23)-1))) cerr<<"visits "<<visits<<endl;
#endif
    if (dep==43) {
        cout<<"WITNESS";
        for (int i:chosen) cout<<" "<<i;
        cout<<endl;
        exit(42);
    }
    V bill,req;
    for (;;) {
        if (_mm512_cmplt_epu8_mask(f,d)) return;
        V unpaid=_mm512_subs_epu8(a,g);
        bill=credit;
        for (U t=_mm512_cmpgt_epu8_mask(unpaid,zero); t; t&=t-1) {
            int k=__builtin_ctzll(t);
            bill=debit(bill,vacancy[k]);
            if (lane(unpaid,k)==2) bill=debit(bill,vacancy[k]);
        }
        if (_mm512_movepi32_mask(bill)) return;
        alignas(64) int b[16];
        _mm512_store_si512(b,bill);
        U force=0,oneOrMore=0;
        Mask del;
        for (int k=0;k<16;k++) {
            int j=b[k]?min(255,max(1,b[k]>>shiftBy[k])):0;
            auto &o=table[k][j];
            del|=o.banned; force|=o.oneTooMuch; oneOrMore|=o.twoTooMuch;
        }
        del&=av;
        if (del.none()) {
            V room=_mm512_min_epu8(a,g);
            req=_mm512_mask_mov_epi8(_mm512_maskz_subs_epu8(oneOrMore,room,one),force,room);
            break;
        }
        av^=del; subtract(del,f,g);
    }
    V s=score(f,d),t=score(g,req);
    int val=smallest(_mm512_min_epu8(s,t));
    assert(val<127);
    auto sm=_mm512_set1_epi8(val);
    U m=_mm512_cmpeq_epu8_mask(s,sm);
    int h=m?__builtin_ctzll(m):55+__builtin_ctzll(_mm512_cmpeq_epu8_mask(t,sm));
    int ways=1+val/2;
    if (dep<=probelev && ways>1) h=probe(av,dep,f,g,d,a,req,ways,bill);
    Mask opts=av&line[h];
    for (int i=opts._Find_first(); ways>0; --ways,i=opts._Find_next(i)) {
        assert(i<392);
        av.reset(i); f=sub(f,inc[0][i]); g=sub(g,inc[1][i]);
        if (_mm512_cmpgt_epi32_mask(fee[i],bill)) continue;
        auto del=forbidden(i,dep,d,a)&av;
        V ff=f,gg=g;
        subtract(del,ff,gg);
        chosen[dep]=i;
        visit(av^del,dep+1,ff,gg,sub(d,inc[0][i]),sub(a,inc[1][i]),debit(credit,fee[i]));
    }
}
void geometry() {
    for (int i=0;i<392;i++) {
        int x=i/14,y=2*(i%14)+x%2;
        pt[i]={x,y,{(x+y)/2,41+(x-y)/2,55+x,83+y}};
        for (int h:pt[i].h) {
            line[h].set(i);
            V &c=inc[h>=55][i];
            reinterpret_cast<unsigned char*>(&c)[h<55?h:h-55]=1;
        }
    }
    for (int i=0;i<392;i++) for (int j=0;j<i;j++) for (int k=0;k<392;k++) {
        auto &p=pt[i], &q=pt[j], &r=pt[k];
        if ((q.x-p.x)*(r.y-p.y)==(q.y-p.y)*(r.x-p.x))
            blocked[i][j].set(k),blocked[j][i].set(k);
    }
}
int main(int argc,char **argv) {
    ios::sync_with_stdio(false);
    assert(argc==4);
    probelev=atoi(argv[1]);extra=atoi(argv[2]);mode=atoi(argv[3]);
    assert(probelev>=0 && probelev<=42 && extra>=0 && extra<=10 && mode>=0 && mode<=15);
    geometry();setup();
    int id,demand[55],mass[2]={};
    cin>>id;
    Mask av; av.set();
#ifdef NARROW
    // Empty final column. Its two vacancies are charged by visit().
    av&=~line[82];
#endif
    V d=zero,a=zero;
    for (int j=0;j<55;j++) {
        cin>>demand[j];
        assert(cin && 0<=demand[j] && demand[j]<=2);
        mass[j>=28]+=demand[j];
        reinterpret_cast<unsigned char*>(&d)[j]=demand[j];
        if (!demand[j]) av&=~line[j];
    }
    assert(mass[0]==43 && mass[1]==43);
    for (int j=0;j<56;j++) reinterpret_cast<unsigned char*>(&a)[j]=2;
    alignas(64) int fee0[392][16],bill[16],vac[56][16];
    for (int k=0;k<16;k++) {
        int p[111],mx=0;
        bill[k]=0;
        for (int j=0;j<111;j++) {
            cin>>p[j];
            assert(cin && -2000000<=p[j] && p[j]<=2000000);
            bill[k]+=p[j]*(j<55?demand[j]:2);
            if (j>=55) {
                assert(p[j]>=0);
                vac[j-55][k]=p[j]; mx=max(mx,2*p[j]);
            }
        }
        for (int i=0;i<392;i++) {
            int z=0;
            for (int h:pt[i].h) z+=p[h];
            assert(z>=0);
            fee0[i][k]=z;
            mx=max(mx,z);
        }
        while ((mx>>shiftBy[k])>255) ++shiftBy[k];
        for (int j=0;j<256;j++) {
            int upper=j?((j+1)<<shiftBy[k])-1:0;
            auto &o=table[k][j];
            for (int i=0;i<392;i++) if (fee0[i][k]>upper) o.banned.set(i);
            for (int i=0;i<56;i++) {
                if (vac[i][k]>upper) o.oneTooMuch|=U(1)<<i;
                if (2*vac[i][k]>upper) o.twoTooMuch|=U(1)<<i;
            }
        }
    }
    string trailing;
    assert(!(cin>>trailing));
    for (int i=0;i<392;i++) fee[i]=_mm512_load_si512(fee0[i]);
    for (int i=0;i<56;i++) vacancy[i]=_mm512_load_si512(vac[i]);
    V f=zero,g=zero;
    for (int i=av._Find_first();i<392;i=av._Find_next(i)) {
        f=add(f,inc[0][i]);g=add(g,inc[1][i]);
    }
    visit(av,0,f,g,d,a,_mm512_load_si512(bill));
    cout<<id<<" "<<visits<<endl;
}
