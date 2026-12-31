"""Recompute the shifted-mirror bound with regenerated diagonal profiles."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def run():
    parser = ArgumentParser()
    parser.add_argument('--sieve', type=Path, default=HERE.parent/'sieve28'/'check.py')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        search = Path(work)/'search'
        subprocess.run(['g++','-std=c++17','-O3','-march=native',
                        str(HERE/'search.cpp'),'-o',str(search)],check=True)
        profiles = subprocess.check_output([sys.executable,'-B',str(args.sieve),'--emit'])
        assert len(profiles.splitlines()) == 74047
        recording = subprocess.check_output([str(search)],input=profiles)
        if recording.splitlines() != (HERE/'records.txt').read_bytes().splitlines():
            raise ValueError('The shifted-mirror transcript changed')
        results = [list(map(int,row.split())) for row in recording.splitlines()]
        assert [r[0] for r in results] == [1,-1,0,2,-2,11]
        assert all(sum(r[5:11])==r[4] for r in results)
        print('Mirror classes checked',len(results))
        print('Five-site cases',sum(r[4] for r in results))
        print('Pair search calls',sum(r[-1] for r in results))
        print('PASS no 43-set with 19 pairs for these mirrors')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    run()
