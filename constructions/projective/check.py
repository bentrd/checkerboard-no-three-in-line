"""Independent determinant checks for the projective-map note."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
import subprocess
import tempfile


def det(p, q, r):
    x, y = p
    u, v = q
    a, b = r
    return (u-x)*(b-y) - (a-x)*(v-y)


def placements(points, k, forms):
    groups = []
    for a, b in forms:
        lines = defaultdict(int)
        for i, (x, y) in enumerate(points):
            lines[a*x+b*y] |= 1 << i
        groups.append(list(lines.values()))
    size = len(points)
    ban = [[0]*size for _ in points]
    for i, j in combinations(range(size), 2):
        ban[i][j] = ban[j][i] = sum(
            1 << w for w, p in enumerate(points)
            if det(points[i], points[j], p) == 0)
    out = []

    def search(mask, used, path):
        left = k - len(path)
        if not left:
            out.append(tuple(points[i] for i in path))
            return
        best = 10000
        for group in groups:
            total = 0
            for line in group:
                available = line & mask
                if not available:
                    continue
                count = available.bit_count()
                quota = min(count, 1 if line & used else 2)
                total += quota
                score = 2*count - 3*quota
                if score < best:
                    best, pool, cap, parent = score, available, quota, group
            if total < left:
                return
            if parent is group:
                other = total - cap
        # The next chosen site is the first selected on this line.
        required = max(1, left-other)
        for _ in range(pool.bit_count()-required+1):
            bit = pool & -pool
            i = bit.bit_length()-1
            pool ^= bit
            mask ^= bit
            new = mask
            for j in path:
                new &= ~ban[i][j]
            search(new, used | bit, path + [i])
        if other >= left:
            search(mask, used, path)

    search((1 << size)-1, 0, [])
    return out


def sites(n, e=0):
    return [(x,y) for x in range(n) for y in range((x+e)%2, n, 2)]


def canonical(S):
    def orient(a, b, flip):
        pts = [(a*x, b*y) if not flip else (a*y, b*x) for x,y in S]
        u = min(x for x,y in pts)
        v = min(y for x,y in pts)
        return tuple(sorted((x-u, y-v) for x,y in pts))
    return min(orient(a,b,f) for a in (-1,1) for b in (-1,1) for f in (0,1))


def norm(a,b,c):
    assert a*b*c
    d = gcd(a,b,c) if a > 0 else -gcd(a,b,c)
    return a//d, b//d, c//d


def bary(A,B,C,P):
    return det(P,B,C), det(A,P,C), det(A,B,P)


def signature(points):
    a,b,c,d,*rest = points
    r,s,t = bary(a,b,c,d)
    return tuple(norm(x*s*t, y*r*t, z*r*s)
                 for x,y,z in (bary(a,b,c,p) for p in rest))


def pencil(S,p):
    x,y = p
    def key(q):
        return Fraction(q[1]-y,q[0]-x) if q[0] != x else Fraction(1000)
    return sorted((q for q in S if p!=q), key=key)


def matches(sets):
    # A line pencil is a projective line. Its order is cyclic up to reversal.
    bases = defaultdict(set)
    for S in sets:
        L = [S[0]] + pencil(S,S[0])
        bases[signature(L)].add(norm(*bary(*L[:4])))
    first = {s[0] for s in bases}
    count = 0
    for S in sets:
        for p in S:
            others = pencil(S,p)
            for i in range(len(others)):
                row = others[i:] + others[:i]
                for order in (row, row[::-1]):
                    L = [p] + order
                    if signature(L[:5])[0] not in first:
                        continue
                    target = bases.get(signature(L))
                    if target:
                        assert target == {norm(*bary(*L[:4]))}
                        count += 1
    assert count >= len(sets)
    return count


def main():
    root = Path(__file__).resolve().parent
    for n,k,total in [(6,8,155), (7,10,58), (8,11,896), (9,13,932), (10,14,5604)]:
        group = []
        for e in range(1+n%2):
            group.extend(placements(sites(n,e), k, [(1,1)]))
        assert len(set(map(frozenset,group))) == len(group) == total
        distinct = sorted(set(map(canonical,group)))
        print(n,k,len(group),len(distinct),matches(distinct),flush=True)

    assert not placements(sites(6), 9, [(1,1)])
    for c in range(5):
        pts = [(x,y) for x,y in sites(28) if ((3*x-y)//2)%5 == c]
        assert not placements(pts, 21, [(3,-1),(1,3)])
    print('Five modular classes checked.',flush=True)
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/'project'
        subprocess.run(['g++','-std=c++17','-O3',root/'project.cpp','-o',exe],check=True)
        data = subprocess.check_output([exe],text=True)
        print(data,end='')
        assert data == (root/'frames.txt').read_text()


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
