"""Exclude 39 monochromatic points preserved by an axis reflection.

Coordinates run from -12 to 12. Use profiles.py for the diagonal counts.
Run python3 -B mirror.py from this directory. No external dependencies.
"""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import profiles


def profiles_for_axis(p, diagonals):
    # Reflection forces one point (0,c), then 19 pairs (+/-x,y).
    # All four sides have exactly two points, so we omit five row
    # indices from the 24 different from c, and five positive x slots
    # from [1,1,...,12,12]. Neither omission can affect an outer side.
    by_square = defaultdict(list)
    for xmiss in sorted(set(combinations(sorted(list(range(1,12))*2), 5))):
        by_square[sum(x*x for x in xmiss)].append(xmiss)
    for _, word, other in diagonals:
        if word != other:
            continue
        U = [2*j+p-24 for j, k in enumerate(word) for _ in range(int(k))]
        s = sum(U)
        q = sum(t*t for t in U)
        for c in range(-11, 12):
            if c % 2 != p:
                continue
            for ymiss in combinations([k for k in range(-11,12) if k != c], 5):
                if 2*sum(ymiss) + c != -s:
                    continue
                target = 2600 - (q+c*c)//2 - sum(y*y for y in ymiss)
                for xmiss in by_square[target]:
                    rows = [y for y in range(-12,13) if y != c and y not in ymiss]
                    if sum(x%2 for x in xmiss) + sum((p-y)%2 for y in rows) == 12:
                        yield U, c, rows, xmiss


def exclude(p):
    # A site is either one pair or the axis point. A triple in one
    # row is already excluded, so forbidden triples use distinct sites.
    sites = [(x,y) for x in range(13) for y in range(-12,13) if (x+y)%2 == p]
    n = len(sites)
    bit = [1<<i for i in range(n)]
    forbidden = [[0]*n for _ in sites]
    for i, j, k in combinations(range(n), 3):
        a,b = sites[i]
        c,d = sites[j]
        e,f = sites[k]
        # Collinearity allows any choice of three x signs. Signed terms
        # can sum to zero iff one absolute value equals the other two summed.
        v,w,z = abs(a*(d-f)), abs(c*(f-b)), abs(e*(b-d))
        if v+w+z != 2*max(v,w,z):
            continue
        for r,s,t in ((i,j,k),(i,k,j),(j,k,i)):
            forbidden[r][s] |= bit[t]
            forbidden[s][r] |= bit[t]

    def diagonal(z):
        return 38 + (z+24-p)//2

    labels = [(y+12, x+25, diagonal(y+x), diagonal(y-x)) for x,y in sites]
    masks = [0]*63
    for i,(x,y) in enumerate(sites):
        if x:
            for j in labels[i]:
                masks[j] |= bit[i]

    def dfs(left, chosen):
        nonlocal nodes
        nodes += 1
        if len(chosen) == 20:
            raise RuntimeError([sites[i] for i in chosen])
        best = n
        for j,k in enumerate(need):
            if k:
                options = left & masks[j]
                slack = options.bit_count() - k
                if slack < 0:
                    return
                if slack < best:
                    best, choices = slack, options
        while choices:
            item = choices & -choices
            choices ^= item
            left ^= item
            i = item.bit_length()-1
            rest = left
            for j in labels[i]:
                need[j] -= 1
                if need[j] == 0:
                    rest &= ~masks[j]
            for j in chosen:
                rest &= ~forbidden[i][j]
            dfs(rest, chosen + (i,))
            for j in labels[i]:
                need[j] += 1

    nodes = count = 0
    for U, c, rows, xmiss in profiles_for_axis(p, profiles.build(p)[-1]):
        count += 1
        need = [0]*63
        for y in rows:
            need[12+y] = 1
        for x in range(1,13):
            need[25+x] = 2-xmiss.count(x)
        for z in U:
            need[diagonal(z)] += 1
        need[diagonal(c)] -= 1
        if min(need) < 0:
            continue
        left = sum(bit[i] for i,(x,y) in enumerate(sites)
                   if x and all(need[j] for j in labels[i]))
        dfs(left, (sites.index((0,c)),))
    print(f'Parity {p}: excluded {count} mirror profiles in {nodes} nodes.')


if __name__ == '__main__':
    exclude(0)
    exclude(1)
