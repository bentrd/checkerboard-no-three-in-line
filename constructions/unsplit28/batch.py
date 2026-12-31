"""Reproduce the exhaustive searches sharing the sets of occupied diagonals."""
from fractions import Fraction
from pathlib import Path
import argparse
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def orient(levels):
    """Represent the support by an integer, and make it as small as possible."""
    def mask(row):
        return sum(1 << j for j, v in enumerate(row) if v)
    back = levels[::-1]
    first = sum((2*j - len(levels) + 1)*v for j, v in enumerate(levels))
    if mask(back) < mask(levels) or (mask(back) == mask(levels) and first < 0):
        return back
    return levels


def instance(data, cuts, ids):
    source = data.splitlines()
    assert len(source) == 74047
    assert 1 <= len(ids) <= 64 and len(set(ids)) == len(ids)
    levels = []
    for i in ids:
        assert 0 <= i < len(source)
        _, *d = map(int, source[i].split())
        assert len(d) == 55 and all(0 <= v <= 2 for v in d)
        assert sum(d[:28]) == sum(d[28:]) == 43
        d = orient(d[:28]) + orient(d[28:])
        if levels:
            assert list(map(bool, d)) == list(map(bool, levels[0]))
        levels.append(d)

    src = [list(map(int, row.split())) for row in cuts.splitlines()]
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
        total = max(sum(a*b for a, b in zip(p, d)) for d in levels) + 2*sum(p[55:])
        return Fraction(total, max(1, max(p[55:])))

    rows = sorted(prices, key=priority)[:16]
    table = [[len(ids)]] + [[i, *d] for i, d in zip(ids, levels)] + rows
    return ('\n'.join(' '.join(map(str, r)) for r in table) + '\n').encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    base = HERE.parent
    if not (base/'sieve28').is_dir():
        candidates = (p/'checkerboard-lower' for p in HERE.parents)
        base = next((p for p in candidates if (p/'sieve28').is_dir()), base)
    parser.add_argument('--root', type=Path, default=base)
    parser.add_argument('--emit', action='store_true')
    args = parser.parse_args()
    sieve = args.root.resolve() / 'sieve28'
    records = (HERE/'batch.txt').read_bytes()
    groups, seen = [], set()
    for row in records.splitlines():
        count, *ids, calls = map(int, row.split())
        assert 1 <= count <= 64 and count == len(ids) and calls > 0
        assert not seen.intersection(ids)
        seen.update(ids)
        groups.append(ids)
    assert groups
    data = subprocess.check_output([sys.executable, '-B', sieve/'check.py', '--emit'])
    cuts = (sieve/'cuts.txt').read_bytes()
    inp = b''.join(instance(data, cuts, ids) for ids in groups)
    if args.emit:
        sys.stdout.buffer.write(inp)
        return
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'batch'
        subprocess.run(['g++', '-O3', '-std=c++17', '-march=native',
                        HERE/'batch.cpp', '-o', exe], check=True)
        result = subprocess.run([exe], input=inp, stdout=subprocess.PIPE)
        sys.stdout.buffer.write(result.stdout)
        result.check_returncode()
        assert result.stdout == records


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
