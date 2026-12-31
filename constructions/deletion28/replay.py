"""Reproduce the 301 distinguished-site calculations on side 28."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Enable Python assertions")

HERE = Path(__file__).resolve().parent


def key(site, hit):
    """Forget choice of side, and allow transposing a site on x=y."""
    assert 0 <= site < 392 and hit in {3, 5, 6, 9, 10, 12}
    x, j = divmod(site, 14)
    y = 2*j + x%2
    assert x <= y and x+y <= 26
    k = min(hit, 15-hit)
    if x == y and k == 6:
        k = 5
    return site, k


def records():
    expected = {key(14*x+y//2, h)
                for x in range(14) for y in range(x, 27-x, 2)
                for h in (3, 5, 9)}
    assert len(expected) == 301
    seen = set()
    rows = []
    for line in (HERE / "records.txt").read_text().splitlines():
        r = tuple(map(int, line.split()))
        i, h, x, y, b, pairs, margins, trees, visits, leaves, ext = r
        assert (x, y) == (i//14, 2*(i%14)+(i//14)%2)
        assert pairs >= 0 and margins >= trees >= 0
        assert visits >= trees and visits >= leaves >= 0 and ext >= 0
        k = key(i, h)
        assert k not in seen
        seen.add(k)
        rows.append(r)
    assert seen == expected
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit", action="store_true", help="check case coverage, no replay")
    mode.add_argument("--smoke", action="store_true", help="replay three small cases")
    mode.add_argument("--case", type=int, nargs=2, metavar=("SITE", "MASK"))
    mode.add_argument("--axes", action="store_true",
                      help="test only the partition into both diagonals versus both axes")
    parser.add_argument("--emit", action="store_true", help="print C++ input instead")
    args = parser.parse_args()
    rows = records()
    if args.smoke:
        rows = [r for r in rows if r[:2] in {(77, 12), (5, 9), (12, 3)}]
        assert len(rows) == 3
    if args.case:
        rows = [r for r in rows if key(*r[:2]) == key(*args.case)]
        assert len(rows) == 1
    if args.axes:
        rows = [r for r in rows if r[1] in (3, 12)]
        assert len(rows) == 105

    data = "".join(f"{r[2]} {r[3]} {r[1]}\n" for r in rows)
    if args.emit:
        print(data, end="")
        return
    if not args.audit:
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "delete"
            subprocess.run(["g++", "-O3", "-march=native", "-std=c++17",
                            HERE / "delete.cpp", "-o", exe], check=True)
            test = subprocess.run([exe], input=data, text=True, stdout=subprocess.PIPE)
            if test.returncode:
                print(test.stdout, file=sys.stderr)
                test.check_returncode()
            got = [tuple(map(int, line.split())) for line in test.stdout.splitlines()]
            assert got == rows
    print("audited" if args.audit else "replayed", len(rows), "cases")
    print("diagonal pairs, margins, trees, visits, seeds, extension calls")
    print(*(sum(r[k] for r in rows) for k in range(5, 11)))


if __name__ == "__main__":
    main()
