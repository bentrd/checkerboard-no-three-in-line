"""Standalone finite obstruction to concave formulas. Python 3, no dependencies.

Let D(m,n) be the largest size of a set of lattice sites of the same chessboard
color with no three collinear on an m by n board. If D were given on all
m <= n by min(2*m, floor(F(m,n))) for a concave F, then F(6,10) >= 12 and
F(8,12) >= 16 would imply F(7,11) >= 14. Below we check D(6,10) = 12,
D(7,11) = 13 and D(8,12) = 16, even for either color specified in advance.
"""
from itertools import combinations

outer = {
    6: [(0,2),(0,6),(1,5),(1,9),(2,0),(2,2),(3,7),(3,9),(4,0),(4,4),(5,3),(5,7)],
    8: [(0,4),(0,10),(1,1),(1,9),(2,0),(2,4),(3,9),(3,11),
        (4,0),(4,2),(5,7),(5,11),(6,2),(6,10),(7,1),(7,7)]
}
middle = [
    [(0,0),(0,2),(1,1),(1,9),(2,8),(2,10),(3,9),(4,0),(4,2),(5,1),(5,3),(6,8),(6,10)],
    [(0,1),(0,5),(1,2),(1,8),(2,1),(3,8),(3,10),(4,3),(4,7),(5,0),(5,2),(6,3),(6,9)]
]


def aligned(p,q,r):
    x,y = p
    u,v = q
    a,b = r
    return (u-x)*(b-y) == (a-x)*(v-y)


def check(m, color, size, sites):
    assert len(set(sites)) == len(sites) == size
    assert all(0 <= x < m and 0 <= y < m+4 and (x+y)%2 == color for x,y in sites)
    assert not any(aligned(*triple) for triple in combinations(sites,3))


def full(color, chosen=()):
    # At most two sites can lie in any column, so 14 requires two in all seven.
    x = len(chosen)//2
    if x == 7:
        return True
    candidates = [(x,y) for y in range(11) if (x+y)%2 == color
                  and not any(aligned(p,q,(x,y)) for p,q in combinations(chosen,2))]
    # A previous site cannot be on the vertical line through two new sites.
    return any(full(color, chosen+pair) for pair in combinations(candidates,2))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    for e in (0,1):
        for m, sites in outer.items():
            check(m,e,2*m,[(m-1-x if e else x,y) for x,y in sites])
        check(7,e,13,middle[e])
        assert not full(e)
        print(f'Color {e} has maxima 12, 13, 16 at 6x10, 7x11, 8x12.')
