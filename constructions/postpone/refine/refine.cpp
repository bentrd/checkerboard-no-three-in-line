// Full-chord squared-angle enclosure for the postponed part of the sweep.
// Algorithm adapted from the rectangle and angular-bin bounds in Sweep.tex.
// No code or tables from the angular solver are required at run time.
#include <algorithm>
#include <array>
#include <set>
#include <tuple>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>
using namespace std;
using Z=int64_t;
using Wide=__int128_t;
constexpr int K=160,D=24;
#ifdef FINAL
constexpr int N=65536,MaxRefine=16;
#elif defined(FINE)
constexpr int N=32768,MaxRefine=8;
#else
constexpr int N=8192,MaxRefine=4;
#endif
constexpr int First=-48,Last=72; // exclusive upper bound
constexpr Z Scale=100000, Unit=1000000, Den=K*D*Scale;
using Score=array<Z,4>;
void check(bool ok){ if(!ok) throw logic_error("inconsistent angular enclosure"); }
Z up(Z x,Z y){ check(x>=0 && y>0); return x/y+(x%y!=0); }
Z h[K][K];
constexpr int Span=Last-First, Origin=150*D+First;
Z delta[Span][Span];
Z boostCap=0;

struct Corner{ int x,y; Z height; };
struct Affine{
    Z a=0,b=0;
    void add(Z m,Z c){a+=m;b+=c;}
    Z eval(int t)const{return a*t+b;}
};
struct Chart {
    vector<Corner> corners;
    bool flip;
    Z at(int i,int j)const{
        return (i<0||j<0||i>=K||j>=K)?0:h[i][flip?K-1-j:j];
    }
    explicit Chart(bool negative):flip(negative){
        for(int i=0;i<=K;i++) for(int j=0;j<=K;j++){
            Z c=at(i-1,j)+at(i,j-1)-at(i,j)-at(i-1,j-1);
            if(c)corners.push_back({i*D,j*D,c});
        }
    }
    size_t base=0;
    void refresh(){
        if(!base)base=corners.size();
        corners.resize(base);
        auto val=[](int x,int y){
            return x<0 || y<0 || x>=Span || y>=Span?Z(0):delta[x][y];
        };
        for(int i=0;i<=Span;i++)for(int j=0;j<=Span;j++){
            Z c=val(i-1,j)+val(i,j-1)-val(i,j)-val(i-1,j-1);
            if(c)corners.push_back({Origin+i,flip?K*D-Origin-j:Origin+j,flip?-c:c});
        }
    }
    // A*s+B>0, at integer s in [1,end), is one interval.
    static void active(Affine *buf,int end,Z A,Z B,Z a,Z b){
        int l=1,r=end;
        if(A>0 && B<0) l=int(min<Z>(end,1+(-B)/A));
        if(A<0) r=B<=0?1:int(min<Z>(end,1+(B-1)/(-A)));
        if(A==0 && B<=0)return;
        if(l<r){buf[l].add(a,b);buf[r].add(-a,-b);}
    }
    // X,Y are the lower left corner of the pivot tile in mesh units.
    void integrate(int f,int X,int Y,bool swap,Score &scores)const{
        if(flip)Y=K*D*f-1-Y;
        Z z=0;
        for(int i=0;i<K;i++){
            Z best=0;
            for(int j=0;j<K;j++)
                if(Z(j)*D*f*N<=(Y+1LL)*N+K*D*f && Z(j+1)*D*f*N>=Z(Y)*N-K*D*f)
                    best=max(best,at(i,j));
            z+=best;
        }
        Z zero=up((z*D+Span*boostCap)*Unit,Den);
        vector<Affine> pos(N+2),neg(N+2);
        for(int t=0;t<4;t++){
            fill(pos.begin(),pos.end(),Affine{});
            fill(neg.begin(),neg.end(),Affine{});
            int x=X+(t&1),y=Y+(t>>1);
            for(auto [i,j,c]:corners){
                i*=f;j*=f;
                Z a=i-x,b=Z(y-j)*N;
                if(c>0)active(pos.data(),N+1,a,b,c*a,c*b);
                else{
                    // 4 times the hinge argument at the square and bin centres.
                    Z v=2*(i-X)-1;
                    active(neg.data(),N,2*v,v+Z(2*N)*(2*(Y-j)+1),c*a,c*b);
                }
            }
            Affine p=pos[1],q{};
            Wide sum=Wide(zero)*zero;
            for(int j=1;j<N;j++){
                q.add(neg[j].a,neg[j].b);
                Z left=p.eval(j)+q.eval(j);
                p.add(pos[j+1].a,pos[j+1].b);
                Z right=p.eval(j+1)+q.eval(j+1);
                Z a=up(left*(Unit/Scale),Z(j)*K*D*f);
                Z b=up(right*(Unit/Scale),Z(j+1)*K*D*f);
                check(a<=100*Unit && b<=100*Unit);
                sum+=up(a*a+a*b+b*b,3)+up(max<Z>(0,b-a)*b,3*j);
            }
            int u=flip?t^2:t; if(swap)u=(u>>1)+2*(u&1);
            check(sum+scores[u]<(Wide(1)<<62));
            scores[u]+=Z(sum);
        }
    }
};
constexpr Z Cutoff=(N/8192)*26950500000000000LL;
Z visits[32]{};
Z certify(const Chart& pos,const Chart& neg,int X,int Y,int f=1){
    visits[f]++;
    Score scores{};
    pos.integrate(f,X,Y,false,scores);neg.integrate(f,X,Y,false,scores);
    pos.integrate(f,Y,X,true,scores);neg.integrate(f,Y,X,true,scores);
    Z val=*max_element(scores.begin(),scores.end());
    if(val<=Cutoff || f>=MaxRefine)return val;
    Z best=0;
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)
        best=max(best,certify(pos,neg,2*X+i,2*Y+j,2*f));
    return best;
}
int main(int argc,char **argv){
    check(argc==5); ifstream f(argv[1]); int k; check(bool(f>>k)&&k==K);
    for(auto &row:h) for(auto &x:row) check(bool(f>>x)&&0<=x&&x<=1600000);
    for(int i=0;i<K;i++)for(int j=0;j<i;j++)check(h[i][j]==h[j][i]);
    Chart pos(false),neg(true);
    ifstream input(argv[2]);
    int count; check(bool(input>>count)&&count>=1&&count<=Span*(Span+1)/2);
    vector<tuple<int,int,Z>> order;
    set<pair<int,int>> used;
    for(int n=0;n<count;n++){
        int i,j; Z boost;
        check(bool(input>>i>>j>>boost));
        boost+=atoi(argv[3]);
        check(i>=First && i<=j && j<Last && boost>=0 && boost<=Scale);
        check(used.emplace(i,j).second);
        order.emplace_back(i,j,boost);
        boostCap=max(boostCap,boost);
        int x=150*D+i,y=150*D+j;
        delta[i-First][j-First]=delta[j-First][i-First]=-h[x/D][y/D];
    }
    input>>ws; check(input.eof());
    ifstream pick(argv[4]);
    for(auto [i,j,boost]:order){
        delta[i-First][j-First]=delta[j-First][i-First]=boost;
        int use;
        check(bool(pick>>use)&&(use==0||use==1));
        if(!use)continue;
        pos.refresh();neg.refresh();
        int X=150*D+i,Y=150*D+j;
        cout<<i<<' '<<j<<' '<<certify(pos,neg,X,Y)<<endl;
    }
    for(int f:{1,2,4,8,16})if(f<=max(MaxRefine,8))cerr<<f<<" "<<visits[f]<<"\n";
}
