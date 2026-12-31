"""Audit the 35-point witness and all lifts in the supplied affine census."""
from itertools import combinations
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable assertions")


def collinear(a, b, c):
    return ((a[0]-c[0])*(b[1]-c[1]) == (a[1]-c[1])*(b[0]-c[0]))


def check(s):
    assert len(set(s)) == len(s) == 35
    assert all(0 <= a < 28 and 0 <= b < 28 for a, b in s)
    assert all(not collinear(*t) for t in combinations(s, 3))


def lift(q, t):
    assert all((b-a-t) % 3 == 0 for a,b in q)
    return [(a, a + 2*((b-a-t)//3)) for a,b in q]


def audit(s):
    check(s)
    assert all((x+y) % 2 == 0 for x,y in s)
    count = 0
    for h in range(-min(y for x,y in s), 28-max(y for x,y in s)):
        r = {(x,y+h) for x,y in s}
        outside = {(x,y) for x in range(28) for y in range((x+h)%2,28,2)} - r
        assert len(outside) == 392-35
        assert all(any(collinear(a,b,p) for a,b in combinations(r,2)) for p in outside)
        count += 1
    return count, sum((x-a)**2+(y-b)**2 for (x,y),(a,b) in combinations(s,2))


def main():
    if len(sys.argv) > 1:
        assert sys.argv[1:] == ['--full']
        with tempfile.TemporaryDirectory() as work:
            exe = Path(work)/'census'
            subprocess.run(['g++','-std=c++17','-O3','-march=native',here/'search.cpp','-o',exe],check=True)
            data = subprocess.check_output([exe])
        assert data == (here/'census.txt').read_bytes()
        print('Census reproduced.')
    else:
        print('Reading census only. Use --full for exhaustion.')
    rows = (here/'census.txt').read_text().splitlines()
    assert len(rows) == 4
    assert rows[0] == 'total 0 262 19 0 29208726'
    assert rows[-1] == 'total 1 261 18 2 344881269'
    sets = []
    total = 0
    s0 = [tuple(map(int,line.split())) for line in (here/'example.txt').read_text().splitlines()]
    for row in rows[1:3]:
        s = row.split()
        assert s[:2] == ['set','1'] and len(s) == 72
        val = list(map(int,s[2:]))
        q = list(zip(val[::2],val[1::2]))
        check(q)
        source = lift(q,1)
        if not sets:
            assert source == s0
        target = lift([(b,a) for a,b in q],-1)
        assert [((3*y-x)//2+1,(x+y)//2+1) for x,y in source] == target
        ns, ds = audit(source)
        nt, dt = audit(target)
        assert {ds,dt} == {154376,150768}
        print('Source and target shifts', ns, nt, 'squared distance sums', ds, dt)
        total += ns+nt
        sets.append(set(q))
    assert sets[0] != sets[1] == {(27-b,27-a) for a,b in sets[0]}
    assert total == 26
    print('35 points, 26 maximal lifts verified.')


if __name__ == '__main__':
    main()
