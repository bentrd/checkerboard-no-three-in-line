"""One-color 43-set, test every 22-subset with at most one principal pair."""
import argparse
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
BASE = next(p for p in (HERE.parent, *(p/'checkerboard-lower' for p in HERE.parents))
            if (p/'prices.py').is_file())
P = runpy.run_path(str(BASE/'prices.py'))
words = P['words']
S, H, A = P['SUM'], P['DIF'], P['AXIS']
T = S + H + A + A
NONE = 69  # No duplicate. All 111 capacities are one in this case.
LABELS = [NONE] + list(range(68, 54, -1)) + [
    (27+k)//2 if k % 2 else 41+k//2 for k in range(27, -1, -1)
]


def cases():
    P['verify']()
    assert len(set(LABELS)) == 43
    for i in LABELS:
        cap = [1]*111
        if i != NONE:
            cap[i] = 2
        B = sum(max(0, t)*c for t, c in zip(T, cap)) - 22*694
        U = [(u, a) for u, a in words(S, cap[:28], 22, B)
             if not 28 <= i < 55 or a <= a[::-1]]
        V = [(v, b) for v, b in words(H, cap[28:55], 22, B)
             if i >= 28 or b <= b[::-1]]
        rows = sorted((u+v, a, b) for u, a in U for v, b in V
                      if u+v <= B and (i >= 55 or (a+b)[i] == 2))
        if not rows:
            assert 25 <= i <= 27 or 52 <= i <= 54
            continue
        data = [[i, B], cap, *([B-r, *a, *b] for r, a, b in rows), [-1]]
        yield i, data


def format_rows(data):
    return ''.join(' '.join(map(str, r)) + '\n' for r in data).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit', action='store_true')
    parser.add_argument('--inputs-only', action='store_true')
    options = parser.add_mutually_exclusive_group()
    options.add_argument('--case', type=int)
    options.add_argument('--axes', action='store_true')
    options.add_argument('--smoke', action='store_true')
    args = parser.parse_args()
    table = dict(cases())
    assert set(LABELS) - table.keys() == {25, 26, 27, 52, 53, 54}
    if args.case is not None:
        if args.case not in table:
            parser.error('Choose an ID from records.txt')
        take = [args.case]
    elif args.axes:
        take = [i for i in table if i >= 55]
    elif args.smoke:
        take = [NONE, 59, 51, 22]
    else:
        take = list(table)
    data = format_rows([T] + [r for i in take for r in table[i]])
    if args.emit:
        sys.stdout.buffer.write(data)
        return
    records = [list(map(int, r.split())) for r in (HERE/'records.txt').read_text().splitlines()]
    assert [r[0] for r in records] == list(table)
    assert all(len(r) == 7 and len(table[r[0]]) == r[1]+3 for r in records)
    possible = set(range(14, 23)) | set(range(41, 51)) | set(range(55, 60))
    assert {r[0] for r in records if r[5]} == possible
    lookup = {r[0]:r for r in records}
    expected = format_rows([lookup[i] for i in take])
    if not args.inputs_only:
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp)/'solve'
            subprocess.run(['g++', '-O3', '-std=c++17', '-march=native',
                            HERE/'solve.cpp', '-o', exe], check=True)
            result = subprocess.run([exe], input=data, stdout=subprocess.PIPE)
            sys.stdout.buffer.write(result.stdout)
            result.check_returncode()
            assert result.stdout == expected
    print('Totals', *(sum(lookup[i][j] for i in take) for j in range(1, 7)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
