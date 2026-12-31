"""Validate the finite centered transfer inputs and replay their searches."""
import argparse
import itertools
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
# source side -> (source count, source size, target side, required matches)
SPECS = {29: (6, 44, 28, 36), 30: (3, 45, 28, 43), 31: (1, 48, 30, 40)}


def verify_board(side, points):
    assert len(points) == SPECS[side][1]
    assert len(set(points)) == len(points)
    assert all(type(a) is int and 0 <= a < side for p in points for a in p)
    assert len({(x+y) % 2 for x, y in points}) == 1
    for (a, b), (c, d), (e, f) in itertools.combinations(points, 3):
        assert (a-c)*(b-f) != (a-e)*(b-d)
    if side == 29:
        assert {(side-1-y, x) for x, y in points} == set(points)


def domains(side, points, color):
    """Align the centers, then reflect an odd-color target to even."""
    _, _, n, required = SPECS[side]
    gap = side - n
    row = [len(points), required]
    for x, y in points:
        options = []
        for a in range(n):
            for b in range((color-a) % 2, n, 2):
                if max(abs(2*(a-x)+gap), abs(2*(b-y)+gap)) > gap:
                    continue
                v = n-1-b if color else b
                assert (a+v) % 2 == 0
                options.append((n//2)*a + v//2)
        assert len(set(options)) == len(options)
        row.extend([len(options), *sorted(options)])
    return row


def cases():
    sources = json.loads((ROOT / "sources.json").read_text())
    seen = {n: 0 for n in SPECS}
    rows = []
    for board in sources:
        side = board["side"]
        points = list(map(tuple, board["points"]))
        verify_board(side, points)
        for color in ((0,) if side == 29 else (0, 1)):
            key = (side, seen[side], color)
            rows.append((key, domains(side, points, color)))
        seen[side] += 1
    assert seen == {side: spec[0] for side, spec in SPECS.items()}
    transcript = (ROOT / "nodes.txt").read_text().splitlines()
    assert len(transcript) == len(rows) == 14
    counts = []
    for ((key, _), line) in zip(rows, transcript):
        n, i, c, match, finish = map(int, line.split())
        assert (n, i, c) == key and match > 0 and finish >= 0
        assert (finish == 0) == (n == 30)
        counts.append((match, finish))
    assert tuple(map(sum, zip(*counts))) == (111728859, 400952)
    return rows, counts


def replay(rows, counts, chosen, native):
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "transfer"
        command = [os.environ.get("CXX", "c++"), "-std=c++17", "-O3"]
        if native:
            command.append("-march=native")
        subprocess.run([*command, str(ROOT / "transfer.cpp"), "-o", str(binary)],
                       check=True)
        for side in (28, 30):
            ids = [i for i in chosen if SPECS[rows[i][0][0]][2] == side]
            if not ids:
                continue
            data = [str(side)]
            for i in ids:
                data.append(" ".join(map(str, [i, *rows[i][1]])))
            print(f"Running {len(ids)} cases on side {side}", flush=True)
            result = subprocess.run([str(binary)], input="\n".join(data)+"\n",
                                    stdout=subprocess.PIPE, text=True, check=True)
            actual = [tuple(map(int, line.split())) for line in result.stdout.splitlines()]
            expected = [(i, *counts[i]) for i in ids]
            if actual != expected:
                raise RuntimeError(f"Node counts differ. Expected {expected}, got {actual}")
            print(f"Matched all {len(ids)} cases on side {side}")


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O so all checks run.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true", help="repeat all searches")
    parser.add_argument("--case", type=int, action="append", choices=range(14),
                        help="replay just this zero-based row of nodes.txt (repeatable)")
    parser.add_argument("--native", action="store_true", help="add -march=native")
    args = parser.parse_args()
    rows, counts = cases()
    print("Validated 10 source sets, 14 cases and the transcript format.")
    if args.replay or args.case:
        replay(rows, counts, args.case or range(len(rows)), args.native)
    else:
        print("Pass --replay to repeat the exhaustive searches.")


if __name__ == "__main__":
    main()
