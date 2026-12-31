"""Independent exact checks of the explicit 42-point placements."""
import json
import itertools
from pathlib import Path
from collections import Counter
if not __debug__:
    raise RuntimeError("Enable Python assertions.")
folder=Path(__file__).resolve().parent
data=json.loads((folder/'boards.json').read_text())
assert (data['side'],data['colour'],data['origin'],data['size'])==(28,0,0,42)
def orbit(A):
    return {frozenset((27-u if a else u,27-v if a else v)
             for x,y in A for u,v in [(y,x) if b else (x,y)])
             for a in [0,1] for b in [0,1]}
def col(p,q,r):
    return (p[0]-q[0])*(r[1]-q[1])==(p[1]-q[1])*(r[0]-q[0])
raw=[tuple(map(int,t.split())) for t in (folder/'boards.txt').read_text().splitlines()]
sets=[]
for i,A in enumerate(data['boards']):
    s=frozenset(map(tuple,A))
    assert len(A)==len(s)==42
    assert all(0<=x<28 and 0<=y<28 and (x+y)%2==0 for x,y in s)
    assert tuple(14*x+y//2 for x,y in A)==raw[i]
    assert all(not col(*triple) for triple in itertools.combinations(s,3))
    assert len(orbit(s))==4
    assert not any(t in orbit(s) for t in sets)
    sets.append(s)
assert len(sets)==len(raw)==9
assert all(any(col(q,p,r) for p,r in itertools.combinations(s,2))
           for s in sets for x in range(28) for y in range(x%2,28,2)
           for q in [(x,y)] if q not in s)
print(len(sets),'pairwise inequivalent maximal sets, each with 42 points.')
ref=folder.parent/'boards'/'28even.json'
if ref.exists():
    old=frozenset(map(tuple,json.loads(ref.read_text())['points']))
    assert all(old not in orbit(s) for s in sets)
    print('All are inequivalent to the reference 28even.json board.')
print('Overlaps up to board symmetries',sorted(Counter(
    max(len(A&B)for B in orbit(C)) for A,C in itertools.combinations(sets,2)).items()))
def distances(A):
    return tuple(sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in itertools.combinations(A,2)))
assert len({distances(A) for A in sets})==len(sets)
if ref.exists() and (folder.parent/'halfturn28'/'sets.txt').exists():
    all_sets=set.union(*(orbit(A) for A in sets+[old]))
    for row in (folder.parent/'halfturn28'/'sets.txt').read_text().splitlines():
        p=tuple(map(int,row.split()[1:]))
        w=frozenset((i//14,2*(i%14)+i//14%2)for j in p for i in (j,391-j))
        assert len(w)==42
        assert all(not col(*triple) for triple in itertools.combinations(w,3))
        all_sets.add(w)
    assert len(all_sets)==292
    print(len(all_sets),'distinct even-color placements across the three data sources.')
    signatures={distances(A) for A in all_sets}
    assert len(signatures)==136
    print(len(signatures),'different squared-distance multisets.')
