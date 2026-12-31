"""Reproduce the short-displacement bounds. No solver is required."""
from pathlib import Path
import argparse
import sys
from math import comb

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
default = next((p for p in (here.parent, *(p/'checkerboard-lower' for p in here.parents))
                if (p/'concentration/finitecheck.py').is_file()), None)
parser.add_argument('--root', type=Path, default=default)
args = parser.parse_args()
if not __debug__:
    raise RuntimeError('Assertions required')
sys.path.insert(0, str(args.root/'concentration'))
from finitecheck import check, R, W

L, _ = check(43)
b = (L+2*W-1)//(2*W)
assert b == 1906
V = [(x,y) for x in range(28) for y in range(-27,28)
     if (x+y)%2==0 and (x>0 or y>0)]
assert len(V) == 756
assert sum(R[v] for v in V) == 666 and max(R.values()) == 30
short = [v for v in V if R[v]]
assert len(short) == 64 and all(x*x+y*y<=80 for x,y in short)
assert b-2*666 > 30*(21-2)

def test(f, t, loss, answer):
    a = sum(max(R[v]*j-t*f(j) for j in range(22)) for v in short)
    assert a == loss and (b-a+t-1)//t == answer
    print(t, a, answer)

test(lambda j: max(0,j-2), 30, 1332, 20)
test(lambda j: j*(j>=2), 27, 732, 44)
test(lambda j: j*(j>=3), 27, 1338, 22)
test(lambda j: comb(j,2), 7, 1162, 107)
test(lambda j: comb(j,3), 10, 1554, 36)

def a(v):
    x,y = v
    return int(max(x,abs(y))<=22)-int(x==abs(y))
assert sum(a(v)>0 for v in V) == 462
assert 4*(27-22)*(28-22) == 120
assert 462+42+120 == 624
loss = sum(max((R[v]+10*a(v))*j-10*comb(j,2) for j in range(22)) for v in V)
assert loss == 6046
assert (b+10*(903-120-42)-loss+19)//20 == 164
print('At most 624 distinct displacements up to sign, at least 164 parallelograms.')

# The two representative slope classes modulo 43.
rows = (here/'projections.txt').read_text().splitlines()
assert len(rows) == 2
for row,p,h,gap in zip(rows,(2,21),(142,150),(51,53)):
    w = list(map(int,row.split()))
    assert len(w)==154 and min(w)>=0
    q = w[111:]
    assert 43*h-2*sum(w[:111])-sum(q)==gap
    for x in range(28):
        for y in range(x%2,28,2):
            s=x+y-27
            d=x-y
            r=(s+p*d)%43
            t=s+2*d if p==2 else 2*s-d
            assert sum(w[i] for i in ((x+y)//2,41+(x-y)//2,55+x,83+y,111+r))>=h
            if q[r]>=gap:
                assert 34<=abs(t)<=52
            if q[r]<=max(q)-gap:
                assert abs(t)<=25
    print('Projection',p,'fee',h,'shortfall',gap)
