"""Static checks for 27 by 28 placements and optional closure replay."""
from itertools import combinations
from functools import lru_cache
from collections import Counter
from pathlib import Path
from argparse import ArgumentParser
import math
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent
ALL=(1<<378)-1

def xy(i):
    x,j=divmod(i,14)
    return x, 2*j+x%2

def reflect(i):
    x,j=divmod(i,14)
    return 14*(26-x)+j

def images(s):
    return {tuple(sorted(s)),tuple(sorted(map(reflect,s)))}

@lru_cache(None)
def other(i,j):
    x,y=xy(i)
    p,q=xy(j)
    a,b=p-x,q-y
    g=math.gcd(a,b)
    a//=g
    b//=g
    if (a+b)%2:
        a*=2
        b*=2
    mask=0
    for direction in [-1,1]:
        p,q=x+direction*a,y+direction*b
        while 0<=p<=27 and 0<=q<=27:
            mask |= 1<<(14*p+q//2)
            p+=direction*a
            q+=direction*b
    return mask & ~(1<<j)

def read(path):
    rows=[tuple(map(int,s.split())) for s in path.read_text().splitlines()]
    assert len(rows)==len(set(rows))
    return rows

def check(rows):
    labeled=set()
    signatures=set()
    dimensions=Counter()
    for s in rows:
        assert len(set(s))==len(s)==41 and min(s)>=0 and max(s)<378
        assert s==min(images(s))
        occ=sum(1<<p for p in s)
        blocked=0
        for i,j in combinations(s,2):
            blocked|=other(i,j)
        assert blocked&ALL==ALL^occ
        points=[xy(p) for p in s]
        x,y=zip(*points)
        dimensions[(max(x)-min(x)+1,max(y)-min(y)+1)]+=1
        signatures.add(tuple(sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in combinations(points,2))))
        labeled.update(images(s))
    print("Maximal 41-sets",len(rows),"representatives",len(labeled),"labeled",len(signatures),"distance signatures.")
    print("Dimensions",dict(dimensions))
    return labeled

def square_images(s):
    t=tuple(14*y+x//2 for x,y in map(xy,s))
    return {tuple(sorted(z))for p in (s,t)for z in (p,tuple(391-i for i in p))}

def transfer(labeled,known):
    found=set()
    for s in labeled:
        mask=((1<<392)-1)^ALL
        for i,j in combinations(s,2):
            mask&=~other(i,j)
            if not mask:break
        assert mask.bit_count()<=1
        if mask:
            z=s+(mask.bit_length()-1,)
            found.add(min(square_images(z)))
    print("Square extensions",len(found),"new",len(found-known))
    return sorted(found-known)

def save(path,rows):
    path.write_text(''.join(' '.join(map(str,row))+'\n'for row in rows))

def check26():
    import json
    from math import comb
    for e in range(2):
        data=json.loads((HERE/f'26x28-{e}.json').read_text())
        assert (data['width'],data['height'],data['color'])==(26,28,e)
        p=[tuple(v)for v in data['points']]
        assert len(p)==len(set(p))==41
        assert all(type(x)==type(y)==int and 0<=x<26 and 0<=y<28 and (x+y)%2==e for x,y in p)
        ct=0
        for (a,b),(c,d),(f,g) in combinations(p,3):
            assert (a-c)*(b-g)!=(a-f)*(b-d)
            ct+=1
        assert ct==comb(41,3)
    print("26 by 28 checked on both colors,",ct,"determinants each.")

def squarecheck(rect,starts,full):
    initial={s[:41]for s in starts}
    for s in rect:
        initial.update(min(square_images(t))for t in images(s))
    out=read(HERE/'squaresets.txt')
    assert set(starts)<=set(out)
    labels=set()
    signatures=set()
    for s in out:
        assert len(set(s))==len(s)==42 and min(s)>=0 and max(s)<392
        assert min(square_images(s))==s
        occ=sum(1<<p for p in s)
        blocked=0
        for i,j in combinations(s,2):
            blocked|=other(i,j)
        assert blocked==((1<<392)-1)^occ
        labels.update(square_images(s))
        pts=list(map(xy,s))
        signatures.add(tuple(sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in combinations(pts,2))))
    assert len(signatures)==len(out)
    trace=(HERE/'squaretrace.txt').read_text().splitlines()
    a,b,c=[s.split()for s in trace]
    assert a[::2]==['seeds','components','orbits']
    assert [b[0],b[3]]==['labeled','representatives']
    assert c[0]=='extensions'
    ns,nc,no=map(int,a[1::2])
    n41,n42,nr=map(int,[b[1],b[2],b[4]])
    hist=list(map(int,c[1:]))
    assert len(hist)==8 and hist[-1]==0
    assert ns==len(initial) and 1<=nc<=ns
    assert no<=n41<=4*no and n41==sum(hist)
    assert 42*n42==sum(i*n for i,n in enumerate(hist))
    assert n42==len(labels) and nr==len(out)
    print("Square search",len(initial),"seeds,",n41,"labeled 41-sets,",n42,"labeled 42-sets,",nr,"distance signatures.")
    if full:
        data=''.join(' '.join(map(str,row))+'\n'for row in sorted(initial))
        replay(data,out,trace,28)

def replay(inputs,rows,trace,width=27):
    with tempfile.TemporaryDirectory() as work:
        exe=Path(work)/'closure'
        subprocess.run(['g++','-std=c++17','-O3','-march=native',f'-DWIDTH={width}',*(['-DFIVE'] if width==28 else []),str(HERE/'closure.cpp'),'-o',str(exe)],check=True)
        result=subprocess.run([exe,str(width+13)],input=inputs,text=True,capture_output=True)
        if result.returncode:
            print(result.stderr[-1500:])
            result.check_returncode()
        assert sorted(tuple(map(int,s.split()))for s in result.stdout.splitlines())==sorted(rows)
        assert result.stderr.splitlines()[-4:-1]==trace
        if width==28:
            assert result.stderr.splitlines()[-5]==(HERE/'fivetrace.txt').read_text().strip()
    print("Closure replay matched.")

def six():
    with tempfile.TemporaryDirectory() as work:
        exe=Path(work)/'test'
        subprocess.run(['g++','-std=c++17','-O3','-march=native',str(HERE/'six.cpp'),'-o',str(exe)],check=True)
        s=(HERE/'squaresets.txt').read_text()
        result=subprocess.run([exe],input=s,text=True,capture_output=True)
        if result.returncode:
            print(result.stdout[-1000:])
            result.check_returncode()
        assert result.stdout==(HERE/'sixtrace.txt').read_text()
        print("Six-deletion test matched.")

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser=ArgumentParser()
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--square',type=Path)
    args=parser.parse_args()
    check26()
    rows=read(HERE/'rectsets.txt')
    labels=check(rows)
    seeds=read(HERE/'rect40.txt')
    basis=set(seeds)
    square=read(HERE/'all42.txt')
    for s in square:
        assert len(set(s))==len(s)==42 and min(s)>=0 and max(s)<392
        occupied=sum(1<<p for p in s)
        assert not any(other(i,j)&occupied for i,j in combinations(s,2))
        for t in square_images(s):
            assert t[39]<378 and min(images(t[:40])) in basis
    print("All edge trims checked",len(square),"square representatives.")
    inputs=read(HERE/'rectstarts.txt')
    assert set(inputs)<=set(rows)
    generated={min(images(t[:40])) for t in inputs}
    generated.update(min(images(t[:40])) for s in square for t in square_images(s))
    assert basis==generated
    trace=(HERE/'recttrace.txt').read_text().splitlines()
    a,b,c=[s.split()for s in trace]
    assert a[::2]==['seeds','components','orbits']
    assert [b[0],b[3]]==['labeled','representatives']
    assert c[0]=='extensions'
    ns,nc,no=map(int,a[1::2])
    n40,n41,nr=map(int,[b[1],b[2],b[4]])
    hist=list(map(int,c[1:]))
    assert len(hist)==8 and hist[-1]==0
    assert ns==len(seeds) and 1<=nc<=ns
    assert no<=n40<=2*no and n40==sum(hist)
    assert 41*n41==sum(i*n for i,n in enumerate(hist))
    assert n41==len(labels) and nr==len(rows)
    print("Reached labeled 40-sets",n40)
    extra=transfer(labels,set(read(args.square)) if args.square else set(square))
    if args.square:
        print("Additional square placements")
        for row in extra:
            print(*row)
    squarecheck(rows,square,args.full)
    if args.full:
        six()
        replay((HERE/'rect40.txt').read_text(),rows,trace)
    else:
        print("Static checks only. Use --full for closure.")

if __name__=='__main__':
    main()
