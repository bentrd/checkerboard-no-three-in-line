"""Integer tally and extra exhaustive searches on the full square of side 28."""
from argparse import ArgumentParser
from functools import lru_cache
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
repo = here.parent
sys.path.insert(0, str(repo))
from unsplit28.replay import instance


@lru_cache(None)
def totals(sequence):
    partial = [0]
    for v in sequence:
        partial.append(partial[-1]+v)
    return [max(partial[i+k]-partial[i] for i in range(len(partial)-k))
            for k in range(13, 28)]


def read_files(args):
    if args.profiles is not None:
        assert args.living is not None
        return args.profiles.read_bytes(), args.living.read_bytes()
    assert args.living is None
    profiles = subprocess.check_output(
        [sys.executable, '-B', repo/'sieve28'/'check.py', '--emit'])
    living = subprocess.check_output(
        [sys.executable, '-B', repo/'sieve28'/'moments.py', '--all-prices',
         '--records-only', '--emit'])
    return profiles, living


def tally(profiles, living, extra):
    live = set(map(int, living.split()))
    data = profiles.splitlines()
    assert len(data) == 74047 and len(live) == 54769 and extra <= live
    best = [100]*15
    rare = {15: set(), 25: set()}
    for i in live:
        _, *p = map(int, data[i].split())
        a, b = tuple(p[:28]), tuple(p[28:])
        assert len(b) == 27 and sum(a) == sum(b) == 43 and 0 <= min(p) <= max(p) <= 2
        for j, (u, v) in enumerate(zip(totals(a), totals(b))):
            bound = u+v-43
            k = j+13
            if (k == 15 and bound < 16) or (k == 25 and bound < 42):
                rare[k].add(i)
            if i not in extra and bound < best[j]:
                best[j] = bound
    assert rare == {15:{41274}, 25:{40538,40539,42801,42802,42925,42926}}
    assert extra <= rare[15] | rare[25]
    assert best == [8,12,15+int(rare[15] <= extra),19,23,27,30,33,36,38,40,41,
                    41+int(rare[25] <= extra),42,43]
    print('Previous ledger', len(live), 'additional exclusions', len(extra),
          'remaining', len(live-extra))
    print('Bounds for k=13 through 27', best, flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--case', type=int)
    mode.add_argument('--inputs-only', action='store_true')
    parser.add_argument('--profiles', type=Path)
    parser.add_argument('--living', type=Path)
    args = parser.parse_args()
    profiles, living = read_files(args)
    cuts = (repo/'sieve28'/'cuts.txt').read_bytes()
    todo = {}
    for line in (here/'cases.txt').read_text().splitlines():
        i, n, depth, extra, probe = map(int, line.split())
        assert i not in todo and n > 0
        data = (here/f'{i}.txt').read_bytes()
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
    tally(profiles, living, set(todo))
    if args.inputs_only:
        print('Checked inputs only. No trees replayed.')
        return
    if args.case is not None and args.case not in todo:
        parser.error('Choose an ID from cases.txt.')
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/'check'
        subprocess.run(['g++','-O3','-march=native','-std=c++17',
                        repo/'guided28'/'exact.cpp','-o',exe],check=True)
        for i,(n,options,data) in todo.items():
            if args.case is not None and args.case != i:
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
