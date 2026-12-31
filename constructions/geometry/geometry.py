"""Necessary geometry from the remaining side-28 diagonal pairs.

Use the outputs of
  python3 -B sieve28/check.py --emit >profiles
  python3 -B sieve28/moments.py --all-prices --records-only --emit >living
from the same release. The search ledgers still require their own full replays.
"""
import argparse
from functools import lru_cache
from pathlib import Path


@lru_cache(None)
def projected(profile, offset):
    w = list(map(int, profile.split()))
    assert len(w) == offset + 1 and sum(w) == 43 and all(0 <= k <= 2 for k in w)
    p = sum((2*i-offset)*k for i,k in enumerate(w))
    q = sum((2*i-offset)**2*k for i,k in enumerate(w))
    return p, 43*q-p*p


def bounds(profiles, living):
    ids = list(map(int, living.read_bytes().split()))
    assert len(set(ids)) == len(ids) and all(0 <= i < 74047 for i in ids)
    keep = set(ids)
    radial, covariance, outer, centers = [], [], set(), set()
    for i, row in enumerate(profiles.read_bytes().splitlines()):
        if i not in keep:
            continue
        _, raw = row.split(maxsplit=1)
        # One digit per count and one space per separator.
        assert raw[55] == 32 and len(raw) == 109
        a, s = projected(raw[:55], 27)
        b, d = projected(raw[56:], 26)
        assert min(s, d) >= 285208
        radial.append(2*(a*a + b*b))
        centers.add((abs(a), abs(b)))
        covariance.append(abs(s-d))
        if abs(s-d) > 37976:
            outer.add(i)
    assert i == 74046 and len(radial) == len(ids)
    lo, hi, r = min(radial), max(radial), max(covariance)
    def dist(t):
        return min(t % 86, -t % 86)**2
    # In 86 times board coordinates, 86 G = (1161+a+b,1161+a-b).
    # Since 1161 = 43 mod 86, grid sites and unit square centers
    # are represented respectively by shifts of 43 and 0.
    lattice = min(dist(43+a+b)+dist(43+a-b) for a,b in centers)
    half = min(dist(a+b)+dist(a-b) for a,b in centers)
    assert lattice >= 244 and half >= 202
    print('Remaining profiles', len(radial))
    print('Minimum squared distances times 86^2 to integer and half-integer lattices',
          lattice, half)
    print('Min and max squared displacement times 86^2', lo, hi)
    print('Max absolute centered cross product times 172', r)
    assert 202 <= lo <= hi <= 17170
    # Population variances on doubled axes times 43^2 are at most U.
    U = 620524
    assert 4*43*46900 <= 13*U
    assert not outer and not ({73960, 3441, 3431} & keep)
    assert r <= 37976
    assert (16*r)**2 < U*(4*285208 + 2*r - U)
    print('Absolute Pearson correlation below 1/16')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profiles', type=Path)
    parser.add_argument('living', type=Path)
    args = parser.parse_args()
    bounds(args.profiles, args.living)
