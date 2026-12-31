/*
   Integer bounds on all earlier squared chord integrals.
   Compile with g++ -std=c++17 -O1 -ftrapv angular.cpp -o angular.
   Input K S H (milli-units), then upper-left quadrant of the tile array.
*/
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using Z = long long;
constexpr Z L = 100000; // units for the (rescaled) chord heights
int K,S,H;
vector<vector<int>> tile;
int peak;

int value(int k,int i,int j){
    if(i < -k || i >= k || j < -k || j >= k) return 0;
    return tile[K/2+(i<0?i:-1-i)][K/2+(j<0?j:-1-j)];
}

Z up(Z a,Z b){
    assert(a>=0 && b>0);
    return (a+b-1)/b;
}
struct Lin {
    Z a=0,b=0; // j -> a*j+b
    void add(Lin x,Z c=1){a+=c*x.a; b+=c*x.b;}
    // Add w times this affine function to bins 1 <= j < N where test is positive.
    void hinge(Lin test,Z w,vector<Lin>& diff,int N) const {
        int l=1,r=N;
        if(test.a==0){
            if(test.b<=0)return;
        }else if(test.a>0){
            if(test.b<=0)l=int(min<Z>(N,1+(-test.b)/test.a));
        }else{
            if(test.b<=0)return;
            r=int(min<Z>(N,up(test.b,-test.a)));
        }
        if(l<r){diff[l].add(*this,w);diff[r].add(*this,-w);}
    }
};

Z visited=0,passed=0,worst=0; int deepest=0;
void box(int k,int X,int Y,int d){
    if(Y>=X+1)return; // x >= y, boundaries covered by continuity
    ++visited;
    if(d>15){
        cerr<<"FAIL at ("<<X<<","<<Y<<") / 2^"<<d<<"\n";
        exit(1);
    }
    const Z A=1LL<<d;
    const int N=min(8192,64<<d);
    array<Z,4> energy={};
    for(int swap=0;swap<2;swap++)for(int sgn:{-1,1}){
        vector<Lin> diff[4][2];
        for(auto& row:diff)for(auto& table:row)table.resize(N+1);
        for(int i=-k;i<=k;i++)for(int j=-k;j<=k;j++){
            const int c=value(k,i-1,j)+value(k,i,j-1)-value(k,i,j)-value(k,i-1,j-1);
            if(!c)continue;
            Lin z[4][2],mid;
            for(int v=0;v<4;v++){
                const Z x=X+(v&1), y=Y+((v>>1)&1);
                const Z P=swap?y:x,Q=sgn*(swap?x:y);
                auto grid=[&](int h){return h==k?x:(h==-k?-x:h*A);};
                Z a=grid(i)-P, b=N*(Q-grid(j));
                for(int e=0;e<2;e++){
                    z[v][e]={a,b+e*a};
                    mid.add(z[v][e]);
                }
            }
            for(int v=0;v<4;v++)for(int e=0;e<2;e++){
                Lin w=z[v][e];w.hinge(c>0?w:mid,c,diff[v][e],N);
            }
        }
        for(int v=0;v<4;v++){
            // First bin: a chord has horizontal length <= 2k in tile units.
            Z crude=up(2LL*k*peak*L,K*S);
            energy[v]+=2*crude*crude;
            Lin cur[2];
            for(int j=1;j<N;j++){
                Z g[2];
                for(int e=0;e<2;e++){
                    cur[e].add(diff[v][e][j]);
                    Z val=cur[e].a*j+cur[e].b;
                    Z denom=A*(j+e)*K*S; assert(val>=0); g[e]=Z((__int128(val)*L+denom-1)/denom);
                }
                // Do NOT clip endpoint bounds unless justified for the interpolant.
                Z a=g[0]*g[0], b=g[1]*g[1];
                energy[v]+=a+b+up(max<Z>(b-a,0),3*j);
            }
        }
    }
    Z scaled=up(*max_element(energy.begin(),energy.end())*1000,2LL*N*L*L);
    if(scaled<=H){
        ++passed; worst=max(worst,scaled); deepest=max(deepest,d);return;
    }
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)box(k,2*X+i,2*Y+j,d+1);
}
int main(){
    cin>>K>>S>>H;
    assert(K%2==0&&2<=K&&K<=32&&1<=S&&S<=1000);
    tile.assign(K/2,vector<int>(K/2));
    for(auto& row:tile)for(int& x:row){
        cin>>x;assert(cin&&0<=x&&x<=5*S);
        peak=max(peak,x);
    }
    for(int i=0;i<K/2;i++)for(int j=0;j<i;j++)assert(tile[i][j]==tile[j][i]);
    for(int k=1;k<=K/2;k++)for(int l=0;l<k;l++)box(k,k-1,l,0);
    cout<<"K="<<K<<" boxes="<<visited<<" leaves="<<passed
        <<" depth="<<deepest<<" H<="<<worst<<"/1000\n";
}
