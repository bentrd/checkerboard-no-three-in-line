"""Generate exact integer input prices and admissible cells for each profile."""
from profiles import *
import sys
import contextlib, io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
    from verify import half

def costs(p,I,C):
    for h,k in product(range(-3,4),repeat=2):
        j=(p+h+k)%2
        A,B,d=certificates[j]
        def a(x):
            r=abs(x)
            return A[r] if r<=12 else A[-1]+(A[-1]-A[-2])*(r-12)+(r-12)*(r-11)
        w=[a(x+h) for x in R]+[a(y+k) for y in R]
        # Extend the signed dual. Normalize the prices in each diagonal
        # family in turn by taking the smallest integer ensuring coverage.
        z={i:B[abs(i+h-k)//2] if abs(i+h-k)//2<len(B) else -100 for i in I}
        t={i:max(d-a(x+h)-a(y+k)-z[x-y] for x,y in C if x+y==i) for i in I}
        z={i:max(d-a(x+h)-a(y+k)-t[x+y] for x,y in C if x-y==i) for i in I}
        c=[a(x+h)+a(y+k)+t[x+y]+z[x-y]-d for (x,y) in C]
        assert min(c)>=0 and min(w)>=0
        yield d,w,t,z,c

def prepare(p,control=False,verbose=False):
    with contextlib.redirect_stdout(io.StringIO()):
        I,C,t,a,d,P=build(p)
    C.sort(key=lambda xy:xy[::-1])
    F=list(costs(p,I,C))
    n=39
    if control:
        n=38
        pts=half[p]+[(-x,-y) for x,y in half[p]]
        assert all(sum(xy[j]==b for xy in pts)==2 for j in (0,1) for b in (-12,12))
        P=[(0,*[''.join(str(sum(x+s*y==i for x,y in pts)) for i in I) for s in (1,-1)])]
    for id,(_,u,v) in enumerate(P):
        best=None
        used=set()
        forced=set()
        for d,w,t,z,c in F:
            r=2*sum(w)-n*d+sum(t[i]*int(x)+z[i]*int(y) for i,x,y in zip(I,u,v))
            if r<0:break
            used.update(m for m,j in enumerate(c) if j>r)
            forced.update(m for m,j in enumerate(w) if j>r)
            if best is None or r*best[0]<best[1]*d:best=d,r,w,c
        else:
            d,r,w,c=best
            prices=[r+1 if i in forced else j for i,j in enumerate(w)]
            charges=[-1 if i in used else j for i,j in enumerate(c)]
            if control:
                assert all(charges[C.index(q)]>=0 for q in pts)
            if verbose: print(p,id,'slack',r,'d',d,'skip',len(used),'full',len(forced),file=sys.stderr)
            yield ' '.join(map(str,[id,n,r,u,v,*prices,*charges]))

if __name__=='__main__':
    for p in (0,1):
        for test in (False,True):
            data=list(prepare(p,test,True))
            Path(('control' if test else 'input')+str(p)+'.txt').write_text('\n'.join(data)+'\n')
