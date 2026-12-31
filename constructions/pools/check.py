"""List all completions of legal 41-subsets of unions of two named placements."""
from pathlib import Path
from itertools import combinations
from collections import Counter, defaultdict
import argparse
import bz2
import json
import subprocess
import tempfile

here = Path(__file__).resolve().parent
points = [(x,y) for x in range(28) for y in range(x%2,28,2)]
trans = [14*y+x//2 for x,y in points]


def images(s):
    u = tuple(trans[i] for i in s)
    for t in (s,u):
        yield tuple(sorted(t))
        yield tuple(sorted(391-i for i in t))


def sets(root):
    parents = set()
    for line in (root/'halfturn28'/'sets.txt').read_text().splitlines():
        half = list(map(int,line.split()[1:]))
        assert len(half)==21 and all(0<=i<196 for i in half)
        parents.update(images(tuple(i for h in half for i in (h,391-h))))
    assert len(parents)==252
    board = json.loads((root/'boards'/'28even.json').read_text())
    parents.update(images(tuple(14*x+y//2 for x,y in board['points'])))
    for row in (root/'legal42'/'boards.txt').read_text().splitlines():
        parents.update(images(tuple(map(int,row.split()))))
    assert len(parents)==292
    for row in (root/'harvest28'/'boards.txt').read_text().splitlines():
        parents.update(images(tuple(map(int,row.split()))))
    assert len(parents)==388
    for p in parents:
        assert len(set(p)) == len(p) == 42 and p[0]>=0 and p[-1]<392
    return parents


def make_pools(parents):
    unions = set()
    for a,b in combinations(sorted(parents),2):
        t = tuple(sorted(set(a)|set(b)))
        unions.add(t)
    pools = {t for t in unions if t==min(images(t))}
    print('Distinct unions and reduced count',len(unions),len(pools))
    assert len(unions) == 74968 and len(pools) == 26760
    return ''.join(f"{len(t)} {' '.join(map(str,t))}\n" for t in sorted(pools)).encode()


def forbidden():
    from math import gcd
    # Walk by the shortest same-color step to every other site on the line.
    masks = [[0]*392 for _ in range(392)]
    for i, (x,y) in enumerate(points):
        for j in range(i):
            u,v = points[j]
            a,b = x-u, y-v
            g = gcd(a,b)
            a,b = a//g,b//g
            if (a+b)%2:
                a,b = 2*a,2*b
            m = 0
            for sign in (-1,1):
                r,s = x + a*sign, y + b*sign
                while 0<=r<28 and 0<=s<28:
                    m |= 1 << (14*r+s//2)
                    r,s = r+a*sign,s+b*sign
            assert m >> j & 1
            masks[i][j] = masks[j][i] = m ^ (1<<j)
    return masks


def allowed(s,masks):
    taken = sum(1<<i for i in s)
    blocked = 0
    for i,j in combinations(s,2):
        blocked |= masks[i][j]
    assert not taken & blocked
    free = ((1<<392)-1) ^ (taken|blocked)
    while free:
        v = free & -free
        yield v.bit_length()-1
        free ^= v


def adjacent(parents, root):
    deleted = defaultdict(list)
    for s in parents:
        for i in range(42):
            deleted[s[:i]+s[i+1:]].append(s)
    counts = Counter(len(t) for t in deleted.values())
    assert counts == {1:16224,2:36}
    union = Counter()
    degree = Counter()
    for containing in deleted.values():
        if len(containing) == 2:
            a,b = containing
            key = tuple(sorted(set(a)|set(b)))
            assert len(key) == 43
            union[key] += 1
            degree.update(containing)
    raw = json.loads((root/'harvest28'/'near.json').read_text())
    given = {t for item in raw for t in images(tuple(14*x+y//2 for x,y in item['points']))}
    assert set(union) == given and len(union) == 12
    assert set(union.values()) == {3}
    assert len(degree) == 36 and set(degree.values()) == {2}
    for t in given:
        bad = []
        for i,j,k in combinations(t,3):
            x,y = points[i]
            u,v = points[j]
            a,b = points[k]
            if (x-a)*(v-b)==(y-b)*(u-a):
                bad.append((i,j,k))
        assert len(bad)==1
        for i in bad[0]:
            assert tuple(j for j in t if i!=j) in parents
    print('Single replacement graph has 12 triangles and 352 isolated vertices.')


def inspect(data, parents):
    masks = forbidden()
    expected = set()
    for s in parents:
        assert not list(allowed(s,masks))
        for i in range(42):
            expected.add(s[:i]+s[i+1:])
    lines = data.splitlines()
    print('Pools, recursive calls, leaves, distinct leaves',lines[0].decode())
    n,visits,leaves,k = map(int,lines[0].split())
    assert (n,visits,leaves,k) == (26760,96629075,2354349,20548)
    assert k == len(lines)-1
    histogram = Counter()
    found,present,all41 = set(),set(),set()
    last = ()
    for row in lines[1:]:
        s = tuple(map(int,row.split()))
        assert len(s)==len(set(s))==41 and s[0]>=0 and s[-1]<392
        assert s>last and s==tuple(sorted(s))
        last = s
        ex = list(allowed(s,masks))
        histogram[len(ex)]+=1
        for i,j in combinations(ex,2):
            if masks[i][j] & sum(1<<p for p in s):
                continue
            raise ValueError(f'43-point solution {s} plus {i} and {j}')
        for i in ex:
            found.update(images(s+(i,)))
        for t in images(s):
            all41.add(t)
            if t in expected:
                present.add(t)
    assert present == expected and len(present) == 16260 and parents <= found
    assert histogram == {0:4288,1:16224,2:36}
    assert len(all41) == 21680 and found == parents
    print('One-point extension counts before restoring symmetry',sorted(histogram.items()))
    print('41-sets after restoring all images',len(all41))
    print('42-sets reachable with one addition',len(found))
    print('Additional placements',len(found-parents))
    print('No 43-set with at least 41 points in any pair of the named sets.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=here.parent)
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--emit',type=Path)
    args = parser.parse_args()
    parents = sets(args.root)
    if args.emit is not None:
        args.emit.write_bytes(make_pools(parents))
        return
    data = bz2.decompress((here/'leaves.bz2').read_bytes())
    if args.full:
        with tempfile.TemporaryDirectory() as work:
            exe = Path(work)/'search'
            subprocess.run(['g++','-std=c++17','-O3','-march=native',here/'search.cpp','-o',exe],check=True)
            generated = subprocess.check_output([exe],input=make_pools(parents))
            if generated!=data:
                raise ValueError('The full transcript differs.')
        print('Reproduced search transcript.')
    else:
        print('Using recorded leaves. Use --full for exhaustion.')
    adjacent(parents,args.root)
    inspect(data,parents)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    main()
