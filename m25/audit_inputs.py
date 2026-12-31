"""Reconstruct the search input by exhaustive, unsymmetrized diagonal-word enumeration."""
from itertools import product
from pathlib import Path
import contextlib
import io
with contextlib.redirect_stdout(io.StringIO()):
    from verify import half, certificates
    from prepare import costs, prepare

if not __debug__:
    raise RuntimeError("Run Python without -O")
ROOT = Path(__file__).resolve().parent
SIGNED = ((138,136,130,120,106,93,80,66,48,26,0,-30,-64),
          (35,34,32,29,25,22,18,13,7,0,-8,-17))

def check_color(p):
    A, B, scale = certificates[p]
    axis = list(range(-12,13))
    offsets = list(range(-24+p,25,2))
    cells = [(x,y) for y in axis for x in axis if (x+y)%2==p]
    assert len(cells)==313-p
    signed = {k: SIGNED[p][abs(k)//2] for k in offsets}
    # This cover is sufficient in itself for completeness of the profile list.
    for x,y in cells:
        assert A[abs(x)] + A[abs(y)] + signed[x+y] + signed[x-y] >= scale
    slack = 4*(sum(A[abs(k)] for k in axis)+sum(max(w,0) for w in signed.values()))-39*scale
    assert slack==(74,22)[p]
    # Enumerate ALL orientations, filtering by total, followed by symmetries.
    words = [('',0)]
    for k in offsets:
        cost = signed[k]
        cap = min(2, sum(x+y==k for x,y in cells))
        words = [(w+str(n), c+2*max(cost,0)-n*cost)
                 for w,c in words for n in range(cap+1)
                 if c+2*max(cost,0)-n*cost<=slack]
    words = {w:c for w,c in words if sum(map(int,w))==39}
    pairs = {(u,v) for u,v in product(words, repeat=2) if words[u]+words[v]<=slack}
    def canonical(u,v):
        # Signs of D and E can be flipped independently, and D and E interchanged.
        a,b = min(u,u[::-1]),min(v,v[::-1])
        return tuple(sorted((a,b),key=lambda w:(words[w],w)))
    keys = sorted({canonical(*pair) for pair in pairs},
                  key=lambda k:((words[k[0]],k[0]),(words[k[1]],k[1])))
    assert len(keys)==(42,43)[p] and all(k in pairs for k in keys)
    # Verify each candidate price system on every cell. Its origin is immaterial.
    covers = list(costs(p,offsets,cells))
    assert len(covers)==49
    for d,w,t,z,c in covers:
        assert d>0 and len(w)==50 and min(w)>=0 and min(c)>=0 and len(c)==len(cells)
        assert all(type(v) is int for v in [d,*w,*t.values(),*z.values(),*c])
        for (x,y),charge in zip(cells,c):
            assert w[x+12]+w[y+37]+t[x+y]+z[x-y]==d+charge
    pool = {}
    saved = (ROOT/f'input{p}.txt').read_text().splitlines()
    assert saved==list(prepare(p))
    for line in saved:
        fields=line.split()
        i,n,r=map(int,fields[:3])
        assert i not in pool and n==39 and tuple(fields[3:5])==keys[i]
        assert len(fields)==55+len(cells)
        pool[i]=(r,list(map(int,fields[5:55])),list(map(int,fields[55:])))
    for i,(u,v) in enumerate(keys):
        U=dict(zip(offsets,map(int,u)))
        V=dict(zip(offsets,map(int,v)))
        tests=[]
        for d,w,t,z,c in covers:
            r=2*sum(w)+sum(U[k]*t[k]+V[k]*z[k] for k in offsets)-39*d
            tests.append((r,w,c))
        if i not in pool:
            assert any(r<0 for r,w,c in tests)
            continue
        r0,prices,charges=pool[i]
        assert 0<=r0<=255 and max(prices)<256
        assert min(r for r,w,c in tests)>=0
        # A recorded budget must match some validated cover. Substitutions
        # require a separate proof for each disabled cell and forced line.
        possible=[(w,c) for r,w,c in tests if r==r0 and
                  all(x==a or x==r0+1 for x,a in zip(prices,w)) and
                  all(x==a or x==-1 for x,a in zip(charges,c))]
        assert possible
        w,c=possible[0]
        for j,toll in enumerate(prices):
            if toll!=w[j]: assert any(W[j]>r for r,W,C in tests)
        for j,charge in enumerate(charges):
            if charge<0: assert any(C[j]>r for r,W,C in tests)
    assert len(pool)==(15,18)[p]
    print(f'Color {p} | {len(words)} words, {len(pairs)} ordered pairs, {len(keys)} symmetry classes, '
          f'{len(keys)-len(pool)} negative budgets, {len(pool)} search inputs verified')
    return pool

def positive(p):
    """Allow the witness plus a deterministic set of distractors for a quick control."""
    row, = list(prepare(p,True))
    assert (ROOT/f'control{p}.txt').read_text().splitlines()==[row]
    fields=row.split()
    witness=set(half[p]) | {(-x,-y) for x,y in half[p]}
    cells=[(x,y) for y in range(-12,13) for x in range(-12,13) if (x+y)%2==p]
    for j,xy in enumerate(cells):
        if xy not in witness and (j*103+57)%313 >= 96:
            fields[55+j]='-1'
    return ' '.join(fields)
if __name__=='__main__':
    for p in (0,1): check_color(p)
