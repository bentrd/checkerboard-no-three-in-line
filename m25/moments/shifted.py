"""Refine existing input*.txt bounds with exact vacancy moment constraints."""
from pathlib import Path
from moment import R, build, match, target

def opt(w, budget, total, cap, minvac):
    # For 11 vacant positions, sum, squares, number odd -> minimum lane cost.
    T=[{} for _ in range(12)]
    T[0][0,0,0]=0
    for i,k in enumerate(R):
        j0=minvac[i]
        if w[i]>budget and not j0:continue
        for n in range(11,-1,-1):
            t=T[n]
            if j0:T[n]={}
            for (s,sq,o),c in t.items():
                for j in range(max(j0,1),min(11-n,2)+1):
                    r=c+j*w[i]
                    if r>budget:break
                    S=s+j*k; Q=sq+j*k*k; rest=11-n-j
                    if Q>cap or (total-S)**2>(cap-Q)*rest:continue
                    O=o+j*(k%2)
                    nxt=T[n+j]
                    if nxt.get((S,Q,O),budget+1)>r:nxt[S,Q,O]=r
    return {(q,o):v for (s,q,o),v in T[11].items() if s==total}

def filterline(I,C,p,line):
    m,n,r,u,v,*c=line.split()
    r=int(r)
    w=list(map(int,c[:50])); c=list(map(int,c[50:]))
    T=target(I,u,v,p)
    X,Y,Q,h,H=T
    live=[(x,y,i) for i,(x,y) in enumerate(C) if c[i]>=0 and u[I.index(x+y)]!='0' and v[I.index(x-y)]!='0']
    orig=len(live)
    while True:
        vacancy=[max(0,2-sum(q[j]==k for q in live)) for j in (0,1) for k in R]
        U=opt(w[:25],r,X,Q,vacancy[:25])
        V=opt(w[25:],r,Y,Q,vacancy[25:])
        t=min(match({X:U},T,p,other=V),default=(r+1,))
        if t[0]>r:return f'{p} {m} excluded'
        left=[q for q in live if c[q[2]]<=r-t[0]]
        if live==left:break
        live=left
    return f'{p} {m} min vacancy cost {t[0]} of {r} extra cuts {orig-len(live)}'

def main():
    for p in (0,1):
        I,C,t,a,d,P=build(p)
        C.sort(key=lambda xy:xy[::-1])
        for line in (Path(__file__).parent.parent/f'input{p}.txt').read_text().splitlines():
            print(filterline(I,C,p,line))
if __name__=='__main__':main()
