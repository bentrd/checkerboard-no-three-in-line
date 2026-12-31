"""Replay shared searches for clusters of side-28 diagonal profiles."""
from argparse import ArgumentParser
import gzip
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent


def read(path):
    return [tuple(map(int, row.split())) for row in path.read_text().splitlines()]


def inputs():
    groups = read(here / 'groups.txt')
    records = read(here / 'records.txt')
    assert groups and len(groups) == len(records)
    seen = set()
    for (count, *ids), (k, first, n, s, a, t, v) in zip(groups, records):
        assert 1 <= k == count == len(ids) <= 63 and first == ids[0]
        assert all(0 <= i < 74047 for i in ids)
        assert not seen.intersection(ids) and len(ids) == len(set(ids))
        seen.update(ids)
        assert 0 <= t <= n and t <= v and t <= a <= s <= n * k and a <= t * k
    return groups, records


def moments(row):
    _, *d = map(int, row.split())
    assert len(d) == 55 and sum(d[:28]) == sum(d[28:]) == 43
    u = [2*i - 27 for i in range(28)]
    v = [2*i - 26 for i in range(27)]
    p = sum(a*b for a, b in zip(d[:28], u))
    q = sum(a*b for a, b in zip(d[28:], v))
    z = 4*sum(x*x for x in u) - 2*sum(a*b*b for a, b in zip(d, u + v))
    return abs(p), abs(q), z


def run():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=here.parent,
                        help='directory containing sieve28 and alternative28')
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--smoke', action='store_true',
                           help='replay the group with the fewest recursive visits')
    selection.add_argument('--group', type=int, metavar='ID',
                           help='replay only the group containing this profile ID')
    parser.add_argument('--individual', action='store_true',
                        help='cross-check with separate searches at each complete margin')
    args = parser.parse_args()
    root = args.root.resolve()
    groups, records = inputs()
    if args.smoke:
        j = min(range(len(groups)), key=lambda k: records[k][-1])
        groups, records = [groups[j]], [records[j]]
    elif args.group is not None:
        matches = [i for i, g in enumerate(groups) if args.group in g[1:]]
        if not matches:
            parser.error('profile ID is absent from the shared ledger')
        j, = matches
        groups, records = [groups[j]], [records[j]]
    profiles = subprocess.check_output(
        [sys.executable, '-B', root / 'sieve28' / 'check.py', '--emit'])
    data = profiles.splitlines()
    assert len(data) == 74047
    for _, *ids in groups:
        assert len({moments(data[i]) for i in ids}) == 1
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        prices = gzip.decompress((root / 'alternative28' / 'allprices.gz').read_bytes())
        assert len(prices.splitlines()) == 2112 and int(prices.splitlines()[0]) == 2111
        (tmp / 'allprices').write_bytes(prices)
        (tmp / 'cuts.txt').write_bytes((root / 'sieve28' / 'cuts.txt').read_bytes())
        ids = tmp / 'input'
        ids.write_text(''.join(' '.join(map(str, g)) + '\n' for g in groups))
        exe = tmp / 'check'
        flags = ['-DINDIVIDUAL'] if args.individual else []
        subprocess.run(['g++', '-O3', '-std=c++17', '-march=native', '-DVECTORIZED', '-fno-ipa-cp-clone',
                        *flags, here / 'cluster.cpp', '-o', exe], check=True)
        out = subprocess.check_output([exe, ids], cwd=tmp, input=profiles)
        actual = [tuple(map(int, r.split())) for r in out.splitlines()]
        assert len(actual) == len(records)
        if args.individual:
            assert all(a[:-1] == b[:-1] and a[-1] >= a[4] for a, b in zip(actual, records))
            print('Separate searches completed.')
        else:
            assert actual == records, 'Grouped replay differs from records.txt'
        print('Clusters checked', len(groups))
        print('Diagonal profiles excluded', sum(g[0] for g in groups))
        print('Complete margins reaching search', sum(a[4] for a in actual))
        print('Recursive visits', sum(a[6] for a in actual))
        if args.smoke or args.group is not None:
            print('Only one cluster checked.')


if __name__ == '__main__':
    run()
