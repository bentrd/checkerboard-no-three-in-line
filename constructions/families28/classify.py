"""Optional classification of all 17-direction covers of the certificate."""
from pathlib import Path
import runpy

here = Path(__file__).parent
verifier = here / 'check.py'
data = runpy.run_path(str(verifier))
rows = data["rows"]
first = data["first"]
intersects = data["intersects"]
contains = data["contains"]
hits = set()


def collect(mask, chosen):
    if not mask:
        hits.add(chosen)
        return
    remaining = mask
    for _ in range(17 - len(chosen)):
        if not remaining:
            break
        remaining &= ~intersects[first(remaining)]
    if not remaining:
        for d in rows[first(mask)]:
            collect(mask & ~contains[d], chosen | {d})


collect((1 << len(rows)) - 1, frozenset())
assert len(hits) == 78 and all(len(h) == 17 for h in hits)
required = frozenset.intersection(*hits)
assert required == {(3, -1), (3, 1), (1, -5), (5, -1),
                    (1, -3), (5, 3), (1, 3), (3, 5)}
print(len(hits), "possible 17-direction covers of these examples.")
print("All include these primitive directions for even color.", sorted(required))
print("For odd color negate the second coordinate of each direction.")
