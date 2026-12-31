"""Exact bounds on translated windows and the logarithmic risk at every pivot."""
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
from itertools import accumulate
from math import floor

SCALE = 10**8
LOG = 10**16
PI = F('3.1415926')


@lru_cache(None)
def log_interval(u):
    # Return integer endpoints in units of 1/LOG for log(1+1/u), u>0.
    a,b = u.numerator + u.denominator, u.numerator
    if a>2*b:
        lo,hi = log_interval(F(1))
        x,y = log_interval(F(2*b, a-2*b))
        return lo+x,hi+y
    v,w = a-b,a+b
    assert 0<v and 3*v<=w
    t = sum(2*LOG*v**k//(k*w**k) for k in range(1,40,2))
    assert 3*LOG < 3**41
    return t,t+21


def max_window(q,r):
    n = len(q)
    h = n/r
    def integral(t):
        k = floor(t)
        return sum(q[:k]) + (t-k)*(q[k] if k<n else 0)
    cuts = {F(0),n-h} | {u for i in range(n+1) for u in [F(i),i-h] if 0<=u<=n-h}
    return max(integral(u+h)-integral(u) for u in cuts)/(n*SCALE)


def risk(q,r):
    n = len(q)
    Q = max(q)
    limit = (PI**2*r/12)*n*SCALE**2
    count, bound = 0,F(0)
    for i,b in enumerate(q):
        @lru_cache(None)
        def value(x):
            # Upper bound on n*SCALE^2*J((i+x)/n)
            k,m = x.numerator,x.denominator
            total = LOG*k*b*b
            s = k*b
            for d in range(i):
                w = q[i-1-d]
                total += LOG*m*w*w
                z = m*d+k
                if z:
                    lo,hi = log_interval(F(z,m))
                    h = s-z*w
                    total += w*h*(hi if h>0 else lo)
                s += m*w
            return F(total,m*LOG)

        def certify(l,h,depth):
            nonlocal count,bound
            a,c = l,l+h
            if a>0:
                error = Q*Q*h*h/(8*a)
                top = max(value(a),value(c))+error
            else:
                logbound = (n-1).bit_length()+depth
                top = value(a)+Q*Q*h*(1+logbound)
            if top<limit:
                bound=max(bound,top)
                count+=1
                return
            assert depth<48,(i,a,c,float(top/limit))
            certify(l,h/2,depth+1)
            certify(l+h/2,h/2,depth+1)

        if all(v>=0 for v in accumulate(w-b for w in reversed(q[:i]))):
            bound=max(bound,value(F(0)),value(F(1)))
            assert bound<limit
            count+=1
        else:
            certify(F(0),F(1),0)
    return bound/limit,count


def check(r,q):
    assert isinstance(r,F) and r>1 and min(q)>0
    mass = F(sum(q),SCALE*len(q))
    row = F(max(q),SCALE)/r
    window = max_window(q,r)
    assert row<2 and window<1
    risk_bound,pieces = risk(q,r)
    assert risk_bound<1
    print(str(r),len(q),*[f'{float(v):.11f}' for v in [mass,row,2*window,risk_bound]],pieces,flush=True)
    return mass


def run():
    # Machin's identity, with alternating sums of opposite parity.
    def atan(b,k):
        return sum(F((-1)**i,(2*i+1)*b**(2*i+1)) for i in range(k))
    assert 16*atan(5,8)-4*atan(239,9)>PI
    data = Path(__file__).with_name('windows.txt').read_text().splitlines()
    goal = {F(2):F('1.5151'), F('2.16'):F('1.5769'), F('2.2'):F('1.5913'), F('3.44'):F(2)}
    print('Ratio, strips, mass, row, doubled window, relative risk bound, pieces')
    for line in data:
        r,*q=line.split()
        r=F(r)
        m=check(r,list(map(int,q)))
        assert m>goal.pop(r)
        assert r==F('3.44') or m<2
    assert not goal
    def cubic(x):
        return 401*x**3-1744*x*x+2240*x-768
    assert cubic(0)<0<cubic(1) and cubic(F('1.5769'))<0<cubic(3)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
