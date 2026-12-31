"""Finite line weights and enumeration on side 28. No LP software needed."""
from itertools import combinations

HALF = [240,198,160,126,96,70,48,30,16,6,0,0,0,0]
AXIS = HALF + HALF[::-1]
P = [-160,-76,0,68,128,180,224,260,294,328,360,384,400,408]
Q = [-152,-72,0,64,120,168,208,240,274,310,338,358,370,374]
SUM = P + P[::-1]
DIF = Q + Q[-2::-1]
FEE = 694
CAP = 4*sum(AXIS) + 2*sum(max(0,t) for t in SUM+DIF)


def cost(x,y):
    assert (x+y)%2==0 and 0<=x<28 and 0<=y<28
    return AXIS[x]+AXIS[y]+SUM[(x+y)//2]+DIF[13+(x-y)//2]-FEE


def bill(t, k, slots=2):
    return slots*max(t,0)-k*t


def verify():
    assert CAP-43*FEE==762 and CAP-44*FEE==68
    assert min(cost(x,y) for x in range(28) for y in range(x%2,28,2))==0
    assert all(SUM[27-i]==v for i,v in enumerate(SUM))
    assert all(DIF[26-i]==v for i,v in enumerate(DIF))


def words(prices, limits, target, budget):
    """Enumerate all capacities, including ties and zero-priced levels."""
    order = sorted(range(len(prices)),key=lambda i:-abs(prices[i]))
    word = [0]*len(prices)
    def visit(step, n, slots, spent):
        if spent>budget or not 0<=n<=slots:
            return
        if step==len(order):
            yield spent, word.copy()
            return
        i = order[step]
        for k in range(limits[i]+1):
            word[i] = k
            yield from visit(step+1,n-k,slots-limits[i],spent+bill(prices[i],k,limits[i]))
    yield from visit(0,target,sum(limits),0)


def halfturn():
    """Each point in the quotient stands for two opposite points."""
    verify()
    budget=CAP//2-21*FEE
    U=list(words(P,[2]*14,21,budget))
    V=list(words(Q,[2]*13+[1],21,budget))
    out=[(budget-u-v,p,q) for u,p in U for v,q in V if u+v<=budget]
    assert len(out)==5264
    return sorted(out,reverse=True)


def reflect(mode):
    """Type of reflected set or of the reflected completion."""
    verify()
    if mode=='other44':
        # Rotate the other mirror to the main diagonal by flipping y.
        # All eligible doubled u,v are odd and no point is fixed.
        for u,p in words(DIF,[1]*27,22,34):
            for v,q in words(P[::-1],[2]*14,22,34-u):
                yield [], 34-u-v, p, q
        return
    if mode=='mirror43':
        # A single fixed point. Choose the top half by central symmetry.
        fixed=([a] for a in range(14))
    elif mode=='mirror44':
        # Zero fixed points would waste 748 on the central difference line.
        assert 2*Q[-1]>68
        fixed=combinations(range(28),2)
    elif mode=='extra':
        # The first fixed point shares its sum line with the extra point.
        fixed=([a,b] for a in range(14) for b in range(28) if b!=a)
    else:
        raise ValueError(mode)
    for indices in fixed:
        qtarget=21
        slack = CAP-(2*qtarget+len(indices))*FEE
        slack -= bill(Q[-1],len(indices))
        for j,i in enumerate(indices):
            used=3 if mode=='extra' and j==0 else 1
            slack -= bill(SUM[i],used)+cost(i,i)
        if slack<0:
            continue
        limits=[int(i not in indices) for i in range(28)]
        ptarget=qtarget-int(mode=='extra')
        for u,p in words(SUM,limits,ptarget,slack//2):
            if mode=='extra':
                p[indices[0]]=1
            for v,q in words(Q[-2::-1],[2]*13,qtarget,slack//2-u):
                yield list(indices), slack//2-u-v, p, q
