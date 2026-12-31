"""Verify 43-site near misses and replay the nine-replacement search."""
from argparse import ArgumentParser
from itertools import combinations, product
from pathlib import Path
import tempfile
import subprocess

HERE = Path(__file__).resolve().parent


def point(p):
    x,j = divmod(p,14)
    return x,2*j+x%2


def collinear(t):
    (x,y),(a,b),(u,v) = map(point,t)
    return (a-x)*(v-y) == (b-y)*(u-x)


def starts():
    signatures = set()
    for row in (HERE/"near.txt").read_text().splitlines():
        p = list(map(int,row.split()))
        assert len(set(p)) == len(p) == 43 and 0 <= min(p) <= max(p) < 392
        sig = tuple(sorted((a-u)**2+(b-v)**2 for (a,b),(u,v) in combinations(map(point,p),2)))
        assert sig not in signatures
        signatures.add(sig)
        bad = sorted(t for t in combinations(sorted(p),3) if collinear(t))
        assert len(bad) == 2 and set(bad[0]).isdisjoint(bad[1])
        for t in bad:
            (a,b),(u,v),_ = map(point,t)
            assert a!=u and b!=v and abs(a-u)!=abs(b-v)
        for i,j in product(*bad):
            yield sorted(set(p)-{i,j})
    assert len(signatures) == 25


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = ArgumentParser()
    parser.add_argument("--full",action="store_true")
    args = parser.parse_args()
    rows = list(starts())
    counts = (HERE/"trace.txt").read_text().splitlines()
    assert len(rows) == len(counts) == 225
    print("Verified 25 distinct distance multisets, with two disjoint oblique triples each.")
    if not args.full:
        print("Use --full to establish the overlap limit.")
        return
    data = "".join("41 "+" ".join(map(str,row))+"\n" for row in rows)
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/"exchange"
        subprocess.run(["g++","-std=c++17","-O3","-march=native",
                        str(HERE/"exchange.cpp"),"-o",str(exe)],check=True)
        result = subprocess.check_output([exe,"7","43"],input=data,text=True)
    lines = result.splitlines()
    assert len(lines) == len(rows)
    for i,(line,expected) in enumerate(zip(lines,counts),1):
        assert line.startswith(f"{i} checked ")
        assert line.split(" time ")[0] == expected
    print("All 225 neighborhoods matched the trace.")


if __name__ == "__main__":
    run()
