"""Static checks, or an exact replay with the original public coordinate file."""
from argparse import ArgumentParser
from collections import Counter
import hashlib
from itertools import combinations
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
DIGEST = '8629c5a2385097cffe2b84cbafa47fc67c190fd8de448d6a938ef78401667d75'
ALPHABET = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,.'
DIRECT = [1668787, 942312, 378223, 99869, 13957, 995]
OTHER = [196, 64, 2, 1, 0, 0]


def xy(p):
    x,j = divmod(p,14)
    return x, 2*j+x%2


def canonical(row):
    t = tuple(14*y+x//2 for x,y in map(xy,row))
    return min(tuple(sorted(q)) for p in (row,t) for q in (p,tuple(391-i for i in p)))


def legal(points):
    assert len(set(points))==len(points)
    for (a,b),(c,d),(e,f) in combinations(points,3):
        assert (a-c)*(b-f)!=(a-e)*(b-d)


def decode(s):
    n = len(s)//2
    assert len(s)==2*n+1
    p = [(i//2,ALPHABET.index(t))for i,t in enumerate(s[1:])]
    assert Counter(y for x,y in p)=={j:2 for j in range(n)}
    return p


def check41(rows):
    assert len(rows)==len(set(rows))==21
    signatures = set()
    for row in rows:
        assert len(row)==41 and min(row)>=0 and max(row)<392
        assert row==canonical(row)
        p = list(map(xy,row))
        legal(p)
        signatures.add(tuple(sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in combinations(p,2))))
    sample = json.loads((ROOT/'example.json').read_text())
    p = decode(sample['source'])
    assert len(p)==42
    legal(p)
    q = [(a+b-7,13-a+b)for a,b in p]
    q = [(x,y)for x,y in q if 0<=x<28 and 0<=y<28]
    assert len(q)==40
    q.append(tuple(sample['extra']))
    assert all(0<=x<28 and 0<=y<28 and (x+y)%2==0 for x,y in q)
    legal(q)
    assert canonical(tuple(14*x+y//2 for x,y in q)) in rows
    print("Verified the 40+1 construction and",len(rows),"legal 41-sets with",len(signatures),"distance signatures.")
    return sample


def compile_program(folder,name):
    exe=folder/name
    subprocess.run(['g++','-std=c++17','-O3','-march=native',str(ROOT/(name+'.cpp')),'-o',str(exe)],check=True)
    return exe


def expand(folder,source,kind):
    args = [compile_program(folder,kind)]
    if kind=='direct':
        args.append('35')
    with source.open('rb') as f, tempfile.TemporaryFile() as logs:
        with subprocess.Popen(args,stdin=f,stdout=subprocess.PIPE,stderr=logs) as generator:
            result = subprocess.run([folder/'extend'],stdin=generator.stdout,capture_output=True)
            generator.stdout.close()
            generator.wait()
            logs.seek(0)
            details = logs.read().decode()
            if generator.returncode or result.returncode:
                print(details[-500:],result.stderr[-500:],result.stdout[-300:])
                raise RuntimeError('enumeration did not complete')
    lines = result.stderr.decode().splitlines()
    report = [line.split() for line in lines if ' donors ' in line]
    assert [int(r[0]) for r in report]==list(range(35,44))
    assert [int(r[2]) for r in report]==(DIRECT if kind=='direct' else OTHER)+[0,0,0]
    assert not any(int(r[4])for r in report if int(r[0])>=42)
    if kind=='direct':
        assert 'scanned 431049 listed 3104143 ' in details
    else:
        assert 'finish 431049 tried 22654814 cosets 12569009 lines 263 ' in details
    rows = []
    for line in result.stdout.splitlines():
        k,n,number,c,d,m,*t = map(int,line.split())
        assert k==len(t)==41
        rows.append(canonical(t))
    assert len(rows)==(33 if kind=='direct' else 0)
    print(kind,"checked",sum(int(r[2])for r in report),"translated clips.")
    return rows


def periodic(folder,source):
    exe=compile_program(folder,'periodic')
    actual={}
    for lo,hi in [(9,11),(12,13),(14,16),(17,86)]:
        with source.open('rb') as f:
            q = subprocess.run([exe,'43' if lo==9 else '42',str(lo),str(hi)],stdin=f,capture_output=True)
        if q.returncode or q.stdout:
            print(q.stderr[-400:],q.stdout[-400:])
            raise RuntimeError('unexpected periodic output')
        assert b'finish 431049 ' in q.stderr
        for line in q.stderr.splitlines():
            if line.split()[0].isdigit():
                n,rows,translations,large,passed,nodes,found,raw,cut = map(int,line.split())
                assert found==0 and rows*2*n*n==translations
                actual[n]=(rows,translations,large,passed,found)
    expect = {}
    for line in (ROOT/'periods.txt').read_text().splitlines():
        n,*values=map(int,line.split())
        expect[n]=tuple(values)
    assert actual==expect
    print("Periodic search checked",sum(t[1] for t in actual.values()),"oriented shifts.")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser=ArgumentParser()
    parser.add_argument('--catalog',type=Path)
    args=parser.parse_args()
    rows=[tuple(map(int,s.split()))for s in (ROOT/'sets41.txt').read_text().splitlines()]
    sample=check41(rows)
    if not args.catalog:
        print("Static checks only. Use --catalog for enumeration.")
        return
    data=args.catalog.read_bytes()
    assert hashlib.sha256(data).hexdigest()==DIGEST
    assert data.splitlines()[sample['row']-1].decode()==sample['source']
    with tempfile.TemporaryDirectory() as work:
        folder=Path(work)
        compile_program(folder,'extend')
        found=expand(folder,args.catalog,'direct')
        found+=expand(folder,args.catalog,'other')
        assert set(found)==set(rows)
        periodic(folder,args.catalog)


if __name__=='__main__':
    main()
