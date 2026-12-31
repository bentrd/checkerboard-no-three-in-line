"""Reproduce the two-edge and independent-set tests on side 28."""
import argparse
from itertools import combinations
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions")

HERE = Path(__file__).resolve().parent
BORDER = 0
WIDTH = 2
RADIUS = 17


def action(a, transpose, turn):
    if a < 28:
        return 27-a if turn else a
    if a < 55:
        return 82-a if transpose != turn else a
    axis, i = divmod(a-55, 28)
    return 55 + 28*(axis ^ transpose) + (27-i if turn else i)


def key(a, b):
    return min(tuple(sorted((action(a, t, u), action(b, t, u))))
               for t in (0, 1) for u in (0, 1))


def levels(width, radius):
    return ([i for i in range(28) if abs(2*i-27) <= radius]
            + [i for i in range(28, 55) if abs(2*i-82) <= radius]
            + [i for i in range(55, 111) if min((i-55)%28, (82-i)%28) < width])


def outer_pairs():
    """Disjoint doubled diagonal pairs for the outer-diagonal test."""
    def radius(i):
        return abs(2*i-27 if i < 28 else 2*i-82)
    return {key(a, b) for a, b in combinations(range(55), 2)
            if max(radius(a), radius(b)) > 21 or radius(a)+radius(b) > 32}


def records():
    cuts = {key(a, b) for a, b in combinations(levels(BORDER, 27), 2)}
    marked = {key(a, b) for a, b in combinations(levels(WIDTH, RADIUS), 2)}
    seen = set()
    rows = []
    for line in (HERE / "records.txt").read_text().splitlines():
        r = tuple(map(int, line.split()))
        i, j, side, budget, diag, margins, trees, visits, leaves, ext = r
        assert 0 <= i < j < 111 and side in (21, 22)
        assert (i, j) == key(i, j) and r[:3] not in seen
        assert (i, j) in cuts or (side == 21 and (i, j) in marked)
        assert diag >= 0 and margins >= trees >= 0
        assert visits >= trees and visits >= leaves >= 0 and ext >= 0
        seen.add(r[:3])
        rows.append(r)
    assert cuts <= {(i, j) for i, j, side in seen}
    assert marked <= {(i, j) for i, j, side in seen if side == 21}
    long_pairs = outer_pairs()
    assert len(long_pairs) == 262
    assert long_pairs <= {(i, j) for i, j, side in seen if side == 22}
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit", action="store_true", help="check only case coverage")
    mode.add_argument("--smoke", action="store_true", help="replay three small cases")
    mode.add_argument("--case", type=int, nargs=3, metavar=("I", "J", "SIDE"))
    mode.add_argument("--diagonals", action="store_true",
                      help="test only deletion of two diagonal edges")
    mode.add_argument("--outer", action="store_true",
                      help="test only disjoint doubled pairs for fringe.py")
    mode.add_argument("--marked", action="store_true",
                      help="test only the independent 21-set condition")
    parser.add_argument("--emit", action="store_true", help="write the C++ input")
    args = parser.parse_args()
    rows = records()
    if args.smoke:
        rows = [r for r in rows if r[:3] in {(12, 34, 21), (34, 35, 21), (4, 31, 22)}]
        assert len(rows) == 3
    if args.case:
        rows = [r for r in rows if r[:3] == tuple(args.case)]
        assert len(rows) == 1
    if args.diagonals:
        # Either side suffices. Prefer the larger part if both are available.
        rows = list({r[:2]: r for r in sorted(rows) if r[1] < 55}.values())
        assert len(rows) == 574
    if args.outer:
        selected = outer_pairs()
        rows = [r for r in rows if r[2] == 22 and r[:2] in selected]
        assert len(rows) == 262
    if args.marked:
        selected = levels(WIDTH, RADIUS)
        rows = [r for r in rows if r[2] == 21 and r[0] in selected and r[1] in selected]

    data = "".join(f"{r[0]} {r[1]} {r[2]}\n" for r in rows)
    if args.emit:
        print(data, end="")
        return
    if not args.audit:
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "pairs"
            subprocess.run(["g++", "-O3", "-march=native", "-std=c++17",
                            HERE / "pairs.cpp", "-o", exe], check=True)
            test = subprocess.run([exe], input=data, text=True, stdout=subprocess.PIPE)
            if test.returncode:
                print(test.stdout, file=sys.stderr)
                test.check_returncode()
            got = [tuple(map(int, line.split())) for line in test.stdout.splitlines()]
            assert got == rows
    print("audited" if args.audit else "replayed", len(rows), "cases")
    print("diagonal lists, margins, trees, visits, seeds, extension calls")
    print(*(sum(r[k] for r in rows) for k in range(4, 10)))


if __name__ == "__main__":
    main()
