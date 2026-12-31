# Side 28 with both diagonal populations fixed

This checks one even-color profile at a time for a legal set of 43
sites. It keeps both axial populations variable throughout the search.
The [first exclusions](profiles.txt) remove **31** previously unresolved
profiles in **1,725,786,685** recursive calls. The two columns give
the profile ID and the exact visit count. See [the geometry
calculation](../geometry/geometry.md#central-diagonals) for the
consequences. Use the following from this folder to repeat that batch.

~~~sh
python3 -B replay.py --new
~~~

The 31 cases split into four groups. With S = x+y−27 and H = x−y
the central labels run from −8 to 8. The radius is max(|S|,|H|).

| Excluded feature | Number of profiles | IDs in the ledger |
|---|---:|---|
| Two central labels with just one point each | 1 | 41230 |
| Only 12 points within radius 14 | 1 | 22629 |
| Three points outside radius 25 | 3 | 2523, 2524, 30588 |
| Both opposite corners occupied | 26 | All remaining entries |

The counts refer to the surviving profiles before this batch. The joint
check in [moments.py](../sieve28/moments.py) recomputes the radial
bounds after removing all 31. In particular at least 42 points have
radius at most 26, so the two sites of radius 27 cannot both be used.

## Short diagonals and shared profiles

The [next eight cases](outer.txt) take 234,472,897 visits in the same checker. Among them are the last three profiles with three or more doubles on the ten diagonals of length at most five. A [shared tree](batch.md) covers another three profiles in 25,222,592 visits. Use the following commands to replay these two additional batches.

~~~sh
python3 -B replay.py --outer
python3 -B batch.py
~~~

The [guided search](../guided28/README.md) handles further cases involving central diagonals. The [combined verification](../sieve28/moments.py) checks disjointness and computes both the central and outer counts.

## Comparison with previous searches

The separate [benchmark records](records.txt) verify the method
on previously excluded profiles. ID 73023 is a benchmark, already excluded in
`alternative28/rings.txt`. It must not be subtracted from the live
profile count a second time. ID 33128 supplies a smaller smoke test
already covered by `sieve28/records.txt`.

| Profile | Recursive calls here | Earlier recorded calls |
|---|---:|---:|
| 33128 | 574,986 | 247,866 |
| 73023 | 187,091,469 | 4,668,068,665 |

For 73023 the earlier count was 24.95 times as large. The smaller
benchmark favors the earlier method. The costs of a call differ, and
trial probes used only to order the branches are outside these counts.
These are comparisons of tree sizes.

## Replay

Use Python 3.10 or later, GCC with libstdc++ and an AVX-512BW/DQ CPU.
From this directory run

```
python3 -B replay.py --case 73023
```

For the shorter test, replace `73023` with `33128`. If the repository
is elsewhere, supply its location with
`--root`. The output is the zero-based profile ID and
the number of recursive calls, including failed leaves. The script
compares both with `records.txt`. Successful exhaustion requires normal
exit. A solution prints its ordered site indices and exits with status
42. There is no cutoff, random sampling or floating-point computation.

To inspect the input or build separately, use

```
python3 -B replay.py --case 73023 --emit > input
g++ -O3 -march=native -std=c++17 check.cpp -o check
./check < input
```

Keep assertions enabled. Optionally add `-DPROGRESS` to print the visit
count to standard error every 8,388,608 calls. The reference replay
regenerates the list using `sieve28/check.py --emit`. Feeding an
arbitrary profile directly to the C++ program would only test those
supplied populations, independently of the ID printed alongside them.

## Coordinates and prices

Number the 392 even-color sites by `14x + floor(y/2)` in zero-based
coordinates. The four families, in input order, have indices

* 0 through 27 for `(x+y)/2`
* 28 through 54 for `41+(x−y)/2`
* 55 through 82 for `55+x`
* 83 through 110 for `83+y`.

The first input row gives the ID and 55 diagonal populations. Reverse
each diagonal family if necessary to make its centered first moment
nonnegative. The maps `(x,y) → (27−y,27−x)` and `(x,y) → (y,x)`
perform the two independent reversals and preserve this color.

The remaining 16 rows are price vectors of length 111. Start with
`sieve28/cuts.txt` and take its 207 rows in each orientation, ordered
by no reversal, second family reversed, first family reversed and both
reversed. The zero-based row number is 207 times the orientation number
plus the original row index. Rank by increasing initial budget divided
by the largest axial price or one, whichever denominator is larger.
Break ties by row number. Take the first 16, retaining repetitions.
For ID 73023 the indices are

```
151 565 399 813 163 577 141 555 733 319 596 511 124 820 553 182
```

The C++ checker independently verifies nonnegative axial prices and
nonnegative site costs, where cost is the sum of the four incident
prices. Each coefficient has absolute value at most 2,000,000.

## Why the tree is exhaustive

For each price vector the initial budget is the sum of diagonal
population times price plus twice every axial price. In any completion
this equals the sum of selected site costs plus the price of all vacant
axial slots. Debit only chosen site costs permanently. On an axial line
with unused capacity a and g free sites, at least max(0,a−g) slots must
stay vacant. Charge them temporarily at every node. A negative balance
rules out the node. Delete sites too expensive for any balance, repeating
until stable. Of the remaining min(a,g) slots, if even one more vacancy
is unaffordable then all must be occupied. If two more vacancies are
unaffordable, at most one can be vacant. The strongest requirement from
any price is necessary.

For speed, bucket zero represents zero exactly. A positive balance uses
bucket `min(255,max(1,balance >> shift))`. The upper endpoint for
positive bucket j is `((j+1) << shift)−1`. The shift is chosen so this
last endpoint covers every site cost and every one- or two-vacancy
charge. Thus even a balance beyond the final endpoint can never lose an
affordable option. The selected site's cost is tested at the exact
balance. All signed 32-bit calculations fit. The initial budget,
selected costs and forced vacancies together have absolute sum at most
`(198+43×4+112)×2,000,000`.

Reject a diagonal with fewer free sites than its remaining demand.
Branch on any primary line with positive requirement d and f free
sites. The first chosen site is among the first f−d+1, in site order.
In each child remove that site and the earlier candidates on the line.
Close each newly filled line, and remove every free site collinear with
the new site and a previous choice. The masks use integer determinants
and cover all slopes. Every legal completion belongs to one child.
Depth 43 supplies a placement. Exhaustion excludes the given profile.

The default pivot minimizes `2(f−d)+2−d`, giving the fewest first-site
choices. Through depth 12, when there is no forced choice, also consider
lines with one extra first-site choice. Simulate the immediate children
and put P equal to the product over 55 diagonals of the binomial
coefficients for choosing their remaining populations from free sites.
Each line scores the sum over its children of approximations to
`1024 × (P_child/P)^(1/4)`, with impossible children scored zero.
Choose the smallest score, breaking ties by line index. The ratio starts at 2^40 and is multiplied by
successive numerator factors and divided with integer truncation by
their corresponding denominator factors. Each factor ratio is at most
one, and each numerator is at most 378. A table gives the integer
fourth root. These probes only choose a pivot. Every child of that
pivot is still tested by the regular search rules.
