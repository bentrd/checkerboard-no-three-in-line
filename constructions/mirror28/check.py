"""Audit the offset reflection search on the even color of side 28."""
from itertools import combinations
from pathlib import Path
import math
import subprocess
import tempfile
import sys
import argparse

HOME = Path(__file__).resolve().parent

def xy(p):
    return p//14, p//14%2 + 2*(p%14)

def col(a,b,c):
    x,y = a
    u,v = b
    r,s = c
    return (u-x)*(s-y) == (r-x)*(v-y)

def verify():
    data = (HOME/'m1').read_text()
    seen = set()
    orbits = set()
    extras = []
    for r in data.splitlines():
        m,*a = map(int,r.split())
        assert len(a) == len(set(a)) == m == 40
        assert min(a) >= 0 and max(a) < 378
        coords = list(map(xy,a))
        for (x,y),(u,v) in zip(coords[::2],coords[1::2]):
            assert x < 13 and x+u == 26 and y == v
        assert not any(col(*t) for t in combinations(coords,3))
        seen.add(tuple(sorted(a)))
        for b in (a, [14*y+x//2 for x,y in coords]):
            orbits.add(tuple(sorted(b)))
            orbits.add(tuple(sorted(391-p for p in b)))
        for y in range(1,28,2):
            if all(not col(p,q,(13,y)) for p,q in combinations(coords,2)):
                extras.append((len(seen),y))
    assert len(seen) == len(data.splitlines()) == 59
    print(len(seen),'starts and',len(orbits),'images')
    print('Possible singletons on the axis',extras)
    return data

def replay(exe,data,lo,hi,filename):
    completed = subprocess.run([exe,str(lo),str(hi)],input=data,text=True,capture_output=True,check=True)
    if completed.stdout:
        raise RuntimeError(completed.stdout)
    expected = (HOME/filename).read_text().splitlines()
    actual = completed.stderr.splitlines()
    assert len(expected) == len(actual) == 59
    n = sum(math.comb(20,h) for h in range(lo,hi+1))
    for j,(a,b) in enumerate(zip(expected,actual),start=1):
        assert a.split()[:-1] == b.split()[:-1]
        vals = b.split()
        assert int(vals[1]) == j and int(vals[3]) == j*n and int(vals[11]) == 0
    print('Omitted pairs', lo, 'to',hi, actual[-1])

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    opt = argparse.ArgumentParser()
    opt.add_argument('--inputs-only',action='store_true')
    args=opt.parse_args()
    data=verify()
    if not args.inputs_only:
        with tempfile.TemporaryDirectory() as work:
            exe=Path(work)/'unlock'
            subprocess.run(['g++','-std=c++17','-O3','-march=native',str(HOME/'unlock.cpp'),'-o',exe],check=True)
            replay(exe,data,0,6,'ulog')
            replay(exe,data,7,7,'ulog7')
            replay(exe,data,8,8,'ulog8')
