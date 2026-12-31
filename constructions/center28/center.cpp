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
U fourth[1025];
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
int probe(Mask av,int dep,V f,V g,V d,V a,V req,int &ways) {
    int best=-1, bound=1000000, count=0;
    for (int h=0;h<111;h++) {
        int wanted=h<55?lane(d,h):lane(req,h-55);
        if (!wanted) continue;
        int k=(h<55?lane(f,h):lane(g,h-55))-wanted+1;
        if (k>ways+1) continue;
        int sum=0;
        Mask opts=av&line[h],free=av;
        V F=f;
        int i=opts._Find_first();
        for (int l=0;l<k;l++,i=opts._Find_next(i)) {
            assert(i<392);
            free.reset(i); F=sub(F,inc[0][i]);
            auto lost=forbidden(i,dep,d,a)&free;
            V left=F, rem=sub(d,inc[0][i]);
            for (int j=lost._Find_first(); j<392; j=lost._Find_next(j))
                left=sub(left,inc[0][j]);
            if (_mm512_cmplt_epu8_mask(left,rem)) continue;
            U ratio=U(1)<<40;
            for (int j=0;j<55;j++) if (lane(d,j)) {
                int den=choices(lane(f,j),lane(d,j));
                int num=choices(lane(left,j),lane(rem,j));
                assert(0<num && num<=den);
                if (num<den) ratio=ratio*num/den;
            }
            sum+=int(upper_bound(fourth,fourth+1025,ratio)-fourth)-1;
        }
        if (sum<bound) { best=h; count=k; bound=sum; }
    }
    assert(best>=0 && count>0);
    ways=count;
    return best;
}

// f,g count free sites. d gives required diagonal populations remaining,
// a gives unused axial capacities. credit charges only selected sites.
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
    if (dep<=12 && ways>1) h=probe(av,dep,f,g,d,a,req,ways);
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
    for (U i=0;i<=1024;i++) fourth[i]=i*i*i*i;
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
int main() {
    ios::sync_with_stdio(false);
    geometry();
    int id;
    while(cin>>id){
    for(auto &row : table)for(auto &entry:row)entry={};
    fill(shiftBy,shiftBy+16,0);
    int demand[55],mass[2]={};
    Mask av; av.set();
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

    for (int i=0;i<392;i++) fee[i]=_mm512_load_si512(fee0[i]);
    for (int i=0;i<56;i++) vacancy[i]=_mm512_load_si512(vac[i]);
    V f=zero,g=zero;
    for (int i=av._Find_first();i<392;i=av._Find_next(i)) {
        f=add(f,inc[0][i]);g=add(g,inc[1][i]);
    }
    int center[18],level[18],sz=0;
    for(int i=0;i<392;i++){
        int x=pt[i].x,y=pt[i].y,t=min({x,y,27-x,27-y});
        if(t>=11){center[sz]=i;level[sz++]=t;}
    }
    assert(sz==18);
    for(int x=0;x<18;x++)for(int y=x+1;y<18;y++)for(int z=y+1;z<18;z++){
#ifdef OUTER
        if(level[x]!=12||level[y]!=12||level[z]!=12)continue;
#else
        if(level[x]+level[y]+level[z]<37)continue;
#endif
        Mask free=av;
        V F=f,G=g,D=d,A=a,credit=_mm512_load_si512(bill);
        int dep=0;visits=0;
        for(int i:{center[x],center[y],center[z]}){
            if(!free[i]||_mm512_cmpgt_epi32_mask(fee[i],credit))break;
            Mask del=forbidden(i,dep,D,A)&free;
            del.set(i);free^=del;
            subtract(del,F,G);
            D=sub(D,inc[0][i]);A=sub(A,inc[1][i]);credit=debit(credit,fee[i]);
            chosen[dep++]=i;
        }
        if(dep==3)visit(free,dep,F,G,D,A,credit);
        cout<<id<<" "<<x<<" "<<y<<" "<<z<<" "<<visits<<endl;
    }
    }
    assert(cin.eof());
}
