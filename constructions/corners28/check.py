"""Recombine complete outer-corner patterns and fill every remaining site."""
from itertools import combinations
from pathlib import Path
import argparse
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def xy(p):
    x, j = divmod(p, 14)
    return x, 2*j + x%2


def images(s):
    t = [14*xy(p)[1] + xy(p)[0]//2 for p in s]
    for q in (s, t):
        yield tuple(sorted(q))
        yield tuple(sorted(391-p for p in q))


def corner(p):
    x, y = xy(p)
    if x+y <= 12:
        return 0
    if x+y >= 42:
        return 1
    if x-y >= 14:
        return 2
    if x-y <= -14:
        return 3
    return 4


def legal(s):
    if len(set(s)) != len(s) or any(p < 0 or p >= 392 for p in s):
        return False
    for (x,y),(a,b),(c,d) in combinations(map(xy,s),3):
        if (x-a)*(y-d) == (x-c)*(y-b):
            return False
    return True


def encode(root):
    source = (root / "paths" / "28.txt").read_text().splitlines()
    starts = set()
    for line in source:
        s = tuple(map(int, line.split()))
        assert len(s) == 42 and legal(s)
        starts.update(images(s))
    assert len(starts) == 968
    sets = [{tuple(p for p in s if corner(p) == i) for s in starts}
            for i in range(4)]
    counts = [len(c) for c in sets]
    assert counts == [843, 843, 868, 868]
    print("Corner pattern counts", counts, flush=True)
    data = []
    for group in sets:
        data.append(str(len(group)))
        for s in sorted(group):
            assert legal(s)
            assert all(q in sets[corner(q[0])] for q in images(s))
            data.append(" ".join(map(str, (len(s),*s))))
    return "\n".join(data)+"\n"


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parent)
    args = parser.parse_args()
    data = encode(args.root)
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / "corners"
        subprocess.run(["g++", "-std=c++17", "-O2", "-march=native",
                        str(HERE / "corners.cpp"), "-o", str(exe)], check=True)
        result = subprocess.run([str(exe)], input=data, text=True, capture_output=True)
        print(result.stdout, end="")
        if result.stderr:
            print(result.stderr)
        result.check_returncode()
        assert result.stdout == (HERE / "trace.txt").read_text()
    print("Verified both choices of opposite corners.")


if __name__ == "__main__":
    main()
