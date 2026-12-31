"""Verify the fractional saturation certificate, using only integer arithmetic."""
from math import gcd
from collections import defaultdict


class Q:
    """(a + b z)/d, where z = (sqrt(33)-3)/2 satisfies z^2=6-3z."""
    __slots__ = ("a", "b", "d")

    def __init__(self, a, b=0, d=1):
        assert d != 0
        g = gcd(a, b, d) * (1 if d > 0 else -1)
        self.a, self.b, self.d = a // g, b // g, d // g

    def __neg__(self):
        return Q(-self.a, -self.b, self.d)

    def __add__(self, v):
        if isinstance(v, int):
            return Q(self.a + v*self.d, self.b, self.d)
        return Q(self.a*v.d + v.a*self.d, self.b*v.d + v.b*self.d, self.d*v.d)

    def __sub__(self, v):
        return self + (-v)

    def __rsub__(self, v):
        return (-self) + v

    def __mul__(self, v):
        if isinstance(v, int):
            return Q(self.a*v, self.b*v, self.d)
        w = self.b*v.b
        return Q(self.a*v.a + 6*w, self.a*v.b + self.b*v.a - 3*w, self.d*v.d)

    def __truediv__(self, v):
        return self * (v.inverse() if isinstance(v, Q) else Q(1, 0, v))

    def __rtruediv__(self, v):
        return self.inverse() * v

    def inverse(self):
        c = self.a-3*self.b
        return Q(c*self.d, -self.b*self.d, self.a*c-6*self.b*self.b)

    def __eq__(self, v):
        if isinstance(v, int):
            return self.b == 0 and self.a == v*self.d
        return (self.a, self.b, self.d) == (v.a, v.b, v.d)

    def __hash__(self):
        if self.b == 0 and self.d == 1:
            return hash(self.a)
        return hash((self.a, self.b, self.d))

    def __lt__(self, v):
        w = self-v
        u, b = 2*w.a-3*w.b, w.b
        if b == 0:
            return u < 0
        if b > 0:
            return u < 0 and u*u > 33*b*b
        return u < 0 or u*u < 33*b*b

    def __gt__(self, v):
        return (-self) < (-v)

    def __abs__(self):
        return -self if self < 0 else self

    def __bool__(self):
        return bool(self.a or self.b)

    def __repr__(self):
        return f"Q({self.a},{self.b},{self.d})"

    __radd__ = __add__
    __rmul__ = __mul__


w, o, i = Q(0, 1, 3), Q(0), Q(1)

v = dict(C=(1-w, 1+w), F=(o, i), G=(o, w), H=(o, 1+w),
         J=(i, i), K=(i, w), L=(w, i), M=(w, w))
mass = dict(CFH=Q(17,-12,37), CGJ=Q(362,-175,1776), CGM=Q(-5466,4039,1776),
            CHJ=Q(-2,243,1776), CHK=Q(18,-11,48), CJK=Q(18,-11,48),
            FGM=Q(17,-12,37), GHJ=Q(-1214,1277,2368), GHK=Q(10,-7,8),
            GHL=Q(-66,51,64), GHM=Q(18,-13,12), JKM=Q(12,-7,12))


def area2(name):
    (x, y), (a, b), (c, d) = (v[j] for j in name)
    return abs((a-x)*(d-y) - (b-y)*(c-x))


def jumps(name, p, q, folded):
    """Knot, density jump and slope jump for a unit-mass triangle."""
    for r in ([q, -q] if folded else [q]):
        vals = [p*v[j][0]+r*v[j][1] for j in name]
        for j, t in enumerate(vals):
            a, b = t-vals[j-1], t-vals[j-2]
            if a and b:
                dy, ds = o, 2/(a*b)
            else:
                z = 1/(a+b)
                dy, ds = -z, -z*z
            if folded:
                if not t:
                    continue
                if t < 0:
                    t, dy = -t, -dy
            yield t, dy, ds


def events(p, q):
    out = defaultdict(lambda: (o, o))
    for name, m in mass.items():
        for t, dy, ds in jumps(name, p, q, p*q != 0):
            a, b = out[t]
            out[t] = a + m*dy, b + m*ds
    return {t: z for t, z in out.items() if any(z)}


def peak(p, q):
    """Integrate leftwards from above the support. Include both one-sided limits."""
    e = events(p, q)
    prev = max(e)
    y = slope = best = o
    for t in sorted(e, reverse=True):
        y -= (prev-t)*slope
        dy, ds = e[t]
        best = max(best, y, y-dy)
        assert not min(y, y-dy) < 0
        y -= dy
        slope -= ds
        prev = t
    assert not y-prev*slope < 0
    return max(best, y-prev*slope)


def check():
    assert w*w+w == Q(2,0,3)
    assert all(not x < 0 and not i < x and not y < w and not 1+w < y
               and not 2 < x+y for x, y in v.values())
    assert sum(mass.values()) == 1
    assert all(0 < m and 0 < area2(t) for t, m in mass.items())
    H = sum(2*m/area2(t) for t, m in mass.items())
    assert H < Q(507,0,100)
    assert events(1, 0) == {o: (i, o), i: (-i, o)}
    assert events(0, 1) == {w: (i, o), 1+w: (-i, o)}
    assert events(1, 1) == {Q(2): (-i, o)}
    print("Mass, axial and folded diagonal laws verified. H =", H)
    # For larger normals, the three signed projections are each at most H/20.
    tau = Q(39,0,50)
    assert 3*H/20 < tau
    peaks = {(p,q): peak(p,q)/(1+(p+q)%2)
             for p in range(1,20) for q in range(1,20)
             if p != q and gcd(p,q) == 1}
    pair = max(peaks, key=peaks.get)
    assert peaks[pair] < tau and pair == (3,1)
    print(len(peaks), "oblique normals. Maximum normalized density", peaks[pair], "at", pair)
    assert 2*tau+12*H/139 < 2
    print("Line bound verified for M >= 136, L = M+3.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    check()
