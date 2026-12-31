"""Small independent check of the failure of concave formulas on three rectangles."""
from itertools import combinations
import json
from pathlib import Path
from construction import legal

folder = Path(__file__).with_name('full')


def full(m,n,e):
    sites = [(x,y) for x in range(m) for y in range((x+e)%2,n,2)]
    columns = [sum(1<<j for j,p in enumerate(sites) if p[0]==x) for x in range(m)]
    block = [[0]*len(sites) for _ in sites]
    for i,j in combinations(range(len(sites)),2):
        x,y = sites[i]
        u,v = sites[j]
        block[i][j] = block[j][i] = sum(
            1<<k for k,(a,b) in enumerate(sites) if (a-x)*(v-y)==(u-x)*(b-y))
    calls = 0

    def visit(masks, chosen):
        nonlocal calls
        calls += 1
        if not masks:
            return True
        i = min(range(len(masks)),key=lambda i:masks[i].bit_count())
        if masks[i].bit_count() < 2:
            return False
        rest = masks[:i]+masks[i+1:]
        costs = []
        available = masks[i]
        while available:
            j = (available & -available).bit_length()-1
            available &= available-1
            cover = 0
            for k in chosen:
                cover |= block[j][k]
            costs.append((j,cover))
        for (u,p),(v,q) in combinations(costs,2):
            # Two sites in this column can only determine a vertical line.
            # No future column contains a third site on that line.
            unblocked = ~(p|q)
            nxt = [w&unblocked for w in rest]
            if all(w.bit_count() >= 2 for w in nxt) and visit(nxt,chosen+(u,v)):
                return True
        return False

    result = visit(columns,())
    print(m,n,'color',e,'full columns possible',result,'recursive calls',calls)
    return result


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    def witness(m,n,e,pts,k):
        assert len(pts) == k and legal(pts)
        assert all(0<=x<m and 0<=y<n and (x+y)%2==e for x,y in pts)
        print('Witness',m,n,e,k)
    def read(name):
        return json.loads((folder/name).read_text())
    for m in (6,8):
        pts = read('witnesses.json')[m-1]['points']
        witness(m,m+4,0,pts,2*m)
        witness(m,m+4,1,[(m-1-x,y) for x,y in pts],2*m)
    for e in range(2):
        witness(7,11,e,read('7x11.json')[e],13)
        assert not full(7,11,e)
    print('The full-column region fails midpoint convexity on both colors.')
    for m,n in [(10,16),(14,23)]:
        witness(m,n,0,read(f'{m}x{n}.json'),2*m-1)
    assert not full(10,16,0)
    print('Use full/check.py --replay for the separate 14 by 23 upper bound.')
