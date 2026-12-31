"""Rigorous interval checks for the rotation obstruction. Python standard library."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError('Assertions must be enabled')

class I:
    def __init__(self,a,b=None):
        self.lo=F(a)
        self.hi=F(b) if b is not None else self.lo
        assert self.lo<=self.hi
    def __add__(self,q):
        q=as_interval(q)
        return I(self.lo+q.lo,self.hi+q.hi)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,q):
        return self+-as_interval(q)
    def __rsub__(self,q):
        return -self+q
    def __mul__(self,q):
        q=as_interval(q)
        products=[x*y for x in [self.lo,self.hi] for y in [q.lo,q.hi]]
        return I(min(products),max(products))
    __rmul__=__mul__
    def __truediv__(self,q):
        q=as_interval(q)
        assert q.lo>0
        return self*I(1/q.hi,1/q.lo)
    def floor(self):
        assert self.lo//1==self.hi//1
        return self.lo//1
    def positive_part(self):
        return I(max(0,self.lo),max(0,self.hi))
    def inside(self,l,h):
        assert F(l)<self.lo<=self.hi<F(h)

def as_interval(a):
    return a if isinstance(a,I) else I(a)

def cubic(t):
    return t**3+12*t*t+24*t-18

low,high=F('0.57609'),F('0.57610')
for _ in range(90):
    m=(low+high)/2
    if cubic(m)<0:
        low=m
    else:
        high=m
assert cubic(low)<0<cubic(high)
t=I(low,high)
p=(411-252*t-34*t*t)/1203
h=(342-438*t-40*t*t)/1203
g=1-p-h
ell=(26976+28050*t+2677*t*t)/55338
c=(1+p)/2-h
B=(c-p)*(2*ell-c-p)
a=h/2
T=2*B+2*h*(ell-p)+((p-ell)*(p-ell)-(g-ell)*(g-ell))/2+h*h/8
alpha=2-2*p
j=1-2*h-ell
b=ell-g
delta=p-h
tau=3*(1-p)-2*(p+h)
alpha.inside('1.57682339687380845','1.57682339687380846')
(T-b*tau).inside('0.66','0.68')
(j*j/(2*T)).inside('0.00376555','0.00376556')
mu=(j*delta*delta-delta*delta*delta/3-a*a*delta/2+2*a*a*a/3)/(2*delta*T)
mu.inside('0.002385012766267','0.002385012766269')
print('Slope, maximum and mean bounds checked')
for n,m,k,margin in [(1139,2,1796,'0.00126'),(1139,4,1796,'0.00626'),
                      (1536,2,2422,'0.00111'),(2623,4,4136,'0.00255')]:
    assert m==2 or n%2==1
    assert (alpha*n).floor()==k and k%m==0
    d=n*alpha-k
    x=(-4*h*n*delta-tau*d)/m
    turns=(x/delta).floor()
    u=x-turns*delta
    G=j*u-u*u/2
    if turns%2:
        G=G-a*a/2+(a*a-u*u).positive_part()
    gap=m*G-T*d-(F(4,3)+8*a)/n
    assert gap.lo>F(margin)
    print(f'n={n}  rotation order {m}  excluded {k}  upper {k-m}  margin > {margin}')
