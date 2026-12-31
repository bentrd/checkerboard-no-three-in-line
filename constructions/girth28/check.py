"""Verify the obstruction to three consecutive six-site subgraphs."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from pathlib import Path
import subprocess
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions.")
here = Path(__file__).resolve().parent
scale = 100000
sites = [(i,j) for i in range(28) for j in range(i%2,28,2)]
labels = [(x, y+28, 56+(x+y)//2, 97+(x-y)//2) for x,y in sites]


def col(i,j,k):
    a,b = sites[i]
    c,d = sites[j]
    e,f = sites[k]
    return (a-c)*(b-f) == (b-d)*(a-e)


def rows(path):
    return [tuple(map(int,l.split())) for l in path.read_text().splitlines()]


def check():
    chains = rows(here/'candidates.txt')
    prices = rows(here/'bounds.txt')
    assert len(chains) == len(prices) == 24
    assert len(set(q[:16] for q in chains)) == 24
    assert [r[:16] for r in sorted(chains)] == [r[:16] for r in sorted(prices)]
    worst = 0
    for chain, cert in zip(sorted(chains),sorted(prices)):
        assert len(chain) == 18 and len(cert) == 127
        u, p = chain[:16], cert[16:]
        assert min(p)>=0 and min(u)>=0 and max(u)<392 and len(set(u)) == 16
        assert not any(col(*t) for t in combinations(u,3))
        layers = (0,1,1,2,2,3,4,4,5,5,6,7,7,8,8,9)
        for i,j in combinations(range(16),2):
            edge = bool(set(labels[u[i]]).intersection(labels[u[j]]))
            assert edge == (abs(layers[i]-layers[j]) == 1)
        fixed = Counter(q for i in u for q in labels[i])
        assert max(fixed.values())<=2
        closed = {q for i in u[1:-1] for q in labels[i]}
        free = [j for j in range(392) if not closed.intersection(labels[j])
                and not any(col(i,k,j) for i,k in combinations(u,2))]
        assert len(free)==chain[-1] and not set(free).intersection(u)
        bound = sum((2-fixed[q])*p[q] for q in range(111))
        bound += sum(max(0,scale-sum(p[q] for q in labels[i])) for i in free)
        assert bound < 27*scale
        worst = max(worst,bound)
    print('All 24 chains checked. Maximum certified total in units of 1/100000:',
          16*scale+worst)


def replay():
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/'chains'
        subprocess.run(['g++','-std=c++17','-march=native','-O3',
                        '-fsanitize=signed-integer-overflow','-fno-sanitize-recover=all',
                        here/'chains.cpp','-o',exe],check=True)
        result = subprocess.run([exe], capture_output=True, check=True)
        assert sorted(result.stdout.splitlines()) == sorted(
            (here/'candidates.txt').read_bytes().splitlines())
        assert result.stderr == (here/'trace.txt').read_bytes()
        print(result.stderr.decode(),end='')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--replay',action='store_true')
    if parser.parse_args().replay:
        replay()
    check()
