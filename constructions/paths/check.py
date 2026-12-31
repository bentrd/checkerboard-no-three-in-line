"""Verify the starting configurations and replay the bounded-triple searches."""
from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path
import tempfile
import subprocess
import json

HERE = Path(__file__).resolve().parent


def images(s, n):
    half = n // 2
    tr = [half * (2*(p % half) + (p//half) % 2) + (p//half)//2 for p in s]
    for t in s, tr:
        yield tuple(sorted(t))
        yield tuple(sorted(n*half - 1 - p for p in t))


def coordinates(p, n):
    x, j = divmod(p, n//2)
    return x, 2*j + x%2


def starts(n):
    rows = (HERE / f"{n}.txt").read_text().splitlines()
    result = set()
    signatures = set()
    for line in rows:
        s = tuple(map(int, line.split()))
        assert len(set(s)) == len(s) == (42 if n == 28 else 45)
        assert s == min(images(s, n)) and 0 <= s[0] and s[-1] < n*n//2
        points = [coordinates(p, n) for p in s]
        for (x,y),(a,b),(c,d) in combinations(points,3):
            assert (x-a)*(y-d) != (x-c)*(y-b)
        signatures.add(tuple(sorted((x-a)**2+(y-b)**2
                                    for (x,y),(a,b) in combinations(points,2))))
        result.update(images(s, n))
    print(n, "representatives", len(rows), "placements", len(result),
          "distinct distance multisets", len(signatures), flush=True)
    assert len(signatures) == len(rows)
    return result


def compare(root, n, data):
    if n == 28:
        def from_list(q):
            return set(images([14*x+y//2 for x,y in q], n))
        expected = set()
        for row in (root / "halfturn28/sets.txt").read_text().splitlines():
            h = map(int, row.split()[1:])
            expected.update(images([s for p in h for s in (p,391-p)], n))
        expected.update(from_list(json.loads((root / "boards/28even.json").read_text())["points"]))
        for folder in ("legal42", "harvest28", "further28", "extras28"):
            for row in (root / folder / "boards.txt").read_text().splitlines():
                expected.update(images(tuple(map(int, row.split())),n))
        assert len(expected) == 852
    else:
        expected = set()
        for k in (15, 20, 21, "20b"):
            p = json.loads((root / f"board30/odd/30_0_45_{k}.json").read_text())["points"]
            expected.update(images([15*x+y//2 for x,y in p], n))
        assert len(expected) == 16 and expected == data
    assert expected <= data
    print("Previously listed", len(expected), "additional", len(data - expected), flush=True)


def replay(n, historic=False):
    extra = ["-DSINGLE30"] if historic else []
    suffix = "mixed" if n == 30 and not historic else ""
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / "path"
        subprocess.run(["g++", "-std=c++17", "-O3", "-march=native",
                        f"-DSIDE={n}", *extra, str(HERE / "path.cpp"), "-o", str(exe)], check=True)
        rows = (HERE / f"{n}.txt").read_text().splitlines(keepends=True)
        if historic:
            assert n == 30 and len(rows) == 4
            rows = rows[:3]
        out = subprocess.check_output([str(exe)], input="".join(rows), text=True)
    assert out == (HERE / f"trace{n}{suffix}.txt").read_text()
    print("Verified", n, "historical" if historic else "current", out.splitlines()[-2:], flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = ArgumentParser()
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--root", type=Path)
    parser.add_argument("--side", type=int, choices=(28,30))
    args = parser.parse_args()
    for n in ([args.side] if args.side else [28,30]):
        boards = starts(n)
        if args.root:
            compare(args.root, n, boards)
        if args.full:
            replay(n)
            if n == 30:
                replay(n, historic=True)


if __name__ == "__main__":
    main()
