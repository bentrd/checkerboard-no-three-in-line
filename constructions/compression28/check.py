"""Generate and optionally replay all 26 centered displacement tests."""
from itertools import combinations
from pathlib import Path
import argparse
import json
import os
import subprocess
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions.")
here = Path(__file__).resolve().parent


def images(P, n):
    for A in (P, [(y,x) for x,y in P]):
        for a in range(2):
            for b in range(2):
                yield tuple(sorted((n-1-x if a else x, n-1-y if b else y) for x,y in A))


def domains(board, dx, dy, colour):
    n = board["side"]
    for x,y in board["points"]:
        D = []
        for i in range(-4, 5):
            for j in range(-4, 5):
                if abs(2*i+n-28)>dx or abs(2*j+n-28)>dy:
                    continue
                u,v = x+i,y+j
                if 0<=u<28 and 0<=v<28 and (u+v)%2==colour:
                    if colour:
                        u=27-u
                    D.append(14*u+v//2)
        yield sorted(D)


def setup():
    B=json.loads((here/"boards.json").read_text())
    assert len(B)==7
    states=set()
    for i,board in enumerate(B):
        n = board["side"]
        assert n==(29 if i<6 else 30)
        P=list(map(tuple,board["points"]))
        assert len(set(P))==len(P)==44
        assert all(0<=x<n and 0<=y<n and (x+y)%2==board["colour"] for x,y in P)
        assert all((x-u)*(b-v)!=(y-v)*(a-u)
                   for (x,y),(a,b),(u,v) in combinations(P,3))
        if i<6:
            assert {(28-y,x) for x,y in P}==set(P)
            states.update(images(P,n))
    assert len(states)==12
    raw=list(map(int,(here/"prices.txt").read_text().split()))
    assert len(raw)==83
    x=raw[:28]
    u=[max(t,0) for t in raw[28:56]]
    v=[max(t,0) for t in raw[56:]]
    assert min(x)>=0 and 2*(2*sum(x)+sum(u)+sum(v))-43*694==762
    assert min(x[a]+x[b]+u[(a+b)//2]+v[13+(a-b)//2]
               for a in range(28) for b in range(a%2,28,2))>=694
    cases=[(6,2,2,c) for c in range(2)]
    cases.extend((i,dx,dy,c) for dx,dy in [(5,1),(1,5)] for i in range(6) for c in range(2))
    rows=[]
    for i,dx,dy,c in cases:
        row=[i,dx,dy,c]
        for D in domains(B[i],dx,dy,c):
            row.extend([len(D),*D])
        rows.append(" ".join(map(str,row)))
    expected=(here/"nodes.txt").read_text().splitlines()
    assert len(expected)==len(cases)
    total=0
    for j,(case,line) in enumerate(zip(cases,expected)):
        a,b,x,y,c,result,nodes=map(int,line.split())
        assert a==j and (b,x,y,c)==case and result==0 and nodes>0
        total+=nodes
    print(len(cases),"cases with",total,"recorded calls.")
    return "\n".join(rows)+"\n",expected


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--replay",action="store_true")
    args=p.parse_args()
    data,expected=setup()
    if args.replay:
        with tempfile.TemporaryDirectory() as d:
            exe=Path(d)/"search"
            subprocess.run([os.environ.get("CXX","g++"),"-O3","-march=native","-std=c++17",
                            str(here/"shrink.cpp"),"-o",str(exe)],check=True)
            out=subprocess.run([exe],input=data,text=True,
                               check=True,capture_output=True,cwd=here)
            assert out.stdout.splitlines()==expected
            print("Replayed all tests successfully.")
