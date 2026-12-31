"""Verify the explicit placements, dimensions covered and optional full replay."""
import argparse
from itertools import combinations
import json
import os
from pathlib import Path
import subprocess
import tempfile

if not __debug__:
    raise RuntimeError('Enable Python assertions.')
here=Path(__file__).resolve().parent
def passes(m,n):
    return 3*(m*n-m%2)*(n-m)>=2*m*(m*m-1)

def verify():
    data=json.loads((here/'witnesses.json').read_text())
    lines=(here/'cases.txt').read_text().splitlines()
    assert data and lines
    stream=iter(lines)
    print('M N colour cases nodes')
    for m,d in enumerate(data,1):
        assert d['M']==m
        n0=d['N']
        assert m<=n0<=31 and passes(m,n0)
        count=total=0
        for n in range(m,n0+1):
            if not passes(m,n):
                continue
            for c in range(1+((m & n)&1)):
                a,b,e,ok,nodes,budget,*ids=map(int,next(stream).split())
                assert (a,b,e)==(m,n,c)
                count+=1
                total+=nodes
                if ok==0:
                    assert not ids
                    continue
                assert ok==1 and n==n0 and c==d['colour']
                points=sorted([p//100,p%100] for p in ids)
                assert points==d['points']
                assert len(points)==len(set(map(tuple,points)))==2*m
                assert all(0<=x<m and 0<=y<n and (x+y)%2==c for x,y in points)
                assert all(sum(x==i for x,y in points)==2 for i in range(m))
                for (x,y),(a,b),(u,v) in combinations(points,3):
                    assert (x-a)*(v-b)!=(y-b)*(u-a)
                break
        assert ok==1
        print(m,n0,d['colour'],count,total)
    assert next(stream,None) is None
    return len(data),lines

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    last,lines=verify()
    if args.replay:
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'thin'
            subprocess.run([os.environ.get('CXX','g++'),'-O3','-march=native','-std=c++17',
                            here/'thin2.cpp','-o',exe],check=True)
            command=[exe,'1',str(last)]
            out=subprocess.run(command,check=True,text=True,capture_output=True)
            assert out.stdout.splitlines()==lines
        print('Reproduced all decisions and node counts.')
