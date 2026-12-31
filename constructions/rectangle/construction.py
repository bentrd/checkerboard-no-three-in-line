"""Finite two-per-column construction and necessary condition. Standard library."""
import argparse
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n)+1))


def first_odd_prime(m):
    p = max(3, m | 1)
    while not prime(p):
        p += 2
    return p


def gap(p):
    """Return length h and first residue of a longest run of nonsquares."""
    squares = {i*i % p for i in range((p+1)//2)}
    best = length = 0
    start = None
    for i in range(p):
        length = 0 if i in squares else length+1
        if length > best:
            best, start = length, i+1-length
    return best, start


def construction(m, color=0, p=None):
    """Return height, prime, and 2m points of one prescribed color."""
    if p is None:
        p = first_odd_prime(m)
    if not (p >= m >= 1 and p % 2 and prime(p) and color in (0, 1)):
        raise ValueError('Need an odd prime p >= m >= 1 and color 0 or 1')
    h, a = gap(p)
    b = (-h-a) % p
    points = []
    for x in range(m):
        y = (x*x+b) % p
        if (x+y) % 2 != color:
            y += p
        assert 0 <= y < 2*p-h
        points.extend([(x,y), (x,y+2*p)])
    return 4*p-h, p, points


def moment_slack(m, n):
    """Negative strictly rules out 2m for m <= n."""
    assert 1 <= m <= n
    return 3*(m*n-(m % 2))*(n-m)-2*m*(m*m-1)


def legal(points):
    for i,(x,y) in enumerate(points):
        used = set()
        for u,v in points[i+1:]:
            a,b = u-x,v-y
            d = gcd(a,b)
            if not d:
                return False
            if a < 0 or (a == 0 and b < 0):
                d = -d
            key = a//d,b//d
            if key in used:
                return False
            used.add(key)
    return True


def test():
    for m in range(1,151):
        for e in range(2):
            n, p, points = construction(m,e)
            assert len(points) == 2*m
            assert all(0 <= x < m and 0 <= y < n and (x+y)%2 == e for x,y in points)
            assert legal(points) and moment_slack(m,n) >= 0
        for n in range(m,2*m+1):
            # Six times maximum sum of squared radii minus six times diagonal minimum.
            def top(k):
                return sum(sorted(((2*i+1-k)**2 for i in range(k)),reverse=True)[:m])
            assert moment_slack(m,n) == 3*(top(m)+top(n))-4*m*(m*m-1)
    print('Checked 300 constructions and the axial formula for all m <= n <= 2m, m <= 150.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('m', type=int, nargs='?')
    parser.add_argument('--color', type=int, choices=[0,1], default=0)
    parser.add_argument('--prime', type=int)
    args = parser.parse_args()
    if args.m is None:
        test()
    else:
        n,p,points = construction(args.m, args.color, args.prime)
        print(f'# {args.m} x {n}, prime {p}, color {args.color}, {len(points)} sites')
        for x,y in points:
            print(x,y)
