"""Finite extension bound and deterministic conic witness, Python 3.10+.

Examples:
    python3 seeded.py 27 28 --seed 0 6
    python3 seeded.py 28 28 --seed 0 6 --seed 0 10 --prime 17
    python3 seeded.py 6 6 --colour 1 --fraction
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import ceil, gcd, isqrt


def odd_prime(p):
    return p >= 3 and p % 2 == 1 and all(p % d for d in range(3, isqrt(p) + 1, 2))


def validate(M, N, colour, points):
    if len(set(points)) != len(points):
        raise ValueError("Repeated point")
    for x, y in points:
        if not (type(x) is int and type(y) is int and 0 <= x < M and 0 <= y < N
                and (x + y) % 2 == colour):
            raise ValueError(f"Invalid point {(x, y)}")
    for (x, y), (a, b), (c, d) in combinations(points, 3):
        if (a - x)*(d - y) == (b - y)*(c - x):
            raise ValueError(f"Collinear triple {(x, y), (a, b), (c, d)}")


def direction(seed, point):
    dx, dy = point[0] - seed[0], point[1] - seed[1]
    g = gcd(dx, dy)
    if dx < 0 or (dx == 0 and dy < 0):
        g = -g
    return dx // g, dy // g


def graph(M, N, colour, seeds):
    """For each eligible vertex, list its incident seed lines."""
    forbidden = {s: {direction(s, t) for t in seeds if t != s} for s in seeds}
    lines = {}
    for x in range(M):
        for y in range((colour - x) % 2, N, 2):
            v = x, y
            if v in forbidden:
                continue
            keys = [(s, direction(s, v)) for s in seeds]
            if all(d not in forbidden[s] for s, d in keys):
                lines[v] = frozenset(keys)
    return lines


def conditional_numerators(lines, p):
    """Expected degree given occurrence, multiplied by (p-1)^2."""
    groups = defaultdict(list)
    for vertex, keys in lines.items():
        for key in keys:
            groups[key].append(vertex)
    total = dict.fromkeys(lines, 0)
    # Different seed lines cannot contain the same edge of this graph.
    for group in groups.values():
        if len(group) < 2:
            continue
        uv = [((x+y) % p, (x-y) % p) for x, y in group]
        left, right, both = Counter(u for u, v in uv), Counter(v for u, v in uv), Counter(uv)
        for point, (u, v) in zip(group, uv):
            same = both[u, v]
            different = len(group) - left[u] - right[v] + same
            total[point] += (same - 1)*(p-1)**2 + different*(p-2)
    return total


def expected_lower(lines, p):
    """Exact lower bound on mean independent set size before adding seeds."""
    D = (p-1)**2
    total = Fraction(0)
    for num, count in Counter(conditional_numerators(lines, p).values()).items():
        q, r = divmod(num, D)
        # Interpolate 1/(q+1), 1/(q+2) with weights 1-r/D, r/D.
        total += Fraction(count * (D*(q+2) - r), D*(q+1)*(q+2))
    return total * Fraction(p-1, p*p)


def greedy(vertices, lines):
    chosen = []
    while vertices:
        sizes = Counter(h for v in vertices for h in lines[v])
        # Every adjacent pair belongs to exactly one common line.
        v = min(vertices, key=lambda x: (sum(sizes[h]-1 for h in lines[x]), x))
        chosen.append(v)
        vertices = [w for w in vertices if w != v and lines[v].isdisjoint(lines[w])]
    return chosen


def conic_witness(lines, p, need):
    if need == 0:
        return (0, 0, 1), []
    for a in range(p):
        for b in range(p):
            buckets = defaultdict(list)
            for x, y in lines:
                k = ((x+a)**2 - (y+b)**2) % p
                if k:
                    buckets[k].append((x, y))
            for k, vertices in sorted(buckets.items()):
                if len(vertices) >= need:
                    chosen = greedy(vertices, lines)
                    if len(chosen) >= need:
                        return (a, b, k), chosen
    raise RuntimeError("No conic attained the proved bound")


def solve(M, N, seeds=(), colour=None, p=None, fraction=False):
    """Return a JSON-ready result. Seeds and output use zero-based coordinates."""
    if type(M) is not int or type(N) is not int or min(M, N) < 1:
        raise ValueError("Positive integer dimensions required")
    seeds = [tuple(s) for s in seeds]
    if colour is None:
        colour = sum(seeds[0]) % 2 if seeds else 0
    if colour not in (0, 1):
        raise ValueError("Colour must be 0 or 1")
    validate(M, N, colour, seeds)
    if p is None:
        p = max(3, (max(M, N) + 1)//2)
        while not odd_prime(p):
            p += 1
    if type(p) is not int or 2*p < max(M, N) or not odd_prime(p):
        raise ValueError("Require an odd prime with 2p >= max(M,N)")
    lines = graph(M, N, colour, seeds)
    mean = expected_lower(lines, p)
    params, extension = conic_witness(lines, p, ceil(mean))
    points = seeds + extension
    validate(M, N, colour, points)
    result = dict(M=M, N=N, colour=colour, prime=p, seeds=len(seeds), eligible=len(lines),
                  bound=len(seeds)+ceil(mean), conic=params, size=len(points), points=points)
    if fraction:
        result["extension_mean_lower"] = str(mean)
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("M", type=int)
    cli.add_argument("N", type=int)
    cli.add_argument("--seed", action="append", nargs=2, type=int, default=[], metavar=("X", "Y"))
    cli.add_argument("--colour", type=int, choices=[0, 1], help="Default from first seed, otherwise 0")
    cli.add_argument("--prime", type=int, help="Default to smallest admissible odd prime")
    cli.add_argument("--fraction", action="store_true", help="Include exact mean extension lower bound")
    args = cli.parse_args()
    try:
        print(json.dumps(solve(args.M, args.N, args.seed, args.colour, args.prime, args.fraction)))
    except ValueError as error:
        cli.error(str(error))
