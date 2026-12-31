"""Integer tally and extra exhaustive searches on the full square of side 28."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
repo = here.parent
sys.path.insert(0, str(repo))
from unsplit28.replay import instance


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
    previous = {int(line.split()[0]) for line in
                (repo/'windows28'/'cases.txt').read_text().splitlines()}
    assert len(previous) == 7 and previous <= live and not previous & extra
    candidates = live - previous - extra
    minimum, maximum = 10**9, 0
    min_pop = [5]*19
    for i in candidates:
        _, *p = map(int, data[i].split())
        a, b = p[:28], p[28:]
        assert len(b) == 27 and sum(a) == sum(b) == 43 and 0 <= min(p) <= max(p) <= 2
        pops = [b[13]]
        for t in range(1,19):
            v = a if t%2 else b
            j = (len(v)-1-t)//2
            pops.append(v[j]+v[-1-j])
        min_pop = list(map(min,min_pop,pops))
        x = sum(k*t for k,t in zip(a,range(-27,28,2)))
        y = sum(k*t for k,t in zip(b,range(-26,27,2)))
        s = 43*sum(k*t*t for k,t in zip(a,range(-27,28,2)))-x*x
        d = 43*sum(k*t*t for k,t in zip(b,range(-26,27,2)))-y*y
        minimum = min(minimum, 2*(x*x+y*y))
        maximum = max(maximum, abs(s-d))
    print('After the window ledger',len(live-previous),'additional exclusions', len(extra),
          'remaining', len(candidates))
    print('Squared centroid distance times 86 squared at least',minimum)
    print('Absolute population covariance times 86 squared at most',maximum)
    assert (minimum,maximum) == (250,37632)
    assert maximum <= 37632 and 37632**2*10**12 < 61903**2*620524*(4*285208+2*37632-620524)
    print('Minimum populations at absolute diagonal labels 0 to 18', min_pop)
    assert min_pop == [1]+[3]*10+[2]*6+[1,1]
    return minimum,maximum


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
    assert len(todo)==31 and sum(t[0] for t in todo.values())==17035940128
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
