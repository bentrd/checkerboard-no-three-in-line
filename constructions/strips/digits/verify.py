"""Finite local checks for the digit construction. Run python3 -B verify.py."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd


def admissible(perm):
    q = len(perm)
    v = list(range(q))
    assert q%2 and sorted(perm)==v
    assert sorted(i+j-q//2 for i,j in enumerate(perm))==v
    assert sorted((j-i)%q for i,j in enumerate(perm))==v


def family(path,p):
    lines = Path(__file__).with_name(path).read_text().splitlines()
    table = []
    for line in lines:
        w,*perm = map(int,line.split())
        assert len(perm)==p and w>0
        admissible(perm)
        table.append((w,perm))
    total = sum(w for w,_ in table)
    assert total>0 and all(p%d for d in range(2,p))
    maximum = 0
    for slope in range(p):
        hit = [0]*p
        for w,perm in table:
            for i,j in enumerate(perm):
                hit[(j-slope*i)%p] += w
        maximum = max(maximum,*hit)
    # Vertical lines have exactly one hit.
    result = F(max(maximum,total),total)
    print(p,len(table),total,maximum,result,float(result))
    return result,table


def make(q,t,table):
    # Deterministic cycling for consistency tests only.
    assert q>=t>=1 and gcd(t,6)==1
    p = len(table[0][1])
    perm = []
    for i in range(q):
        j=0
        d=1
        while d*t<q:
            a = table[(i%d+d)%len(table)][1]
            j += d*a[(i//d)%p]
            d *= p
        assert d*t==q
        perm.append(j+d*((-2*(i//d)-1)%t))
    admissible(perm)
    return perm


def arms(perm,L):
    q=len(perm)
    m=q//2
    pts=set()
    assert L>=6*q
    for i,j in enumerate(perm):
        for sign in (-1,1):
            x=i+j-q+1
            y=j-i+sign*q
            assert -m<=x<=m and abs(x)+abs(y)<=2*q-1 and (x+y)%2==1
            x+=L
            for _ in range(4):
                pts.add((x,y))
                x,y=-y,x
    assert len(pts)==8*q
    assert all((x+y-L)%2 for x,y in pts)
    from collections import Counter
    for u,v in [(1,0),(0,1),(1,1),(1,-1)]:
        proj=Counter(u*x+v*y for x,y in pts)
        assert max(proj.values())==2
        if u*v:
            assert len(proj)==4*q
            radius=2*q-1
            step=2
        else:
            radius=m
            step=1
        assert all(proj[a*L+b]==2 for a in [-1,1]
                   for b in range(-radius,radius+1,step))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    mu,tab=family('base13.txt',13)
    assert len(tab)==4 and sum(w for w,_ in tab)==4
    assert mu==F(9,4) and mu**1000<13**317
    for k,t in [(1,1),(2,5),(3,1)]:
        q=13**k*t
        arms(make(q,t,tab),6*q)
    mu,tab=family('base19.txt',19)
    assert len(tab)==108 and sum(w for w,_ in tab)==32028
    assert mu==F(40016,32028)
    assert mu<F(5,4) and F(5,4)**250<19**19
    for k,t in [(1,1),(2,5),(2,19),(3,1)]:
        q=19**k*t
        arms(make(q,t,tab),6*q+1)
    print("All checks passed.")
