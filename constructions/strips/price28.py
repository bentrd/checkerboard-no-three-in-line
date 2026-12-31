"""Integer proof that the prescribed eight points do not extend to 43."""
from itertools import combinations
import json
from check import folder, place, read

sites = [(x, y) for x in range(28) for y in range(x % 2, 28, 2)]
core = set(place(28, 0, read()))
assert core == {(13+x, 13+y) for a in (-1, 1) for b in (-11, 11)
                for x, y in ((a, b), (b, a))}


def line(p, q):
    a, b = p
    c, d = q
    assert a != c or b != d
    return {(x, y) for x, y in sites if (d-b)*(x-a) == (c-a)*(y-b)}


possible = set(sites) - core
for p, q in combinations(core, 2):
    possible -= line(p, q)
unit, *record = json.loads((folder/'prices.json').read_text())
assert type(unit) is int and unit > 0
owed = dict.fromkeys(possible, unit)
cost = 0
for i, j, price in record:
    assert all(type(v) is int and v >= 0 for v in (i, j, price))
    points = line(sites[i], sites[j])
    cost += (2-len(core & points))*price
    for p in points & possible:
        owed[p] -= price
cost += sum(max(0, v) for v in owed.values())
print(len(possible), "remaining sites,", len(record), "priced lines")
print("Additional sites at most", cost, "/", unit)
assert 4*cost == 139*unit
assert cost < 35*unit
