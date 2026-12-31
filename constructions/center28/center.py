"""Small independent side-28 obstruction using a central triple."""
import argparse
from fractions import Fraction
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
S = list(range(-27, 28, 2))
H = list(range(-26, 27, 2))


def penalty(h):
    return abs(h)+2*max(0, abs(h)-22)


def words(labels):
    """Enumerate all words of mass 43 within four units of the minimum."""
    scores = list(map(penalty, labels))
    order = sorted(range(len(labels)), key=scores.__getitem__)
    slots = [scores[i] for i in order for _ in range(2)]
    limit = sum(slots[:43])+4
    word = [0]*len(labels)

    def visit(step, need, cost):
        if not 0 <= need <= len(slots)-2*step:
            return
        if cost+sum(slots[2*step:2*step+need]) > limit:
            return
        if step == len(order):
            m = sum(q*t for q, t in zip(labels, word))
            if m > 0 or (m == 0 and word <= word[::-1]):
                yield cost, tuple(word)
            return
        i = order[step]
        for k in range(3):
            word[i] = k
            yield from visit(step+1, need-k, cost+k*scores[i])

    yield from visit(0, 43, 0)


def candidates():
    result = {}
    for (a, s), (b, h) in product(words(S), words(H)):
        if a+b <= 929:
            assert (971-a-b) % 2 == 0
            result[s+h] = (971-a-b)//2
    return result


def weight(w):
    diag = [(27-2*w if i < 28 else 0)-abs(h)-2*max(0, w+abs(h)-27)
            for i, h in enumerate(S+H)]
    return diag + [2*max(0, w-min(j,27-j)) for j in range(28)]*2


def price_rows(path):
    raw = [list(map(int, row.split())) for row in path.read_bytes().splitlines()]
    assert len(raw) == 207 and all(len(row) == 111 for row in raw)
    for t in range(4):
        for v in raw:
            su, sv = -1 if t & 2 else 1, -1 if t & 1 else 1
            w = v[:28][::su] + v[28:55][::sv]
            for i in ([83, 55] if t in (1, 2) else [55, 83]):
                w += v[i:i+28][::su]
            yield w


def instance(root, mode):
    # The IDs label records only. Completeness comes from the direct enumeration.
    bounds = candidates()
    records = [tuple(map(int, l.split())) for l in (HERE/'profiles.txt').read_bytes().splitlines()]
    assert len(records) == len(bounds) == len({row[0] for row in records}) == 18
    assert {row[1:] for row in records} == set(bounds)
    prices = list(price_rows(root/'sieve28'/'cuts.txt'))
    lines = []
    for row in records:
        counts = row[1:]
        if mode == 'top' and bounds[counts] < 22:
            continue

        def priority(p):
            total = sum(v*x for v, x in zip(p, counts)) + 2*sum(p[55:])
            return Fraction(total, max(1, max(p[55:])))

        lines.append(row)
        lines.extend(weight(w) for w in range(3, 10))
        lines.extend(sorted(prices, key=priority)[:9])
    return (''.join(' '.join(map(str, row))+'\n' for row in lines)).encode()


def main():
    default = HERE.parent
    if not (default/'sieve28').is_dir():
        roots = (path/'checkerboard-lower' for path in HERE.parents)
        default = next((p for p in roots if (p/'sieve28').is_dir()), default)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=default)
    parser.add_argument('--mode', choices=['top', 'outer'])
    parser.add_argument('--emit', action='store_true')
    args = parser.parse_args()
    if args.emit and not args.mode:
        parser.error('Specify --mode top or --mode outer with --emit.')
    for mode in ([args.mode] if args.mode else ['top', 'outer']):
        inp = instance(args.root, mode)
        if args.emit:
            sys.stdout.buffer.write(inp)
            return
        expected = (HERE/(mode+'.txt')).read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp)/'center'
            flags = ['-DOUTER'] if mode == 'outer' else []
            subprocess.run(['g++', '-O3', '-std=c++17', '-march=native',
                            *flags, HERE/'center.cpp', '-o', exe], check=True)
            result = subprocess.run([exe], input=inp, stdout=subprocess.PIPE)
        if result.returncode:
            sys.stdout.buffer.write(result.stdout)
            result.check_returncode()
        assert result.stdout == expected
        rows = expected.splitlines()
        assert len(rows) == (230 if mode == 'top' else 360)
        print(mode, 'triples', len(rows), 'visits', sum(int(r.split()[-1]) for r in rows))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    main()
