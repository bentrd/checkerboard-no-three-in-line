"""Recheck explicit placement data using determinants."""
from pathlib import Path
from itertools import combinations as choose
import json
import runpy

here=Path(__file__).resolve().parent
root=here.parent
base=runpy.run_path(str(root/'pools'/'check.py'))
old=base['sets'](root)
points=base['points']
images=base['images']

def distances(P):
    return tuple(sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in choose(P,2)))

def col(a,b,c):
    return (a[0]-b[0])*(c[1]-b[1])==(a[1]-b[1])*(c[0]-b[0])

def identifier(P,n):
    assert len(set(P))==len(P)==n
    assert all(0<=x<28 and 0<=y<28 and (x+y)%2==0 for x,y in P)
    return tuple(sorted(14*x+y//2 for x,y in P))

if __name__=='__main__':
    assert __debug__
    sig={distances([points[j]for j in t]) for t in old}
    placements=set(old)
    data=json.loads((here/'forty2.json').read_text())
    assert (data['side'],data['colour'],data['origin'],data['size'])==(28,0,0,42)
    rows=[tuple(map(int,t.split())) for t in (here/'boards.txt').read_text().splitlines()]
    assert len(rows)==len(data['boards'])==28
    for A,raw in zip(data['boards'],rows):
        P=list(map(tuple,A))
        assert identifier(P,42)==raw
        assert all(not col(*t) for t in choose(P,3))
        assert len(set(images(raw)))==4
        d=distances(P)
        assert d not in sig
        sig.add(d)
        placements.update(images(raw))
        assert all(any(col(points[i],a,b) for a,b in choose(P,2)) for i in set(range(392))-set(raw))
    assert len(placements)==500 and len(sig)==188
    print(len(rows),'verified additions,',len(placements),'placements,',len(sig),'distance classes.')
    near=json.loads((here/'near.json').read_text())
    assert len(near)==2
    assert {x-y for x,y in near[1]['triple']} == {-2}
    assert {x+y for x,y in near[0]['triple']} == {24}
    for item in near:
        P=list(map(tuple,item['points']))
        raw=identifier(P,43)
        bad=[t for t in choose(P,3) if col(*t)]
        assert len(bad)==1 and sorted(bad[0])==sorted(map(tuple,item['triple']))
        for q in bad[0]:
            assert identifier(list(set(P)-{q}),42) in placements
    print(len(near),'different 43-point placements with one triple each.')
