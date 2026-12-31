"""The 27 by 28 case of a one-color 43-set. Fixed x=27 empty on the padded board."""
import argparse
import gzip
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0,str(root))
from prices import words, verify, AXIS, SUM, DIF


def rows(p):
    return [tuple(map(int,t.split())) for t in p.read_text().splitlines()]


def prices():
    bank = rows(root/'sieve28'/'cuts.txt')
    assert len(bank) == 207
    for v in bank:
        assert len(v) == 111 and min(v[55:]) >= 0
        u,w,x,y = v[:28],v[28:55],v[55:83],v[83:]
        for t in (v, u+w[::-1]+y+x, u[::-1]+w+y[::-1]+x[::-1],
                  u[::-1]+w[::-1]+x[::-1]+y[::-1]):
            assert all(t[(i+j)//2]+t[41+(i-j)//2]+t[55+i]+t[83+j] >= 0
                       for i in range(28) for j in range(i%2,28,2))
            yield t


def generate(cuts):
    verify()
    assert 762-2*AXIS[27] == 282
    a = list(words(SUM,[2]*27+[0],43,282))
    b = list(words(DIF,[2]*27,43,282))
    assert (len(a),len(b)) == (86,232)
    cases = sorted((762-i-j,*u,*v) for i,u in a for j,v in b
                   if i+j <= 282 and u[:-1] <= v[::-1])
    assert len(cases) == 544
    target = (2,)*27 + (0,) + (2,)*28
    def slack(t,c):
        return sum(x*y for x,y in zip(t[1:]+target,c))
    kept = [t for t in cases if all(slack(t,c) >= 0 for c in cuts)]
    assert len(kept) == 64
    return kept,slack


def analyze(kept,slack,cuts,ledger):
    excluded = {i for i,*_ in ledger}
    assert len(excluded) == len(ledger) == 44
    assert all(0 <= i < 64 and 0 <= t <= c <= n and t <= v for i,n,c,t,v in ledger)
    centers = set()
    bounds = []
    for i, t in enumerate(kept):
        if i in excluded:
            continue
        p,q = t[1:28],t[29:][::-1]
        assert t[28] == 0 and p <= q and sum(p) == sum(q) == 43
        assert p.count(1)+q.count(1) <= 6
        assert all(w[k] == 2 for w in (p,q) for k in range(5,22))
        for col in (55,81,83,84,109,110):
            assert any(slack(t,c) < c[col] for c in cuts)
        a,b = (sum((2*j-26)*k for j,k in enumerate(w)) for w in (p,q))
        x,y = a-b,a+b-43
        centers.add((x,y))
        bounds.append(min(x*x+y*y, (43-abs(x))**2+(43-abs(y))**2))
    assert centers == {(0,-3),(0,1),(0,5),(2,-1),(2,3),(4,-3),(4,1),(4,5),
                       (42,43),(44,-43)}
    assert max(bounds) == 41
    print('Remaining indices', sorted(set(range(64))-excluded))
    print('Centroid offsets times 86', sorted(centers))
    print('Axial alternatives, nonnegative budgets, trees, visits',
          *[sum(col) for col in list(zip(*ledger))[1:]])


def replay(data,ledger,fast):
    folder = root/'alternative28'
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        (tmp/'cuts.txt').write_bytes((root/'sieve28'/'cuts.txt').read_bytes())
        (tmp/'allprices').write_bytes(gzip.decompress((folder/'allprices.gz').read_bytes()))
        (tmp/'ids').write_text(''.join(f'{r[0]}\n' for r in ledger))
        flags = ['-march=native','-DVECTORIZED'] if fast else []
        exe = tmp/'verify'
        subprocess.run(['g++','-O3','-std=c++17','-DNARROW',*flags,
                        folder/'alternative.cpp','-o',exe],check=True)
        with (tmp/'actual').open('wb') as f:
            subprocess.run([exe,'ids'],cwd=tmp,input=data,stdout=f,check=True)
        assert rows(tmp/'actual') == ledger
        print('Matched',len(ledger),'complete exclusions.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fast', action='store_true', help='AVX-512BW and AVX-512DQ')
    options = parser.add_mutually_exclusive_group()
    options.add_argument('--records-only',action='store_true')
    options.add_argument('--smoke',action='store_true')
    options.add_argument('--emit',action='store_true')
    args = parser.parse_args()
    cuts = list(prices())
    kept,slack = generate(cuts)
    data = ''.join(' '.join(map(str,t))+'\n' for t in kept).encode()
    if args.emit:
        sys.stdout.buffer.write(data)
        sys.exit()
    ledger = rows(here/'records.txt')
    analyze(kept,slack,cuts,ledger)
    if args.records_only:
        print('Transcript read only. The exhaustive stage was skipped.')
    elif args.smoke:
        replay(data,sorted(ledger,key=lambda row:row[-1])[:3],args.fast)
        print('Only a sample was checked.')
    else:
        replay(data,ledger,args.fast)
