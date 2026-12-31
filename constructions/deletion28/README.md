# Every single-site deletion leaves an odd cycle on side 28

Suppose a legal 43-set exists on one color of the 28 by 28 square. Form its graph $G$ by joining sites sharing a row, column or diagonal of slope $\pm1$. These are the four principal directions.

**For every vertex $v$, the graph $G-v$ still contains an odd cycle.** In particular its shortest odd cycle has length at most 27, by the [single-deletion argument](../odd28/girth.md#an-odd-cycle-of-length-at-most-27-after-a-deletion). The original graph has an odd cycle of length at most **21**. Indeed if its shortest odd cycle had length $g\ge23$, the [retraction lemma](../odd28/girth.md) would give at least $2g-43\ge3$ vertices belonging to every odd cycle. The existence of a legal 43-set remains open.

## A distinguished site and two directions

By the [two-pair result](../odd28/README.md), every 22 sites have at least two principal edges. If $G-v$ were bipartite, its two parts would therefore each have size 21. Adding $v$ to either part forces two neighbors in that part. Since no direction can supply more than one neighbor, each supplies exactly one. Thus the four directions at $v$ split into two pairs, one for each part.

For each distinguished site and each unordered split, **it suffices to test just one side of the split**. Call the chosen part $A$. It has 21 sites meeting each principal line at most once. Of the four lines through $v$, the two named by the chosen side must each contain a site of $A$, and the other two must avoid it. Check all such $A$ for which $A\cup\{v\}$ is legal. The extension search tests arbitrary completions to 43, so it even excludes the chosen side in the absence of a bipartition.

Reflect one coordinate as needed to take the even color. Use coordinates from 0 to 27 and index a site by $14x+\lfloor y/2\rfloor$. Transposition and half-turn reduce the distinguished site to $x\le y$ and $x+y\le26$, giving 105 sites. Give the four directions bits $1,2,4,8$ in order of constant
$$
     S=x+y-27,\quad H=x-y,\quad X=2x-27,\quad Y=2y-27 .
$$
A side is a mask with two bits set. Complementary masks describe the same split. At the 14 sites with $x=y$ transposition also exchanges the two mixed splits, leaving $105\cdot3-14=301$ cases. The choice of tested side in [records.txt](records.txt) only affects runtime. The verifier checks the full list of cases modulo these equivalences.

## Searching one side

The line indices are $(S+27)/2,41+H/2,55+x,83+y$. Give each line $\ell$ the signed price $p_\ell$ in [delete.cpp](delete.cpp), the same values as [prices.py](../prices.py). Each site has nonnegative cost equal to the sum of its incident prices minus 694. Charge a line with occupancy $d\in\{0,1\}$ the nonnegative amount $\max(p_\ell,0)-d p_\ell$. The sum of the 21 site costs and all the line charges is
$$
    \sum_\ell\max(p_\ell,0)-21\cdot694=728 .
$$
First pay for the four fixed bits at $v$. Enumerate binary occupancy lists for each direction, retaining exactly 21 ones and keeping within the remaining charge budget. Join the four lists by combining the two diagonal lists with two axial lists satisfying
$$
 \sum X=\sum S+\sum H,\qquad \sum Y=\sum S-\sum H,\qquad
 \sum(X^2+Y^2)=2\sum(S^2+H^2).
$$
The two axes have equal numbers of sites with odd coordinate. The absolute axial first moments are at most 147, the sum of the 21 largest odd labels from $-27$ to 27. Subtract the charges of all the unfixed lines to get the exact remaining site budget.

For each complete assignment the [residue identities](../odd28/README.md#residues-and-branching) give 17 additional exact populations. Use 21 for the number of sites in the modulo-three formula. Remove sites in empty classes and sites exceeding the budget. This excludes $v$ since two lines through it are empty. Maintain free and required counts for all 128 classes. If any free count is too small, reject. Otherwise choose a principal line still needing a site with as few available sites as possible. Try every one of them.

Choosing a site closes all four of its principal lines and any newly filled residue class. Remove every secant with an earlier site, including the distinguished site, and enforce the reduced budget. Integer determinants give the secants. The program stores each nonprincipal line of size at least three only once and checks this representation against the determinants for every pair. No other secant needs a separate mask at this stage, since all principal lines at a chosen site close, and lines of size two cannot forbid a third site.

At 21 choices, start the [arbitrary extension search](../odd28/README.md#arbitrary-extensions) on these sites together with $v$. Its prices are clipped to nonnegative values, giving a total budget of 762 with capacities two. The exact extension procedure from the two-pair calculation is included here. It uses no information about the part still to be added. Either search terminates only by exhausting the indicated branches or by printing a 43-set and exiting with status 42. There is no cutoff.

## Reproduction

Run in this directory with Python 3.10 or later and GCC with libstdc++ on an AVX-512BW and AVX-512DQ machine. Keep assertions enabled.

~~~sh
python3 -B replay.py --audit
python3 -B replay.py --smoke
python3 -B replay.py
~~~

The first command checks the ledger coverage only. The second runs three small cases, and the third repeats the entire computation. Use `--case 77 12` to replay the split at site 77 given by mask 12, or `--emit` to write the selected input for the C++ program.

A shorter intermediate conclusion uses `--axes` for the 105 splits putting both axes on the same side. These alone show that any bipartition after a deletion must assign one axis and one diagonal to each side.

Each ledger row gives the site number, chosen mask, $x,y$, remaining budget after fixed bits, number of diagonal list pairs, complete assignments, assignments passing the residue tests, recursive calls on the 21-set, legal 22-site seeds including $v$, and recursive calls for extension. These count branches across cases. No symmetry action is assumed to be free.

| Split | Cases | Diagonal pairs | Margins | 21-site calls | Seeds | Extension calls |
|---|---:|---:|---:|---:|---:|---:|
| Both axes together | 105 | 14,899 | 834,054 | 321,381,324 | 851 | 577,748 |
| Mixed | 196 | 114,043 | 4,666,387 | 2,006,852,769 | 4,443 | 2,137,344 |
| All | 301 | 128,942 | 5,500,441 | 2,328,234,093 | 5,294 | 2,715,092 |

Every complete assignment passed the residue checks. None of the seeds extended to 43 sites.
