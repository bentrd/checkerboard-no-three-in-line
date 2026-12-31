"""Verify weighted certificates for three restrictions of the 43-site problem."""
import json
from collections import Counter
from itertools import combinations
from math import gcd
from functools import lru_cache
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable Python assertions.")


def line(p, q):
    x, y = p
    a, b = q[0] - x, q[1] - y
    g = gcd(a, b)
    if a < 0 or a == 0 and b < 0:
        g = -g
    a, b = a // g, b // g
    return (a, b, a * y - b * x)


def violated(points):
    pairs = Counter(line(p, q) for p, q in combinations(points, 2))
    lines = {l for l, n in pairs.items() if n >= 3}
    assert lines
    assert all(a and b and abs(a) != abs(b) for a, b, c in lines)
    directions = {(a, b) for a, b, c in lines}
    classes = {tuple(sorted((abs(a), abs(b)))) for a, b in directions}
    return lines, directions, classes


def images(indices):
    assert len(indices) == len(set(indices)) == 43
    assert all(type(i) is int and 0 <= i < 392 for i in indices)
    points = [(i // 14, 2 * (i % 14) + (i // 14) % 2) for i in indices]
    for P in (points, [(y, x) for x, y in points]):
        yield P
        yield [(27 - x, 27 - y) for x, y in P]


data = json.loads(Path(__file__).with_name("proof.json").read_text())
labels = ("lines", "directions", "slope classes")
totals = Counter()
families = set()
loads = [Counter() for _ in labels]
for weights, indices in data["rows"]:
    assert len(weights) == 3 and all(type(w) is int and w >= 0 for w in weights)
    for points in images(indices):
        for i, bad in enumerate(violated(points)):
            if i == 1:
                families.add(frozenset(bad))
            totals[i] += weights[i]
            for item in bad:
                loads[i][item] += weights[i]

print(len(data["rows"]), "base configurations")
for i, label in enumerate(labels):
    M = max(loads[i].values())
    assert 0 < M <= data["den"][i]
    bound = (totals[i] + M - 1) // M
    print(label, "total", totals[i], "max load", M, "lower bound", bound)
    assert bound >= (433, 19, 6)[i]

# Each set of bad directions must be met. Bit j denotes row j.
rows = []
for r in sorted(families, key=lambda a: (len(a), sorted(a))):
    if not any(t <= r for t in rows):
        rows.append(r)
contains = Counter()
for j, row in enumerate(rows):
    for direction in row:
        contains[direction] |= 1 << j
intersects = [0] * len(rows)
for j, row in enumerate(rows):
    for direction in row:
        intersects[j] |= contains[direction]


def first(mask):
    return (mask & -mask).bit_length() - 1


@lru_cache(maxsize=40000)
def can_hit(mask, k):
    if not mask:
        return True
    # Greedily choose disjoint remaining rows, which need distinct hits.
    remaining = mask
    for _ in range(k):
        if not remaining:
            break
        remaining &= ~intersects[first(remaining)]
    if remaining:
        return False
    # A hit to this particular remaining row is necessary.
    return any(can_hit(mask & ~contains[d], k - 1) for d in rows[first(mask)])


assert not can_hit((1 << len(rows)) - 1, 20)
print("At least 21 extra directions are necessary.")
