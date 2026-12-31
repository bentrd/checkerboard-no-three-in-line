// g++ -O3 -std=c++17 five.cpp -o five
#include <array>
#include <cassert>
#include <iostream>
#include <cstdlib>
using namespace std;

using Bits = unsigned __int128;
constexpr int width = 5, height = 28, r = height/2, n = width*r;
constexpr Bits bit(int i) {return Bits(1)<<i;}
constexpr Bits column(int i) {return (bit(r)-1)<<(r*i);}
int x(int i) {return i/r;}
int y(int i) {return 2*(i%r)+x(i)%2;}
Bits line[n][n];
int pop(Bits a) {return __builtin_popcountll(a)+__builtin_popcountll(a>>64);}
int first(Bits a) {
    unsigned long long lo=a;
    return lo ? __builtin_ctzll(lo) : 64+__builtin_ctzll(a>>64);
}

Bits add(Bits chosen, Bits free_sites, int i) {
    free_sites &= ~bit(i);
    for(;chosen;chosen&=chosen-1)free_sites &= ~line[i][first(chosen)];
    return free_sites;
}
bool complete(Bits chosen, Bits options, int left) {
    if(!left)return true;
    Bits best=0;
    int least=r+1;
    for(int j=0;j<width;j++) {
        int need=2-pop(chosen&column(j));
        if(!need)continue;
        Bits here=options&column(j);
        int slack=pop(here)-need;
        if(slack<0)return false;
        if(slack<least)best=here,least=slack;
    }
    for(;best;best&=best-1){
        int i=first(best);
        if(complete(chosen|bit(i),add(chosen,options,i),left-1))return true;
        options &= ~bit(i);
    }
    return false;
}
long long visits[8];
void check(Bits chosen, Bits options, int depth, int lo, int limit) {
    visits[depth]++;
    // An extension of one child already extends this seed.
    Bits children=options&~(bit(lo)-1);
    if(depth==limit||!children){
        if(!complete(chosen,options,2*width-depth)){
            cout<<"No extension";
            for(;chosen;chosen&=chosen-1){
                int i=first(chosen);
                cout<<" ("<<x(i)<<","<<y(i)<<")";
            }
            cout<<endl;
            exit(42);
        }
        return;
    }
    for(;children;children&=children-1){
        int i=first(children);
        check(chosen|bit(i),add(chosen,options,i),depth+1,i+1,limit);
    }
}
int main(int argc,char**argv){
    int limit=argc==1?5:atoi(argv[1]);
    assert(0<=limit&&limit<=7);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j)
        for(int k=0;k<n;k++)if((x(k)-x(i))*(y(j)-y(i))==(x(j)-x(i))*(y(k)-y(i)))
            line[i][j]|=bit(k);
    check(0,bit(n)-1,0,0,limit);
    for(int i=0;i<=limit;i++)cout<<i<<" "<<visits[i]<<endl;
}
