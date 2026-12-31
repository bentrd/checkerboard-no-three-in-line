"""Reproduce the pointwise symmetry overlap bound on the 28 by 28 board."""
from pathlib import Path
import argparse
import gzip
import hashlib
import importlib.util
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
steps = [6, 134, 1999, 29563, 396013]
expected = [
    (31261, '08f6155d78b85a727c34a6d7df8b2dc3e512846bde2ec21e0ee186b01c77863c', (103008282, 29)),
    (391001, 'b61015ba0baf2d617e5f5b9672e6ddc427c34f1183102044ee83a015038be517', (1244157241, 30)),
]


def label(i):
    x, j = divmod(i, 14)
    y = 2*j + x%2
    return 14*(abs(x+y-27)//2) + abs(x-y)//2


def parents(root):
    spec = importlib.util.spec_from_file_location('pool_check', root/'pools'/'check.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    boards = module.sets(root)
    assert len(boards) == 388
    folded = {tuple(sorted(map(label, t))) for t in boards}
    assert len(folded) == 157
    print('Named placements and distinct multisets', len(boards), len(folded), flush=True)
    return ''.join('42 '+' '.join(map(str, s))+'\n' for s in sorted(folded)).encode()


def check_profiles(root, tmp, saved):
    # Check every survivor from the companion ledgers. The proof of the
    # earlier profile exclusions is separate.
    if saved is not None:
        source, indices = [Path(p).read_bytes() for p in saved]
    else:
        sieve = root/'sieve28'
        source = subprocess.check_output([sys.executable, '-B', sieve/'check.py', '--emit'])
        indices = subprocess.check_output([sys.executable, '-B', sieve/'moments.py',
                                          '--all-prices', '--records-only', '--emit'])
    lines = source.splitlines()
    ids = list(map(int, indices.split()))
    assert len(lines) == 74047 and ids and len(ids) == len(set(ids))
    need = set()
    for i in ids:
        assert 0 <= i < len(lines)
        row = tuple(map(int, lines[i].split()))
        assert len(row) == 56
        u, v = row[1:29], row[29:]
        need.add(tuple(u[13-a]+u[14+a] for a in range(14)) + (v[13],)
                 + tuple(v[13-b]+v[13+b] for b in range(1,14)))
    data = gzip.decompress((here/'profiles.gz').read_bytes())
    all_rows = [tuple(map(int, line.split())) for line in data.splitlines()]
    assert len(all_rows) == 8285
    for row in all_rows:
        # The leading entry is an unused price budget.
        assert len(row) == 29 and all(0 <= j <= 4 for j in row[1:])
        assert row[15] <= 2 and sum(row[1:15]) == sum(row[15:]) == 43
    eligible = {row[1:] for row in all_rows}
    assert len(eligible) == 8285 and need <= eligible
    print(len(ids), 'profile pairs give', len(need), 'folded pairs, covered by',
          len(eligible), flush=True)
    (tmp/'mfold').write_bytes(data)


def compile_both(tmp, fast):
    for name in ('enumerate', 'lift'):
        opts = ['-march=native', '-DVECTORIZED'] if fast else []
        subprocess.run(['g++', '-O3', '-std=c++17', *opts, here/(name+'.cpp'),
                        '-o', tmp/name], check=True)


def candidates(tmp, seeds, batch):
    records = set()
    for d in (range(4) if not batch else [4]):
        rows = subprocess.check_output([tmp/'enumerate', str(d)], input=seeds,
                                       cwd=tmp).splitlines(keepends=True)
        assert len(rows) == steps[d]
        records.update(rows)
        print(d, 'deletions,', len(rows), 'rows with repetitions', flush=True)
    n, digest, _ = expected[batch]
    assert len(records) == n
    data = b''.join(sorted(records))
    assert hashlib.sha256(data).hexdigest() == digest
    return data


def lift(tmp, data, batch):
    res = subprocess.run([tmp/'lift'], input=data, stdout=subprocess.PIPE)
    if res.returncode:
        print(res.stdout.decode(), flush=True)
        res.check_returncode()
    rows, nodes, depth = map(int, res.stdout.split())
    print(rows, 'multisets,', nodes, 'recursive calls, maximum depth', depth, flush=True)
    assert rows == expected[batch][0]
    assert (nodes, depth) == expected[batch][2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=here.parent)
    parser.add_argument('--saved', nargs=2, metavar=('DIAGONALS', 'IDS'),
                        help='use local outputs of the two commands in the README')
    parser.add_argument('--fast', action='store_true', help='AVX-512BW')
    parser.add_argument('--inputs-only', action='store_true')
    parser.add_argument('--batch', type=int, choices=[0, 1])
    parser.add_argument('--generate-only', action='store_true')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        seeds = parents(args.root)
        check_profiles(args.root, tmp, args.saved)
        if args.inputs_only:
            print('Inputs checked. No search rerun.')
            return
        compile_both(tmp, args.fast)
        for batch in ([0, 1] if args.batch is None else [args.batch]):
            data = candidates(tmp, seeds, batch)
            if not args.generate_only:
                lift(tmp, data, batch)
        if args.generate_only:
            print('Multisets regenerated. No sign search rerun.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    main()
