# Profile-specific prices for the exact moment search

This calculation uses the [same four fixed margins and vacancy equations](moment.md) on the 28 by 28 board. It searches additional profiles without imposing point-set symmetry. No relaxation result or numerical LP output is trusted by the verifier.

The 1,123 new profiles took 258,369 complete axial alternatives and 188,187,475 recursive calls. We replayed them without caps in three batches of 1,035, three and 85. The second batch finished the last cases at vacancy square sum 858. All 70 previously outstanding cases with budget below 42 are now ruled out.

## Certificates

The integer incidence matrix $A$ has 392 rows, one per site, and 111 columns, one per line of the four families in order U, V, X, Y. Given all four populations $m$, each selection vector $s$ must satisfy $A^T s=m$. The crucial test is the identity

$$
m^T p = s^T (A p).
$$

For any integer price row $p$ with nonnegative site costs $A p$, this excludes $m$ if the left side is negative. Otherwise the left side is a budget on future selected site costs. To support early rejection while generating the two vacancy lists, require that both axial blocks of $p$ are nonnegative. This can always be arranged by subtracting each axial block's minimum from that block and adding both minima to the first diagonal block. Site costs are unchanged.

Each price block in `new_prices.txt.gz` starts with a profile ID and the number of custom rows. The next lines contain 111 integers each. The checker validates the ranges, signs and all 392 site costs of every custom row it uses. For a profile with $k$ custom rows it takes the usual sixteen sorted reference rows, then replaces their last $k$ slots in reverse order by the custom rows. All other tests and branching rules agree with the exact moment calculation. No custom rows are needed for a profile absent from the file.

## Discovery

For a fixed diagonal profile we sampled complete axial populations from the vacancy dynamic program. Given a nonempty sample, let $b$ be its mean population vector. We solved the linear program minimizing $b^T p$ with $A p\ge0$ and all prices between −1 and 1. A strictly negative optimum gives a price violated by part of the sample. We scaled and rounded these prices to integers. On each first-family diagonal we increased its price by any negative minimum site cost in absolute value. We removed sampled vectors having negative budget at the resulting row and repeated on the rest.

Many unrelated samples produced the same prices. We pooled the rows, reflected them in the two long diagonals and selected rows per profile. To evaluate one row on one sampled population, assign zero weight to a negative budget. Otherwise use the cube of the fraction of all sites affordable on that budget. Starting with unit weight per sampled population, greedily choose a row minimizing the sum of the updated weights after multiplication, taking at most ten rows. We also retained some successful initial trials using the mean-based rows directly. Sampling, LP choices, scoring and exploratory search limits affect only the discovery phase.

The last batch targeted profiles with only 18 doubly occupied diagonals in at least one family. We also tried subtracting a multiple of the average incidence vector of candidate sites from the sample mean before solving for prices. This favors prices that penalize those sites. For six cases we chose prices by intersecting the affordable site sets from consecutive trials, minimizing the sum of sixth powers of the remaining site counts across the sample.

## Independent replay

Place `moment_custom.cpp`, `margin_replay.py`, `new_records.txt`, and `new_prices.txt.gz` alongside the original sieve data. Run `python3 -B margin_replay.py --fast` for the AVX-512BW and AVX-512DQ replay. Omit `--fast` to use the scalar traversal. The optional `--smoke` checks only 32 small instances. Use Python 3.10+ and GCC with C++17. The uncapped checker prints the profile ID, the number of complete axial alternatives and the number of recursive calls. A witness exits with status 42.

## Combining the results

The initial enumeration allows capacity two at every diagonal. The extreme sum levels 0 and 54 contain only one grid site each, so their counts cannot be two. This eliminates another 16 profiles after the other searches. This argument uses distinct sites.

These tables describe the intermediate count before the [complete-margin searches](../alternative28/README.md), [shared searches](../cluster28/README.md), [flexible axial search](../unsplit28/README.md) and [guided search](../guided28/README.md), which together leave 54,769 profiles. Run `python3 -B moments.py --combined --records-only --emit` to print the 62,227 remaining profile IDs after checking that the ledgers are disjoint. For an uncapped rerun of both moment searches replace `--records-only` by `--fast`, and run `python3 -B twelve.py --fast` separately to reproduce the four other exclusions. Reading the ledgers alone does not establish the reported search results.

| Singly occupied diagonals | Profiles remaining |
|---:|---:|
| 2 | 3,292 |
| 4 | 20,678 |
| 6 | 28,495 |
| 8 | 9,216 |
| 10 | 546 |

All 502 of the original 74,047 profiles with vacancy square sum $Z<866$ have been excluded. By the [distance identity](moment.md), the sum of squared distances to the center of the original board is at most $7308-866/4=7091.5$ for any legal 43-set. The remaining profiles have original price budget at least 42. A profile counts line populations. It can contain many concrete placements, or none.

## Doubly occupied diagonals

Every remaining profile requires at least 18 diagonals with two points in each family. There are 435 cases with exactly 18 in one of the families. This follows by counting the entries equal to two separately in positions 1 through 28 and 29 through 55 of each surviving profile, with the budget in position zero. The following table keeps the names of the families after normalizing the color to even.

| Sum family | Difference 18 | Difference 19 | Difference 20 | Difference 21 |
|---:|---:|---:|---:|---:|
| 18 | 0 | 0 | 59 | 126 |
| 19 | 0 | 419 | 4,823 | 3,765 |
| 20 | 68 | 4,085 | 20,444 | 9,391 |
| 21 | 182 | 4,286 | 11,287 | 3,292 |
