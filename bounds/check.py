"""Finite checks for the checkerboard bounds. Python 3, standard library only."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import floor

if not __debug__:
    raise RuntimeError('Run without -O so all assertions are checked.')


class Interval:
    """Closed intervals with rational endpoints. No floating point arithmetic."""
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = Q(hi) if hi is not None else self.lo
        assert self.lo <= self.hi

    def widen(self):
        # Bound denominators before repeated summation.
        scale = 10**55
        return Interval(Q(floor(scale*self.lo), scale),
                        Q(-floor(-scale*self.hi), scale))

    def __add__(self, other):
        y = box(other)
        return Interval(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        y = box(other)
        z = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return Interval(min(z), max(z))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = box(other)
        assert y.lo*y.hi > 0
        return self * Interval(1/y.hi, 1/y.lo)

    def __rtruediv__(self, other):
        return box(other) / self

    def below(self, other):
        return self.hi < box(other).lo

    def bounds(self, a, b):
        assert Q(a) < self.lo <= self.hi < Q(b)

    def intpart(self):
        assert floor(self.lo) == floor(self.hi)
        return floor(self.lo)


def box(x):
    return x if isinstance(x, Interval) else Interval(x)


def polynomial(x):
    return ((401*x - 1744)*x + 2240)*x - 768


# The middle root is bracketed. There are also roots in (0,1) and (2,3).
lo, hi = Q(3,2), Q(8,5)
for _ in range(430):
    mid = (lo+hi)/2
    if polynomial(mid) > 0:
        lo = mid
    else:
        hi = mid
alpha = Interval(lo,hi)
assert polynomial(0) < 0 < polynomial(1)
assert polynomial(2) < 0 < polynomial(3)
assert polynomial(alpha.lo) > 0 > polynomial(alpha.hi)
p = 1-alpha/2
p.bounds('.2115883', '.2115884')
# Prellberg, arXiv:2605.09215v2, equations (1)-(6).
c = (187*p*p*p - 211*p*p + 61*p - 5)/(2*(71*p*p - 66*p + 11))
d = 1+p-c
e, f, g = (2*c+3*p-1)/4, (-2*c+5*p+1)/4, (1-3*p+2*c)/2
assert p.below(c) and c.below(d) and d.below(1)
assert 0 < e.lo and e.below(f) and f.below(g) and g.below(1)
C = -c*c + (c-d)*(e+f)/2 + d*d - 2*d - g*g + 2*p*p + 1
D = -c-d-2*g+4*p
E = -2*c*c + c*(e+f) - (e*f+e+f+g*g)/2 + 2*p*p
H = -2*c-g+4*p-1
K, r = (H-D)/(C*H-D*E), (C-E)/(C*H-D*E)
ell = -K*(e+f)/2-r
s0 = -K*g*g/2-r*g
j = -2*K*p-2*r
K.bounds('1.2556', '1.2557')
j.bounds('1.4664', '1.4665')
for jump in (ell+2*K*c+2*r, 2*K*(1-d)-ell, K*(f-e)/2, -K*g-r):
    assert jump.lo > 0
L = 4*(c-p)
assert (K*L/3).below('.554') and (40*K.hi)**2 < 3*(9*Q('3.23'))**2
assert Q('.554')+Q('3.23')/128 < Q('.5794') < 5*(8-5*alpha.hi)
assert j.lo/2 * (1-Q('.5794')/128)**2 > Q('.5794')
assert (c-p).lo > Q('.33')
assert j.lo*(1-Q('.5794')/256)-K.hi/128 > Q('1.44')
print('Coefficient, curvature, jump and rounding inequalities passed.')


def left(t, cut):
    if t < cut.lo:
        return True
    assert t > cut.hi
    return False


p, c, d, e, f, g, K, r, ell, s0 = (
    v.widen() for v in (p, c, d, e, f, g, K, r, ell, s0))


def A1(t):
    return -K*(t*t-p*p)-2*r*(t-p)


Ac = A1(c)
Ad = Ac+ell*(d-c)


@lru_cache(None)
def A(t):
    if left(t, p):
        return box(0)
    if left(t, c):
        return A1(t)
    if left(t, d):
        return Ac+ell*(t-c)
    return Ad+K*((1-d)*(1-d)-(1-t)*(1-t))


@lru_cache(None)
def B(t):
    if left(t, e):
        return K*t*t/2+r*t+s0
    if left(t, f):
        return -ell*t + s0-K*e*f/2
    if left(t, g):
        return K*t*t/2+r*t+s0
    return box(0)


def costs(n):
    axes = 4*sum(B(1-Q(abs(2*i+1-n), n)) for i in range(n))
    diag = [2*sum(A(1-Q(abs(k), n)) for k in range(1-n, n) if k % 2 == b)
            for b in (0, 1)]
    return [axes+diag[b]+diag[(b+n-1) % 2] for b in (0, 1)]


for n in [*range(2, 128), 397]:
    limit = (alpha*n).intpart() + 1
    W = costs(n)
    if n == 5:
        assert all(w.below(9) for w in W)
        pts = [(0,1),(0,3),(1,0),(1,4),(3,0),(3,4),(4,1),(4,3)]
        assert len(set(pts)) == 8 and all(0 <= x < n and 0 <= y < n and (x+y)%2
                                         for x,y in pts)
        for (x,y),(u,v),(a,b) in combinations(pts, 3):
            assert (u-x)*(b-y) != (v-y)*(a-x)
    else:
        assert all(w.below(limit) for w in W)
    if n == 397:
        assert limit == 626 and all((n*(w-n*alpha)).below('.372') for w in W)
        assert n*(626-n*alpha.hi) > Q('.441')
print('Direct covers for both colors at n=2,...,127 and n=397 passed. D(5)=8.')


def convergents(x):
    a0, a1, b0, b1 = 0, 1, 1, 0
    while True:
        t = x.intpart()
        a0, a1, b0, b1 = a1, a0+t*a1, b1, b0+t*b1
        yield a1, b1
        x = 1/(x-t)


N = 10**43
possible = []
for k, (a, b) in enumerate(convergents(alpha/2)):
    if b >= N:
        print("checked",k)
        break
    if b % 2 == 0:
        continue
    excess = b*(2*a-b*alpha)
    if excess.hi < 0 or excess.lo >= Q('.5794'):
        continue
    excess.bounds('0', '.5794')
    jmult = 1
    while jmult*b < N and jmult**2*excess.lo < Q('.5794'):
        assert jmult**2*excess.hi < Q('.5794')
        possible.append((jmult*a,jmult*b))
        jmult += 2
print('Candidates:', possible)

# Arithmetic in the parity-restricted wavefront construction.
M = [[0,27,28,23,22,19], [27,31,14,12,12,21], [28,14,5,8,10,15],
     [23,12,8,7,8,12], [22,12,10,8,7,10], [19,21,15,12,10,9]]
assert [list(col) for col in zip(*M)] == M
assert max(map(max,M)) == 31 and sum(map(sum,M)) == 541
assert max(map(sum,M)) == 119
cells = [(i,j,M[i][j]) for i in range(6) for j in range(6)]
assert max(sum(z for i,j,z in cells if i-j==k) for k in range(-5,6)) == 67
profile = [sum(z for i,j,z in cells if i+j+1==k) for k in range(13)]
assert profile == [0,0,54,87,74,73,78,69,46,31,20,9,0]
scale, cap, eps = Q('1.416'), Q('84.7'), Q('0.0001')
for upper in (Q(119,120), Q(67,60), cap/60, Q(31,40), Q(31,30)):
    assert scale*upper < 2-eps
assert Q(12678736196647,3865470566400) < Q('3.28')
assert 3*scale**2*Q('3.28')/(2*Q('3.14159')**2) < 1-2*eps
loss = (87-cap)**2/2*(Q(1,33)+Q(1,13))
assert loss == Q(12167,42900)
assert scale*(541-loss)/720 == Q(1368607247,1287000000) > Q('1.0634')
print('Wavefront arithmetic passed. The two cited preprints remain inputs.')

from extra import certify
assert k == 87 and len(possible) == 8
assert possible[:2] == [(1,1), (313,397)]
for a,b in possible[2:]:
    certify(a,b,[t.lo for t in (c,d,e,f,g)])

# Compare with the values quoted on page 1. This checks only the pattern,
# not the proofs of the individual board sizes.
data = dict(enumerate([8,10,12,14,15,16,18,20,21,23,24,26,27,29,30,32,33,35,36,38,40],6))
data[31] = 48
assert all((n*alpha).intpart()-m in (0,1) for n,m in data.items())
print('Comparison with the reported values passed. All finite checks passed.')
