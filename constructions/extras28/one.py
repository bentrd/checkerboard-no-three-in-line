"""Replay the 14 fixed-margin tests for at most ten full points at side 28."""
from argparse import ArgumentParser
import gzip
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
bank = here.parent / 'alternative28'
basic = {7, 8, 9}


def inputs():
    profiles = subprocess.check_output(
        [sys.executable, '-B', here.parent / 'sieve28' / 'check.py', '--emit'])
    data = subprocess.check_output(
        [sys.executable, '-B', here / 'holes.py'], input=profiles).splitlines(keepends=True)
    assert len(data) == 14 and len(set(data)) == 14
    for row in data:
        _, *d = map(int, row.split())
        assert len(d) == 111 and d.count(1) == 34
        assert min(d) >= 0 and max(d) <= 2
        assert all(sum(d[i:j]) == 43 for i, j in [(0, 28), (28, 55), (55, 83), (83, 111)])
    return data


def ledger(data, case):
    records = {}
    for row in (here / 'one.txt').read_text().splitlines():
        index, profile, budgets, trees, visits = map(int, row.split())
        assert 1 <= index <= 14 and index not in records
        assert profile == int(data[index - 1].split()[0])
        assert budgets == trees == 1 and visits > 0
        records[index] = (profile, budgets, trees, visits)
    if case is None:
        assert list(records) == list(range(1, 15)), 'Full replay requires all 14 cases in order'
        return records
    if case not in records:
        raise ValueError(f'No ledger entry for case {case}')
    return {case: records[case]}


def replay(tmp, data, records):
    prices = gzip.decompress((bank / 'allprices.gz').read_bytes())
    (tmp / 'allprices').write_bytes(prices)
    builds = {}
    for index, expected in records.items():
        split = index not in basic
        if split not in builds:
            exe = tmp / ('split' if split else 'basic')
            flags = ['-DSPLIT_OVERLAP'] if split else []
            subprocess.run(['g++', '-O3', '-march=native', '-std=c++17',
                            '-DVECTORIZED', *flags, here / 'one.cpp', '-o', exe], check=True)
            builds[split] = exe
        output = subprocess.check_output(
            [builds[split]], cwd=tmp, input=data[index - 1]).splitlines()
        assert len(output) == 1
        actual = tuple(map(int, output[0].split()))
        if actual != expected:
            raise ValueError(f'Case {index} gave {actual}, expected {expected}')
        print(f'Case {index} matched profile {actual[0]} with {actual[-1]:,} visits', flush=True)


def run():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--case', type=int, choices=range(1, 15), metavar='N',
                        help='check only assignment N, numbered from 1 through 14')
    args = parser.parse_args()
    data = inputs()
    records = ledger(data, args.case)
    with tempfile.TemporaryDirectory() as work:
        replay(Path(work), data, records)
    if args.case is None:
        visits = sum(record[-1] for record in records.values())
        print(f'Excluded all 14 assignments under the restriction in {visits:,} visits.')
    else:
        print('Only one assignment was checked.')


if __name__ == '__main__':
    run()
