// g++ -O3 -std=c++17 block.cpp -o block
// Look even among arbitrary six sites, without requiring legality.
#include <cassert>
#include <iostream>
using namespace std;

constexpr int n=28, sizeV=(n-1)*n/2;
struct Point {int x,y;};
Point v[sizeV];
unsigned hit[sizeV][sizeV];
int stackV[6];
long long visited;

bool search(int depth, unsigned covered, const int* ids, int count) {
    visited++;
    if(depth==6)return __builtin_popcount(covered)==14;
    // At most one of the 15 secants can fail to give a new intercept.
    int candidates[sizeV];
    for(int j=0;j<=count-(6-depth);j++) {
        int a=ids[j];
        unsigned z=covered;
        for(int i=0;i<depth;i++) z|=hit[a][stackV[i]];
        int lost=(depth+1)*depth/2-__builtin_popcount(z);
        if(lost>1)continue;
        stackV[depth]=a;
        int available=0;
        for(int l=j+1;l<count;l++) {
            int b=ids[l];
            // If already one short, each future pair must hit a fresh site.
            if(lost && !(hit[b][a]&~z))continue;
            candidates[available++]=b;
        }
        if(search(depth+1,z,candidates,available))return true;
    }
    return false;
}
int main() {
    int ids[sizeV];
    for(int target=0;target<14;target++){
        int count=0;
        // Put the target at x=0 and take its eligible rows to be even.
        for(int x=-target;x<n-target;x++)if(x)
            for(int y=0;y<n;y++)if((x+y)%2==0){
                ids[count]=count;
                v[count++]={x,y};
            }
        assert(count==sizeV);
        for(int i=0;i<count;i++)for(int j=0;j<i;j++){
            auto a=v[i],b=v[j];
            int top=a.x*b.y-b.x*a.y;
            int bot=2*(a.x-b.x);
            hit[i][j]=(bot && top%bot==0 && top/bot>=0 && top/bot<14)
                      ? 1u<<(top/bot) : 0u;
        }
        visited=0;
        if(search(0,0,ids,count)){
            cerr<<"Six-site cover found at "<<target<<endl;
            return 42;
        }
        cout<<target<<" "<<visited<<endl;
    }
}
