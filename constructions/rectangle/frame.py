"""Small checks of the frame and kernel in switches.md, using integer arithmetic only."""
from collections import Counter, defaultdict

def lines(x, y, q):
    assert (x + y) % 2 == q
    values = (x, y, (x + y - q) // 2, (x - y - q) // 2)
    return list(enumerate(values))

def switch():
    # Multiply (1-z)(1-w)(z-w)(1-zw) in u,v coordinates.
    g = {(0, 0): 1}
    for terms in [((0,0),(1,0)), ((0,0),(0,1)), ((1,0),(0,1)), ((0,0),(1,1))]:
        h = Counter()
        for (u,v), c in g.items():
            for (a,b), s in zip(terms, (1,-1)):
                h[u+a,v+b] += s*c
        g = {k:v for k,v in h.items() if v}
    assert max(g) == (3,2) and g[3,2] == -1
    assert len(g) == 8 and all(abs(v) == 1 for v in g.values())
    offsets = {(u+v-5,u-v-1): c for (u,v),c in g.items()}
    for axis, bounds in enumerate([(-4,0),(-3,1)]):
        p = [a[axis] for a in offsets]
        assert (min(p),max(p)) == bounds
    sums = Counter()
    for (x,y), c in offsets.items():
        for l in lines(x,y,0):
            sums[l] += c
    assert not any(sums.values())

def check(m, n, q):
    a = defaultdict(set)
    b = {}
    total = set()
    for x in range(m):
        for y in range(n):
            if (x+y)%2 != q:
                continue
            ls = lines(x,y,q)
            total.update(ls)
            if x >= 4 and 3 <= y <= n-2:
                continue
            b[x,y] = ls
            for s in ls:
                a[s].add((x,y))
    r = 2*(m+n) - 8 + (m%2)*(n%2)*(1-2*q)
    assert len(b) == r and len(total) == r+7
    while b:
        t = next((s for s in a if len(a[s]) == 1),None)
        assert t is not None
        v = next(iter(a[t]))
        for s in b.pop(v):
            a[s].remove(v)
    return r

if __name__ == '__main__':
    switch()
    for n in range(4,11):
        for m in range(4,n+1):
            for q in range(2):
                check(m,n,q)
    for m,n in [(27,28),(28,28),(28,29),(29,29)]:
        print(m,n, [check(m,n,q) for q in range(2)])
