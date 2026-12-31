"""Independently count all depth-six arrivals before splitting profile zero."""
from pathlib import Path
from functools import lru_cache

def check_frontier(p):
    data = (Path(__file__).parent / f'input{p}.txt').read_text().splitlines()[0].split()
    assert data[:2] == ['0','39']
    points = [(x,y) for y in range(-12,13) for x in range(-12,13) if (x+y)%2==p]
    prices = list(map(int,data[5:55]))
    cost = list(map(int,data[55:]))
    # The order of these lines is the last tie-break in both searches.
    lines, quota, price = [], [], []
    def add_line(which,k,d,t):
        lines.append(sum(1<<j for j,(x,y) in enumerate(points) if which(x,y)==k))
        quota.append(d)
        price.append(t)
    for word,fn in zip(data[3:5],(lambda x,y:x+y,lambda x,y:x-y)):
        for k,d in zip(range(-24+p,25,2),word):
            add_line(fn,k,int(d),None)
    for offsets in [(-12,12),range(-11,12)]:
        for i,fn in enumerate((lambda x,y:x,lambda x,y:y)):
            for k in offsets:
                add_line(fn,k,2,None if abs(k)==12 else prices[25*i+k+12])
    init=sum(1<<j for j,c in enumerate(cost) if c>=0)
    for l,q in zip(lines,quota):
        if q==0: init &= ~l

    @lru_cache(None)
    def line_through(i,j):
        a,b = points[i]
        c,d = points[j]
        return sum(1<<k for k,(x,y) in enumerate(points) if (x-a)*(d-b)==(y-b)*(c-a))

    @lru_cache(None)
    def affordable(b):
        return sum(1<<j for j,c in enumerate(cost) if 0<=c<=b)

    counts=[0]*7
    def visit(path,occupied,free,budget):
        counts[len(path)]+=1
        if len(path)==6:return
        counts_left=[q-(l&occupied).bit_count() for l,q in zip(lines,quota)]
        avail=[(l&free).bit_count() for l in lines]
        rest=budget-sum(w*max(0,m-f) for w,m,f in zip(price,counts_left,avail) if w)
        if rest<0:return
        choices=[]
        for i,(l,f,m,w) in enumerate(zip(lines,avail,counts_left,price)):
            if w==None:
                if f<m:return
                e=m
            else:
                e=min(m,f)-rest//w if w else 0
            if e>0:choices.append((f-e+1,-e,i))
        ways,_,i=min(choices)
        for _ in range(ways):
            mask=free & lines[i]
            bit=mask & -mask
            j=bit.bit_length()-1
            free ^= bit
            if cost[j]>rest:continue
            nxt=free & affordable(rest-cost[j])
            for h in path:nxt &= ~line_through(h,j)
            for l,m in zip(lines,counts_left):
                if m==1 and l&bit:nxt &= ~l
            visit(path+(j,),occupied|bit,nxt,budget-cost[j])
    visit((),0,init,int(data[2]))
    assert counts==([1,5,25,145,491,2024,6822],[1,5,15,65,225,1243,3929])[p]
    print('Color',p,'| depth 0 through 6',counts)
    line_through.cache_clear()
    return counts

if __name__=='__main__':
    for p in (0,1): check_frontier(p)
