// Check joint laws on one line and one additional site by integer max flow.
#include <algorithm>
#include <cassert>
#include <iostream>
using namespace std;
using Z = long long;
constexpr int N=392;
constexpr int P=30;
Z X[N],Y[N][N],D;
Z cap[P][P], need[P];
int n;

struct Flow{
    static constexpr int K=2*P+2;
    Z a[K][K]{};
    int j[K],dist[K],q[K];
    int s,t;
    bool levels(){
        fill(dist,dist+t+1,-1);
        q[0]=s;dist[s]=0;
        int z=1;
        for(int p=0;p<z;p++){
            int u=q[p];
            for(int i=1;i<=t;i++){
                if(dist[i]!=-1 || a[u][i]==0)continue;
                dist[i]=dist[u]+1;
                if(i==t)return true;
                q[z++]=i;
            }
        }
        return false;
    }
    Z send(int u,Z b){
        if(!b || u==t)return b;
        Z total=0;
        for(int &i=j[u];i<=t;i++){
            if(!a[u][i] || dist[i]!=dist[u]+1)continue;
            Z w=send(i,min(b-total,a[u][i]));
            a[u][i]-=w;
            a[i][u]+=w;
            total+=w;
            if(total==b)break;
        }
        return total;
    }
    bool check(){
        s=0;t=2*n+1;
        for(int i=0;i<=t;i++)fill(a[i],a[i]+t+1,0);
        Z b=0;
        for(int i=0;i<n;i++){
            b+=need[i];
            a[s][i+1]=a[n+i+1][t]=need[i];
            for(int h=0;h<n;h++)a[i+1][n+h+1]=cap[i][h];
        }
        while(b>0 && levels()){
            fill(j,j+t+1,1);
            Z w=send(s,b);
            assert(w>0);
            b-=w;
        }
        return b==0;
    }
} f;

int main(){
#ifdef NDEBUG
    return 2;
#endif
    int len;
    cin>>D>>len;
    assert(D>0 && D<1000000000000000LL && len==6517);
    for(auto &row:Y)for(auto &u:row){
        cin>>u;
        assert(u>=0 && u<=D);
    }
    for(int i=0;i<N;i++)X[i]=Y[i][i];
    int count=0,fail=0;
    for(int l=0;l<len;l++){
        int m,id[P];
        cin>>m;
        assert(3<=m && m+2<=P);
        n=m+2;
        for(int i=0;i<m;i++){
            cin>>id[i];
            assert(0<=id[i] && id[i]<N);
        }
        Z free=2*D;
        for(int i=0;i<m;i++){
            Z left=X[id[i]];
            for(int j=0;j<m;j++){
                Z w=i==j?0:Y[id[i]][id[j]];
                cap[i][j]=2*w;
                left-=w;
            }
            assert(left>=0);
            cap[i][m]=cap[m][i]=cap[i][m+1]=cap[m+1][i]=left;
            free-=X[id[i]]+left;
        }
        assert(free>=0);
        cap[m][m]=cap[m+1][m+1]=0;
        cap[m][m+1]=cap[m+1][m]=free;
        assert(cin);
        for(int v=0;v<N;v++){
            if(find(id,id+m,v)!=id+m)continue;
            Z rem=2*X[v];
            for(int i=0;i<m;i++){
                need[i]=2*Y[id[i]][v];
                rem-=Y[id[i]][v];
            }
            assert(rem>=0);
            need[m]=need[m+1]=rem;
            ++count;
            if(!f.check()){
                ++fail;
                if(fail<=10)cout<<"failed "<<l<<" "<<m<<" "<<v<<endl;
            }
        }
    }
    assert(count==2529610);
    cout<<"selector tests "<<count<<" failures "<<fail<<endl;
    return fail?1:0;
}
