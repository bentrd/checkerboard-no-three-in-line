"""Regenerate all canonical profiles, then test 19 pairs on x+y=27 of the even color."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def run():
    parser = ArgumentParser()
    parser.add_argument('--sieve', type=Path, default=HERE.parent/'sieve28'/'check.py')
    parser.add_argument('--fast', action='store_true', help='Use AVX-512BW and AVX-512DQ')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        search = Path(work)/'search'
        flags = ['-DFAST', '-march=native'] if args.fast else []
        subprocess.run(['g++', '-std=c++17', '-O3', *flags, str(HERE/'search.cpp'),
                        '-o', str(search)], check=True)
        profiles = subprocess.check_output([sys.executable, '-B', str(args.sieve), '--emit'])
        assert len(profiles.splitlines()) == 74047
        recording = subprocess.check_output([str(search)], input=profiles)
        if recording.splitlines() != (HERE/'records.txt').read_bytes().splitlines():
            raise ValueError('The opposite long diagonal transcript changed')
        results = [list(map(int, row.split())) for row in recording.splitlines()]
        assert [r[0] for r in results] == [0]
        assert sum(r[1] for r in results) == 74047
        print('Five-site cases', sum(r[-2] for r in results))
        print('Pair search calls', sum(r[-1] for r in results))
        print('PASS no 43-set with 19 pairs on the diagonal of the other color')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    run()
