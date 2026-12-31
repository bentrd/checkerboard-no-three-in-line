"""Check 42-sets directly, or replay the closure at overlap 39."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ALL = (1 << 392) - 1


def coordinates(i):
    x, j = divmod(i, 14)
    return x, 2*j + x % 2


def images(row):
    t = [14*y + x//2 for x, y in map(coordinates, row)]
    for s in row, t:
        yield tuple(sorted(s))
        yield tuple(sorted(391-p for p in s))


@lru_cache(None)
def other_points(i, j):
    """All other even-color sites on the line through i and j."""
    x, y = coordinates(i)
    u, v = coordinates(j)
    a, b = u-x, v-y
    d = gcd(a, b)
    a //= d
    b //= d
    if (a+b) % 2:
        a *= 2
        b *= 2
    mask = 0
    for sign in (-1, 1):
        p, q = x + sign*a, y + sign*b
        while 0 <= p < 28 and 0 <= q < 28:
            mask |= 1 << (14*p + q//2)
            p += sign*a
            q += sign*b
    return mask & ~(1 << j)


def read(path):
    rows = [tuple(map(int, s.split())) for s in path.read_text().splitlines()]
    assert len(set(rows)) == len(rows)
    return rows


def direct(rows):
    signatures = set()
    labeled = set()
    for s in rows:
        assert len(set(s)) == len(s) == 42
        assert min(s) >= 0 and max(s) < 392 and s == min(images(s))
        points = list(map(coordinates, s))
        for axis in zip(*points):
            assert min(axis) == 0 and max(axis) == 27
        # A secant may contain no third selected point. Every vacant
        # site must lie on at least one secant for maximality.
        occupied = sum(1 << i for i in s)
        blocked = 0
        for i,j in combinations(s, 2):
            blocked |= other_points(i, j)
        assert blocked == ALL ^ occupied
        signature = tuple(sorted((x-u)**2 + (y-v)**2
                                 for (x,y),(u,v) in combinations(points, 2)))
        assert signature not in signatures
        signatures.add(signature)
        labeled.update(images(s))
    print("Verified maximal 42-sets", len(signatures), "classes,", len(labeled), "with images.")
    print("A legal 43 would raise the minimum totals to", len(signatures)+43,
          "classes and", len(labeled)+172, "with images.")
    return labeled


def inspect(trace, ninputs, rows, labeled):
    lead, counts, histogram = (line.split() for line in trace)
    assert lead[::2] == ["seeds", "components", "orbits40", "directed"]
    assert counts[0] == "labeled" and counts[4] == "classes42"
    assert histogram[0] == "extensions" and len(histogram) == 8
    n, components, orbits, directed = map(int, lead[1::2])
    n40, n41, n42, classes = map(int, counts[1:4] + counts[5:])
    cells = list(map(int, histogram[1:]))
    assert n == ninputs and 1 <= components <= ninputs
    assert n40 == sum(cells) and orbits <= n40 <= 4*orbits
    assert n42 == len(labeled) and classes == len(rows)
    assert not directed % 2
    assert not cells[6] and sum(i*a for i,a in enumerate(cells)) == 41*n41
    assert 861*n42 <= sum(comb(i,2)*a for i,a in enumerate(cells))
    # Count 39-sets contained in a reached 42-set by a two-term
    # inclusion-exclusion bound. Every such 39-set has at least three
    # one-site extensions to reached 40-sets.
    masks = [sum(1 << i for i in s) for s in labeled]
    duplicate_bound = sum(comb((x&y).bit_count(), 39) for x,y in combinations(masks,2))
    correction = n42*comb(42,3) - duplicate_bound
    n39 = 40*n40 - directed//2 + correction
    print("39-set lower bound", n39, "including correction", correction)
    print("Counts for sizes 40, 41 and 42", n40, n41, n42)


def combine(outputs, rows, trace):
    # Any common 40-set orbit would connect the input components
    # and thus repeat an orbit of 42-sets between the batches.
    found = []
    summaries = []
    for output in outputs:
        summaries.append(output[-3:])
        for line in output[:-3]:
            n, v, *s = map(int, line.split())
            assert (n, v) == (42, 0)
            found.append(tuple(s))
    assert sorted(found) == sorted(rows)
    for j,wanted in enumerate(trace):
        records = [t[j].split() for t in summaries]
        assert all(len(s) == len(wanted.split()) for s in records)
        for k,token in enumerate(wanted.split()):
            if token.isdigit():
                assert sum(int(s[k]) for s in records) == int(token)
            else:
                assert all(s[k] == token for s in records)
    print("Both closure batches matched.")


def replay(seeds, rows, trace):
    outputs = []
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / "closure"
        subprocess.run(["g++", "-std=c++17", "-O3", "-march=native",
                        str(HERE / "closure.cpp"), "-o", str(exe)], check=True)
        for group in [seeds[:305], seeds[305:]]:
            data = "".join(" ".join(map(str, s))+"\n" for s in group)
            result = subprocess.run([exe], input=data, text=True, stdout=subprocess.PIPE)
            if result.returncode:
                print(result.stdout[-1000:])
                result.check_returncode()
            outputs.append(result.stdout.splitlines())
    combine(outputs, rows, trace)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = ArgumentParser()
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--root", type=Path, default=HERE.parent)
    args = parser.parse_args()
    base = read(args.root / "paths" / "28.txt")
    assert len(base) == 305
    seeds = base + read(HERE / "additional.txt")
    rows = read(HERE / "sets.txt")
    assert len(set(seeds)) == len(seeds) and set(seeds) <= set(rows)
    labeled = direct(rows)
    trace = (HERE / "trace.txt").read_text().splitlines()
    inspect(trace, len(seeds), rows, labeled)
    if args.full:
        replay(seeds, rows, trace)
    else:
        print("Static checks only. Use --full for closure.")


if __name__ == "__main__":
    main()
