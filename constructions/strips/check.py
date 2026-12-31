"""Verify the four arms in all directions. Use Python 3.10+ without -O."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

folder = Path(__file__).resolve().parent
last = 629


def scales():
    # Bound t by two rationals. A and h decrease/increase oppositely with t.
    a = Fraction(57609234850545, 10**14)
    b = a + Fraction(1, 10**14)
    def f(t):
        return t**3 + 12*t*t + 24*t - 18
    assert f(a) < 0 < f(b)
    def h(t):
        return (342-438*t-40*t*t)/1203
    def A(t):
        return 1-(411-252*t-34*t*t)/1203
    return (h(b), h(a)), (A(a), A(b))


H, A = scales()


def nearest(n, bounds, parity):
    lo, hi = (n*b/2 for b in bounds)
    q = 2*((lo+1-parity)//2)+parity
    assert q-1 < lo < hi < q+1
    return q


def parameters(n, color):
    # For even n, work first on color 0 and reflect the final pattern if needed.
    q = nearest(n, H, 1)
    L = nearest(n, A, 1-color if n % 2 else 1)
    assert L >= 6*q and L+q//2 <= (n-1)//2
    return q, L


def legal(points):
    for x, y in points:
        slopes = set()
        for u, v in points:
            a, b = u-x, v-y
            if a == b == 0:
                continue
            g = gcd(a, b)
            if a < 0 or (a == 0 and b < 0):
                g = -g
            slopes.add((a//g, b//g))
        if len(slopes) != len(points)-1:
            return False
    return True


def rotate(p):
    return -p[1], p[0]


def orbit(seed, L):
    arm = [(L+x, y) for x, y in seed]
    points = []
    for _ in range(4):
        points.extend(arm)
        arm = list(map(rotate, arm))
    return points


def validate(q, seed):
    assert q > 0 and q % 2 and len(set(seed)) == len(seed) == 2*q
    assert all(abs(x) <= q//2 and abs(x)+abs(y) < 2*q and (x+y)%2
               for x, y in seed)
    assert Counter(x for x, y in seed) == {x: 2 for x in range(-q//2+1, q//2+1)}
    labels = Counter(x+s*y for x, y in seed for s in (-1, 1))
    assert labels == {x: 2 for x in range(1-2*q, 2*q, 2)}
    heights = Counter(abs(y) for x, y in seed)
    assert heights[0] <= 1 and max(heights.values()) <= 2
    assert legal(seed)


def forbidden(q, seed):
    """For L >= 6q, a triple has two members in one arm. Rotate it to the east."""
    bad = set()
    for (x, y), (a, b) in combinations(seed, 2):
        u, v = a-x, b-y
        for p in seed:
            c = (1, 0)
            for _ in range(3):
                c, p = rotate(c), rotate(p)
                # Cross product of (u,v) with the offset from the east site.
                slope = u*c[1] - v*(c[0]-1)
                const = u*(p[1]-y) - v*(p[0]-x)
                if slope == 0:
                    assert const
                elif const % slope == 0:
                    L = -const//slope
                    if L >= 6*q:
                        bad.add(L)
    return bad


def read():
    out = defaultdict(list)
    for line in (folder/'seeds.txt').read_text().splitlines():
        q, *pairs = line.split()
        out[int(q)].append([tuple(map(int, v.split(','))) for v in pairs])
    return out


def place(n, e, seeds):
    q, L = parameters(n, e)
    c = (n-1)//2
    for seed in seeds[q]:
        local = orbit(seed, L)
        if legal(local):
            points = [(c+x, c+y) for x, y in local]
            if n%2 == 0 and e:
                points = [(n-1-x, y) for x, y in points]
            assert len(set(points)) == 8*q
            assert all(0 <= min(x, y) <= max(x, y) < n and (x+y)%2 == e
                       for x, y in points)
            return sorted(points)
    raise AssertionError((n, e, q, L))


def replay(seeds):
    requested = defaultdict(set)
    for n in range(20, last+1):
        for e in range(2):
            q, L = parameters(n, e)
            requested[q].add(L)
    assert set(requested) == set(seeds)
    for q, choices in sorted(seeds.items()):
        for seed in choices:
            validate(q, seed)
        missed = set.intersection(*(forbidden(q, s) for s in choices))
        assert not missed & requested[q]
        start = 1+max(missed, default=6*q-1)
        if q <= 17:
            assert start <= 11*q
        print(f"q={q:2}, {len(choices):2} seeds, all L >= {start}, "
              f"all {len(requested[q])} requested shifts")
    print(f"Verified both colors for n = 20 through {last}.")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int, nargs='?')
    parser.add_argument('color', type=int, nargs='?', choices=(0, 1), default=0)
    parser.add_argument('--points', action='store_true')
    args = parser.parse_args()
    seeds = read()
    if args.n is None:
        replay(seeds)
    elif 20 <= args.n <= last:
        points = place(args.n, args.color, seeds)
        print(f"{len(points)} sites, n={args.n}, color={args.color}")
        if args.points:
            for x, y in points:
                print(x, y)
    else:
        parser.error(f"Choose 20 <= n <= {last}")
