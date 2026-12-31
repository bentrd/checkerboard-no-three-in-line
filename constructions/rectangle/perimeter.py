"""Upper bounds for arbitrary rectangular boards, and exact small checks."""
from argparse import ArgumentParser
from itertools import combinations
from math import isqrt


def moment(m, n):
    """Integer upper bound from (1) and the shorter dimension."""
    s = m + n
    return min(2*m, 2*n, (isqrt(21*s*s + 12*(m-n)**2 + 16) - 3*s)//2)


def envelope(s):
    """Upper bound when only M+N is known, with the odd-size penalty."""
    assert s >= 2
    k = (9*s-1-isqrt(33*s*s))//4
    if k % 2:
        # Among possible M at size k the smallest is (k+1)/2.
        # This gives the largest possible difference N-M.
        m = (k+1)//2
        if k > moment(m, s-m):
            k -= 1
    return k


def upper(m, n):
    assert min(m, n) >= 1
    return min(moment(m, n), envelope(m+n), (m*n+1)//2)


def check():
    # Up to two slots at each level, doubled centered coordinates.
    def top(m, k):
        return sum(sorted([(2*i+1-m)**2 for i in range(m)]*2, reverse=True)[:k])

    assert 32**2 > 7*144
    exceptions = [(m,n,k) for m in range(1,33) for n in (m,m+1)
                  for k in range(1, moment(m,n)+1) if 24*k > 19*(m+n)]
    assert exceptions == [(1,1,2), (2,3,4), (5,5,8), (14,15,23)]
    print("Cases requiring the discrete check", exceptions)
    for m,n,k in exceptions[:2]:
        assert (m*n+1)//2 < k
    for e in (0,1):
        cells = [(x,y) for x in range(5) for y in range(5) if (x+y)%2 == e]
        count = 0
        for board in combinations(cells, 8):
            lines = [(x,y,x+y,x-y) for x,y in board]
            if all(max(row.count(a) for a in row)<=2 for row in zip(*lines)):
                count += 1
        assert count == e
        print("Side 5, parity", e, "four-direction placements of size 8", count)
    a = [i//2 for i in range(23)]
    v = 23*sum(t*t for t in a) - sum(a)**2
    assert (v, top(14,23), top(15,23)) == (5852,1807,2208)
    assert 16*v > 23*(1807+2208)
    for s in range(2, 501):
        base = (9*s-1-isqrt(33*s*s))//4
        assert 2*base**2-9*s*base+6*s*s >= 0
        assert 2*(base+1)**2-9*s*(base+1)+6*s*s < 0
        assert max(min(base, moment(m,s-m)) for m in range(1,1+s//2)) == envelope(s)
    assert envelope(80) == 64
    print("Perimeter and near-square checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("sides", type=int, nargs="*")
    dims = cli.parse_args().sides
    if not dims:
        check()
    elif len(dims)==1 and dims[0]>=2:
        print("Upper bound for all rectangles with this side sum", envelope(dims[0]))
    elif len(dims)==2 and min(dims)>0:
        print("Upper bound on either color", upper(*dims))
    else:
        cli.error("Supply one side sum of at least two or two positive dimensions")
