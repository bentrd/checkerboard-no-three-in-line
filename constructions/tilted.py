"""Sharp same-color example for tilted motions at n=28."""
from itertools import combinations
from math import comb

pairs = [(-1,-1), (2,2), (3,4), (1,5), (1,2), (0,5), (-2,4), (-2,3), (-3,0), (-3,-1)]


def site(i,j):
    return 10+i+3*j, 11+3*i-j


def check():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    pts = {site(i,j) for i,j in pairs} | {site(j,i) for i,j in pairs}
    assert len(pts) == 18 == 2*((28+1)//3)
    for x,y in pts:
        assert 0<=x<28 and 0<=y<28 and (x+y)%2==1
        # Reflection in x-2y+12=0.
        t = 2*(x-2*y+12)
        assert t%5 == 0 and (x-t//5,y+2*(t//5)) in pts
    for (x,y),(a,b),(c,d) in combinations(pts,3):
        assert (a-x)*(d-y) != (b-y)*(c-x)
    print(f'{len(pts)} sites, {comb(len(pts),3)} noncollinear triples, invariant under tilted reflection')
    return sorted(pts)



def more_examples():
    from pathlib import Path
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    solved = set()
    for line in Path(__file__).with_name('tilted-sets.txt').read_text().splitlines():
        n,m,x0,y0,*coords=map(int,line.split())
        assert len(coords)==4*m
        ij=set(zip(coords[::2],coords[1::2]))
        assert len(ij)==2*m and ij=={(j,i) for i,j in ij}
        pts={(x0+i+3*j,y0+3*i-j) for i,j in ij}
        assert len(pts)==2*m and all(0<=x<n and 0<=y<n for x,y in pts)
        for x,y in pts:
            assert (x+y-x0-y0)%2==0
            t=2*(x-x0-2*(y-y0))
            assert t%5==0 and (x-t//5,y+2*(t//5)) in pts
        for (x,y),(a,b),(c,d) in combinations(pts,3):
            assert (a-x)*(d-y)!=(b-y)*(c-x)
        assert 3*m-1 <= n <= 3*m+1
        for side in range(n,3*m+2):
            assert 2*m==2*((side+1)//3)
            solved.add(side)
    print('Verified equality at sides', sorted(solved))
    return solved


if __name__ == '__main__':
    check()
    more_examples()
