"""Small checks for two disjoint shortest 21-cycles."""
from collections import Counter
from itertools import chain, combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'odd28'))
from dense import patterns, equation, reduce_row

if not __debug__:
    raise RuntimeError("Enable assertions")


def extra_edge():
    # Reuse the induced K(3,3) test, allowing an optional edge 6--7.
    ranks = Counter()
    for case in patterns():
        basis = []
        for edge in case:
            row = reduce_row(equation(*edge), basis)
            if any(row):
                basis.append((next(i for i, v in enumerate(row) if v), row))
        edges = {(i, j) for i, j, m in case}
        forced = any(not any(reduce_row(equation(i, j, m), basis))
                     for i, j in combinations(range(8), 2)
                     if (i, j) not in edges and (i, j) != (6, 7)
                     for m in range(4))
        assert forced
        ranks[len(basis)] += 1
    assert ranks == {12: 108, 13: 468}
    print('Extra endpoint edge allowed, counts by rank', sorted(ranks.items()))


def subsets(v):
    return chain.from_iterable(combinations(v, k) for k in range(len(v)+1))


def count_full(P, Q, c, d):
    C, D = Counter(c), Counter(d)
    for p in P:
        C[p+1] += 1
        D[p-1] += 1
    for q in Q:
        C[q-1] += 1
        D[q+1] += 1
    full = int(len(c)+len(d) == 4)
    for j in set(C) | set(D):
        if max(C[j], D[j]) > 2:
            return -1
        rung = int(max(C[j], D[j]) <= 1)
        full += int(C[j]+rung == 2) + int(D[j]+rung == 2)
    return full


def check():
    for c, d in [((0, 2), (1, 3)), ((0, 2), (3,)), ((0,), (1, 3))]:
        scores = []
        for P in subsets(range(4)):
            if not P:
                continue
            for Q in subsets(range(-1, 5)):
                if Q and len(c)+len(d) < 4:
                    continue
                if any(abs(p-q)>1 for p in P for q in Q):
                    continue
                scores.append(count_full(P, Q, c, d))
        print('Neighbors on C and D', c, d, 'cases', len(scores),
              'upper bound on full sites', max(scores))
        assert max(scores) < 11


if __name__ == '__main__':
    check()
    extra_edge()
