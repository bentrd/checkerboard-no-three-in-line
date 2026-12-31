"""K(3,3) with two extra nonadjacent degree-two endpoints is impossible.

The graph contains every pair of sites sharing a row, column or principal
diagonal. Its vertices are distinct, and the same direction cannot occur
twice at a vertex. There are no board size or integrality assumptions.
"""
from collections import Counter
from itertools import combinations, permutations, product

NORMALS = [(1, 0), (0, 1), (1, 1), (1, -1)]
ROWS = list(permutations(range(4), 3))


def patterns():
    # Core parts 0,1,2 and 3,4,5. Add vertices 6 and 7 respectively.
    # Sort the columns by row 0, then the last two rows by column 0.
    for a in combinations(range(4), 3):
        for b in ROWS:
            if any(i == j for i, j in zip(a, b)):
                continue
            for c in ROWS:
                if b[0] > c[0] or any(k in (i, j) for i, j, k in zip(a, b, c)):
                    continue
                M = (a, b, c)
                P = [6-sum(t) for t in M]
                Q = [6-sum(t) for t in zip(*M)]
                core = [(i, 3+j, M[i][j]) for i in range(3) for j in range(3)]
                for p, q in product(combinations(range(3), 2), repeat=2):
                    if P[p[0]] == P[p[1]] or Q[q[0]] == Q[q[1]]:
                        continue
                    yield core + [(i, 7, P[i]) for i in p] + [(3+j, 6, Q[j]) for j in q]


def equation(i, j, m):
    row = [0]*16
    u, v = NORMALS[m]
    row[2*i:2*i+2] = u, v
    row[2*j:2*j+2] = -u, -v
    return row


def reduce_row(row, basis):
    for k, pivot in basis:
        if row[k]:
            row = [pivot[k]*x-row[k]*y for x, y in zip(row, pivot)]
    return row


def check():
    ranks = Counter()
    for case in patterns():
        basis = []
        for edge in case:
            row = reduce_row(equation(*edge), basis)
            if any(row):
                basis.append((next(i for i, v in enumerate(row) if v), row))
        edges = {(i, j) for i, j, m in case}
        forced = any(not any(reduce_row(equation(i, j, m), basis))
                     for i, j in combinations(range(8), 2) if (i, j) not in edges
                     for m in range(4))
        if not forced:
            raise RuntimeError(case)
        ranks[len(basis)] += 1
    print("Induced eight-site patterns by rank", sorted(ranks.items()))
    assert ranks == {12: 108, 13: 468}


if __name__ == '__main__':
    check()
