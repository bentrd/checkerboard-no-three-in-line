"""Reproduce the moment table and parity calculation in sharp.pdf."""
from itertools import product
from math import isqrt
import sys


def prediction(m):
    """Large-width fractional prediction, also an integer necessary length (M>=2)."""
    if m < 2:
        raise ValueError("use width at least two")
    n = (3*m+isqrt(33*m*m))//6 + 1
    t = 3*n*(n-m)-2*m*m
    return n, t, n + int(t in (1, 3, 9) or (t == 4 and m % 2 == 1))


def S(k):
    return k*(k*k-1)//3


def B(k, z):
    r = (z+2*(k-1)) % 4
    return 4*S(k)+k*min(r, 4-r)**2


def gap(m, n, e):
    a = b = 0
    if (m+n) % 2:
        s = 2-((2*e+m-n+2) % 4)
        if m % 2:
            b = s
        else:
            a = s
    T = S(m)+m*a*a+S(n)+n*b*b
    for d in (0, 1):
        k = (n+1-d)//2 - (m+1-(d ^ e))//2
        T -= B(k, 2*d+1-n-b)
    return 2*T-B(m, 2*e+2-m-n-a-b)-B(m, 2*e+n-m-a+b)


def correction(m, n, e):
    if m % 2 == 0:
        if n % 2 == 0:
            return -8*m
        return -14*m if m % 4 == 0 else 10*m-24*n
    if n % 2 == 0:
        return 4*m-18*n if n % 4 == 0 else -20*m+6*n
    z = 2-m % 4
    if (m-n) % 4 == 0:
        return 10*m-6*n if e == 0 else 10*m-30*n+24*z
    return -14*m-6*n if e == 0 else 34*m-30*n+24*z


def verify():
    # On a fixed pair of residues mod four the distance terms are constant.
    # Both sides have degree at most three in each variable.
    for a, b, e in product(range(4), range(4), range(2)):
        for i, j in product(range(4), repeat=2):
            m, n = 100+4*i+a, 144+4*j+b
            t = 3*n*(n-m)-2*m*m
            assert 3*gap(m, n, e) == 2*m*t+correction(m, n, e)
    print("All 32 polynomial identities verified.")

    # For 1.45 < n/m < 1.47 and m >= 189, 3G/m is affine in
    # n/m and 1/m within each residue case. Test the four corners.
    def bounds(a, b, e, t):
        k = correction(a, b, e)
        x = (correction(a+4, b, e)-k)//4
        y = (correction(a, b+4, e)-k)//4
        c = k-a*x-b*y
        return [100*189*(2*t+x)+189*y*r+100*c*w
                for r, w in product((145, 147), (0, 1))]
    for a, b, e in product(range(4), range(4), range(2)):
        assert max(bounds(a, b, e, -1)) < 0
        assert min(bounds(a, b, e, 18)) > 0
    seeds = []
    for m in range(1, 58):
        for n in range((35*m+23)//24, 101):
            t = 3*n*(n-m)-2*m*m
            if 1 <= t <= 17:
                seeds.append((t, m, n))
                bad = t in (1, 3, 9) or (t == 4 and m % 2 == 1)
                for s, e in product((1, -1), (0, 1)):
                    tests = bounds((s*m)%4, (s*n)%4, e, t)
                    assert (max(tests) < 0 if bad else min(tests) >= 0)
    assert len(seeds) == 14
    print("Descent seeds (t, M, N)", sorted(seeds))
    print("Signs verified on both colors for all M >= 189.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    if len(sys.argv) == 1:
        verify()
    for arg in sys.argv[1:]:
        m = int(arg)
        n, t, lower = prediction(m)
        print(f"M={m}  ceil(rho*M)={n}  T={t}  necessary integer length={lower}")
        if m <= 188:
            print("Fractional thresholds for colors 0 and 1:", lower, lower-int(m == 13))
        else:
            print("Predicted fractional threshold for both colors:", lower)
