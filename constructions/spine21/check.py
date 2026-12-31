from itertools import combinations, permutations, product
from collections import Counter
import forty

if not __debug__:
    raise RuntimeError("Enable assertions")
import numpy as np

dyads = list(combinations(range(4), 2))


def subdivisions():
    perms = [
        [dyads.index(tuple(sorted((P[i], P[j])))) for i, j in dyads]
        for P in permutations(range(4))
    ]
    for a in range(1, 23):
        for b in range(a, 23):
            for c in range(b, 23):
                for K in product(range(4), repeat=4):
                    if sum(K) > 3:
                        continue
                    d, e, f = (
                        21 + 2 * K[0] - a - b,
                        21 + 2 * K[1] - a - c,
                        21 + 2 * K[2] - b - c,
                    )
                    if min(d, e, f) < a or d + e + f != 21 + 2 * K[3]:
                        continue
                    V = (a, b, c, d, e, f)
                    if all(V <= tuple(V[i] for i in p) for p in perms):
                        yield V


def make(V):
    n = sum(V) - 2
    t = 4
    edges = []
    for (a, b), l in zip(dyads, V):
        for _ in range(l - 1):
            edges.append((a, t))
            a = t
            t += 1
        edges.append((a, b))
    assert n == t
    return n, edges


def dist(n, edges):
    """Shortest walks of both parities, using the bipartite double cover."""
    D = np.full((2 * n, 2 * n), 100, dtype=np.int16)
    np.fill_diagonal(D, 0)
    for i, j in edges:
        D[i, j + n] = D[j, i + n] = D[i + n, j] = D[j + n, i] = 1
    for k in range(2 * n):
        np.minimum(D, D[:, k, None] + D[None, k, :], out=D)
    return D


def more(n, D):
    return [
        (i, j)
        for i, j in combinations(range(n), 2)
        if D[i, j] >= 20 and D[i, j + n] > 1
    ]


def reduces(n, E, extra):
    """Certify a smaller odd K4 by deleting paths and suppressing degree-two vertices."""
    a = [{} for _ in range(n)]
    for i, j in E + extra:
        a[i][j] = a[j][i] = 1

    def test(A):
        if sum(bool(v) for v in A) >= n:
            return False
        while True:
            vertex = next((x for x, v in enumerate(A) if len(v) == 2), None)
            if vertex == None:
                break
            x, y = A[vertex]
            if x in A[y]:
                return False
            A[x][y] = A[y][x] = A[x].pop(vertex) + A[y].pop(vertex)
            A[vertex] = {}
        br = [i for i, v in enumerate(A) if len(v) > 0]
        return (
            len(br) == 4
            and all(len(A[i]) == 3 for i in br)
            and all(
                (A[i][j] + A[j][k] + A[k][i]) % 2 for i, j, k in combinations(br, 3)
            )
        )

    def solve(A, depth=0, less=False):
        if depth == len(extra):
            return less and test(A)
        for i, q in enumerate(A):
            if len(q) < 3:
                continue
            for j in q:
                path = [i, j]
                while len(A[path[-1]]) == 2:
                    path.append(next(x for x in A[path[-1]] if x != path[-2]))
                if path[-1] < i or (
                    len(path) == 2 and not less and depth + 1 == len(extra)
                ):
                    continue
                B = [s.copy() for s in A]
                for x, y in zip(path, path[1:]):
                    del B[x][y], B[y][x]
                if solve(B, depth + 1, less or len(path) >= 3):
                    return True
        return False

    return solve(a)


def maps(n, E):
    adj = [set() for _ in range(n)]
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    mask = (1 << 21) - 1

    def rec(D, queue):
        while queue:
            u = queue.pop()
            t = D[u]
            v = ((t << 1) | (t >> 1) | (t << 20) | (t >> 20)) & mask
            for j in adj[u]:
                r = D[j] & v
                if not r:
                    return False
                if r != D[j]:
                    D[j] = r
                    queue.append(j)
        choices = [(x.bit_count(), i) for i, x in enumerate(D) if x & (x - 1)]
        if not choices:
            return D
        k, i = min(choices)
        t = D[i]
        while t:
            x = t & (-t)
            t -= x
            r = D.copy()
            r[i] = x
            res = rec(r, [i])
            if res:
                return res
        return False

    D = [mask] * n
    D[0] = 1
    D[next(iter(adj[0]))] = 2
    result = rec(D, [0, *adj[0]])
    if result:
        assert all(t.bit_count() == 1 for t in result)
        assert all(
            (result[i].bit_length() - result[j].bit_length()) % 21 in (1, 20)
            for i, j in E
        )
    return result


def addz(E, b):
    n = 42
    H = dist(n, E)

    def sel(T, cands):
        yield T
        if len(T) >= 4:
            return
        for i, t in enumerate(cands):
            yield from sel(T + [t], [s for s in cands[i + 1 :] if H[t, n + s] >= 19])

    counts = Counter()
    core = maps(n, E + b)
    for T in sel([], list(range(n))):
        if len(b) + len(T) < 25:
            continue
        if core and all(
            min(
                (core[i].bit_length() - core[j].bit_length()) % 21,
                (core[j].bit_length() - core[i].bit_length()) % 21,
            )
            in (0, 2)
            for i in T
            for j in T
        ):
            counts["easy"] += 1
            continue
        E1 = E + [(i, n) for i in T]
        D = dist(n + 1, E1)
        valid = [(i, j) for i, j in b if D[i, j] >= 20]
        if len(valid) + len(T) < 25:
            counts["few"] += 1
            continue
        if maps(n + 1, E1 + valid):
            counts["maps"] += 1
            continue
        counts["degree test"] += 1
        deg = Counter(v for h in E1 + valid for v in h)
        if sum(d >= 4 for d in deg.values()) < 11:
            counts["under"] += 1
            continue
        limit = len(valid) + len(E1) - 69
        assert limit <= 2
        for k in range(limit + 1):
            for cut in combinations(valid, k):
                de = deg.copy()
                de.subtract(v for h in cut for v in h)
                if max(de.values()) > 4 or sum(d >= 4 for d in de.values()) < 11:
                    continue
                V = E1 + [e for e in valid if e not in cut]

                assert maps(43, V), V
                counts["mapped after cutting"] += 1
    return counts


def adj(D, n, h, k):
    x, y = h
    u, v = k
    return all(
        D[x, z] + D[y, w + n] >= 19 and D[x, z + n] + D[y, w] >= 19
        for z, w in ((u, v), (v, u))
    )


def check(V):
    n, E = make(V)
    D = dist(n, E)
    q = 3 * n - 105
    totals[n] += 1
    F = more(n, D)
    if len(F) < q:
        return
    initial[n] += 1
    F = [e for e in F if not reduces(n, E, [e])]
    if len(F) < q:
        return
    simple[n] += 1
    G = {h: set(k for k in F if k != h and adj(D, n, h, k)) for h in F}
    if V == (1, 1, 19, 21, 1, 1):
        for pair in specials:
            x, y = pair
            assert x in G and y in G and reduces(n, E, [x, y])
            G[x].discard(y)
            G[y].discard(x)

    # Enumerate maximal cliques by Bron-Kerbosch with a pivot.
    def bk(R, P, X):
        if not P and not X:
            yield R
            return
        t = max(P | X, key=lambda u: len(P & G[u]))
        for h in P - G[t]:
            yield from bk(R + [h], P & G[h], X & G[h])
            P.remove(h)
            X.add(h)

    for b in bk([], set(F), set()):
        if len(b) < q:
            continue
        counts[n, len(b)] += 1
        if n == 40:
            forty.handle(n, E, b)
        else:
            assert n == 42
            detail.update(addz(E, b))


specials = [
    ((0, 23), (3, 23)),
    ((0, 23), (4, 41)),
    ((0, 23), (21, 22)),
    ((0, 40), (4, 22)),
    ((0, 40), (21, 41)),
    ((0, 40), (3, 40)),
]
totals = Counter()
initial = Counter()
simple = Counter()
counts = Counter()
detail = Counter()
for V in subdivisions():
    check(V)
for name, counter in [
    ("All", totals),
    ("Enough chords", initial),
    ("After shortening", simple),
    ("Cliques", counts),
    ("Attachments", detail),
]:
    print(name, sorted(counter.items()))
