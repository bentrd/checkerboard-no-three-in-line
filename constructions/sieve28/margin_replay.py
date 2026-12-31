"""Recompute the extra moment exclusions with profile-specific prices."""
from argparse import ArgumentParser
import gzip
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent


def read(path):
    return [tuple(map(int, row.split())) for row in path.read_text().splitlines()]


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--fast', action='store_true', help='use AVX-512BW and AVX-512DQ')
    parser.add_argument('--smoke', action='store_true', help='replay 32 small instances')
    parser.add_argument('--sieve', type=Path, default=here)
    parser.add_argument('--solver', type=Path, default=here/'moment_custom.cpp')
    args = parser.parse_args()
    sieve = args.sieve.resolve()
    ledger = read(here/'new_records.txt')
    indices = [i for i, a, b in ledger]
    assert len(indices) == len(set(indices))
    assert all(0 <= i < 74047 and 0 <= a <= b for i, a, b in ledger)
    prices = gzip.decompress((here/'new_prices.txt.gz').read_bytes())
    # Price blocks contain an ID, a row count, then that many lines of prices.
    priced = set()
    rows = iter(prices.splitlines())
    for line in rows:
        i, n = map(int, line.split())
        assert i not in priced and 1 <= n <= 16
        priced.add(i)
        for _ in range(n):
            entry = list(map(int, next(rows).split()))
            assert len(entry) == 111
    assert priced <= set(indices)
    if args.smoke:
        short = sorted(ledger, key=lambda a: a[2])
        ledger = short[:16] + [e for e in short if e[2] >= 10000][:16]
        assert len(ledger) == 32
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        profiles = subprocess.check_output([sys.executable, '-B', sieve/'check.py', '--emit'])
        assert len(profiles.splitlines()) == 74047
        request, actual, extra = tmp/'ids', tmp/'actual', tmp/'prices'
        request.write_text(''.join(f'{i}\n' for i, a, b in ledger))
        extra.write_bytes(prices)
        exe = tmp/'checker'
        options = ['-march=native', '-DVECTORIZED'] if args.fast else []
        subprocess.run(['g++', '-O3', '-std=c++17', *options, str(args.solver), '-o', str(exe)], check=True)
        with actual.open('w') as out:
            subprocess.run([exe, request, extra], cwd=sieve, input=profiles, stdout=out, check=True)
        if read(actual) != ledger:
            raise ValueError('The extra moment transcript changed')
        print('Matched moment exclusions',len(ledger))
        print('Complete axial alternatives',sum(a for _,a,_ in ledger))
        print('Recursive calls',sum(b for _,_,b in ledger))
        if args.smoke:
            print('Only a sample was checked.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    run()
