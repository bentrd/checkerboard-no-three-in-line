"""Optional refinement of the seeded bound using conditional second moments."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import chain
from math import ceil
import seeded


def pairs(n):
    return n*(n-1)//2


def collisions(values):
    return sum(map(pairs, Counter(values).values()))


def moments(lines, p):
    """For each vertex yield counts of incident edges and edge pairs given occurrence.

    Both counts are summed over the (p-1)^2 possible conditional translations.
    """
    lines_to_vertices = defaultdict(list)
    for vertex, keys in lines.items():
        for key in keys:
            lines_to_vertices[key].append(vertex)
    D = (p-1)**2
    for v, keys in lines.items():
        x, y = v
        z = 0
        generic = []
        for a, b in chain.from_iterable(lines_to_vertices[h] for h in keys):
            if (a, b) == v:
                continue
            u, w = (a-x+b-y) % p, (a-x-b+y) % p
            if u and w:
                generic.append((u, w))
            elif not (u or w):
                z += 1
        g = len(generic)
        equal = collisions(generic)
        # Exclude pairs with common u, common w or common slope. Any
        # two of these three coincidences imply all three.
        good = (pairs(g) - collisions(u for u, w in generic)
                - collisions(w for u, w in generic)
                - collisions(u * pow(w, -1, p) % p for u, w in generic)
                + 2*equal)
        first = z*D + g*(p-2)
        second = pairs(z)*D + (z*g + equal)*(p-2) + good
        yield v, first, second


def refined_lower(lines, p, bipartite=True):
    """Lower bound on mean greedy extension size. No conics need to be listed."""
    D = (p-1)**2
    total = Fraction()
    for v, f, b in moments(lines, p):
        r = len(lines[v])
        if bipartite and r == 2:
            # Paths and even cycles give at least half the nonisolated
            # vertices in addition to every isolated vertex.
            total += Fraction(2*D - f + b, 2*D)
        else:
            total += max(Fraction(((2*q+2)*D-f)*(r+1) + 2*b - 2*q*f + q*(q+1)*D,
                                  D*(q+1)*(q+2)*(r+1))
                         for q in range(max(1, r)))
    return total * Fraction(p-1, p*p)


if __name__ == "__main__":
    # First eight entries of boards/28even.json
    A = [(0, 6), (0, 10), (1, 5), (1, 19), (2, 12), (2, 24), (3, 7), (3, 23)]
    print("M  N  seeds  original  quadratic  refined  found")
    for M in (27, 28):
        for r in range(len(A)+1):
            lines = seeded.graph(M, 28, 0, A[:r])
            old = seeded.expected_lower(lines, 17)
            quadratic = refined_lower(lines, 17, False)
            new = refined_lower(lines, 17)
            if not old <= quadratic <= new:
                raise RuntimeError("Unexpected ordering")
            _, extra = seeded.conic_witness(lines, 17, ceil(new))
            seeded.validate(M, 28, 0, A[:r]+extra)
            print(M, 28, r, r+ceil(old), r+ceil(quadratic), r+ceil(new), r+len(extra))
