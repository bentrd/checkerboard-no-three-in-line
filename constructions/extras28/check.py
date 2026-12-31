"""Verify explicit 42-point placements and 43-point single-triple witnesses."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from math import gcd
import argparse
import json
import runpy

if not __debug__:
    raise RuntimeError("Enable Python assertions.")
folder=Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text())


def decode(i):
    return i//14,2*(i%14)+(i//14)%2


def images(P):
    for Q in (P,[(y,x) for x,y in P]):
        yield tuple(sorted(Q))
        yield tuple(sorted((27-x,27-y) for x,y in Q))


def check_points(A,n):
    P=tuple(sorted(map(tuple,A)))
    assert len(set(P))==len(P)==n
    assert all(type(x) is int and type(y) is int and
               0<=x<28 and 0<=y<28 and (x+y)%2==0 for x,y in P)
    return P


def col(p,q,r):
    return (p[0]-q[0])*(r[1]-q[1])==(p[1]-q[1])*(r[0]-q[0])


def line(p,q,r):
    assert col(p,q,r)
    a,b=q[1]-p[1],p[0]-q[0]
    g=gcd(a,b)
    if a<0 or a==0 and b<0:
        g=-g
    a,b=a//g,b//g
    return a,b,a*p[0]+b*p[1]


def distances(P):
    return tuple(sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in combinations(P,2)))


def scan_near(items):
    needed=set()
    seen=set()
    deletions=set()
    for item in items:
        P=check_points(item['points'],43)
        rep=min(images(P))
        assert rep not in seen
        seen.add(rep)
        bad=[t for t in combinations(P,3) if col(*t)]
        assert len(bad)==1 and tuple(sorted(map(tuple,item['triple'])))==bad[0]
        needed.update(line(*t) for t in images(bad[0]))
        deletions.update(tuple(p for p in P if p!=q) for q in bad[0])
    return needed,deletions


def projections(p):
    x,y=p
    return (x,y,x+y,x-y)


def candidate_holes(P):
    occupied=Counter(it for p in P for it in enumerate(projections(p)))
    return {q for q in map(decode, range(392))
            if q not in P and all(occupied[it]==1 for it in enumerate(projections(q)))}


def main(root):
    data=read(folder/'forty2.json')
    assert (data['side'],data['size'],data['origin'],data['colour'])==(28,42,0,0)
    rows=[tuple(map(int,row.split())) for row in (folder/'boards.txt').read_text().splitlines()]
    assert len(data['boards'])==len(rows)==88
    sig=set()
    boards=set()
    for A,raw in zip(data['boards'],rows):
        P=check_points(A,42)
        assert tuple(14*x+y//2 for x,y in P)==raw
        assert all(not col(*t) for t in combinations(P,3))
        d=distances(P)
        assert d not in sig
        sig.add(d)
        assert len(set(images(P)))==4
        boards.update(images(P))
        assert all(any(col(decode(i),p,q) for p,q in combinations(P,2))
                   for i in set(range(392))-set(raw))
    print(len(sig),"new distance multisets of maximal 42-point sets, with",len(boards),"placements.")
    near=read(folder/'single.json')
    assert len(near)==8
    lines,removed=scan_near(near)
    sets43=[set(map(tuple,item['points'])) for item in near]
    oblique,=[P for P in sets43 if {(1,21),(3,11),(5,1)}<=P]
    assert (oblique-{(1,21)})|{(6,16)} in sets43
    print(len(near),"sets of 43 with exactly one triple each.")
    print("Necessary restrictions (a,b,c) for ax+by=c",sorted(lines))
    if (root/'pools'/'check.py').exists() and (root/'further28'/'boards.txt').exists():
        old=runpy.run_path(str(root/'pools'/'check.py'))['sets'](root)
        previous={tuple(sorted(decode(i) for i in S)) for S in old}
        for row in (root/'further28'/'boards.txt').read_text().splitlines():
            previous.update(images([decode(i) for i in map(int,row.split())]))
        assert len(previous)==500
        previous_sig={distances(P) for P in previous}
        assert len(previous_sig)==188
        assert sig.isdisjoint(previous_sig)
        assert removed<=previous|boards
        assert len(sig|previous_sig)==276 and len(previous|boards)==852
        holes=Counter(len(candidate_holes(P)) for P in previous|boards)
        assert holes=={0:832,1:20}
        print("Number of candidate holes per placement and frequency",sorted(holes.items()))
        print(len(sig|previous_sig),"total distance multisets and",len(previous|boards),"placements per color.")
        prior=read(root/'harvest28'/'near.json')+read(root/'further28'/'near.json')
        older,_=scan_near(prior)
        assert len(older)==8
        all_lines,_=scan_near(prior+near)
        assert all_lines==older|lines
        expected={(a,b,c) for a,b in [(1,0),(0,1)] for c in (1,2,25,26)}
        expected.update((1,1,c) for c in (20,22,24,30,32,34))
        expected.update((1,-1,c) for c in (-12,-10,-4,-2,2,4,10,12))
        expected.update((a,b,c) for a,b in [(5,1),(1,5)] for c in (26,136))
        assert all_lines==expected
        print(len(all_lines),"necessary individual lines including earlier results.")
        print("Additional lines",sorted(lines-older))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,default=folder.parent)
    main(parser.parse_args().root)
