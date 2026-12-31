"""Recompute exclusions using prices chosen after fixing all four margins."""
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
    parser.add_argument('--smoke', action='store_true', help='check one small instance per batch')
    parser.add_argument('--sieve', type=Path, default=here.parent/'sieve28')
    args = parser.parse_args()
    sieve = args.sieve.resolve()
    first = read(here/'records.txt')
    radial = read(here/'radial.txt')
    ranked = read(here/'ranked.txt')
    assert len(ranked) == 3735 and ranked == sorted(ranked)
    further = read(here/'further.txt')
    assert len(further) == 1647 and further == sorted(further)
    window = read(here/'window.txt')
    assert len(window) == 1200 and window == sorted(window)
    center = read(here/'center.txt')
    assert center == [(3133, 28374, 3687, 3682, 48767773)]
    bands = read(here/'bands.txt')
    assert len(bands) == 5 and bands == sorted(bands)
    rings = read(here/'rings.txt')
    assert len(rings) == 6 and rings == sorted(rings)
    ledger = first + radial + ranked + further + window + center + bands + rings
    indices = [row[0] for row in ledger]
    assert len(indices) == len(set(indices))
    assert all(0 <= i < 74047 and 0 <= t <= c <= n and t <= v for i,n,c,t,v in ledger)
    prices = gzip.decompress((here/'allprices.gz').read_bytes())
    rows = prices.splitlines()
    assert len(rows) == 2112 and int(rows[0]) == 2111
    assert all(len(line.split()) == 111 for line in rows[1:])
    if args.smoke:
        ledger = [min(batch, key=lambda row: row[-1]) for batch in (first,radial,ranked,further,window,center,bands,rings)]
        assert len(ledger) == 8
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        profiles = subprocess.check_output([sys.executable, '-B', sieve/'check.py', '--emit'])
        data = profiles.splitlines()
        assert len(data) == 74047
        for i,*_ in first:
            v = list(map(int,data[i].split()))[1:]
            assert min(v[:28].count(2),v[28:].count(2)) == 18
        u = [2*i-27 for i in range(28)]
        v = [2*i-26 for i in range(27)]
        for i,*_ in radial:
            t = list(map(int,data[i].split()))[1:]
            z = 4*sum(x*x for x in u)-2*sum(w*x*x for w,x in zip(t,u+v))
            assert z in (866,874,882,890,898)
        request, actual = tmp/'ids', tmp/'actual'
        request.write_text(''.join(f'{row[0]}\n' for row in ledger))
        (tmp/'allprices').write_bytes(prices)
        (tmp/'cuts.txt').write_bytes((sieve/'cuts.txt').read_bytes())
        options = ['-march=native', '-DVECTORIZED'] if args.fast else []
        exe = tmp/'checker'
        subprocess.run(['g++', '-O3', '-std=c++17', *options, str(here/'alternative.cpp'), '-o', str(exe)], check=True)
        with actual.open('w') as out:
            subprocess.run([exe,request], cwd=tmp, input=profiles, stdout=out, check=True)
        if read(actual) != ledger:
            raise ValueError('The complete-margin transcript changed')
        print('Matched exclusions', len(ledger))
        print('Complete axial alternatives', sum(row[1] for row in ledger))
        print('Nonnegative budgets', sum(row[2] for row in ledger))
        print('Search trees', sum(row[3] for row in ledger))
        print('Recursive calls', sum(row[4] for row in ledger))
        if args.smoke:
            print('Only a sample was checked.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    run()
