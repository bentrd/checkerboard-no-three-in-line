"""Read the finite witnesses and verify them independently by integer arithmetic."""
from itertools import combinations
from pathlib import Path
import argparse

if not __debug__:
    raise RuntimeError("Enable assertions.")
root = Path(__file__).resolve().parent


def low(x):
    return abs(x) & -abs(x)


def legal(n, e, p):
    assert len(set(p)) == len(p)
    assert all(0 <= x < n and 0 <= y < n and (x+y) % 2 == e for x,y in p)
    for (x,y),(a,b),(u,v) in combinations(p,3):
        assert (a-x)*(v-y) != (b-y)*(u-x)


def parts():
    rows = (root/'record.txt').read_text().splitlines()
    points = {}
    for n in range(1,36):
        for c in range(4):
            kind, w, color, size, *sites = rows.pop(0).split()
            assert (kind,int(w),int(color)) == ('square',n,c)
            p = [tuple(map(int,t.split(','))) for t in sites]
            assert len(p) == int(size)
            assert all((x+y) % 4 == c for x,y in p)
            for (x,y),(a,b) in combinations(p,2):
                assert a != x and (a+b-x-y) % (4*low(a-x)) == 0
            points[n,c] = p
        for e in range(2):
            q = points[n,e] + points[n,e+2]
            legal(n,e,q)
            if n == 28:
                assert len(points[n,e]) == len(points[n,e+2]) == 13
            if 6 <= n <= 35:
                # The two rational bounds on alpha have the same floors here.
                lo, hi = 15768233968*n//10**10, 15768233969*n//10**10
                assert lo == hi
                if n >= 7:
                    assert max(len(q),4*((n+3)//4)) < lo-1
                elif e == 0:
                    assert len(q) == lo-1
    last = -1
    for t in range(70,140):
        k = 23*t//100
        if t < 139 and k == 23*(t+1)//100:
            continue
        tag,w,h,cap,count = rows.pop(0).split()
        assert (tag,int(w),int(h),int(cap)) == ('limit',t//2,(t+1)//2,k)
        assert int(count) >= last
        last = int(count)
    assert not rows
    return points


def axial(e):
    q = [(0,0),(0,4),(2,8),(2,12),(4,1),(4,5),(6,9),
         (6,13),(8,0),(8,4),(10,8),(10,12),(12,1),(12,5)]
    for (x,y),(a,b) in combinations(q,2):
        assert low(x-a) != low(y-b)
    p = [(2*x+i,2*y+(i^e)) for x,y in q for i in (0,1)]
    legal(28,e,p)
    assert len(p) == 28
    return p


def lower(k):
    return min(a*d+b*c
               for a in range(15) for b in range(15-a) for c in range(15-a)
               for d in [k-a-b-c] if 0 <= d <= 14-max(b,c))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('side', type=int, nargs='?', default=28, choices=range(1,36))
    parser.add_argument('color', type=int, nargs='?', default=0, choices=(0,1))
    args = parser.parse_args()
    p = parts()
    examples = [axial(i) for i in (0,1)]
    assert min(lower(k)+lower(43-k) for k in range(15,22)) == 92
    print("All witnesses checked. This does not rerun the upper-bound searches.")
    n,e = args.side,args.color
    for c in (e,e+2):
        print(f"Sum residue {c} modulo 4, {len(p[n,c])} sites", sorted(p[n,c]))
    if n == 28:
        print("Column parity split, 28 sites", sorted(examples[e]))
