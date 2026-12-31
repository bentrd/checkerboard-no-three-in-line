# Two diagonal edge deletions and independent sets on side 28

Suppose there is a legal 43-set on one color of the 28 by 28 board. Its principal graph $G$ joins sites sharing a row, column or diagonal of slope $\pm1$.

**Deleting any two diagonal edges leaves an odd cycle.** Equivalently, every division of the sites into two parts avoiding repeated rows and columns within parts leaves at least three diagonal pairs inside the parts in total. Such divisions exist because the row and column edges form two matchings.

**Every 22 sites have at least two principal edges even after discarding all diagonal lines of magnitude greater than 21**, where the magnitudes are $|x+y-27|$ and $|x-y|$. Thus after deleting those lines and any one additional edge, an odd cycle of length at most 27 remains.

**Every independent set of 21 sites in $G$ meets at least 42 of the following 43 principal lines** on the even color, using coordinates from 0 to 27.

* The 18 diagonals with $|x+y-27|\le 17$ and the 17 with $|x-y|\le 17$.
* The rows and columns indexed $0,1,26,27$.

To see another consequence, let $G_0$ contain just the edges on those 43 lines. If an independent 21-set exists in $G$, splitting off this set leaves at most one edge of $G_0$ inside either part in total. Indeed any such edge requires a missed line. Thus two edge-disjoint odd cycles on the marked lines alone would preclude an independent 21-set. Also, the independent set has either 13 or 14 sites at Manhattan distance at most 17 from the center. Every site lies on at least one of the marked diagonals because $|x+y-27|+|x-y|\le27$. A site lies on both precisely inside this diamond. Counting incidences therefore gives 21 plus the number of sites inside. In the case of 13 sites inside, the independent set must meet every marked row and column.

Reflect one coordinate for the other color. These are necessary conditions. The existence of a legal 43-set remains open.

## Why one side suffices

Suppose deleting two edges left a bipartite graph. By the [two-pair result](../odd28/README.md), every 22 sites in the original graph contain at least two edges. Thus the larger part must contain both deleted edges. It has exactly 22 sites, since if it had more we could choose 22 omitting one endpoint. The edges are disjoint by the [single-site result](../deletion28/README.md), since otherwise removing their common vertex would leave a bipartite graph. Their principal lines $i,j$ are distinct. We have two necessary conditions.

* The larger part is a legal 22-set with exactly the two doubled principal lines $i,j$, giving two disjoint pairs.
* The smaller part is an independent 21-set avoiding both $i$ and $j$, because both lines are already full.

For each pair of lines from the deletion family the search rules out at least one of these two possibilities by testing all corresponding seeds for **arbitrary** extension to 43. The choice of side affects runtime only. In particular a 21-site test excludes that missing pair for every independent 21-set, regardless of the graph on the other sites. For every pair of marked lines the ledger contains the 21-site test. This proves the independent-set assertion. It also proves that deleting any two edges on the 43 marked lines leaves an odd cycle. Hence any partition with just two edges inside the parts must use at least one row or column edge and at least one edge outside the marked family.

## Enumeration

Use the centered labels
$$
 S=x+y-27,\quad H=x-y,\quad X=2x-27=S+H,\quad Y=2y-27=S-H.
$$
The line indices are $(S+27)/2,41+H/2,55+x,83+y$. Transposition and half-turn generate four symmetries preserving the even color. Retain the lexicographically least sorted pair of indices among its four images. This leaves 574 pairs for the diagonal-only deletion claim.

The signed prices $p_\ell$ are the integers in [prices.py](../prices.py), repeated in [pairs.cpp](pairs.cpp). Each site costs the sum of its four prices minus 694, always nonnegative. At capacity $c$ with occupancy $d$, a line costs $c\max(0,p_\ell)-dp_\ell\ge0$. Use capacity one except on $i,j$ in the 22-site test, where the capacity is two. After paying the charges for the two fixed occupancies, the remaining budgets for the other line charges and all site costs are
$$
 B_{21}=728-\sum_{\ell\in\{i,j\}}\max(0,p_\ell),\qquad
 B_{22}=34+\sum_{\ell\in\{i,j\}}(p_\ell-\max(0,-p_\ell)).
$$
These follow by summing the site costs and line charges. The fixed occupancies are both zero or both two.

As in the [distinguished-site proof](../deletion28/README.md), enumerate all occupancy lists in each family with the target population, respecting the budget. A bit indicates an occupied line. Preload the contributions of the two second copies for target 22. Join lists by the sums of $X$ and $Y$, the identity $X^2+Y^2=2(S^2+H^2)$ and equal odd populations on both axes. With at least 20 distinct labels in each axial list, the absolute first moment is at most $160+2\cdot27=214$, safely below the cutoff 230. Indeed the largest 20 odd labels from $-27$ to 27 sum to 160. Among symmetries preserving $\{i,j\}$ retain the least tuple of the four binary masks in integer order.

Set the [seventeen residue populations](../odd28/README.md#residues-and-branching) using the current target size. Discard sites on empty lines, in empty classes, or at the possible intersection of $i,j$. That intersection cannot be used in either test. Reject a free count below its required count, and enforce the budget remaining for site costs. Choose a line with remaining demand exactly one and the fewest options. Such a line exists at any unfinished feasible node because at least two directional families contain no doubled lines. Try every option. Each chosen site closes all its principal lines except a doubled line still needing a second site. Close filled residue classes and remove every nonprincipal secant to earlier choices by exact determinants. Each leaf at the target starts the [arbitrary extension search](../odd28/README.md#arbitrary-extensions) from scratch with clipped prices and budget 762. A witness would print its site numbers and exit with status 42. Neither stage has a cutoff.

## Dropping the outer diagonals

Let $G_*$ keep all 56 rows and columns and just the 43 diagonal labels of magnitude at most 21. We show **every 22 sites induce at least two edges of $G_*$**. Suppose instead they induce at most one. Call a principal line containing two of the 22 sites a double. At least two doubles exist in the full graph by the [two-pair result](../odd28/README.md).

First suppose both axes have distinct coordinates and there are exactly two doubles. At least one of the two diagonal magnitudes exceeds 21. For disjoint pairs, the ledger above contains the 22-site test for all such choices. In fact it also covers all choices with sum of magnitudes exceeding 32, a total of 262 pair types for the union. For pairs sharing a site $v$, necessarily $|S|+|H|\le27$. The remaining 21 sites meet both diagonals through $v$ and avoid its row and column. The [single-site ledger](../deletion28/records.txt) contains the mask 3 test for every such $v$ with an outer diagonal, twelve choices modulo symmetry. Thus the two-double case is impossible. More generally, if exactly two doubles exist and both are diagonal, their magnitudes are at most 21 and add to at most 32. In particular at least one has magnitude at most 16.

To check the remaining cases, write $s=\sum S^2$ and $t=\sum H^2$. For 22 distinct axial labels the maximum square sum is $7308-70=7238$, by omitting the six smallest magnitudes. With one axial double this maximum increases by $27^2-7^2=680$. If the central diagonal labels do not double, then $s\ge3542$ and $t\ge3564$, by filling the smallest magnitudes first. A second copy of an outer label cannot lower these minima. A single central double saves at most $21^2-1=440$ in the first family or $22^2=484$ in the second.

* For distinct rows and columns with at least three diagonal doubles, at most one central, we have $s+t\le7238$. Both diagonal lists may be reversed independently by symmetry. Omit six labels from each axis. Their total omitted square sum $Z=2(7308-s-t)$ is less than 2000.
* For exactly one axial double there are no central doubles and at least one outer double. Transpose to put the double in $X$. Use half-turn to retain one orientation of the $S$ list, and test both orientations of $H$. Here $s+t\le7578$ and $Z\le404$. Omit seven labels in $X$ and six in $Y$, and add a second copy of one retained $X$ label. The net omitted square sum in $X$ is at least $119-729=-610$ and at most $404-70=334$. Thus the raw omissions cost at most 1063 in $X$ and at most 1014 in $Y$.

In both cases [fringe.py](fringe.py) enumerates lists of 22 diagonal entries, each multiplicity zero, one or two. An exact suffix minimum of the remaining square sum prunes this recursion. Match the axial lists by first moments, the net omitted square sum $Z$ and the odd population, discarding negative total site costs. Run the same exact search on each surviving assignment. This time doubled lines may intersect in chosen sites, so each choice closes just the incident lines with remaining demand one. There is always a remaining row of demand one until completion.

| Axial doubles | Diagonal lists | Complete margins | Retained | Search calls | Seeds | Extension calls |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 2,533 | 436 | 358 | 127,781 | 2 | 233 |
| 1 | 1,122 | 22,066 | 19,801 | 17,811,114 | 35 | 25,489 |

None of these seeds extended. This proves the assertion for $G_*$. Deleting all outer diagonal edges and any one further edge therefore still leaves an odd cycle, since otherwise the larger color class would contradict the assertion.

## Short odd cycles after discarding lines

The [direct bound from the two-pair calculation](../odd28/girth.md#a-direct-bound-using-the-two-pair-calculation) applies to $G_*$ itself and gives an odd cycle of length at most 25. **After discarding the outer diagonals and then deleting any one edge, an odd cycle of length at most 27 remains.** This uses the following general observation.

Let $F$ have odd order $m\ge9$ and suppose every $(m+1)/2$ vertices induce at least two edges. Then after deleting any edge $e$, the shortest odd cycle has length at most $2m/3$. Indeed $F-e$ has independence number at most $(m-1)/2$ and is therefore nonbipartite. If its shortest odd cycle had length $g>2m/3$, we would have $2g-m\ge3$. Apply the [retraction lemma](../odd28/girth.md#a-retraction-lemma) to $F-e$. For consecutive fibers of sizes $a_i$, indexed modulo $g$, let
$$
 d_i=(m-1)/2-\sum_{j=0}^{(g-3)/2} a_{i+2j}.
$$
These are nonnegative by independence. Two consecutive sums cover all fibers except the one at $i-1$, giving $a_{i-1}=1+d_i+d_{i+1}$. Each nonsingleton therefore has a neighboring nonsingleton.

Three consecutive singletons are impossible. Removing the middle vertex leaves two alternating independent classes, each of size $(m-1)/2$. Restoring that vertex to either class creates at most one edge in $F-e$, so both enlarged classes must contain $e$ in $F$. This is impossible since they intersect in one vertex. Thus every run of singletons has length at most two and every run of nonsingletons has length at least two. There are at least as many nonsingletons as singletons, giving $m\ge3g/2$, a contradiction.

**The bound 27 also applies to $G_*-v$ for any vertex $v$ provided it still has an odd cycle.** This proviso holds whenever $\deg_{G_*}(v)\le3$, in particular whenever $v$ lies on an outer diagonal. Indeed otherwise a bipartition after removing $v$ would have two parts of 21 and adding $v$ to each requires two neighbors there.

Here are details of the size bound for this last claim. The clipped prices in the extension search give at most 762 for all vacancies. If nine distinct retained diagonals each had a vacancy, they alone would cost at least $2(64+68+120+128)+168=928$. At least 35 of the 43 retained diagonal labels thus give edges. There are also at least 15 row and 15 column edges, giving at least 61 edges after one vertex deletion.

Suppose the shortest odd cycle in $G_*-v$ has length $g\ge29$. Again retract onto it. Three consecutive singleton fibers would allow removing the middle vertex and restoring it to a larger alternating class, producing at least 22 vertices with at most one edge in $G_*$. Let $L$ be the number of nonsingleton fibers, in $q$ runs. There are singleton fibers because $42<2g$. We have $2q\ge g-L$, $q\le L$, and $L\ge10$. There are $r=42-g\le13$ vertices outside the cycle. Put
$$
 \Delta=\sum_{w\text{ outside}}(4-\deg_{G_*-v}(w)).
$$
The cycle vertices have degree sum at most $2g+2r=84$ since each outside vertex sees at most two cycle vertices. Consequently $122\le84+4r-\Delta$, giving $\Delta\le14$.

An isolated nonsingleton fiber contributes at least two to $\Delta$. Each end of a longer run contributes at least one unless the next fiber inside the run has size at least three. At most $r-L$ fibers have that size and each spoils at most two end contributions. Thus $\Delta\ge2q-2(r-L)\ge g+L-2r\ge L+3$. This leaves just the following cases.

* For $L=10$ all ten runs are isolated by $2q\ge g-L$, already contributing at least 20.
* For $L=11$ there are at least nine runs. If at least eight are isolated they contribute at least 16. Otherwise exactly seven are isolated and two are of length two. To keep $\Delta\le14$ each end of both longer runs must contribute zero, so all four of their fibers have size at least three. This contradicts $r-L\le2$.

## Reproduction

Run in this directory using Python 3.10+ and GCC with libstdc++ on an AVX-512BW and AVX-512DQ machine. Keep assertions enabled.

~~~sh
python3 -B check.py --audit
python3 -B check.py --smoke
python3 -B check.py
python3 -B fringe.py
~~~

The first command checks the ledger coverage only. The second runs three small cases, and the third repeats all ledger tests. The fourth checks the extra cases for dropping the outer diagonals and checks coverage of the twelve single-site cases, whose full replay is in [deletion28](../deletion28/README.md). Use `--outer` with `check.py` for just the 262 disjoint-pair cases needed with `fringe.py`. Use `--diagonals` for the diagonal-only deletion result, `--marked` for the independent-set assertion, or `--case 12 34 21` for one row. The option `--emit` writes C++ input instead.

Each row in [records.txt](records.txt) gives the two line indices, target size, budget after the fixed occupancies, count of diagonal list pairs, complete assignments before symmetries, assignments retained after symmetry and residue checks, first-stage calls, seeds, and extension calls. The counts measure branches across tests.

| Target size | Cases | Diagonal pairs | Margins | Retained | Search calls | Seeds | Extension calls |
|---|---:|---:|---:|---:|---:|---:|---:|
| 21 | 376 | 62,131 | 6,271,614 | 4,727,729 | 2,653,174,379 | 12,995 | 19,589,156 |
| 22 | 284 | 32,894 | 1,105,668 | 760,378 | 1,028,813,119 | 2,602 | 1,416,127 |
| All | 660 | 95,025 | 7,377,282 | 5,488,107 | 3,681,987,498 | 15,597 | 21,005,283 |

None of the seeds extended to 43 sites.
