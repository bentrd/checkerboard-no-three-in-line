"""Finite translation check. Run from any directory with Python 3."""
from pathlib import Path
from collections import Counter

def plus(a,b):return (a[0]+b[0],a[1]+b[1])
def minus(a,b):return (a[0]-b[0],a[1]-b[1])
P=[(x,y) for x in range(28) for y in range(x%2,28,2)]
T=[(x,y) for x in range(-4,5) for y in range(-4,5)
   if (x+y)%2==0 and x*x+y*y<=20]
Z=sorted({plus(a,b) for a in P for b in T})
R=Counter(minus(a,b) for a in T for b in T if a!=b)
k=len(T)
assert k==37 and sum(R.values())==k*(k-1)
W=100000
def check(m):
    data=Path(__file__).with_name('weights'+str(m)+'.txt')
    w,y=[list(map(int,l.split())) for l in data.read_text().splitlines()]
    assert len(y)==len(Z) and len(w)==111 and min(w)>=0
    Y=dict(zip(Z,y))
    def score(a):
        x,z=a
        return (w[(x+z)//2]+w[41+(x-z)//2]+w[55+x]+w[83+z]
                +sum(Y[plus(a,b)]for b in T))
    L=(sum(sorted(map(score,P))[:m])-2*sum(w)
       -sum(max(t*h-t*(t-1)*W for t in range(m+1))for h in y))
    excess=L-2*W*k*(k-1)
    pairs=(excess+2*W*max(R.values())-1)//(2*W*max(R.values()))
    print(m,len(Z),max(R.values()),L,L/W/(k*(k-1)),pairs)
    return L,pairs
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for m in (40,43):
        L,t=check(m)
        assert L>2*W*k*(k-1)
        assert (L,t)=={40:(278330440,2),43:(381104486,20)}[m]
