"""Rational margins and finite upper witnesses for Filling every column."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys

directory = Path(__file__).resolve().parents[1] / "rectangle" / "quadratic"
sys.path.insert(0,str(directory))
from check import check, risk, verify_pi
from multiplicity import estimate

def margins():
    verify_pi()
    row = (directory/"data.txt").read_text().splitlines()[2]
    s,g,*z = map(F,row.split())
    assert s == F(343,100) and g == 2 and len(z)==120
    assert all(t.denominator==1 for t in z)
    q,p = list(map(int,z[:60])),list(map(int,z[60:]))
    check(s,q,p,g)
    cost0, cost1 = (risk(s,q,p,e)[0] for e in [0,1])
    C,A = estimate(q,p,s)
    assert C>F('2.000009') and max(cost0,cost1)<F('0.999998')
    assert A<F('1.781451')
    th = F('0.000001')
    assert A+2*th < F('1.78147') < 2*(1-th)-F('0.2185')
    assert 2*F('4.1')**2/1000 < F('.04')

def legal(points):
    return all((a-x)*(d-y)!=(b-y)*(c-x)
               for (x,y),(a,b),(c,d) in combinations(points,3))

def candidates(points,x):
    return [y for y in range(x%2,28,2) if legal(points+[(x,y)])]

def finite():
    seven=[(3,17),(4,14),(2,18),(3,15),(2,12),(1,13),(4,20)]
    six=[(0,2),(0,26),(2,8),(2,20),(4,6),(4,22)]
    for s in [seven,six]:
        assert len(set(s))==len(s) and legal(s)
        assert all(0<=x<5 and 0<=y<28 and (x+y)%2==0 for x,y in s)
    assert candidates(seven,0)==[]
    assert candidates(six,1)==[13,15]
    assert candidates(six,3)==[1,3,9,19,25,27]
    forced=six+[(1,13),(1,15)]
    assert legal(forced) and candidates(forced,3)==[]

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    finite()
    margins()
    print("Both finite witnesses and all margins verified.")
