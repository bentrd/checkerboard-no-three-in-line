"""Small exact DP for 39 points on the monochromatic 25 by 25 checkerboard.
Run as PYTHONPATH=.. python moment.py from the moments directory.
"""
from collections import defaultdict
from profiles import build, R

def vacancies(a, maxcost):
    # Missing slots with multiplicity <=2 at each site of one axis.
    # State is sum, sum of squares, number odd. Costs count missing slots only.
    states = [dict() for _ in range(12)]
    states[0][0,0,0] = 0
    for k in R:
        for n in range(10,-1,-1):
            for (s,sq,o),c in states[n].items():
                for j in (1,2):
                    cost=c+j*a(k)
                    if n+j>11 or cost>maxcost:continue
                    nxt=states[n+j]
                    key=(s+j*k,sq+j*k*k,o+j*(k%2))
                    nxt[key]=min(nxt.get(key,10**9),cost)
    out=defaultdict(dict)
    for (s,sq,o),c in states[11].items(): out[s][sq,o]=c
    return out

def target(I,m,n,p):
    D=[k for k,j in zip(I,m) for _ in range(int(j))]
    E=[k for k,j in zip(I,n) for _ in range(int(j))]
    # Sums of vacant x and y slots, and sum of squares over both axes.
    X=-(sum(D)+sum(E))//2
    Y=-(sum(D)-sum(E))//2
    Q=5200-sum(k*k for k in D+E)//2
    h=sum(k%4==p for k in D)
    H=sum(k%4==p for k in E)
    return X,Y,Q,h,H

def match(V,target,p,other=None):
    X,Y,Q,h,H=target
    if other is None:
        other=V[Y]
    for (u,r),cx in V[X].items():
        # r,s count missing odd x and y slots. Y odd iff D,E differ mod 4.
        s=r if p==0 else 9-r
        if not (abs(h-H)<=24-s<=min(h+H,78-h-H)) or (24-s-h-H)%2:continue
        cy=other.get((Q-u,s))
        if cy is not None:yield cx+cy,u,r

def main():
    for p in (0,1):
        I,C,t,a,d,P=build(p)
        V=vacancies(a,max(c for c,_,_ in P))
        live=[]
        for i,(r,m,n) in enumerate(P):
            T=target(I,m,n,p)
            pairs=sorted(match(V,T,p))
            ok=[e for e in pairs if e[0]<=r]
            if ok: live.append(i)
            print(p,i,r, T, 'min',pairs[0][0] if pairs else '-', 'combinations',len(ok))
        print('live',p,len(live),live)

if __name__=='__main__':main()
