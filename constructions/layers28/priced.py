"""Outer vacancy price bound. Run from this directory, or pass --emit for just the margins."""
from functools import lru_cache
from itertools import product, combinations_with_replacement
from pathlib import Path
import argparse
import gzip
import subprocess
import sys
import tempfile

import verify as v

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import prices

MINIMUM = 668


def high_price():
    """Only the cheapest diagonal pair is possible when the boundary pays this much."""
    budget = 762 - MINIMUM
    sums = list(prices.words(prices.SUM,[2]*28,43,budget))
    difs = list(prices.words(prices.DIF,[2]*27,43,budget))
    profiles = set()
    for (a,x),(b,y) in product(sums,difs):
        if a+b <= budget:
            profiles.add((a+b,tuple(x+y)))
    diag = v.diagonals()
    orbit = {(68,tuple(diag[:28][::a]+diag[28:][::b])) for a,b in product([1,-1],repeat=2)}
    assert profiles == orbit
    return diag


@lru_cache(None)
def inner(k,first,second):
    entries = []
    for code in v.complete(6,k,first,second):
        c = sum(prices.AXIS[i]*((code >> (2*i)) & 3) for i in range(6,22))
        e = sum((code >> (2*i)) & 3 for i in range(7,22,2))
        entries.append((c,e,code))
    return entries


def completions(hs):
    energy = sum((27-2*h)**2 for h in hs)
    budget = 694 - sum(prices.AXIS[h] for h in hs)
    remainder = 2658-energy
    for pieces in product(*(v.options(h,hs.count(h)) for h in sorted(set(hs)))):
        outer = sorted(sum(pieces,()))
        x = [i for i in outer if i<28]
        y = [i-28 for i in outer if i>=28]
        xx = sum(1 << (2*i) for i in x)
        yy = sum(1 << (2*i) for i in y)
        fx = -43-sum(v.U[i] for i in x)
        fy =   1-sum(v.U[i] for i in y)
        diff = sum(i%2 for i in x)-sum(i%2 for i in y)
        m,n = 13-len(x),13-len(y)
        zx = sum(sorted([q*q for q in v.U]*2)[:m])
        zy = sum(sorted([q*q for q in v.U]*2)[:n])
        for z in range(zx,remainder-zy+1,8):
            if m*z<fx*fx or n*(remainder-z)<fy*fy:
                continue
            left = inner(m,fx,z)
            if not left:
                continue
            right = inner(n,fy,remainder-z)
            if not right:
                continue
            for c,e,a in left:
                if c>budget:
                    continue
                for d,j,b in right:
                    if j==e+diff and c+d<=budget:
                        yield a+xx,b+yy


def patterns():
    # Keep the more expensive group first to match the original two runs.
    for low,high in ((674,694),(MINIMUM,673)):
        for k in range(9):
            for hs in combinations_with_replacement(range(6),k):
                w = sum(prices.AXIS[h] for h in hs)
                energy = sum((27-2*h)**2 for h in hs)
                if low<=w<=high and energy+sum(v.slots[:26-k])<=2658 and energy<v.LIMIT:
                    yield hs


def instance():
    prices.verify()
    rows = [high_price()]
    for i,hs in enumerate(patterns()):
        pairs = list(completions(hs))
        rows.append((i,len(pairs)))
        rows.extend(pairs)
    return ''.join(' '.join(map(str,row))+'\n' for row in rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit', action='store_true')
    parser.add_argument('--scalar', action='store_true')
    args = parser.parse_args()
    data = instance()
    if args.emit:
        print(data,end='')
        return
    folder = HERE.parent/'alternative28'
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        (tmp/'allprices').write_bytes(gzip.decompress((folder/'allprices.gz').read_bytes()))
        exe = tmp/'test'
        options = [] if args.scalar else ['-march=native','-DVECTORIZED']
        subprocess.run(['g++','-std=c++17','-O3',*options,'-I',folder,
                        HERE/'test.cpp','-o',exe],check=True)
        result = subprocess.check_output([exe],text=True,input=data,cwd=tmp)
    assert result == (HERE/'priced.txt').read_text()
    rows = [list(map(int,l.split())) for l in result.splitlines()]
    print(len(rows), 'patterns, totals', *[sum(col) for col in list(zip(*rows))[1:]])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
