"""Outer vacancy moment bound at side 28, standard Python 3."""
import argparse
from collections import Counter
from functools import lru_cache
import gzip
from itertools import combinations_with_replacement, product
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
LIMIT = 2432
labels = list(range(-27,28,2))+list(range(-26,27,2))
U = list(range(-27,28,2))
depth = [min(i,27-i) for i in range(28)]
slots = sorted([u*u for u in U]*4)


def diagonals():
    # The 43 slots of lowest squared cost on each family.
    d = []
    for levels in (labels[:28], labels[28:]):
        order = sorted(levels*2, key=lambda a: (a*a, -a))
        counts = Counter(order[:43])
        d.extend(counts[h] for h in levels)
        assert order[43]**2 == order[42]**2
        changes = [v*v-u*u for v in order[43:] for u in order[:43] if v*v>u*u]
        assert min(changes) >= 80
    f = -sum(h*q for h,q in zip(labels,d))
    g = -sum(h*q*(1 if i<28 else -1) for i,(h,q) in enumerate(zip(labels,d)))
    z = 4*sum(u*u for u in U)-2*sum(q*h*h for h,q in zip(labels,d))
    assert (f,g,z) == (-43,1,2658)
    assert 9*17**2+sum(slots[:17]) > z
    assert LIMIT+sum(slots[:18]) > z-160
    return d


@lru_cache(None)
def options(h,k):
    pool = [i for i in range(56) if depth[i%28]==h]
    return [t for t in combinations_with_replacement(pool,k)
            if all(t.count(i)<=2 for i in pool)]


def patterns(costs):
    # Minimum possible squared sum for a fixed slot count and first moment.
    mins = {(0,0):0}
    for u in U*2:
        for (k,f),z in list(mins.items()):
            if k < 13:
                key = k+1, f+u
                mins[key] = min(mins.get(key,10**6),z+u*u)
    out = []
    for k in range(9):
        for hs in combinations_with_replacement(range(6),k):
            energy = sum((27-2*h)**2 for h in hs)
            if energy < LIMIT or energy+sum(slots[:26-k])>2658:
                continue
            if sum(costs[h] for h in hs)>694:
                continue
            for pieces in product(*(options(h,hs.count(h)) for h in sorted(set(hs)))):
                vs = sorted(sum(pieces,()))
                x = [U[i] for i in vs if i<28]
                y = [U[i-28] for i in vs if i>=28]
                lower = mins.get((13-len(x),-43-sum(x)),10**6)
                lower += mins.get((13-len(y),1-sum(y)),10**6)
                if lower+energy <= 2658:
                    out.append((energy,vs))
    return sorted(out, key=lambda p:(-p[0],p[1]))


@lru_cache(None)
def complete(j,k,f,z):
    # List all fillings with k slots, first moment f and square sum z.
    if k==0:
        return (0,) if f==z==0 else ()
    if 2*(22-j)<k or k*z<f*f:
        return ()
    result = []
    u = U[j]
    for l in range(min(2,k)+1):
        for tail in complete(j+1,k-l,f-u*l,z-u*u*l):
            result.append((l << (2*j)) | tail)
    return tuple(result)


def alternatives(energy, vs):
    x = [i for i in vs if i<28]
    y = [i-28 for i in vs if i>=28]
    xx = sum(1 << (2*i) for i in x)
    yy = sum(1 << (2*i) for i in y)
    def odd(code):
        return sum((code >> (2*i)) & 3 for i in range(1,28,2))
    for z in range(2659-energy):
        if (z+sum(U[i]**2 for i in x))%8 != 5:
            continue
        xs = complete(6,13-len(x),-43-sum(U[i] for i in x),z)
        if not xs:
            continue
        ys = complete(6,13-len(y),1-sum(U[i] for i in y),2658-energy-z)
        for a,b in product(xs,ys):
            if odd(a+xx)==odd(b+yy):
                yield a+xx, b+yy


def instance(root):
    sys.path.insert(0,str(root))
    import prices
    prices.verify()
    d = diagonals()
    assert sum(prices.bill(p,t) for p,t in zip(prices.SUM+prices.DIF,d))==68
    rows = [d]
    for i,(energy,vs) in enumerate(patterns(prices.AXIS)):
        pairs = list(alternatives(energy,vs))
        rows.append((i,len(pairs)))
        rows.extend(pairs)
    return ''.join(' '.join(map(str,row))+'\n' for row in rows)


def main():
    roots = [HERE.parent]+[p/'checkerboard-lower' for p in HERE.parents]
    root = next((p for p in roots if (p/'alternative28').is_dir()),HERE.parent)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=root)
    parser.add_argument('--emit',action='store_true')
    parser.add_argument('--scalar',action='store_true')
    args = parser.parse_args()
    root = args.root.resolve()
    data = instance(root)
    if args.emit:
        print(data,end='')
        return
    folder = root/'alternative28'
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        bank = gzip.decompress((folder/'allprices.gz').read_bytes())
        (tmp/'allprices').write_bytes(bank)
        exe = tmp/'test'
        options = [] if args.scalar else ['-march=native','-DVECTORIZED']
        subprocess.run(['g++','-std=c++17','-O3',*options,'-I',folder,
                        HERE/'test.cpp','-o',exe],check=True)
        result = subprocess.check_output([exe],text=True,input=data,cwd=tmp)
    assert result == (HERE/'records.txt').read_text()
    rows = [list(map(int,l.split())) for l in result.splitlines()]
    print(len(rows), 'patterns, totals', *[sum(col) for col in list(zip(*rows))[1:]])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
