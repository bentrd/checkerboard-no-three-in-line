"""Verify 42-point placements and individual necessary lines at side 28."""
from itertools import combinations
from pathlib import Path
from math import gcd
import json
import sys

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
folder = Path(__file__).resolve().parent
companion = Path(sys.argv[1]) if len(sys.argv) > 1 else folder.parent


def read(path):
    return json.loads(path.read_text())


def encode(s):
    return frozenset((14*x + y//2) for x, y in s)


def decode(j):
    return j//14, 2*(j % 14)+(j//14) % 2


def orbit(s):
    return {frozenset((27-u, 27-v) if h else (u, v)
                      for x, y in s for u, v in [(y, x) if t else (x, y)])
            for h in range(2) for t in range(2)}


def col(p, q, r):
    return (p[0]-r[0])*(q[1]-r[1]) == (p[1]-r[1])*(q[0]-r[0])


def line(p, q, r):
    assert col(p, q, r)
    x, y = p
    a, b = q[0] - x, q[1] - y
    g = gcd(a, b)
    if a < 0 or a == 0 and b < 0:
        g = -g
    a, b = a//g, b//g
    return a, b, a*y-b*x


def board(s, n=42):
    B = frozenset(tuple(p) for p in s)
    assert len(B) == len(s) == n
    assert all(type(x) is int and type(y) is int and
               0 <= x < 28 and 0 <= y < 28 and (x+y) % 2 == 0 for x, y in B)
    if n == 42:
        assert all(not col(*t) for t in combinations(B, 3))
    return B


def distances(B):
    return tuple(sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in combinations(B, 2)))


raw = read(folder/'boards.json')
assert (raw['side'], raw['colour'], raw['size'], raw['origin']) == (28, 0, 42, 0)
new = [board(row) for row in raw['boards']]
assert len({distances(B) for B in new}) == len(new) > 0
for B in new:
    assert len(orbit(B)) == 4
    for j in set(range(392)) - encode(B):
        assert any(col(decode(j), p, q) for p,q in combinations(B, 2))
print(len(new), "pairwise noncongruent maximal 42-point sets, each with four images.")
assert [sorted(encode(B)) for B in new] == [
    list(map(int, row.split())) for row in (folder/'boards.txt').read_text().splitlines()]

known = set().union(*(orbit(B) for B in new))
paths = [companion/'boards'/'28even.json', companion/'legal42'/'boards.json',
         companion/'halfturn28'/'sets.txt']
if all(f.exists() for f in paths):
    first, solids, half = paths
    old = orbit(board(read(first)['points']))
    for row in read(solids)['boards']:
        old |= orbit(board(row))
    for row in half.read_text().splitlines():
        half_indices = [int(p) for p in row.split()[1:]]
        old.add(board([decode(i) for j in half_indices for i in (j, 391-j)]))
    assert {distances(B) for B in old}.isdisjoint(distances(B) for B in new)
    known |= old
    assert len(known) == 388
    assert len({distances(B) for B in known}) == 160
    assert all(min(a)==0 and max(a)==27 for B in known for a in zip(*B))
    print("Every placement spans both coordinate intervals.")
    print(len(known), "placements per color with the three companion files.")
    print(len({distances(B) for B in known}), "distinct distance multisets in total.")

near = read(folder/'near.json')
essential = set()
for item in near:
    B = board(item['points'], 43)
    bad = [t for t in combinations(B, 3) if col(*t)]
    assert len(bad) == 1 and sorted(bad[0]) == sorted(map(tuple, item['triple']))
    for image in orbit(bad[0]):
        essential.add(line(*image))
    if all(f.exists() for f in paths):
        assert all(B - {p} in known for p in bad[0])
print(len(near), "sets with exactly one collinear triple.")
print("Necessary even-color lines (a,b,c) representing a*y - b*x = c",
      sorted(essential))
