"""Reproduce the legal eight-replacement neighborhoods and count components."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from pathlib import Path
import subprocess
import tempfile
from check import starts, HERE


def components(n, data):
    # A vertex is the bit mask of the complete placement.
    vertices = [sum(1 << x for x in s) for s in data]
    edges = Counter()
    adj = {v: set() for v in vertices}
    for v,w in combinations(vertices, 2):
        k = (v ^ w).bit_count() // 2
        if k <= 8:
            edges[k] += 1
            adj[v].add(w)
            adj[w].add(v)
    sizes = Counter()
    unseen = set(vertices)
    while unseen:
        stack = [unseen.pop()]
        size = 0
        while stack:
            u = stack.pop()
            size += 1
            more = adj[u] & unseen
            unseen.difference_update(more)
            stack.extend(more)
        sizes[size] += 1
    print(n, "edges", sorted(edges.items()), "components", sorted(sizes.items()))
    if n == 28:
        assert edges == {1:180, 2:30, 3:12, 4:6, 5:8, 8:8}
        assert sizes == {1:720, 2:30, 3:48, 4:6, 5:4}
    else:
        assert edges == {3:2, 5:4}
        assert sizes == {1:4, 2:6}


def audit(n, data, trace):
    seeds = [set(map(int, row.split())) for row in (HERE/f"{n}.txt").read_text().splitlines()]
    rows = trace.splitlines()
    assert rows.pop() == f"inputs {len(seeds)}"
    found = set()
    for row in rows:
        index, k, *t = map(int, row.split())
        assert 0 <= index < len(seeds) and 1 <= k <= 8 and len(set(t)) == len(t) == 2*k
        old = seeds[index]
        assert set(t[:k]) <= old and not set(t[k:]) & old
        new = tuple(sorted((old - set(t[:k])) | set(t[k:])))
        assert new in data, (n, index, new)
        found.add((index, new))
    expected = {(i,s) for i,a in enumerate(seeds) for s in data if 1 <= len(a.difference(s)) <= 8}
    assert found == expected and len(rows) == len(expected)
    print(n, "directed replacements from representatives", len(rows), flush=True)


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = ArgumentParser()
    parser.add_argument("--full", action="store_true", help="repeat both exhaustive searches")
    args = parser.parse_args()
    for n in (28,30):
        data = starts(n)
        trace = (HERE / f"legal{n}.txt").read_text()
        audit(n, data, trace)
        components(n, data)
        if args.full:
            with tempfile.TemporaryDirectory() as work:
                exe = Path(work) / "exchange"
                subprocess.run(["g++", "-std=c++17", "-O3", "-march=native",
                                f"-DSIDE={n}", HERE / "exchange.cpp", "-o", exe], check=True)
                with (HERE / f"{n}.txt").open() as stream:
                    out = subprocess.check_output([exe], stdin=stream, text=True)
                assert out == trace
                print(n, "full search matched", flush=True)
    if not args.full:
        print("Records only. Full searches are required to prove closure.")


if __name__ == "__main__":
    run()
