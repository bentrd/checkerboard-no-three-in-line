"""Verify examples, the quarter-turn calculation and the 28-board records."""
import io
import json
import subprocess
import tempfile
from collections import Counter
from itertools import combinations
from pathlib import Path
from prices import words, halfturn
from replay import compile_cpp, check_reflections

ROOT=Path(__file__).resolve().parent


def geometry(points,n,color):
    points=list(map(tuple,points))
    assert len(set(points))==len(points)
    assert all(0<=x<n and 0<=y<n and (x+y)%2==color for x,y in points)
    assert all((u-x)*(b-y)!=(v-y)*(a-x)
               for (x,y),(u,v),(a,b) in combinations(points,3))
    return frozenset(points)


def target(n):
    def cubic(x):
        return 401*x**3-1744*x*x*n+2240*x*n*n-768*n**3
    # The polynomial is strictly decreasing on [1.5,1.65].
    k=1576823*n//1000000
    assert 30*n<=20*k<20*(k+1)<=33*n and cubic(k)>0>cubic(k+1)
    return k-1


def examples():
    for path in sorted((ROOT/'boards').glob('*.json')):
        data=json.loads(path.read_text())
        n=data['side']
        color=data['colour']
        w=geometry(data['points'],n,color)
        assert len(w)==data['size'] and data['origin']==0
        if n in (29,39,41):
            assert {(n-1-y,x) for x,y in w}==w
        if n==30:
            assert {(n-1-x,n-1-y) for x,y in w}==w
        print(f'{path.name}  {len(w)} points  target {target(n)}  verified',flush=True)


def extension_test(w,c):
    # Every pair blocking p is disjoint from every other blocking pair.
    # This follows because w has no collinear triple.
    from math import gcd
    for x in range(-6,35):
        for y in range(-6,35):
            if (x+y)%2!=c or (x,y) in w:
                continue
            slopes=set()
            for u,v in w:
                a,b=u-x,v-y
                g=gcd(a,b)
                if a<0 or (a==0 and b<0):
                    g=-g
                slopes.add((a//g,b//g))
            assert len(w)-len(slopes) >= 1+(-4<=x<=32 and -4<=y<=32)


def quarter(tmp):
    exe=compile_cpp(tmp,'quarter/qexact')
    for spec in (ROOT/'quarter'/'weights.txt').read_text().splitlines():
        n,c,k,fee,*prices=map(int,spec.split())
        h=n//2
        a,p=prices[:h+1],prices[h+1:]
        assert len(p)==h+1-c and min(a)>=0 and n%2==1
        assert 4*(k-1)<target(n)<=4*k
        assert all(a[x]+a[y]+p[(x+y)//2]+p[abs(x-y)//2]>=fee
                   for x in range(1,h+1) for y in range(h+1) if (x+y)%2==c)
        lim=[2]*len(p)
        if c==0:
            lim[0]=1
        B=2*sum(a)-a[0]+sum(m*max(0,t)for m,t in zip(lim,p))-k*fee
        assert 0<=B<=3000
        profiles=sorted(words(p,lim,2*k,B))
        text=io.StringIO()
        print(spec,file=text)
        for loss,profile in profiles:
            print(B-loss,*profile,file=text)
        run=subprocess.run([exe],input=text.getvalue(),text=True,capture_output=True,check=True)
        last=run.stderr.strip().splitlines()[-1].split()
        assert int(last[0])==len(profiles)
        found=set()
        for row in run.stdout.splitlines():
            assert row.startswith('solution ')
            w=geometry([tuple(map(int,t.split(','))) for t in row.split()[1:]],n,c)
            assert len(w)==4*k and {(n-1-y,x)for x,y in w}==w and w not in found
            if n==29:
                extension_test(w,c)
            found.add(w)
        assert int(last[3])==len(found)
        if n in (39,41):
            assert not found
        else:
            assert len(found)==(2 if c==0 else 10)
        print('Quarter-turn',n,c,'profiles',len(profiles),'nodes',last[2],'sets',len(found),flush=True)


def trades(tmp):
    exe=compile_cpp(tmp,'halfturn28/trade',['-march=native'])
    rows=io.StringIO()
    seeds=set()
    def save(S):
        assert len(S)==42
        transposed={14*(2*(i%14)+(i//14)%2)+(i//14)//2 for i in S}
        key=min(tuple(sorted(S)),tuple(sorted(transposed)))
        if key not in seeds:
            print(*sorted(S),file=rows)
            seeds.add(key)
    save({14*x+y//2 for x,y in json.loads((ROOT/'boards/28even.json').read_text())['points']})
    for line in (ROOT/'halfturn28/sets.txt').read_text().splitlines():
        p=set(map(int,line.split()[1:]))
        save(p|{391-i for i in p})
    assert len(seeds)==127
    run=subprocess.run([exe,'7'],input=rows.getvalue(),text=True,capture_output=True,check=True)
    records=[' '.join(l.split()[:9]) for l in run.stdout.splitlines()]
    assert len(records)==127
    assert all(l.split()[:2]==[str(i),'checked'] for i,l in enumerate(records,1))
    assert records==(ROOT/'halfturn28/trades.txt').read_text().splitlines()
    print('No 43-point extension after at most seven deletions in any of 127 seeds.',flush=True)


def diagonal(tmp):
    folder=ROOT/'diagonal28'
    exe=compile_cpp(tmp,'diagonal28/search')
    output=''.join(subprocess.check_output([exe,str(c)],cwd=folder,text=True) for c in [0,1])
    assert output==(folder/'results.txt').read_text()
    print(output.strip(),flush=True)


def vertical(tmp):
    folder=ROOT/'vertical28'
    exe=compile_cpp(tmp,'vertical28/search',['-march=native'])
    output=subprocess.check_output([exe],cwd=folder,text=True)
    assert output==(folder/'results.txt').read_text()
    print(output.strip(),flush=True)


def ht_records():
    folder=ROOT/'halfturn28'
    ledger=[tuple(map(int,s.split())) for s in (folder/'ledger.txt').read_text().splitlines()]
    sets=[tuple(map(int,s.split())) for s in (folder/'sets.txt').read_text().splitlines()]
    jobs=halfturn()
    assert len(ledger)==len(jobs)==5264
    for i,(tag,b,visits) in enumerate(ledger,1):
        assert tag==i and b==jobs[i-1][0] and visits>=1
    assert sum(t for _,_,t in ledger)==3650611270
    S=set()
    for tag,*indices in sets:
        assert 1<=tag<=len(jobs)
        assert len(indices)==len(set(indices))==21 and all(0<=i<196 for i in indices)
        w=[(i//14,2*(i%14)+(i//14)%2) for i in indices]
        p,q=[0]*14,[0]*14
        for x,y in w:
            p[min(x+y,54-x-y)//2]+=1
            q[13-abs(x-y)//2]+=1
        assert [p,q]==list(jobs[tag-1][1:])
        geometry(w+[(27-x,27-y) for x,y in w],28,0)
        S.add(frozenset(indices))
    assert len(S)==len(sets)==252
    counts=Counter(s-{i} for s in S for i in s)
    assert Counter(counts.values())==Counter({1:5280,2:6})
    print('Half-turn records verified. 252 sets, no 20-pair subset with three extensions.',flush=True)
    return jobs,ledger,sets


def half_replay(tmp, mode, start=1, end=5264):
    from prices import P,Q,HALF
    jobs,ledger,sets=ht_records()
    if mode=='records':
        return
    assert 1<=start<=end<=len(jobs)
    data=io.StringIO()
    print(*P,*Q,*HALF,file=data)
    for remaining,p,q in jobs:
        print(remaining,*p,*q,file=data)
    source='rfast' if mode=='fast' else 'rot'
    exe=compile_cpp(tmp,'halfturn28/'+source,['-march=native'])
    run=subprocess.run([exe,str(start),str(end)],input=data.getvalue(),text=True,
                       capture_output=True,check=True)
    lines=run.stderr.strip().splitlines()
    assert len(lines)==end-start+1
    for j,line in enumerate(lines,start):
        tag,b,nodes=map(int,line.split()[:3])
        assert (tag,b)==ledger[j-1][:2] and nodes>0
        if mode=='fast':
            assert nodes==ledger[j-1][2]
    def normalize(row):
        return row[0],tuple(sorted(row[1:]))
    actual=[normalize(tuple(map(int,row.split())))for row in run.stdout.splitlines()]
    expected=[normalize(row)for row in sets if start<=row[0]<=end]
    assert sorted(actual)==sorted(expected)
    print(f'Exhaustive agreement on half-turn profiles {start} through {end}.',flush=True)


if __name__=='__main__':
    import argparse
    import sys
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--half',choices=['fast','scalar','records'],default='records')
    parser.add_argument('--start',type=int,default=1)
    parser.add_argument('--end',type=int,default=5264)
    parser.add_argument('--quarter',action='store_true')
    parser.add_argument('--diagonal',action='store_true')
    parser.add_argument('--vertical',action='store_true')
    parser.add_argument('--trades',action='store_true')
    args=parser.parse_args()
    examples()
    with tempfile.TemporaryDirectory() as tmp:
        half_replay(tmp, args.half,args.start,args.end)
        if args.quarter:
            quarter(tmp)
        if args.diagonal:
            diagonal(tmp)
        if args.trades:
            trades(tmp)
        if args.vertical:
            vertical(tmp)
    subprocess.run([sys.executable,str(ROOT/'board30'/'replay.py')],check=True)
