"""Recompute the off-center half-turn bound. Run with assertions enabled."""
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
            raise ValueError('The displaced half-turn transcript changed')
        results = [list(map(int,row.split())) for row in recording.splitlines()]
        assert [(d,e) for d,e,*_ in results] == [
            (d,e) for d in range(1,7) for e in range(-d,d+1,2)]
        assert all(sum(r[6:12])==r[5] for r in results)
        print('Displaced centers checked',len(results))
        print('Five-point cases',sum(r[5] for r in results))
        print('Pair search calls',sum(r[-1] for r in results))
        print('PASS no 43-set with 19 pairs about a displaced center')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    run()
