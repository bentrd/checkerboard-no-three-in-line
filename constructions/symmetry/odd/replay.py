"""Reproduce the enumeration, validate witnesses and independently check small sides."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
LIMIT = 55


def orbit(a, b):
    return {(i*x, j*y) for x, y in ((a, b), (b, a)) for i in (-1, 1) for j in (-1, 1)}


def legal(points):
    return not any((x-a)*(v-b) == (y-b)*(u-a)
                   for (x,y), (u,v), (a,b) in combinations(points, 3))


def brute(n, colour):
    groups = [orbit(a,b) for a in range(n//2+1) for b in range(a+1)
              if (a+b) % 2 == colour]
    hist = Counter()
    for mask in range(1 << len(groups)):
        active = [g for j,g in enumerate(groups) if mask >> j & 1]
        union = set().union(*active)
        if legal(union):
            hist[len(union), sum(len(g)==4 for g in active)] += 1
    return hist


def threshold(n):
    # Both rational bounds 333/106 < pi < 355/113 give the same ceiling.
    lo, hi = 333, 355
    k = next(k for k in range(1, n+1) if 12*(106*k)**2 >= (lo*n)**2)
    assert 12*(113*k)**2 >= (hi*n)**2
    return k


def tables(data):
    ids = [(n,c) for n in range(1,LIMIT+1,2) for c in (0,1)]
    counts = defaultdict(dict)
    witnesses = {}
    for line in data.splitlines():
        tag, *values = line.split()
        n, c, k, *other = map(int, values)
        assert (n,c) in ids and 0 <= k <= 2*n
        if tag == 'C':
            special, count = other
            assert (k,special) not in counts[n,c]
            assert count > 0 and 0 <= special <= 2
            assert (k == 1 and not special and not c) or (k >= 4*special and (k-4*special)%8 == 0)
            counts[n,c][k,special] = count
        else:
            assert tag in ('W','F') and (n,c,tag) not in witnesses
            assert len(other)%2 == 0
            pairs = list(zip(other[::2],other[1::2]))
            assert pairs == sorted(set(pairs))
            assert all(0<=b<=a<=n//2 and (a+b)%2==c for a,b in pairs)
            if tag == 'F':
                assert all(0<b<a for a,b in pairs)
            points = set().union(*(orbit(*p) for p in pairs))
            assert len(points) == k and legal(points)
            witnesses[n,c,tag] = k, other

    output = {'counts.txt': [], 'maxima.txt': [], 'free.txt': [], 'threshold.txt': []}
    for n,c in ids:
        h = counts[n,c]
        assert h[0,0] == 1 and h.get((1,0),0) == 1-c
        if n <= 11:
            assert h == brute(n,c)
        t = threshold(n)
        total = sum(v for (k,s), v in h.items() if k >= t)
        free = sum(v for (k,s), v in h.items() if k >= t and k != 1 and not s)
        output['threshold.txt'].append([n,c,t,total,free])
        for (k,s), count in sorted(h.items()):
            output['counts.txt'].append([n,c,k,s,count])
        for tag, filename in [('W','maxima.txt'),('F','free.txt')]:
            hist = Counter()
            for (k,s), count in h.items():
                if tag == 'W' or (s == 0 and k != 1):
                    hist[k] += count
            k, coords = witnesses[n,c,tag]
            assert max(hist) == k
            output[filename].append([n,c,k,hist[k],sum(hist.values()),*coords])
    return {f: ''.join(' '.join(map(str,row))+'\n' for row in rows)
            for f,rows in output.items()}


def main():
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'d4'
        subprocess.run(['g++','-O3','-march=native','-std=c++17',
                        HERE/'d4.cpp','-o',exe],check=True)
        data = subprocess.check_output([exe],input=str(LIMIT)+'\n',text=True)
    for filename, rows in tables(data).items():
        assert (HERE/filename).read_text() == rows
    print(f'Checked all odd sides through {LIMIT} on both colours.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
