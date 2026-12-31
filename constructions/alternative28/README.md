# Pricing each complete set of line counts on the 28 by 28 board

This search tests diagonal profiles of a hypothetical 43-point placement on a single checkerboard color with no three collinear. For each profile in the first batch, count the doubly occupied sum diagonals and the doubly occupied difference diagonals. The smaller of those counts is 18. A second batch instead tests profiles of high squared radius. A third batch prioritizes low budgets. A fourth also targets singly occupied levels and possible centroid locations. The fifth batch returns to low budgets. No batch imposes a geometric symmetry on the placement.

## Replay

Run `python3 -B replay.py --fast` from this directory on a machine with GCC, libstdc++, Python 3.10+ and AVX-512BW and AVX-512DQ. Omit `--fast` for the slower scalar code. The optional `--smoke` checks one small case from each batch. The full script runs the [diagonal sieve](../sieve28/README.md), unpacks `allprices.gz` and compares the uncapped integer search against the eight ledgers records.txt, radial.txt, ranked.txt, further.txt, window.txt, center.txt, bands.txt and rings.txt in sequence. The single case in center.txt also runs in smoke mode. The [shared search](../cluster28/README.md) has its own replay. A 43-site witness would print its site indices and exit with status 42. Every record gives the following five numbers.

1. The zero-based profile ID in the output of `sieve28/check.py --emit`.
2. Complete axial alternatives passing the original sixteen prices.
3. Alternatives passing all 2,111 additional budget tests.
4. Search trees left after residue and site availability tests.
5. Total recursive calls including failed leaves.

## Testing complete margins

Follow the [moment argument](../sieve28/moment.md) to enumerate both axial vacancy lists in every admissible split. This uses the original sixteen price rows chosen from the 207 initial inequalities and their reflections. These rows have nonnegative axial prices, so the costs of partially enumerated vacancies remain valid lower bounds.

After both vacancy vectors are known, all 111 line populations are prescribed. Let $A$ be the site by line incidence matrix in order U, V, X, Y, with $U=(x+y)/2$, $V=13+(x-y)/2$, $X=x$ and $Y=y$. At a complete population vector $m$, every valid selection $s$ satisfies $A^T s=m$. A price row $p$ with nonnegative site costs $Ap$ therefore satisfies

$$
m^T p = s^T (Ap) \ge 0.
$$

At this step axial prices may be negative. Check every additional price on every site. For each column vacancy vector store the full budget before axial vacancies minus its column bill, and for each row vacancy vector store its row bill. Their difference gives the exact budget for each of the 2,111 rows. Reject a negative result. Intersect the affordable site masks over all rows as in the original moment checker. The masks round their price thresholds upward, so every affordable site is retained.

For the surviving sites $S$, write $F(p,b)$ for the number admitted by row $p$ at budget $b$, using the same rounded thresholds and restricting to $S$. To pick sixteen prices for this particular tree, prefer the smallest values of

$$
3 F(p,\lfloor m^T p/4\rfloor)+F(p,\lfloor m^T p/24\rfloor),
$$

breaking ties by input order. The smaller budgets are only for ranking. Every actual charge is against the full remaining budget.

## Seventeen more exact populations

In addition to full geometric lines, track the two residue tables described in the [moment notes](../sieve28/moment.md). To see the first identity, let $X_i,Y_j,S_k,D_l$ count residues modulo 3 of $x,y,x+y,x-y$. Each point in cell $(i,j)$ lies on all four residue lines through that cell and every other point lies on one. Its population is therefore

$$
N_{ij}=(X_i+Y_j+S_{i+j}+D_{i-j}-43)/3.
$$

For the second table use $X_i,Y_j$ for counts modulo 4. Only the eight same-parity cells occur. Let $O$ count odd $x$, and $P,Q$ count odd values of $(x+y)/2,(x-y)/2$ respectively. Since $x$ is odd when these two parities differ, $t=(P+Q-O)/2$ counts sites where both halves are odd. These are precisely the two even cells $(0,2)$ and $(2,0)$. The odd cells $(1,1)$ and $(3,3)$ together have population $P-t$. This fixes twice the populations of $(0,0)$ and $(1,1)$ as $X_0+Y_0-t$ and $X_1+Y_1+P-t-O$. Obtain the other six counts by subtraction. Reject any nonintegral or negative result.

Remove sites when a required residue population is filled. Reject a node if any class has fewer available sites than required. The vectorized implementation places the nine and eight counts in the spare byte lanes of the diagonal and axial vectors. Counts never exceed the number of sites in a class, which is at most 50. Only geometric lines take part in branch scoring.

## Search and certificates

Use the same exhaustive first-member traversal as the original moment search. For a required line with $r$ remaining positions and $f$ available sites, branch on the first selected member among the first $f-r+1$ sites. Remove earlier candidates, sites on completed lines and residue classes, and sites collinear with any previously selected site and the new choice. Subtract the chosen site's exact costs on all sixteen rows, rejecting an overrun. Repeat until failure or completion.

All supplied prices have magnitude at most two million. Even accounting separately for the 86 diagonal incidences, 112 full axial slots and 26 vacancies, an absolute bound of 448 million suffices for the additive budgets. The moment argument's integer and threshold bounds apply here too.

The price file begins with the number of rows, followed by 111 signed integers per row. It pools existing sieve prices and their reflections with additional rows found by LP searches on sampled axial alternatives. We targeted both the mean population and individual populations, sometimes subtracting a multiple of the average incidence vector on the allowed sites to expose more expensive sites. After rounding, increasing the price on a sum diagonal can correct any negative site cost there. This is a way to find certificates. No floating-point LP computation or selection heuristic is needed to validate a supplied inequality.

## Replayed result

The full vectorized replay excluded the 57 listed profiles. Of 996,285 complete axial alternatives that passed the initial sixteen prices, 65,419 had nonnegative budgets at every additional price. After the other initial checks, 65,376 search trees required 80,281,315 recursive visits. This reduces the number of alternatives sent to the search by a factor of about 15 relative to the first budget tests. It does not give the same factor in running time.

## Radial layers

Let Z be the combined squared vacancy moment defined in the [moment argument](../sieve28/moment.md). On the 28 by 28 board the sum of squared distances to the center is 7308 − Z/4. The residue of Z modulo 8 is 2. Sorting by Z gives the following new exclusions, checked with exactly the same algorithm.

| Z | Previously unexcluded | Newly excluded |
|---:|---:|---:|
| 866 | 9 | 9 |
| 874 | 30 | 30 |
| 882 | 35 | 35 |
| 890 | 48 | 48 |
| 898 | 66 | 66 |

The second batch uses 1,634,090 complete axial alternatives, with 174,192 passing all budget tests. Its 173,396 search trees required 2,330,455,969 recursive calls. In the initial sieve's 74,047 pairs all 1,627 with Z below 906 are now excluded, so the sum of squared distances is at most 7,081.5.

## Ranking by available budget

The first two batches combined with the [previous tally](../sieve28/extra.md) left 61,982 pairs. From that list, the third batch excludes **3,735 more**. The first 1,286 exclusions had a residual budget of 60 or less in the original sieve. This includes all 157 previously open cases with budget at most 48. We chose the other 2,449 exclusions using the smallest normalized budgets across a collection of prices with nonnegative axial entries. We also used short pilot runs to estimate search sizes. The selection rule affects the order of work only. Every included case ran to completion with the same exact search. Incomplete cases contribute nothing to the exclusions.

The third ledger records 28,449,665 complete alternatives, 1,278,357 nonnegative budgets, 1,274,526 trees and 654,118,669 recursive visits. It leaves the radial bound unchanged.

## Further profile tests

The third batch left 58,247 pairs. The fourth excludes **1,647 more**, including all 42 remaining cases with original budget 50. We also prioritized singly occupied diagonals, small distances from the centroid to grid points or unit-square centers, and low normalized budgets. Only completed searches enter further.txt.

Of 15,567,832 complete alternatives, 848,396 had nonnegative budgets under every additional price. After the initial tests, 846,306 trees required 494,120,970 recursive visits. The radial bound is unchanged. The [centroid calculation](../geometry/geometry.md) now puts the centroid at least $\sqrt{61}/43$ grid units from every integer site.

| Singly occupied diagonals | Before fourth batch | Newly excluded | Remaining |
|---:|---:|---:|---:|
| 2 | 3,159 | 47 | 3,112 |
| 4 | 19,594 | 383 | 19,211 |
| 6 | 26,673 | 773 | 25,900 |
| 8 | 8,347 | 375 | 7,972 |
| 10 | 474 | 69 | 405 |

## Fifth batch

From the preceding 56,600 pairs, the fifth batch excludes **1,200 more**. It prioritized the 29 cases checked at original residual budget 52 and then small relative budgets across multiple sets of prices. All rows in window.txt ran to completion. Only completed exclusions were used. No limit on visits occurs in the replay.

The 9,237,965 complete axial alternatives gave 517,684 nonnegative budgets. The 515,199 trees required 444,022,624 recursive calls. This ledger is independent of the restricted deletion tests.

## Central diagonals and shared searches

The fifth batch left 55,400 profile pairs. Among these, ID 3133 alone has an empty diagonal in the central intervals $|x+y-27|\le 7$ or $|x-y|\le 8$ on the even color. Its empty level is $x-y=8$ in the stored orientation. The sixth ledger [center.txt](center.txt) excludes this case. Of 28,374 complete axial alternatives, 3,687 passed the budget tests. The 3,682 search trees required 48,767,773 recursive visits.

The [shared search](../cluster28/README.md) excludes a further **566** pairs in 19 groups. Within a group, the normalized first moments and total quadratic moment agree. The solver enumerates common axial alternatives once and shares branches across all compatible diagonal profiles. For these groups, 961,644 four-margin assignments reached search. They required 37,119 shared trees with 409,559,349 recursive visits.

A [seventh batch](bands.txt) excludes another 5 pairs, chosen for unusually sparse central diagonal counts. The 159,677 axial alternatives yielded 17,774 nonnegative budgets. The 17,746 search trees required 158,724,102 visits. Only finished exclusions appear in the ledger.

An [eighth batch](rings.txt) excludes another 6 pairs, chosen for unusually sparse central diagonal counts. The 233,852 axial alternatives yielded 62,874 nonnegative budgets. The 62,378 search trees required 6,931,998,473 visits. Only finished exclusions appear in the ledger.

## Current profile counts

A [separate search with flexible axial counts](../unsplit28/README.md) excludes 31 more profiles. There are now 54,791 pairs with original residual budget at least 54. Of these, 373 have only 18 doubly occupied levels in at least one family. In order of 2, 4, 6, 8 and 10 singly occupied diagonals the counts are 3,011, 18,685, 25,052, 7,651 and 392. Every remaining pair meets all [19 central diagonals](../geometry/geometry.md#central-diagonals) and doubles at least 17.

| Doubled sum levels | Difference 18 | Difference 19 | Difference 20 | Difference 21 |
|---:|---:|---:|---:|---:|
| 18 | 0 | 0 | 47 | 113 |
| 19 | 0 | 290 | 4,013 | 3,245 |
| 20 | 55 | 3,367 | 18,049 | 8,451 |
| 21 | 158 | 3,758 | 10,234 | 3,011 |

Use `python3 -B ../sieve28/moments.py --all-prices --records-only --emit` from this folder to check that the batches are disjoint, check the table, and emit the remaining indices. This checks recorded claims only. Full replay instructions are in the [project guide](../README.md).
