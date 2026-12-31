# Four 45-point sets at side 30

Each color has four mutually noncongruent examples. The coordinates run from 0 through 29. Opposites are exchanged by the half-turn about the board center. Reflection across the vertical midline transfers each example to the other color.

| Complete opposite pairs | Even color | Odd color |
| ---: | --- | --- |
| 15 | [Coordinates](30_0_45_15.json) | [Coordinates](30_1_45_15.json) |
| 20 | [Coordinates A](30_0_45_20.json) | [Coordinates A](30_1_45_20.json) |
| 20 | [Coordinates B](30_0_45_20b.json) | [Coordinates B](30_1_45_20b.json) |
| 21 | [Coordinates](30_0_45_21.json) · [Diagram](points.pdf) | [Coordinates](30_1_45_21.json) |

Run `python3 -B check.py` here to test all 14,190 triple determinants in each file, count opposite pairs and verify that all four multisets of squared distances are distinct on each color.

### Completing three particular cores

Retain the complete pairs of an even-color placement. The remaining points are as follows.

| Example | Points outside the core |
| --- | --- |
| 20 pairs A | (2,6), (6,18), (12,8), (23,15), (27,7) |
| 20 pairs B | (2,24), (8,26), (21,7), (25,7), (27,3) |
| 21 pairs | (4,2), (10,12), (25,11) |

For each row, the only individually admissible additions are the listed points and their opposites. Exactly two choices give a legal 45-set, namely the listed additions and their simultaneous half-turn. No choice gives a legal 46-set. The checker enumerates all individually admissible sites and tests all subsets of the two relevant sizes. After the individual checks, every possible new triple contains at least two additions.

## Why 21 opposite pairs is sharp

Use the separately verified [bound of 44 for half-turn invariant sets at side 30](../README.md). Suppose a legal set has 22 complete opposite pairs and at least one further point p. Its invariant 44-site core can accept p, so by rotation it can also accept the opposite point q. If q is already present, we have an invariant set of size 46. Otherwise consider adding both p and q to the core. A forbidden triple would have to contain both additions and a point r of the core. The line pq passes through the center, so the opposite of r is also on this line and in the core. Then p, r and the opposite of r already form a forbidden triple. This is impossible. The resulting invariant 46-set contradicts the bound, proving sharpness.

## Search

The first searches recombined near-solutions on two chosen families of parallel lines by partitioning their differences into alternating cycles. Replacing one parent by the other on complete cycles preserves any common counts on the two families. Penalizing collinear triples and moving individual sites then repairs the offspring. Another search started with symmetric 44-sets. Removing one opposite pair leaves a 42-site core. Testing the remaining individual additions in triples found the example with 21 pairs.

The second example with 20 pairs came from a search over symmetric cores. A tabu search moved one opposite pair at a time, penalizing collinear triples. Starting from legal 44-site placements, the next passes traversed legal 21-pair and 20-pair cores by replacing one pair at a time. They also tried removing one further pair, then testing compatible subsets of individually admissible single points.

The proof uses the displayed coordinates and the cited symmetry result independently of these heuristics. The [path searches](../../paths/README.md) examine larger moves from all four starts.

## Optional overlap calculation

Any legal 46-set can share at most **36 points** with any displayed set on the same color. Square images inherit the bound. Run `python3 -B replay.py` on a machine with GCC and AVX-512 including vector population count. This calculation is separate from checking the 45-point sets.

The script uses the even color, since reflection transfers the result to the odd color. It numbers sites by 15x + floor(y/2), choosing a canonical image under transposition and the half-turn for each input. For every number of deletions k from zero through eight, a candidate sharing exactly 45−k points must add k+1 sites outside the original set.

For each outside site, the original pairs collinear with it form a matching. Two such pairs sharing a vertex would be a collinear triple of original points. An outside site is available precisely when every blocking pair has lost at least one endpoint. The code counts surviving pairs for all outside sites using four simultaneous bit masks, least significant bit first. Overflow sites and original sites start at 15, so neither can drop to zero within eight deletions.

The recursive search deletes original sites in increasing order. When deleting a site, decrease the counts on its incident pairs except those whose other member was already deleted. A count decreases by at most one. At the final deletion, only sites with current count zero or one can become available. Prune when this leaves too few possibilities. For each deletion set with enough available sites, the insertion recursion considers them in increasing order, excluding all sites collinear with each newly selected site and any retained or previously inserted site. The replay compares the counts of calls to the insertion routine from each deletion depth, and a successful insertion would print a witness instead of the expected transcript.

The argument rules out small changes to these examples. It leaves unrestricted existence of a 46-set open.
