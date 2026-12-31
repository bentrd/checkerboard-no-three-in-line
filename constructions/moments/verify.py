"""Exact integer checks for the pair certificate. Python 3.10+ standard library."""
from itertools import combinations
from math import gcd
from pathlib import Path
import lzma

here = Path(__file__).resolve().parent


def read(name="pair.xz"):
    with lzma.open(here / name, "rt") as f:
        m, k, d = map(int, f.readline().split())
        values = list(map(int, f))
    assert (m, k) in [(25, 39), (28, 43)] and d > 0
    points = [(a, b) for a in range(m) for b in range(m) if (a+b)%2 == m%2]
    n = len(points)
    assert n == m*m//2
    ids = {p: j for j, p in enumerate(points)}
    images = [[ids[a, b], ids[b, a], ids[m-1-a, m-1-b], ids[m-1-b, m-1-a]]
              for a, b in points]
    W = [[None]*n for _ in points]
    h = 0
    for i in range(n):
        for j in range(i, n):
            if W[i][j] is not None:
                continue
            for u, v in zip(images[i], images[j]):
                W[u][v] = W[v][u] = values[h]
            h += 1
    assert h == len(values) == (19502 if m == 28 else 12324)

    # Minimal Euclidean correction off the diagonal to make every row exact.
    r = [k*row[i]-sum(row) for i, row in enumerate(W)]
    R = sum(r)
    factor = (n-1)*(n-2)
    Y = [[factor*w + ((n-1)*(r[i]+r[j])-R if i != j else 0)
          for j, w in enumerate(row)] for i, row in enumerate(W)]
    return points, k, d*factor, Y


def positive_definite(Y):
    # Work in the upper triangle only. Rounding down the quotients in
    # a Schur complement adds less than one per entry. Subtract the order
    # of the new matrix on its diagonal to get a Loewner lower bound.
    H = [row.copy() for row in Y]
    n = len(Y)
    for k, pivot in enumerate(H):
        d = pivot[k]
        assert d > 0
        for i in range(k+1, n):
            a = pivot[i]
            row = H[i]
            for j in range(i, n):
                row[j] -= a*pivot[j]//d
            row[i] -= n-k-1


def lines(points):
    # Group unordered pairs by their unique primitive unoriented line.
    all_lines = {}
    for i, (a, b) in enumerate(points):
        for j in range(i):
            c, d = points[j]
            u, v = a-c, b-d
            g = gcd(u, v)
            u, v = u//g, v//g
            all_lines.setdefault((u, v, a*v-b*u), set()).update((i, j))
    return [sorted(l) for l in all_lines.values() if len(l) >= 3]


def pair_tests(k, D, Y):
    x = [row[i] for i, row in enumerate(Y)]
    assert sum(x) == k*D
    for i, row in enumerate(Y):
        assert sum(row) == k*x[i]
        assert 0 < 2*x[i] < D
        if k == 43:
            assert 1000*x[i] < 256*D
        for j, w in enumerate(row):
            assert Y[j][i] == w
            if j != i:
                assert 0 < w < x[i]
                if k != 43:
                    continue
                assert 0 < 3*w < x[i]
                if 5*min(x[i], x[j]) >= D:
                    assert 100*w > D
    return x


def capacity_tests(D, x, Y, sets):
    n = len(x)
    N = len(sets)
    assert (n,N) in [(392,6517), (312,4086)]
    z = [sum(x[i] for i in L) for L in sets]
    assert max(z) < 2*D
    order = sorted(range(N), key=lambda h: -z[h])
    checks = 0
    for a, h in enumerate(order):
        L = sets[h]
        t = [sum(row[j] for j in L) for row in Y]
        for i, s in enumerate(t):
            assert 0 <= s <= 2*x[i]
            assert 0 <= z[h]-s <= 2*(D-x[i])
        assert sum(t[i]-x[i] for i in L) >= 2*(z[h]-D)
        if n == 312:
            continue
        for g in order[a+1:]:
            needed = 2*(z[h]+z[g])-4*D
            if needed <= 0:
                break
            assert sum(t[i] for i in sets[g]) >= needed
            checks += 1
    print(N, "lines.")
    if n == 312:
        print("No products of distinct line slacks required for the side-25 test.")
    else:
        assert checks == 465103
        print(checks, "nontrivial products of distinct line slacks.")


def separation(points, D, Y):
    A = [240,198,160,126,96,70,48,30,16,6,0,0,0,0]
    P = [0,0,0,68,128,180,224,260,294,328,360,384,400,408]
    Q = [0,0,0,64,120,168,208,240,274,310,338,358,370,374]
    A, P, Q = A + A[::-1], P + P[::-1], Q + Q[-2::-1]
    assert all(A[x]+A[y]+P[(x+y)//2]+Q[13+(x-y)//2] >= 694 for x,y in points)
    assert 4*sum(A)+2*sum(P)+2*sum(Q)-43*694 == 762 < 2*P[13]
    line = [i for i,(x,y) in enumerate(points) if x+y == 26]
    empty = D - sum(Y[i][i] for i in line) + sum(Y[i][j] for i,j in combinations(line,2))
    assert (empty, D) == (762490092, 152490000000000)
    print("The line x+y=26 must be occupied, yet its empty probability is", empty, "/", D)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    for name in ("side25.xz", "pair.xz"):
        audit(name)


def audit(name):
    points, k, D, Y = read(name)
    x = pair_tests(k, D, Y)
    if k == 39:
        # The stronger side-28 test really does fail on this table.
        L = [i for i,(a,b) in enumerate(points) if b-a == 15]
        H = [i for i,(a,b) in enumerate(points) if b-a == 19]
        product = 4*D - 2*sum(x[i] for i in L+H) + sum(Y[i][j] for i in L for j in H)
        assert (product, D) == (-626105090094148, 37599900001542560)
    print("Mass", k, "with common denominator", D)
    positive_definite(Y)
    print("Positive definiteness confirmed.")
    capacity_tests(D, x, Y, lines(points))
    if k == 43:
        separation(points, D, Y)
    print("Pair certificate verified.")


if __name__ == "__main__":
    main()
