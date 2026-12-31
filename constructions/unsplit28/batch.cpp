// Shared diagonal supports. Reads one or more groups using the format in batch.md.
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
int probe(Mask av,int dep,V f,V g,V d,V a,V req,V pivot,V low,int &ways) {
    int best=-1, bound=1000000, count=0;
    for (int h=0;h<111;h++) {
        int wanted=h<55?lane(pivot,h):lane(req,h-55);
        if (!wanted) continue;
        int k=(h<55?lane(f,h):lane(g,h-55))-wanted+1;
        if (k>ways+1) continue;
        int sum=(h<55 && wanted>lane(low,h))?1024:0;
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
using namespace std;
struct Bounds {
    V lo,hi,cheap,rich;
};
inline V addcost(V a,V b) { return _mm512_add_epi32(a,b); }
Bounds join(Bounds a,Bounds b) {
    return {_mm512_min_epu8(a.lo,b.lo),_mm512_max_epu8(a.hi,b.hi),
            _mm512_min_epi32(a.cheap,b.cheap),_mm512_max_epi32(a.rich,b.rich)};
}
U twos[55];
Bounds single[64],cache[8][256];
int K;
inline Bounds aggregate(U mask) {
    int t=__builtin_ctzll(mask);
    if(!(mask&(mask-1)))return single[t];
    int k=t/8;
    Bounds r=cache[k][(mask>>(8*k))&255];
    mask&=~(U(255)<<(8*k));
    while(mask) {
        k=__builtin_ctzll(mask)/8;
        r=join(r,cache[k][(mask>>(8*k))&255]);
        mask&=~(U(255)<<(8*k));
    }
    return r;
}
struct State {
    Mask av;
    V f,g,used,a,paid;
    U active;
    int dep;
    unsigned short path[43];
};
struct Pick {
    Mask opts;
    V bill,high;
    int ways;
    bool skip;
};
void witness(State const &s) {
    cout<<"WITNESS";
    for(int i:s.path)cout<<" "<<i;
    cout<<endl;
    exit(42);
}
bool propagate(State&s,Pick &r) {
    ++visits;
#ifdef PROGRESS
    if(!(visits&((U(1)<<23)-1)))cerr<<"visits "<<visits<<endl;
#endif
    Bounds B=aggregate(s.active);
    V low,req;
    // Profiles in a group agree on zero lines. Only demand one
    // versus two can vary on a positive line.
    for(;;) {
        V room=add(s.used,s.f);
        if(_mm512_cmpgt_epu8_mask(B.lo,room)||_mm512_cmplt_epu8_mask(B.hi,s.used))return false;
        U live=s.active;
        for(U t=_mm512_cmpgt_epu8_mask(B.hi,room);t;t&=t-1)live&=~twos[__builtin_ctzll(t)];
        for(U t=_mm512_cmplt_epu8_mask(B.lo,s.used);t;t&=t-1)live&=twos[__builtin_ctzll(t)];
        if(!live)return false;
        V unpaid=_mm512_subs_epu8(s.a,s.g),cost=s.paid;
        for(U t=_mm512_cmpgt_epu8_mask(unpaid,zero);t;t&=t-1) {
            int k=__builtin_ctzll(t);cost=addcost(cost,vacancy[k]);
            if(lane(unpaid,k)==2)cost=addcost(cost,vacancy[k]);
        }
        if(_mm512_cmpgt_epi32_mask(cost,B.rich))return false;
        if(_mm512_cmpgt_epi32_mask(cost,B.cheap)) {
            for(U t=live;t;t&=t-1)if(_mm512_cmpgt_epi32_mask(cost,single[__builtin_ctzll(t)].rich))live^=t&-t;
            if(!live)return false;
        }
        if(live!=s.active){s.active=live;B=aggregate(live);}
        r.high=sub(B.hi,s.used);
        low=sub(B.lo,s.used);
        // Each coordinate uses the highest remaining bill among profiles.
        r.bill=debit(B.rich,cost);
        alignas(64) int b[16];_mm512_store_si512(b,r.bill);
        U force=0,oneOrMore=0;Mask del;
        for(int k=0;k<16;k++){
            int j=b[k]?min(255,max(1,b[k]>>shiftBy[k])):0;
            auto &o=table[k][j];del|=o.banned;force|=o.oneTooMuch;oneOrMore|=o.twoTooMuch;
        }
        for(U t=_mm512_cmpeq_epu8_mask(r.high,zero)&_mm512_cmpgt_epu8_mask(s.f,zero);t;t&=t-1)
            del|=line[__builtin_ctzll(t)];
        del&=s.av;
        if(del.none()){
            V avail=_mm512_min_epu8(s.a,s.g);
            req=_mm512_mask_mov_epi8(_mm512_maskz_subs_epu8(oneOrMore,avail,one),force,avail);
            break;
        }
        s.av^=del;subtract(del,s.f,s.g);
    }
    if(s.dep==43)witness(s);
    V pivot=_mm512_maskz_mov_epi8(_mm512_cmpeq_epi8_mask(low,r.high),low);
    V u=score(s.f,pivot),v=score(s.g,req);
    int val=smallest(_mm512_min_epu8(u,v));
    // No positive exact diagonal or compulsory axis is common.
    // Use maximum demands and add a separate skip branch when needed.
    if(val==127){
        pivot=r.high;
        u=score(s.f,pivot);
        val=smallest(u);
    }
    assert(val<127);
    auto sm=_mm512_set1_epi8(val);
    U m=_mm512_cmpeq_epu8_mask(u,sm);
    int h=m?__builtin_ctzll(m):55+__builtin_ctzll(_mm512_cmpeq_epu8_mask(v,sm));
    r.ways=1+val/2;
    if(s.dep<=12 && r.ways>1){
        for(int j=0;j<s.dep;++j)chosen[j]=s.path[j];
        h=probe(s.av,s.dep,s.f,s.g,r.high,s.a,req,pivot,low,r.ways);
    }
    r.opts=s.av&line[h];r.skip=h<55&&lane(pivot,h)>lane(low,h);
    return true;
}
inline Mask childMask(State const&s,int i,V high){
    Mask del;
    for(int j=0;j<s.dep;++j)del|=blocked[i][s.path[j]];
    for(int h:pt[i].h)if((h<55?lane(high,h):lane(s.a,h-55))==1)del|=line[h];
    return del&s.av;
}
template<class F> void children(State&s,Pick&r,F emit) {
    for(int i=r.opts._Find_first();r.ways>0;--r.ways,i=r.opts._Find_next(i)){
        assert(i<392);s.av.reset(i);
        s.f=sub(s.f,inc[0][i]);s.g=sub(s.g,inc[1][i]);
        if(_mm512_cmpgt_epi32_mask(fee[i],r.bill))continue;
        auto del=childMask(s,i,r.high);
        State z=s; z.av^=del;subtract(del,z.f,z.g);
        z.used=add(s.used,inc[0][i]);z.a=sub(s.a,inc[1][i]);
        z.paid=addcost(s.paid,fee[i]);z.path[z.dep++]=i;
        emit(z);
    }
    // Otherwise all first-site possibilities have been covered already.
    if(r.skip)emit(s);
}
void dfs(State&s) {
    Pick r;
    if(propagate(s,r))children(s,r,dfs);
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);geometry();
    while(cin>>K){
        assert(K>=1&&K<=64);
        int id[64],dem[64][55];
        fill(twos,twos+55,0);
        State start={};start.av.set();start.active=~U(0)>>(64-K);
        for(int t=0;t<K;++t){
            int mass[2]={}; V d=zero;cin>>id[t];
            for(int j=0;j<55;++j){
                int &u=dem[t][j]; cin>>u;
                assert(cin&&0<=u&&u<=2&&bool(u)==bool(dem[0][j]));
                mass[j>=28]+=u;
                reinterpret_cast<unsigned char*>(&d)[j]=u;
                if(u==2)twos[j]|=U(1)<<t;
                if(!u)start.av&=~line[j];
            }
            assert(mass[0]==43&&mass[1]==43);
            single[t].lo=single[t].hi=d;
        }
        for(int j=0;j<56;++j)reinterpret_cast<unsigned char*>(&start.a)[j]=2;
        alignas(64) int fee0[392][16],bill[64][16]={},vac[56][16];
        fill(shiftBy,shiftBy+16,0);
        for(int k=0;k<16;++k){
            int p[111],mx=0;
            for(int j=0;j<111;++j){
                cin>>p[j];assert(cin&&-2000000<=p[j]&&p[j]<=2000000);
                for(int t=0;t<K;t++)bill[t][k]+=p[j]*(j<55?dem[t][j]:2);
                if(j>=55){
                    assert(p[j]>=0);vac[j-55][k]=p[j];mx=max(mx,2*p[j]);
                }
            }
            for(int i=0;i<392;++i){
                int z=0;for(int h:pt[i].h)z+=p[h];
                assert(z>=0);fee0[i][k]=z;mx=max(mx,z);
            }
            while((mx>>shiftBy[k])>255)++shiftBy[k];
            for(int j=0;j<256;++j){
                int upper=j?((j+1)<<shiftBy[k])-1:0;
                auto &o=table[k][j];o={};
                for(int i=0;i<392;++i)if(fee0[i][k]>upper)o.banned.set(i);
                for(int i=0;i<56;++i){
                    if(vac[i][k]>upper)o.oneTooMuch|=U(1)<<i;
                    if(2*vac[i][k]>upper)o.twoTooMuch|=U(1)<<i;
                }
            }
        }
        for(int i=0;i<392;++i)fee[i]=_mm512_load_si512(fee0[i]);
        for(int i=0;i<56;++i)vacancy[i]=_mm512_load_si512(vac[i]);
        for(int t=0;t<K;++t)single[t].cheap=single[t].rich=_mm512_load_si512(bill[t]);
        for(int t=0;t<8;++t)for(int w=1;w<256;++w){
            int k=t*8+__builtin_ctz(w);
            auto &x=single[k];cache[t][w]=(w&(w-1))?join(x,cache[t][w&(w-1)]):x;
        }
        for(int i=start.av._Find_first();i<392;i=start.av._Find_next(i)){
            start.f=add(start.f,inc[0][i]);start.g=add(start.g,inc[1][i]);
        }
        visits=0;
        dfs(start);
        cout<<K;
        for(int i=0;i<K;++i)cout<<" "<<id[i];
        cout<<" "<<visits<<endl;
    }
    assert(cin.eof());
}
