# An unavoidable odd cycle at side 28

Use coordinates $0$ through $27$. A legal set lies on one checkerboard color with no three sites collinear. A principal line is a row, column or diagonal of slope $\pm1$. A line is doubled if it contains two selected sites.

**Theorem.** It takes exactly **73 principal lines** to guarantee that every legal 22-set doubles at least one of them. One minimum family consists of

* the 41 diagonals with $|x+y-27|\le20$ or $|x-y|\le20$ on the selected color,
* the 32 rows and columns indexed $0,\ldots,7$ or $20,\ldots,27$.

Here and below we keep only lines meeting the chosen color. Reflecting one coordinate exchanges the colors, preserving this description. We call these lines marked.

There are exactly **19 minimum families** on each color. Every one includes the same 41 diagonals and at least the 24 rows and columns indexed $0,\ldots,5$ or $22,\ldots,27$. Even if all principal lines are marked, the largest legal set avoiding all marked pairs has size **21**. Thus 21 is the exact maximum for mutually nonattacking queens subject to the one-color and no-three-in-line conditions at side 28.

## A test on a hypothetical 43-set

Join the two sites on each doubled marked line. Any bipartition of 43 vertices has a part of size at least 22, hence a joined pair in that part. The graph therefore contains an odd cycle. In particular a candidate cannot be assembled from two sets each avoiding marked pairs.

The two diagonal families alone give a bipartite graph on sites, as each family gives a matching and cycles must alternate. The same holds for any two principal directions. Thus the odd cycle uses at least three directions. Equivalently, if sites are viewed as edges between their sum and difference levels, a partition into two matchings necessarily puts the endpoints of some marked axial pair in the same part.

**An odd cycle of length at most 33 suffices.** Use the [integer prices](../prices.py) and the original budget of 762 for 43 sites with capacity two. Every undoubled marked line costs at least its price. The 14 cheapest marked prices are four copies each of 30, 48 and 70, and two copies of 64, totaling 720. If 14 undoubled marked lines include a sum diagonal on the even color, its price is at least 128, raising the minimum to 778. Otherwise all marked sum diagonals are doubled, or one can choose 14 including an undoubled one. On the even color there are 22 sum diagonals of strictly positive price, and at least one of their 44 slots must be empty. This costs at least another 68 outside the 14, again exceeding 762. Thus the graph has at least $73-13=60$ edges.

Let $g$ be the length of a shortest odd cycle. We may suppose $g\ge5$. It has no chord, since a chord produces a shorter odd cycle. An outside vertex has at most two neighbors on it. Otherwise take three neighbors. At least one of the three intervening arcs is odd, and an odd arc of length at most $g-4$ must exist. Indeed if one arc has length $g-2$ the other two have length one. Such an odd arc and the two edges to the outside vertex give a shorter odd cycle. Summing degrees on the cycle therefore gives at most $2g+2(43-g)=86$. Off the cycle each degree is at most four. Hence $120\le86+4(43-g)$, giving $g\le33$.

## Why the 73 lines suffice

On the even color impose capacity $c=1$ on each marked line and $c=2$ on the rest. Use the same signed price $t$ as in the original problem. A line with population $k$ incurs charge $c\max(t,0)-kt$. At a site the sum of its four prices minus 694 is nonnegative. For 22 sites all charges plus all selected site costs add to
$$
 \sum c\max(t,0)-22\cdot694=258 .
$$
All terms are nonnegative. The verifier enumerates both diagonal populations up to their capacities, retaining pairs of total population 22 per direction that fit the budget. Reflecting the board in either main diagonal reverses just one population list and preserves the marked lines. Keeping the lexicographically smaller orientation in each family gives 23 pairs.

Write $S=x+y-27$, $H=x-y$, $X=2x-27$, $Y=2y-27$. The diagonal counts specify the sums of $X=S+H$ and $Y=S-H$ and the joint sum of $X^2+Y^2=2(S^2+H^2)$. Also $x$ and $y$ are odd equally often. Enumerate axial counts from the outside inward, keeping the partial charge within the remaining budget. The remaining signed sum is at most the remaining population times the largest available absolute label in magnitude. Joining both axes by the square sum and odd count, and checking the combined charge, leaves 1,129 complete line assignments.

For each assignment the remaining credit is the exact total cost of the sites to select. Drop sites exceeding it. A line still needing $k>0$ sites fails with fewer than $k$ candidates. Otherwise, among its $n$ candidates in index order the first selected must be among the first $n-k+1$. Choose a line minimizing $2n-3k$ and branch on that first site. Remove previously skipped candidates on the line, all newly full lines and all secants from the new site to earlier selections. The verifier groups slopes by primitive integer directions up to sign. This exhausts every completion. The 55,735 recursive calls find none.

## Why no smaller family works

The [witness file](witnesses.txt) lists 227 legal 22-sets on even color, one per row. The site index is $14x+\lfloor y/2\rfloor$. For each row the verifier checks distinctness and every triple determinant. It records the set of all principal lines doubled by that board. Any proposed family must intersect each of these 227 sets of lines.

Exactly 57 different lines occur as singleton requirements. In particular removing one of the two sites on such a line from its witness leaves a legal 21-set with no doubled principal line. This supplies the lower example for the queens claim.

Select all forced lines and discard the requirements they meet. Among remaining requirements choose one with the fewest permitted lines. Branch on the first permitted line included from it, forbidding earlier alternatives and removing every newly met requirement. An empty set of options is a contradiction. Greedily collecting requirements with pairwise disjoint sets of options gives a lower bound on the number of further lines needed. Stop a branch if that bound takes it above 73.

The recursion stops adding lines once all requirements are met. It thus includes every inclusion-minimal cover of size at most 73. None has size below 73. The 19 remaining covers all have size 73, with 65 lines in common. This proves the claimed minimum and restrictions on every minimum family.

Run `python3 -B check.py` from this folder with Python 3.10 or later. This uses only the standard library, the witness file and [prices.py](../prices.py). No profile ledger is required.

## Which minimum families work?

All 19 covers found from the witnesses do work. On even color, transposition and the half-turn about the board center generate four symmetries. The covers form seven orbits of sizes 4, 2, 4, 4, 2, 2 and 1. Each representative has the same 41 marked diagonals and 32 marked axial lines. The choice of axial lines need not be symmetric.

The optional classification repeats the upper proof on one representative of each orbit, this time retaining **all** diagonal orientations. The representative is the least sorted list of marked indices in the orbit, using indices $(x+y)/2$, $41+(x-y)/2$, $55+x$, $83+y$ for the four families. The representatives are processed in lexicographic order. The program regenerates the covers from the witnesses. It recalculates the budget after changing the marked lines and uses the capacities on each axis separately. To join the two lists it stores a square sum $z$ and odd count $o$ as $32z+o$, which is injective since $0\le o\le22$. The final recursion uses the same first-site rule as above. It removes secants by direct cross products.

In total, the seven representatives require 87,582 complete line assignments and 7,673,709 recursive calls. None attains 22. In [records.txt](records.txt) each row gives the representative index starting at zero, orbit size, number of diagonal profiles, number of complete assignments and recursive call count. All counts in this paragraph use one representative per orbit. The symmetric representative at index 6 gives larger counts than the first proof because the full search does not identify reversed diagonal lists.

To reproduce the classification run `python3 -B classify.py` here with Python 3.10+ and GCC with C++17 and libstdc++. This compiles [search.cpp](search.cpp) and rechecks every record without search limits. The smaller Python proof above suffices for the minimum of 73 and the odd-cycle obstruction. These arguments give necessary conditions for a legal 43-set. They leave its existence unsettled.
