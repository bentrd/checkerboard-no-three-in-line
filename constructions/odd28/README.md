# Odd cycles after deleting a line or a site

On a 28 by 28 square suppose there are 43 sites of one checkerboard color with no three on any straight line. Join sites sharing a row, column or diagonal of slope $\pm1$. These four principal directions give four matchings in a simple graph $G$.

**Every 22 of the 43 sites contain at least two principal pairs.** The two pairs need not be disjoint for this argument. This improves the [one-pair test](../queen28/README.md) when **all** principal lines are available. Here the 22 sites must extend to 43. There are legal 22-sets in isolation with just one principal pair.

**There are exactly 57 principal lines that can be the sole doubled principal line in a legal 22-set.** On the even color these are

* the 18 sum diagonals with $|x+y-27|\le17$,
* the 19 difference diagonals with $|x-y|\le18$,
* the 20 rows and columns at distance at most four from the boundary.

These are precisely the principal lines required in **every** family forcing a doubled line on all legal 22-sets, regardless of family size. Indeed each such line has its own witness, and if a line has no such witness the family of all the other principal lines already suffices. For comparison, 65 lines occur in all families of minimum size. The classification of 57 lines does not assume the existence of a 43-set.

The [shortest cycle argument](girth.md) gives an odd cycle of length at most **25** in the original graph. After deleting an edge, or a vertex whose removal leaves an odd cycle, it improves both bounds of 29 below to **27**.

The extension result gives three consequences for any hypothetical 43-set.

* Erasing any one edge of $G$ leaves an odd cycle of length at most **29**.
* For at least **34** of the 43 sites, deleting that site and all its incident edges leaves an odd cycle of length at most **29**. Every site of degree less than four has this property.
* Every splitting into two groups avoiding repeated diagonals within either group places at least two doubled rows or columns inside the larger group. This applies to any choice of two of the four directions to avoid, with the other two directions supplying the pairs. Such splits exist since two matchings form paths and even cycles.

Only the second, stronger counting assertion needs [dense.py](dense.py). Without that small check the proof gives 33 sites. The existence of a 43-set remains unsettled.

## Replay

From this directory use Python 3.10 or later, GCC with libstdc++ and AVX-512BW and AVX-512DQ. Keep assertions enabled.

~~~sh
python3 -B replay.py
python3 -B dense.py
~~~

For a short run of the first program use `--smoke`. Use `--axes` to test only the case of no pairs and all single pairs on rows and columns. This suffices for the diagonal splitting claim. Use `--case 55` or another index from [records.txt](records.txt) for one row. The option `--emit` writes input for the C++ program instead. The only input read outside this directory is [prices.py](../prices.py).

Each row of the ledger gives the exceptional principal line index, diagonal assignments supplied, complete assignments tested after symmetry reductions, assignments passing the residue test, recursive calls for 22 sites, successful 22-site seeds, and recursive calls for extension to 43. The 14,331 diagonal assignments led to 1,014,895 complete assignments. Testing the 1,014,895 that passed the residue checks took 2,500,997,297 calls. The 6,151 seeds took 2,606,322 extension calls, with no witness. The seed count is a count of search leaves after the indicated reductions. No group action on seeds is assumed to be free. Any 43-site witness would print its site numbers and exit with status 42. Neither search uses a cutoff.

## Testing 22 sites

Reflect one coordinate if necessary to take the even color. For $0\le x,y\le 27$ index the sites by $14x+\lfloor y/2\rfloor$. Use centered labels
$$
 S=x+y-27,\quad H=x-y,\quad X=2x-27=S+H,\quad Y=2y-27=S-H.
$$
The line indices are $(S+27)/2,41+H/2,55+x,83+y$. Give each line capacity one except the one required to have two sites. The two diagonal reflections independently reverse $S$ and $H$. Thus it suffices to test each possible doubled diagonal with nonnegative label, reducing the other diagonal count list to its lexicographically smaller orientation. For a doubled row or column transposition and the half-turn reduce the tests to columns 0 through 13. Index 69 signals the test with all capacities one and no doubled line.

For a signed line price $t$ and capacity $c$, a line with $k$ selected sites has nonnegative charge $c\max(0,t)-kt$. At a site the sum of the four incident prices minus 694 is nonnegative, checked directly. For 22 sites the sum of the site costs and line charges is exactly
$$
 B=\sum c\max(0,t)-22\cdot694 .
$$
For each choice of exceptional line, [replay.py](replay.py) lists the diagonal count assignments with 22 sites in both families and total charge at most $B$. The required diagonal double is enforced when applicable. Six indices have no such assignment. In the retained orientations the line indices with at least one legal 22-site leaf are exactly 14 through 22, 41 through 50, and 55 through 59. Reflecting gives the classification above.

For each assignment [solve.cpp](solve.cpp) enumerates both axial lists. Their sums of $X$ and $Y$ are prescribed by the diagonals. The sum of $X^2+Y^2$ is the sum of $2(S^2+H^2)$, and the two axial lists have equal numbers of sites with odd coordinate. The recursive enumeration tries levels from the outside inward, keeping total charge within budget. The remaining signed sum cannot exceed, in absolute value, the remaining population times the largest remaining absolute label. The two lists are joined by square sum and odd population using the key $32z+o$, which is injective for integer $z$ and $0\le o\le22$.

In the costlier cases with index 41 through 47 the program uses further symmetries. If the $S$ count list is symmetric, reflection reversing $S$ changes the column list to the reversed row list. For index 41 the $H$ list can also be taken in its smaller orientation. When this list is symmetric, reflection reversing $H$ changes the column list to the row list. With both symmetries available the half-turn reverses the column list. Always a smallest possible column list passes the tests.

### Residues and branching

The [complete-margin identities](../alternative28/README.md#seventeen-more-exact-populations) also work for 22 sites. The modulo-three populations of $x=i,y=j$ equal
$$
 (X_i+Y_j+U_{i+j}+V_{i-j}-22)/3
$$
where $X,Y,U,V$ here count residues of $x,y,x+y,x-y$. Indeed each point in the cell contributes four times to the numerator before subtraction, and any other point contributes once. For modulo four let $X_i,Y_j$ instead count $x,y$ residues modulo four. Write $O$ for the odd-column count and $P,Q$ for the numbers with odd $(x+y)/2,(x-y)/2$ respectively. Then $t=(P+Q-O)/2$ counts the two cells $(0,2),(2,0)$ together. The two cells $(1,1),(3,3)$ total $P-t$. This fixes twice the populations of $(0,0)$ and $(1,1)$ as $X_0+Y_0-t$ and $X_1+Y_1+P-t-O$. Obtain the other six by subtraction.

Reject nonintegral or negative populations. For a complete assignment all 111 line counts and 17 cell counts are now fixed. Drop sites on empty lines and in empty cells. The residual budget equals the exact cost of all sites still needed. Remove any site exceeding this budget and reject any line or cell with fewer available sites than required.

For any principal line needing $d>0$ sites from $f$ possibilities the first selected must be among its first $f-d+1$. The search chooses a line minimizing $2(f-d)+2-d$ and branches on that first site. Remove it and the earlier skipped sites, close all filled lines and cells and remove all ordinary secants to earlier choices by integer cross products. The two vectors of 64 byte counts hold 55 diagonal levels plus 9 cells and 56 axial levels plus 8 cells. No class contains more than 50 sites. Every 22-site leaf is legal and tested for extension.

### Arbitrary extensions

Start afresh with the 22 chosen sites. Allow every board site outside their ordinary secants. This search does not prescribe the other 21 sites or the line populations of the 43-set. It uses the [extension proof](../geometry/extension.md) with all line prices clipped to nonnegative values. The code checks the total budget 762 and the site costs.

For each line $h$, let $m_h$ be the smaller of its unused capacity and number of available sites. Each directional family must have total $m_h$ at least the number of sites still needed. Charge all unfillable slots at their line prices, temporarily subtracting them from the budget left after the chosen sites. Reject negative slack and remove sites costing more than the slack, iterating to stability. Choose an active line and branch on its first additional site, deleting earlier alternatives and newly forbidden sites as before. Skipping the line entirely requires further slack of at least $m_h$ times its price. These alternatives exhaust all completions.

## At least 69 edges by second moments

This also follows from the [single-line count](../extras28/holes.md). Here is a separate short argument. Let $d$ count doubled levels in a family of length $n$. There are $43-d$ occupied levels and $43-n\le d\le21$. To minimize the contribution to $2S^2+2H^2-X^2-Y^2$, sort the individual signed square costs in increasing order and add the first $43-d$ plus the first $d$. For the diagonal families the levels closest to zero are cheapest. For $X,Y$ the levels farthest from zero are cheapest.

| Family | First $d$ | Initial cost | Savings for successive doubles |
|---|---:|---:|---|
| $S$ | 15 | 16886 | 1008, 880, 672, 528, 336, 176 |
| $H$ | 16 | 15856 | 840, 704, 504, 352, 168 |
| $X$ or $Y$ | 15 | −13875 | 168, 120, 112, 72, 56, 24 |

The starting sum is 4992 and the actual sum must be zero. At most 68 edges would allow only seven savings. Only the seven largest can suffice, giving $(19,19,15,15)$ and slack 144. The occupied $S$ levels must be the 24 closest, since replacing a 23 by a 25 in absolute value alone costs 192. Among the 19 doubled levels the only possible deviation in magnitudes replaces a 17 by a 19 at cost 144. Thus $|\sum S|$ is 17 or 19. For $H$ the occupied 24 and doubled 19 levels must both be closest to zero because any change in magnitudes costs at least 152. Hence $|\sum H|=24$.

One of $|\sum X|,|\sum Y|$ is therefore 41 or 43. Each axis uses all 28 levels, leaving 13 distinct odd vacant labels with opposite sum. Their minimum square sum without a first-moment condition is 741. For sum 41 or 43 after reflection, the minimum is 909 or 965 respectively. Indeed, subtract the consecutive odd list $-9,-7,\ldots,15$ of sum 39 from the sorted list, and halve the differences. This gives a nondecreasing integer sequence summing to one or two. At minimum the entries differ by at most one, since increasing the last smallest entry and decreasing the first largest when they differ by at least two preserves order and reduces the square sum of the labels. Hence increase the last one or two baseline labels by two. The extra cost exceeds 144, proving the edge bound.

## Odd cycles and deletions

Each bipartition of 43 sites has at least 22 on one side, which contains at least two edges. Thus $G$ remains nonbipartite after deleting any edge. If $G-v$ is bipartite, each part must have 21 sites. Adding $v$ to either part forces two neighbors in it. Thus $v$ has degree four. In fact **every independent 21-set contains at least two neighbors of each outside vertex**.

Whenever a deletion leaves a nonbipartite graph, let $g$ be its shortest odd cycle length. For $g\ge5$ the cycle has no chord. No outside vertex has three neighbors on it, since among the three intervening arcs some odd arc has length at most $g-4$, yielding a shorter odd cycle. On $n$ remaining vertices, the total degree sum on the cycle is therefore at most $2n$, and the other degrees are at most four. The edge count is at most $3n-2g$. After an edge deletion there are 43 vertices and at least 68 edges. After a vertex deletion there are 42 vertices and at least 65 edges. Both give $g\le29$.

### At most nine indispensable sites

The following bound holds for **any finite configuration** of $m$ distinct points with no three collinear, using the same four principal directions. Suppose the graph contains an odd cycle and still does after deleting any one edge. Let $T$ be the set of vertices occurring on every odd cycle, and put $k=|T|$. Then
$$
 k\le 2 \qquad\text{or}\qquad 13k\le 11m-5|E(G)|.
$$
For $m=43$ and at least 69 edges this gives $13k\le128$ when $k>2$, hence $k\le9$.

Suppose $k\ge3$. Pick $v\in T$ and split it into $s,t$ according to the two parts of $G-v$, attaching the two neighbors in one part to $s$ and the other two to $t$. A part with no neighbors would already give a bipartition of $G$. A part with one neighbor would give a bipartition after deleting that edge. The degree bound forces exactly two each. The new graph is bipartite and its simple $s$ to $t$ paths correspond to odd cycles in $G$. No one edge separates them, so by the edge version of Menger's theorem there are two edge-disjoint paths.

The vertices of $T$ other than $v$ are mandatory on every such path. Together with $s,t$ they occur in a fixed order because each intermediate one separates $s$ from $t$. The two paths use every edge incident to these $k+1$ boundary vertices by the degree bound. Between successive boundary vertices there are $k$ intervals. Each component off the boundary that attaches to it belongs to a single interval. Indeed it is used by a path, and attachment to nonconsecutive vertices would allow bypassing a mandatory vertex. Direct edges between boundary vertices likewise join consecutive ones.

Write $r$ for the number of interior vertices of an interval. Its two edge-disjoint path segments have the same parity. The graph is simple, so $r\ge2$. Each endpoint has degree two within the interval and internal degrees are at most four, giving at most $2r+2$ edges.

**Equality is impossible.** Otherwise all interior vertices would use all four directions. Give the two parts of this bipartite interval opposite signs. Let $D$ be the signed sum of the positions of the interior vertices. In each direction the signed sum of the corresponding linear label over the endpoints of edges of that direction is zero. Use $x,y,x+y,x-y$ as linear labels. The interior contribution is the label evaluated at $D$.

If $r$ is even, in each direction the number of boundary incidences is even. Thus the endpoints use the same two directions. The other two independent labels give $D=0$. The endpoints have opposite signs by counting signed incidences in a used direction and in an unused one. The two used labels must now agree at both endpoints, impossible for distinct sites. If $r$ is odd, each label has exactly one boundary incidence. The endpoints have equal signs by the same incidence count. The two labels used at each endpoint determine its position as $D$ or $-D$ with the same sign for both. This is again impossible. Even at $s,t$ the positions of the endpoints of a single interval are distinct because $k\ge3$.

Thus every interval has at most $2r+1$ edges. For $r=2,3$ the bipartite bound $\lfloor(r+2)^2/4\rfloor$ gives at most $2r$. For $r=4,5$ add at most four boundary edges to $\lfloor r^2/4\rfloor$ for the same conclusion.

For $r=6$, reaching 13 requires all nine interior edges of a complete bipartite graph with parts of size three, plus four edges from the two nonadjacent endpoints. They lie on opposite sides since four edges cannot go to three interior vertices already of degree three. This would give an induced eight-site pattern in $G$. Even if an endpoint represents the split vertex $v$, the other copy cannot have an edge to this interval because the boundary vertices cannot be bypassed.

The small check [dense.py](dense.py) rules this out by linear algebra. Assign each of the nine interior edges its direction from a four-letter alphabet. In the $3\times3$ array of assignments each row and column has distinct letters. Permute the columns to sort the first row and then the last two rows to sort their entries in the first column. Each interior vertex has only one direction left for a possible edge to a boundary vertex. Try every choice of two neighbors for each endpoint, keeping distinct directions at each.

Each of the 13 edges requires equality of a specified label $x,y,x+y$ or $x-y$ at its ends. The 13 homogeneous equations on 16 coordinates have rank 12 in 108 cases and rank 13 in 468. In every case the row span also contains an equation equating a principal label on a required nonedge. This contradicts the induced graph. To test row span, the program stores successive pivots, subtracting multiples of earlier pivot rows after scaling by their nonzero pivot entries. A zero remainder certifies membership. The test uses only integer arithmetic and applies to arbitrary real positions.

Consequently only intervals with $r\ge7$ can exceed $2r$ edges. There are $m-k$ vertices off the boundary including any unattached components, which themselves have at most twice as many edges as vertices. After reserving two vertices per interval, at most $\lfloor(m-3k)/5\rfloor$ intervals can have seven or more. Hence
$$
 |E(G)|\le 2(m-k)+\lfloor(m-3k)/5\rfloor,
$$
which proves the bound. Omitting the eight-site test gives the same inequality with denominator four, excluding $k\ge11$ at side 28.
