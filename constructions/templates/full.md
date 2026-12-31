# When can every column be filled?

[Illustrated argument](full.pdf) · [LaTeX source](full.tex) · [Profile and witness checks](full.py)

Fix either checkerboard color. All straight lines have capacity two. A seed is a legal set that has to stay in the placement. A full extension contains exactly two points in each of the $M$ columns of a board of height $N$. Extensions count as distinct if their occupied sites differ.

## A threshold up to logarithmic factors

Write $E_e(M,N)$ for the largest integer $s\le 2M$ such that every seed of size at most $s$ extends fully on color $e$, provided a full placement exists. For $\sqrt N\exp(2\log N/\log\log N)\le M\le N/3.43$ the draft proves

$$
 (1-o(1))\sqrt N\ \le\ E_e(M,N)\ \le\ O(\sqrt N\log^2 N).
$$

* The lower bound applies for every $N\ge3.43M$, capped at $2M$. For any fixed $\varepsilon>0$, all seeds of size $m\le(1-\varepsilon)\sqrt N$ extend for sufficiently large $N$. In particular **every legal seed extends** if $N\ge(4+\varepsilon)M^2$ for large $M$.
* For $3.43M\le N\le1000M$ there are at least $N^{0.2185M}$ full extensions per such seed. This also applies to the empty seed, giving a count at the exact maximum. For $N>1000M$ the lower bound is $N^{0.95(2M-m)}$.
* For fixed $a,\tau>0$ the conclusions about extending and counting hold up to $m\le N^{3/4-\tau}$ if each unfilled column retains at least $aN$ sites of the color off the seed and its secants. For the square-root result the elementary direction count in Section 1 suffices.
* The upper construction blocks every eligible site on an empty edge using secants among the prescribed points. It works up to $M=N$. This obstructs filling every column. It leaves the original lower-bound question on empty squares open.

The proof at bounded ratios modifies the [quota sweep](../quotas/quotas.pdf) and uses the [quadratic profiles](../rectangle/quadratic/README.md). Process severely depleted columns first, cap lines through seed points at one new point, and trim candidates with too many conflicts. For $M\log(2M)=o(N)$ there is also a separate proof with the local lemma. The obstruction uses random parabolas with independently adjustable slopes. The proof checks survival of their covering pairs after removing conflicts. The asymptotic statements are drafts for mathematical review.

## Exact examples at height 28

Page 12 has the two diagrams. On the 5 by 28 board **$E_e(5,28)=5$**. With even color, the six sites
$$
 (0,2),(0,26),(2,8),(2,20),(4,6),(4,22)
$$
force heights 13 and 15 in column 1 if the board is to be full. This eliminates every choice in column 3. Initially column 3 has six choices. The obstruction also prevents filling any board of height 28 and width at least five containing the seed in those columns.

For $5\le M\le28$ the smallest seed that covers **all** sites of an empty column of its color by secants has size seven. On the even color an example blocking column zero is
$$
 (3,17),(4,14),(2,18),(3,15),(2,12),(1,13),(4,20).
$$
Reflect the height coordinate about $13.5$ for the odd color.

## Reproduction

Run in this directory with Python 3 and a C++17 compiler supporting 128-bit unsigned integers.

~~~sh
python3 -B full.py
g++ -O3 -std=c++17 five.cpp -o /tmp/five
/tmp/five | diff -u five.txt -
g++ -O3 -std=c++17 block.cpp -o /tmp/block
/tmp/block | diff -u block.txt -
~~~

* The Python check uses exact rational bounds for the third profile and the integral in the [rectangle count](../rectangle/quadratic/multiplicity.md). It verifies legality and every relevant candidate list of the two finite seeds separately by determinants.
* [five.cpp](five.cpp) lists every legal seed through size five on one color in increasing order. When adding a point it erases the entire line through it and each previous point from all available sites. A leaf has size five or no available larger index. The extension search tests every leaf, using all available indices and branching in a column with least spare capacity. If an earlier candidate there was skipped it need never be tried again in that branch. Each nonleaf inherits the completion of a child. The transcript gives seed counts by size.
* [block.cpp](block.cpp) places the target column at zero by translation and uses reflection in height to make its eligible heights even. A horizontal reflection reduces the 28 choices of column to 14. For each, even allowing arbitrary sets, the program excludes six sites outside the target column covering all 14 required sites. Index $j$ contributes bit $j$ for intercept $2j$. Along the search the number of pairs minus the number of distinct hits never decreases and can be at most one for a successful six-set. With the full deficit already spent, a prospective site giving a missing or repeated hit with the latest point may be discarded. The transcript gives column indices before translation and visited nodes. Fewer than six sites have too few pairs.

Build the paper twice with XeLaTeX. The supplied copy uses Source Serif 4 and Public Sans with a Latin Modern fallback in the source.
