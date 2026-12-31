// Adapted for 25 x 25 from Robin Löbbecke's search.c (see M24-LICENSE).
// https://github.com/robin1409/checkerboard-no-three-in-line-24/tree/085a70c626767ec9fe864a7569e832097ec42f8b
// Read proof inputs from standard input. Each comprises one pair of exact
// diagonal counts, 50 axial prices, an available budget and cell costs.
// The generator has established which cells to omit by the price identities.
#include <assert.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef NDEBUG
#error "Assertions erforderlich"
#endif
enum {N=313, L=112, INNER=64};
typedef uint64_t Bits;
typedef struct { Bits w[5]; } Mask;
typedef struct { Mask free; uint8_t f[L], d[L]; } Node;
static Mask line[L], block[5200], forbid[N];
static int x[N], y[N], path[40], row[N][4], quota[L], cost[N];
static int toll[L];
static uint16_t joint[N][N];
static Bits nodes;
static int target=39, nsites, color;
static int minimum(int a,int b){return a<b?a:b;}
static inline int first(Bits b){
#if defined(__GNUC__)
    return __builtin_ctzll(b);
#else
    int j=0;
    while(!(b&1)){ b>>=1; ++j; }
    return j;
#endif
}
static void add(Mask *m,int p){m->w[p/64]|=(Bits)1<<(p%64);}
static inline void join(Mask *m,const Mask *a){for(int k=0;k<5;k++)m->w[k]|=a->w[k];}
// Diagonals at slots 0..49. Interior axes 64..109, four sides 50..53.
static int axis(int j,int i){return (i==0||i==24)?50+2*j+(i==24):INNER-1+23*j+i;}

static void geometry(void){
    int n=0;
    for(int b=0;b<25;b++)for(int a=0;a<25;a++)if((a+b)%2==color){
        int p=n++;
        x[p]=a; y[p]=b;
        row[p][0]=(a+b)/2; row[p][1]=25+(a-b+24)/2;
        row[p][2]=axis(0,a); row[p][3]=axis(1,b);
        for(int h=0;h<4;h++)add(&line[row[p][h]],p);
    }
    assert(n==N-color); nsites=n;
    int index=0;
    for(int p=0;p<nsites;p++)for(int q=p+1;q<nsites;q++)if(!joint[p][q]){
        int a=x[p]-x[q],b=y[p]-y[q], pts[25],cnt=0;
        for(int r=0;r<nsites;r++)if(a*(y[r]-y[q])==b*(x[r]-x[q])){
            assert(cnt<25); pts[cnt++]=r;
        }
        if(cnt<3)continue;
        ++index; assert(index<5200);
        for(int j=0;j<cnt;j++){
            add(&block[index],pts[j]);
            for(int i=0;i<j;i++){
                int u=pts[i],v=pts[j];
                assert(!joint[u][v]);
                joint[u][v]=joint[v][u]=(uint16_t)index;
            }
        }
    }
    assert(index>3500);
    // Check all line masks, including pairs on lines too short to matter.
    for(int p=0;p<nsites;p++)for(int q=p+1;q<nsites;q++)for(int r=q+1;r<nsites;r++){
        int col=(x[p]-x[q])*(y[r]-y[q])==(y[p]-y[q])*(x[r]-x[q]);
        assert(col==(int)((block[joint[p][q]].w[r/64]>>(r%64))&1));
        assert(col==(int)((block[joint[p][r]].w[q/64]>>(q%64))&1));
        assert(col==(int)((block[joint[q][r]].w[p/64]>>(p%64))&1));
    }
}

static inline void remove_point(Node *t,int p){
    for(int j=0;j<4;j++)--t->f[row[p][j]];
}
static inline void choose(const Node *s,Node *t,int p,int depth){
    Mask gone=forbid[p];
#if defined(__clang__)
    #pragma clang loop vectorize(disable)
#endif
    for(int j=0;j<depth;j++)join(&gone,&block[joint[p][path[j]]]);
    *t=*s;
    for(int j=0;j<4;j++){
        assert(t->d[row[p][j]]>0);
        --t->d[row[p][j]];
    }
    for(int k=0;k<5;k++){
        Bits lost=gone.w[k] & s->free.w[k];
        t->free.w[k]^=lost;
        for(;lost;lost&=lost-1)remove_point(t,64*k+first(lost));
    }
    path[depth]=p;
}

// Given residual capacity d and f free points, at least max(0,d-f)
// slots stay vacant. Each extra vacancy costs the fixed line price.
static inline int select_line(const Node *s,int *budget,int *ways){
    unsigned bad=0;
    for(int l=0;l<INNER;l++)bad|=(s->f[l]<s->d[l]);
    if(bad)return -1;
    int due=0;
    for(int l=INNER;l<L;l++){
        int miss=s->d[l]-s->f[l];
        due+=(miss>0?miss:0)*toll[l];
    }
    *budget-=due;
    int rest=*budget;
    if(rest<0)return -1;
    // For positive demand e (1 or 2), minimise the key
    // 128*(2*(f-e)+(2-e))+l to prefer fewer branches.
    // Integer division by 256 yields f-e. The remainder modulo 128 is l.
    int winner=65535;
    for(int l=0;l<INNER;l++){
        int f=s->f[l], d=s->d[l];
        int rank=2*(f-d)+(2-d);
        int score=d?128*rank+l:65535;
        winner=minimum(score,winner);
    }
    for(int l=INNER;l<L;l++){
        int f=s->f[l], d=minimum(f,s->d[l]),p=toll[l];
        // Need max(0,d-floor(rest/p)) for p>0, else 0. Here d<=2.
        int need=(p>rest)?d:((2*p>rest) && (d==2));
        int rank=2*(f-need)+(2-need);
        int score=need?128*rank+l:65535;
        winner=minimum(score,winner);
    }
    assert(winner<65535);
    *ways=winner/256+1;
    return winner%128;
}

#ifdef NACHZAEHLEN
static void audit(const Node *s,int depth,int budget,int chosen,int ways){
    int f[L]={0}, d[L];
    memcpy(d,quota,sizeof(d));
    for(int i=0;i<depth;i++)for(int j=0;j<4;j++)--d[row[path[i]][j]];
    for(int p=0;p<nsites;p++)if((s->free.w[p/64]>>(p%64))&1)
        for(int j=0;j<4;j++)++f[row[p][j]];
    int ok=1;
    for(int l=0;l<L;l++){
        assert(s->d[l]==d[l] && s->f[l]==f[l]);
        if(f[l]<d[l]){
            if(l<INNER)ok=0;
            else budget-=(d[l]-f[l])*toll[l];
        }
    }
    if(!ok || budget<0){assert(chosen<0);return;}
    int best=-1,n=N;
    for(int l=0;l<L;l++){
        int r=d[l];
        if(l>=INNER){
            if(toll[l]==0)continue;
            r=minimum(r,f[l])-budget/toll[l];
        }
        if(r<=0)continue;
        int w=f[l]-r+1;
        if(w<n || (w==n && r==2 && f[best]<f[l])){n=w;best=l;}
    }
    assert(best>=0 && best==chosen && n==ways);
}
#endif

// Every descent adds one point. Stale path entries beyond
// the current depth are never used.
static int search(Node *s,int depth,int budget){
    ++nodes;
    if(depth==target)return 1;
    int rest=budget, ways=0;
    int l=select_line(s,&rest,&ways);
#ifdef NACHZAEHLEN
    audit(s,depth,budget,l,ways);
#endif
    if(l<0)return 0;
    // The first new point of this line in any completion lies
    // among its first f-e+1 candidates. Delete earlier candidates.
    for(int k=0;k<5;k++){
        Bits take=s->free.w[k]&line[l].w[k];
        for(;take;take&=take-1){
            int p=64*k+first(take);
            if(cost[p]<=rest){
                Node t;
                choose(s,&t,p,depth);
                if(search(&t,depth+1,budget-cost[p]))return 1;
            }
            if(!--ways)return 0;
            s->free.w[k]&=~((Bits)1<<(p%64));
            remove_point(s,p);
        }
    }
    abort();
}


static void setup(void){
    memset(forbid,0,sizeof(forbid));
    for(int p=0;p<nsites;p++){
        add(&forbid[p],p);
        for(int j=0;j<4;j++){
            int l=row[p][j];
            if(quota[l]==1)join(&forbid[p],&line[l]);
        }
    }
}
int main(int argc,char **argv){
    assert(argc>=2);
    color=atoi(argv[1]);assert(color==0 || color==1);
    geometry();
    int id, budget;
    char u[32],v[32];
    while(scanf("%d%d%d%25s%25s",&id,&target,&budget,u,v)==5){
        assert(target==39 || target==38);
        assert(strlen(u)==25-color && strlen(v)==25-color);
        int n1=0,n2=0;
        for(int i=0;i<25-color;i++){
            n1+=(quota[i]=u[i]-'0');
            n2+=(quota[i+25]=v[i]-'0');
        }
        assert(n1==target && n2==target);
        for(int j=0;j<2;j++)for(int i=0;i<=24;i++){
            int h=axis(j,i); quota[h]=2;
            assert(scanf("%d",&toll[h])==1 && toll[h]>=0);
        }
        Node s={0};
        for(int l=0;l<L;l++)s.d[l]=quota[l];
        for(int p=0;p<nsites;p++){
            assert(scanf("%d",&cost[p])==1);
            int ok=cost[p]>=0;
            for(int j=0;j<4;j++)if(!quota[row[p][j]])ok=0;
            if(ok){
                add(&s.free,p);
                for(int j=0;j<4;j++)++s.f[row[p][j]];
            }
        }
        setup();
        nodes=0;
        int sol=search(&s,0,budget);
        printf("%d %d %d %d %d %llu",color,id,target,budget,sol,(unsigned long long)nodes);
        if(sol)for(int j=0;j<target;j++)printf(" %d,%d",x[path[j]]-12,y[path[j]]-12);
        putchar('\n');fflush(stdout);
        if(sol && target==39)return 3;
        if(!sol && target==38)abort();
    }
    assert(feof(stdin));
    return 0;
}

