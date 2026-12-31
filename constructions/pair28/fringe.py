"""Outer diagonal pairs for a 22-set with at most one central or axial pair."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from prices import SUM, DIF, AXIS, FEE
import prices


def words(n, central, limit):
    order = sorted(range(n), key=lambda j: -abs(2*j-n+1))

    @lru_cache(None)
    def minimum(i, k, c):
        """Least remaining square sum for k sites and c central doubles."""
        if i == n:
            return 0 if k == c == 0 else 10**8
        if c < 0 or k < 0 or k > 2*(n-i):
            return 10**8
        v = 2*order[i]-n+1
        return min(u*v*v + minimum(i+1, k-u, c-(u == 2 and abs(v) <= 21))
                   for u in range(3))

    a = [0]*n

    def generate(i, k, c, m, z, doubles):
        if z+minimum(i, k, c) > limit:
            return
        if i == n:
            if a <= a[::-1]:
                yield m, z, doubles, tuple(a)
            return
        j = order[i]
        v = 2*j-n+1
        for u in range(3):
            a[j] = u
            yield from generate(i+1, k-u, c-(u == 2 and abs(v) <= 21),
                                m+u*v, z+u*v*v, doubles+(u == 2))

    return list(generate(0, 22, central, 0, 0, 0))


def assignments():
    axial = defaultdict(list)
    for v in combinations(range(28), 6):
        w = [2*i-27 for i in v]
        z = sum(x*x for x in w)
        if z <= 2000:
            axial[-sum(w), z, sum(i%2 for i in v)].append(v)
    bysum = defaultdict(list)
    for m, z, o in axial:
        bysum[m].append((z, o))
    diag = margins = 0
    rows = []
    for a, b in [(0, 0), (1, 0), (0, 1)]:
        S = words(28, a, 7238-3564+484*b)
        H = words(27, b, 7238-3542+440*a)
        for u, s, d, x in S:
            for v, t, e, y in H:
                if d+e < 3 or s+t > 7238:
                    continue
                diag += 1
                m, n = u+v, u-v
                Z = 2*(7308-s-t)
                assert Z <= 2000
                for z, o in bysum[m]:
                    for i in axial[m, z, o]:
                        for j in axial.get((n, Z-z, o), []):
                            margins += 1
                            X = tuple(int(k not in i) for k in range(28))
                            Y = tuple(int(k not in j) for k in range(28))
                            q = x+y+X+Y
                            cost = sum(a*b for a, b in zip(SUM+DIF+2*AXIS, q))-22*FEE
                            if cost >= 0:
                                rows.append(' '.join(map(str, (cost,)+q)))
    return diag, margins, rows


def omissions(k, limit):
    """Omit k axial labels with squared cost at most limit."""
    order = sorted(range(28), key=lambda i: abs(2*i-27))

    def visit(i, w, m, z, o):
        if len(w) == k:
            yield w, m, z, o
            return
        for j in range(i, 28):
            h = order[j]
            v = 2*h-27
            if z+v*v > limit:
                return
            yield from visit(j+1, w+(h,), m-v, z+v*v, o+h%2)
    return visit(0, (), 0, 0, 0)


def one_column():
    """Exactly one double in X, no double in Y and no central double."""
    ys = defaultdict(list)
    for j, n, z, o in omissions(6, 1014):
        ys[n, z, o].append(j)
    bysum = defaultdict(list)
    for n, z, o in ys:
        bysum[n].append((z, o))
    xs = defaultdict(list)
    for i, m, z, o in omissions(7, 1063):
        for r in range(28):
            v = 2*r-27
            if z-v*v <= 334 and r not in i:
                xs[m+v, z-v*v, o-r%2].append((i, r))

    S = words(28, 0, 7578-3564)
    H = words(27, 0, 7578-3542)
    # Only half-turn preserves the choice of axis, so try both H signs.
    H.extend([(-v, t, e, y[::-1]) for v, t, e, y in H if y != y[::-1]])
    diag = margins = 0
    rows = []
    for u, s, d, x in S:
        for v, t, e, y in H:
            if d+e < 1 or s+t > 7578:
                continue
            diag += 1
            m, n = u+v, u-v
            Z = 2*(7308-s-t)
            assert Z <= 404
            for z, o in bysum[n]:
                for i, r in xs.get((m, Z-z, o), []):
                    X = tuple((k not in i)+(k == r) for k in range(28))
                    for j in ys[n, z, o]:
                        margins += 1
                        Y = tuple(int(k not in j) for k in range(28))
                        q = x+y+X+Y
                        cost = sum(a*b for a, b in zip(SUM+DIF+2*AXIS, q))-22*FEE
                        if cost >= 0:
                            rows.append(' '.join(map(str, (cost,)+q)))
    return diag, margins, rows


def check_intersections():
    # If two doubled diagonals meet at a chosen point, use the existing
    # deletion28 test at that point with both diagonals on the tested side.
    ledger = Path(prices.__file__).resolve().parent/'deletion28'/'records.txt'
    tested = set()
    for line in ledger.read_text().splitlines():
        site, mask, x, y, *_ = map(int, line.split())
        if mask == 3:
            tested.add((x, y))
    needed = {(x, y) for x in range(14) for y in range(x, 27-x, 2)
              if max(27-x-y, y-x) > 21}
    assert len(needed) == 12 and needed <= tested


def replay():
    check_intersections()
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/'fringe'
        subprocess.run(['g++', '-O3', '-std=c++17', '-march=native', '-DFRINGE',
                        HERE/'pairs.cpp', '-o', exe], check=True)
        tests = [(assignments, (2533, 436, 358), (358, 127781, 2, 233)),
                 (one_column, (1122, 22066, 19801), (19801, 17811114, 35, 25489))]
        for generate, counts, visits in tests:
            diag, margins, rows = generate()
            print('Diagonal pairs, margins and nonnegative budgets', diag, margins, len(rows), flush=True)
            assert (diag, margins, len(rows)) == counts
            result = subprocess.run([exe], input='\n'.join(rows)+'\n',
                                    text=True, stdout=subprocess.PIPE)
            print(result.stdout.strip(), flush=True)
            result.check_returncode()
            assert tuple(map(int, result.stdout.split())) == visits


if __name__ == '__main__':
    replay()
