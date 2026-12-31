"""Arithmetic for the mixture of prefixes. Use the pinned dm5.dat as input."""
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions for this verifier.")

pi2 = Q(355, 113)**2
root = Q("1.77245")
assert root**2 < Q("3.14159")
D = Q("1.19")*16/(3*root)


def moment(k):
    # Integral of t^k against 6(2-t)/t^4 on [1,4/3].
    def integral(a):
        return (Q(4,3)**(a+1)-1)/(a+1)
    return 12*integral(k-4)-6*integral(k-3)


assert moment(0) == 1 and moment(1) == Q(9,8)
assert moment(-2) == Q(2061,2560)


def verify(label, slope, cost, L, intercept, penalty):
    # The covered mass bound is (cost - gain / C) / (slope - pi2).
    U = (2*pi2/(3*L*D))**2
    gain = pi2*U*moment(-2)/3
    assert 0 < U < 1 and slope > pi2
    B = cost/(slope-pi2)
    K = gain/(slope-pi2)
    assert B < Q(intercept) and K > Q(penalty)
    assert Q(intercept)-Q(penalty) > 1
    print(label)
    print("Maximum prefix parameter", float(U))
    print("Intercept", float(B), "below", intercept)
    print("Subtracted coefficient", float(K), "above", penalty)


def ordinary():
    c = Q("1.867")
    z, E = Q("0.3983753546458099"), Q(1,10**12)
    H, G = Q("0.041374155293"), Q("0.708097118847")
    verify("Ordinary", 12*c**2*(2*z-E), 48*c**2*H+8*c**3*G,
           c*Q("1.171"), "1.86671", "0.0797")


def one_color(path):
    data = path.read_bytes().replace(b'\r\n',b'\n')
    assert sha256(data).hexdigest() == "92a4bc6344045651bc026908f15fe31462e3a17cde3b8bacbd018c07d6b39721"
    head,A,B,*rows = [list(map(int,line.split())) for line in data.splitlines()]
    J,K,N,S = head
    assert (J,K,N,S) == (72,270,186,10**6)
    assert len(A)==len(B)==N+1 and min(A+B)>=0
    assert len(rows)==J and all(len(row)==K+1 and min(row)>=0 for row in rows)
    F = Q(2*sum(sum(a[1:])+sum(a[:-1]) for a in (A,B)),S*N)
    assert F == Q(3625461,15500000)
    Z = Q("2.841300")
    lam = Q("0.67986")
    L = Q("2.8392")
    # Integrate each linear piece to the power 3/2.
    # For v in table units, sqrt(v) is rounded down in units of 1/R.
    R = 10**15
    total = Q(0)
    for i,row in enumerate(rows):
        assert 2*lam**2*(1+Q(J-i,J)**2)*Q(max(row),S) <= L**2
        for x,y in zip(row,row[1:]):
            a,b = sorted((x,y))
            sa,sb = isqrt(a*R*R),isqrt(b*R*R)
            if a==b:
                total += Q(a*(sa+1),R)
            else:
                total += Q(2*(b*b*(sb+1)-a*a*sa),5*R*(b-a))
    G = total/(J*K*10**9)
    assert G < Q("2.669247")
    print("dm5 integration", float(F), float(G))
    verify("One color",24*lam**2*Z,24*lam**2*F+32*lam**3*Q("2.669247"),
           L,"1.359673","0.0512")


if __name__ == "__main__":
    if len(sys.argv)!=2:
        raise SystemExit("Usage: python3 -B check.py PATH/TO/dm5.dat")
    ordinary()
    one_color(Path(sys.argv[1]))
    print("PASS prefix arithmetic")
