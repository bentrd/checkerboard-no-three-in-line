"""Verify a lower bound for fixed subfamilies of principal lines at side 28."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def violated(row):
    """Count all pairs on each line by its primitive equation ax+by=c."""
    assert len(set(row)) == len(row) == 43
    assert all(0 <= i < 392 for i in row)
    points = [(p//14, 2*(p%14)+(p//14)%2) for p in row]
    counts = Counter()
    for (x,y),(u,v) in combinations(points,2):
        a,b = y-v,u-x
        g = gcd(a,b)
        if a < 0 or (a == 0 and b < 0):
            g = -g
        a,b = a//g,b//g
        counts[a,b,a*x+b*y] += 1
    bad = frozenset(line for line,n in counts.items() if n >= 3)
    assert bad and all((a,b) in {(0,1),(1,0),(1,1),(1,-1)} for a,b,c in bad)
    return bad


def possible(rows, k):
    """Can at most k lines meet every remaining set of violations?"""
    if any(not row for row in rows):
        return False
    forced = {next(iter(row)) for row in rows if len(row) == 1}
    if forced:
        k -= len(forced)
        rows = [r for r in rows if r.isdisjoint(forced)]
    if k < 0:
        return False
    if len(rows) <= k:
        return True
    # Greedily find pairwise disjoint sets of violations.
    used = set()
    lower = 0
    freq = Counter()
    for row in rows:
        if row.isdisjoint(used):
            lower += 1
            if lower > k:
                return False
            used.update(row)
        for line in row:
            freq[line] += 32**(8-len(row))
    line = max(freq,key=freq.get)
    return (possible([r for r in rows if line not in r], k-1) or
            possible([r-{line} for r in rows], k))


def main():
    data = Path(__file__).with_name("boards.txt").read_text().splitlines()
    rows = [violated(list(map(int,line.split()))) for line in data]
    forced = sorted(next(iter(row)) for row in rows if len(row) == 1)
    assert len(rows) == len(set(rows))
    print(len(rows), "witnesses and",len(forced),"individually necessary principal lines.")
    print("Individually necessary lines (a,b,c) in ax+by=c",forced)
    bound = 67
    assert len(rows) == 80 and len(forced) == 43
    assert Counter(map(len,rows)) == {1:43, 2:27, 3:10}
    assert not possible(rows,bound-1)
    assert possible(rows,bound)
    print("Minimum number of principal lines hitting this list",bound)


if __name__ == "__main__":
    main()
