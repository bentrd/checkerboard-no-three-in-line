"""Replay the zero-overlap restriction on singly occupied lines at side 28."""
from argparse import ArgumentParser
import gzip
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
bank = here.parent/'alternative28'


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--fast', action='store_true', help='use the AVX-512 build')
    parser.add_argument('--smoke', action='store_true', help='run only the smallest case')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        profiles = subprocess.check_output(
            [sys.executable, '-B', here.parent/'sieve28'/'check.py', '--emit'])
        data = subprocess.check_output(
            [sys.executable, '-B', here/'holes.py'], input=profiles).splitlines(keepends=True)
        record = (here/'holes.txt').read_bytes().splitlines(keepends=True)
        assert len(data) == len(record) == 14
        assert all(x.split()[0] == y.split()[0] for x,y in zip(data,record))
        if args.smoke:
            i = min(range(14), key=lambda j:int(record[j].split()[-1]))
            data,record = [data[i]],[record[i]]
        (tmp/'allprices').write_bytes(gzip.decompress((bank/'allprices.gz').read_bytes()))
        flags = ['-march=native','-DVECTORIZED'] if args.fast else []
        exe = tmp/'driver'
        subprocess.run(['g++','-std=c++17','-O3',*flags,'-I',bank,here/'driver.cpp','-o',exe],
                       check=True)
        out = subprocess.check_output([exe], cwd=tmp, input=b''.join(data))
        assert out == b''.join(record)
        print('Excluded assignments', len(data), 'with',
              sum(int(row.split()[-1]) for row in record), 'visits')
        if args.smoke:
            print('Sample only.')


if __name__ == '__main__':
    run()
