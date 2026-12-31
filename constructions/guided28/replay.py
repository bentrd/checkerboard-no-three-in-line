"""Reconstruct the required diagonal populations and repeat the guided searches."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE))
from unsplit28.replay import instance


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--case', type=int)
    mode.add_argument('--inputs-only', action='store_true')
    args = parser.parse_args()
    profiles = subprocess.check_output(
        [sys.executable, '-B', BASE/'sieve28'/'check.py', '--emit'])
    cuts = (BASE/'sieve28'/'cuts.txt').read_bytes()
    todo = {}
    for line in (HERE/'profiles.txt').read_text().splitlines():
        i, n, depth, extra, probe = map(int, line.split())
        assert i not in todo and n > 0
        data = (HERE/'inputs'/f'{i}.txt').read_bytes()
        header, *prices = data.splitlines()
        assert header == instance(profiles, cuts, i).splitlines()[0]
        assert len(prices) == 16
        for row in prices:
            p = list(map(int,row.split()))
            assert len(p) == 111 and max(map(abs,p)) <= 2000000
            assert min(p[55:]) >= 0
            assert all(p[(x+y)//2]+p[41+(x-y)//2]+p[55+x]+p[83+y] >= 0
                       for x in range(28) for y in range(x%2,28,2))
        todo[i] = n, [str(depth), str(extra), str(probe)], data
    assert todo
    if args.inputs_only:
        print(f'Checked populations and prices for {len(todo)} searches. No trees replayed.')
        return
    if args.case is not None and args.case not in todo:
        parser.error('Choose an ID from profiles.txt.')
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/'check'
        subprocess.run(['g++','-O3','-march=native','-std=c++17',
                        HERE/'exact.cpp','-o',exe],check=True)
        for i,(n,options,data) in todo.items():
            if args.case is not None and i != args.case:
                continue
            result = subprocess.run([exe,*options],input=data,stdout=subprocess.PIPE)
            sys.stdout.buffer.write(result.stdout)
            sys.stdout.buffer.flush()
            result.check_returncode()
            assert result.stdout == f'{i} {n}\n'.encode()


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
