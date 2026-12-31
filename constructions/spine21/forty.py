"""Last 40-site case for odd girth 21. Requires the optional-endpoint test."""

from itertools import combinations
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")


@lru_cache(None)
def attachments():
    # The cyclic order has length 40. At most three antipodal rungs may be absent.
    def dist(a, b):
        return min((a - b) % 40, (b - a) % 40)

    def forces(a, b, t):
        """There is a walk of length <=t, with parity t, after any three losses."""
        d = dist(a, b)
        if d % 2 == t % 2:
            return d <= t
        # The walk crosses a single rung. Count the usable undirected rungs.
        return (
            sum(
                any(dist(a, j) + 1 + dist(j + 20, b) <= t for j in (r, r + 20))
                for r in range(20)
            )
            >= 4
        )

    C = range(40)
    T = [{(i - 1) % 40, (i + 1) % 40, (i + 20) % 40} for i in C]
    # Two neighbors of one outside vertex cannot have an odd walk of length <=17.
    candidates = [{j for j in C if j != i and not forces(i, j, 17)} for i in C]
    triples = []
    for i in C:
        for j in candidates[i]:
            for k in candidates[i] & candidates[j]:
                if i < j < k:
                    triples.append({i, j, k})
                    assert not (candidates[i] & candidates[j] & candidates[k])
    assert len(triples) == 40 and all(t in triples for t in T)

    # Disjoint triples at the ends of a path on three outsiders would
    # permit closing any odd walk of length <=15 by four edges.
    disjoint = [(i, j) for i, j in combinations(C, 2) if T[i].isdisjoint(T[j])]
    for i, j in disjoint:
        assert any(forces(a, b, 15) for a in T[i] for b in T[j])

    # For adjacent outsiders, a closing walk uses three edges instead.
    # All sites in both attachment sets have their full ladder neighborhoods.
    paired = []
    for i, j in disjoint:
        if any(forces(a, b, 16) for a in T[i] for b in T[j]):
            continue
        assert j in T[i] and i in T[j]
        X, Y = T[i] - {j}, T[j] - {i}
        cross = [(a, b) for a in X for b in Y if a in T[b]]
        assert cross
        x, y = cross[0]
        (xx,), (yy,) = X - {x}, Y - {y}
        # 40 and 41 denote the two adjacent outside vertices.
        order = [i, 40, y, j, 41, x, yy, xx]
        assert len(set(order)) == 8
        edges = {(a, b) for a in range(3) for b in range(3, 6)}
        edges.update({(3, 6), (4, 6), (0, 7), (1, 7)})
        nbr = T + [T[i] | {41}, T[j] | {40}]
        for a, b in combinations(range(8), 2):
            if (a, b) == (6, 7):
                continue
            u, v = order[a], order[b]
            assert ((a, b) in edges) == (v in nbr[u] or u in nbr[v])
        paired.append((i, j))
    return len(disjoint), len(paired)


def handle(n, E, b):
    """E is the 42-edge subdivision, b the 18-edge compatibility clique."""
    assert n == 40 and len(E) == 42 and len(b) == 18
    V = range(n)
    graph = [set() for _ in V]
    for i, j in list(E) + list(b):
        assert i in V and j in V and i != j and j not in graph[i]
        graph[i].add(j)
        graph[j].add(i)
    assert all(len(s) == 3 for s in graph)

    # The proposed rungs are the extra edges and two base edges.
    # Recover them by identifying edges lying on two four-cycles.
    def rung(i, j):
        return sum(v in graph[u] for u in graph[i] - {j} for v in graph[j] - {i}) == 2

    rim = [{j for j in graph[i] if not rung(i, j)} for i in V]
    assert all(len(s) == 2 for s in rim)
    order = [0, min(rim[0])]
    while len(order) < 40:
        (j,) = rim[order[-1]] - {order[-2]}
        order.append(j)
    assert set(order) == set(V)
    for k, i in enumerate(order):
        assert graph[i] == {order[(k + d) % 40] for d in (-1, 1, 20)}
    assert all(j not in rim[i] for i, j in b)

    # e outside edges, t attachments, f outside full vertices.
    # At most t distinct ladder vertices can be full.
    assert attachments() == (700, 60)
    possible = []
    for ex in [(), ((0, 1),), ((0, 1), (1, 2))]:
        for a in range(4):
            for c in range(4):
                for d in range(4):
                    hits = (a, c, d)
                    deg = [hits[i] + sum(i in edge for edge in ex) for i in range(3)]
                    if max(deg) > 4:
                        continue
                    if sum(hits) + deg.count(4) >= 11:
                        assert sum(hits) + deg.count(4) == 11
                        possible.append((len(ex), hits))
    assert possible == [(1, (3, 3, 3)), (2, (3, 2, 3))]
    # attachments() rules out the path and forces the forbidden 8-site
    # pattern in the single-edge case. Check that geometric obstruction
    # once via the optional endpoint calculation in double21/check.py.
