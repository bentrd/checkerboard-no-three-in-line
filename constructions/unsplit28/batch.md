# One tree for several diagonal profiles at side 28

Each row of `batch.txt` lists the number of profiles, their zero-based
indices in the 74,047-row sieve and the number of recursive calls in
their common search. From this directory use

```
python3 -B batch.py
```

Use Python 3.10 or later, GCC with libstdc++ and AVX-512BW
and AVX-512DQ. The script regenerates the profiles, compiles
`batch.cpp`, runs every group to exhaustion and compares the output
with the ledger. For a separate build use

```
python3 -B batch.py --emit > input
g++ -O3 -march=native -std=c++17 batch.cpp -o batch
./batch < input
```

Keep assertions enabled. A solution prints the site indices and exits
with status 42. There is no cutoff and all arithmetic is integral.

## Input and grouping

Use the even-color board, line numbering, site order and price
convention of the [individual search](README.md). Each family of
diagonal populations is reversible by a board symmetry. Choose the
orientation that minimizes the integer having bit j set precisely for
an occupied level j, numbering each family from zero. Break a tie by
making the centered first moment nonnegative. Every group contains at
most 64 profiles. After orientation they have exactly the same sets of
occupied diagonals. The checker verifies this condition.

Generate the same 828 oriented price rows from `sieve28/cuts.txt`.
For each row, use the largest initial budget over the group in the
priority criterion of the individual search and retain the first 16.
Each profile keeps its own 16 budgets. The checker verifies that all
site costs and all prices of axial vacancies are nonnegative.

## Shared recursion

A bit mask tracks the profiles still possible after the current
selections and exclusions. For a diagonal, a target must lie between
the number already selected and that number plus the free count. On
a positive diagonal, only one and two can occur as targets. The mask
`twos[h]` gives those needing two. Intersect with this mask if two
sites have been taken, or with its complement if at most one could
still be attained. Reject if all targets on a line are impossible.
A table indexed by eight-bit submasks computes the exact population
and budget extrema over the live profiles.

As in the individual search, temporarily charge the compulsory axial
vacancies in addition to the costs of chosen sites. A profile fails
if any such bill exceeds its initial budget. After these tests use,
in each coordinate, the **largest remaining budget** among survivors.
Any inferred minimum axial demand and any deletion for excessive
site cost are then valid for every survivor. A diagonal may be closed
only once its maximum remaining demand is zero. Repeat after any
deletion. The same 256-bucket rounding, arithmetic bounds and exact
collinearity masks as in the individual search apply.

Normally branch on a diagonal with a common positive remaining demand
or on an axis with an inferred positive minimum demand. For f free
sites and requirement d, try each first choice among the first
f−d+1 candidates, excluding earlier ones. The child removes all
newly saturated lines and sites collinear with any selected pair.
When no such common requirement is available before depth 43, choose
a diagonal with positive **maximum** remaining demand d. In this case
also descend once with the first f−d+1 candidates all excluded when
a smaller demand is possible. This covers every placement with none
of those sites selected. Each step strictly reduces the free set.

Through depth 12 the same integer fourth-root score as in the individual
search probes several candidate lines using the **maximum** diagonal
demands in the score. The extra omission child contributes 1024 to that
score when applicable. This only changes branch order. The regular
tests check all actual branches. At depth 43 the diagonal tests force
agreement with any surviving profile since each family has target sum
43. Exhaustion therefore excludes every listed profile.
