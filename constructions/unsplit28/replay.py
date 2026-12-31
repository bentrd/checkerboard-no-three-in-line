"""Rebuild inputs from the side-28 sieve and replay a profile or the batch."""
from fractions import Fraction
from pathlib import Path
import argparse
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def instance(data, cuts, index):
    entries = data.splitlines()
    assert len(entries) == 74047 and 0 <= index < len(entries)
    _, *d = map(int, entries[index].split())
    assert len(d) == 55 and all(0 <= v <= 2 for v in d)
    assert sum(d[:28]) == sum(d[28:]) == 43
    # Reverse either diagonal family independently by board symmetries.
    for start, size in [(0, 28), (28, 27)]:
        row = d[start:start+size]
        if sum((2*j-size+1)*v for j, v in enumerate(row)) < 0:
            d[start:start+size] = row[::-1]
    src = [list(map(int, line.split())) for line in cuts.splitlines()]
    assert len(src) == 207 and all(len(r) == 111 for r in src)
    prices = []
    for t in range(4):
        for v in src:
            su, sv = -1 if t & 2 else 1, -1 if t & 1 else 1
            w = v[:28][::su] + v[28:55][::sv]
            for i in ([83, 55] if t in (1, 2) else [55, 83]):
                w += v[i:i+28][::su]
            prices.append(w)

    def priority(p):
        total = sum(v*x for v, x in zip(p, d)) + 2*sum(p[55:])
        return Fraction(total, max(1, max(p[55:])))

    rows = sorted(prices, key=priority)[:16]
    return ('\n'.join(' '.join(map(str, r)) for r in [[index, *d], *rows]) + '\n').encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    base = HERE.parent
    if not (base/'sieve28').is_dir():
        candidates = (p/'checkerboard-lower' for p in HERE.parents)
        base = next((p for p in candidates if (p/'sieve28').is_dir()), base)
    parser.add_argument('--root', type=Path, default=base)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--case', type=int, default=73023)
    mode.add_argument('--new', action='store_true', help='replay all new exclusions')
    mode.add_argument('--outer', action='store_true', help='replay the short-diagonal batch')
    parser.add_argument('--emit', action='store_true')
    args = parser.parse_args()
    if args.emit and (args.new or args.outer):
        parser.error('Use --emit for one case.')
    sieve = args.root.resolve() / 'sieve28'
    data = subprocess.check_output([sys.executable, '-B', sieve/'check.py', '--emit'])
    cuts = (sieve/'cuts.txt').read_bytes()
    if args.emit:
        sys.stdout.buffer.write(instance(data, cuts, args.case))
        return
    cases = []
    ledgers = ['profiles.txt'] if args.new else ['outer.txt'] if args.outer else ['profiles.txt','outer.txt','records.txt']
    for name in ledgers:
        for line in (HERE/name).read_text().splitlines():
            i, n = map(int,line.split())
            if args.new or args.outer or i == args.case:
                cases.append((i,n))
    if not cases:
        parser.error('Choose a recorded case, or use --emit to prepare an input.')
    assert len({i for i,n in cases}) == len(cases)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'check'
        subprocess.run(['g++', '-O3', '-std=c++17', '-march=native',
                        HERE/'check.cpp', '-o', exe], check=True)
        for i, n in cases:
            result = subprocess.run([exe], input=instance(data, cuts, i),
                                    stdout=subprocess.PIPE)
            sys.stdout.buffer.write(result.stdout)
            sys.stdout.buffer.flush()
            result.check_returncode()
            assert result.stdout == f'{i} {n}\n'.encode()


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
