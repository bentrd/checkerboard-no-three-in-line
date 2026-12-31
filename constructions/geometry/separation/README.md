# Can we build the two halves independently?

On an $n$ by $n$ square of integer sites choose one color $(x+y)\bmod 2=e$. A legal set has no three collinear in any direction. Can we first split the color into two parts, then choose a legal set in each so that mixed triples are automatically impossible?

Consider a partition by a nonconstant affine parity of the color lattice. Call a pair in the same part **interacting** if its open segment contains a lattice site of the opposite part, selected or otherwise. Call a set **separated** if it has no interacting pair. A pair with no such site also has none further along its line, as proved below. Thus two separately legal and separated parts can always be combined.

**Theorem.** No separated construction for any of the three affine parity splits reaches $\lfloor\alpha n\rfloor-1$ for any $n\ge7$. Here $\alpha=1.57682339687\ldots$ is the middle root of $401z^3-1744z^2+2240z-768$. The diagonal splits give at most $0.92n$ for $n\ge35$. The column split gives at most $4\lceil n/4\rceil$ for all $n$.

At side 28 the exact maxima on either color are **26 for each diagonal split and 28 for the column split**. At side 6 one diagonal split attains the eight-point target on the even color. The theorem leaves the general lower bound open. Its finite part uses the accompanying exhaustive search.

## The three ways to split a color

Use coordinates
$$
 u=(x+y-e)/2,\qquad v=(x-y-e)/2,\qquad
 x=u+v+e,\quad y=u-v .
$$
The infinite color lattice becomes $\mathbb Z^2$. Affine parities, up to swapping parts, are precisely $u,v$ and $u+v$ modulo two. Reflection of $y$ in the board midline exchanges the first two, possibly changing color. The third is column parity up to a constant.

A line through two sites has a primitive integer step in $(u,v)$, obtained by dividing their difference by the gcd of its two coordinates. If that step preserves the parity, every lattice site of the color on the line has the same parity. Otherwise two sites in the same part are an even number of steps apart and the first intermediate site is in the opposite part. Convexity keeps it in the board. A mixed triple would have two sites in the same part, proving the combination rule.

### The diagonal condition

Write $\nu$ for the exponent of two, with $\nu(0)=+\infty$. A step preserves $u$ parity exactly when $\nu(\Delta u)>\nu(\Delta v)$. In the original coordinates this is equivalent to
$$
          \Delta x\ne 0,\qquad \nu(\Delta x+\Delta y)\ge\nu(\Delta x)+2. \tag{1}
$$
Indeed in the forward direction $\nu(\Delta x)=\nu(\Delta y)=\nu(\Delta v)$. Conversely use $\Delta x+\Delta y=2\Delta u$ and $\Delta v=\Delta x-\Delta u$. In particular both coordinates are distinct between any two members of a separated part. All sums $x+y$ in that part agree modulo four.

For a box $0\le x<W,\ 0\le y<H$ define $F_c(W,H)$ to be the maximum size of a legal set with sums congruent to $c$ modulo four and with (1) on every pair. The exact separated maximum for the $u$ split on color $e$ is
$$
                      F_e(W,H)+F_{e+2}(W,H).
$$
No compatibility test between maximizers is needed. Inside each summand ordinary collinear triples are still forbidden.

### After allowing some interactions

In a legal $m$-set take any maximal matching of interacting pairs. Deleting its endpoints leaves a separated set. Thus if the separated maximum is at most $B$, at least $m-B$ deletions are necessary to achieve separation and there are at least $\lceil(m-B)/2\rceil$ disjoint interacting pairs. At side 28 a hypothetical 43-set requires at least 17 deletions for either diagonal split and has at least nine such disjoint pairs. For $n\ge35$ the target forces more than $0.3284n-1$ disjoint pairs in each diagonal split. The pairs can differ between splits.

## Recursion and the uniform bound

For fixed $c$, put $e=c\bmod 2$. Split by the low bit $i$ of $x$. Then $j=i\mathbin{\mathrm{xor}}e$ is the low bit of $y$. Under $(x,y)=(2a+i,2b+j)$ the child has
$$
 W_i=\left\lfloor\frac{W+1-i}2\right\rfloor,\quad
 H_j=\left\lfloor\frac{H+1-j}2\right\rfloor,\quad
 a+b\equiv (c-i-j)/2\pmod2.
$$
Within that child (1) is unchanged because both differences are divided by two. Thus there are two possible sum residues modulo four of the specified parity in each nonempty child. Between children (1) is automatic since $\Delta x$ is odd and all sums agree modulo four.

**Uniform estimate.** Whenever $\min(W,H)\ge35$ and $|W-H|\le1$,
$$
                     F_c(W,H)\le\left\lfloor 23(W+H)/100\right\rfloor. \tag{2}
$$
For $\min(W,H)\ge70$ both children still have minimum dimension at least 35 and differ by at most one in their dimensions. Their widths add to $W$ and heights to $H$. Adding the two inductive bounds gives (2).

The finite base has $70\le t=W+H\le139$. After transposition these boxes are nested in order of $t$. For each value of $k=\lfloor23t/100\rfloor$ it suffices to rule out size $k+1$ on the largest box, separately for every sum residue. Subsets preserve all conditions. The 16 checks are as follows.

| $k$ | Largest box | $k$ | Largest box | $k$ | Largest box | $k$ | Largest box |
|---:|:---|---:|:---|---:|:---|---:|:---|
| 16 | 36×37 | 20 | 45×46 | 24 | 54×54 | 28 | 63×63 |
| 17 | 39×39 | 21 | 47×48 | 25 | 56×57 | 29 | 65×65 |
| 18 | 41×41 | 22 | 49×50 | 26 | 58×59 | 30 | 67×67 |
| 19 | 43×43 | 23 | 52×52 | 27 | 60×61 | 31 | 69×70 |

On squares, adding (2) twice proves the $0.92n$ bound. Direct calculations on both colors through side 35 give the remaining finite assertions for the diagonal splits. The [earlier dyadic argument](../dyadic.pdf) gives a different obstruction using only four line directions. It can prescribe the scale of the interacting pairs.

## Verifying the finite calculations

[check.cpp](check.cpp) enumerates legal patterns in one part at a specified size. Empty patterns occur once, and singletons run over the allowed sites. The size is bounded by the smaller dimension since (1) forbids repeated coordinates. For a larger size, try every allocation between children up to their respective maxima. Each maximum is obtained by descending search. A cached child list includes every legal choice at its size, using either admissible residue.

For each pair of patterns to be merged, reject exactly those with a mixed triple. A triple would use two sites in one child and one in the other. The ordinary primitive step through the two sites has both components odd and sum divisible by four by (1). From the first site, mark every odd step in either direction until the line leaves the parent box. These are precisely the sites of opposite coordinate parities on that line. Test the marked sites against the other pattern in both directions.

The masks use child coordinates $(a,b)$ with bit index $18a+\lfloor b/2\rfloor$. Each child fits inside 35 by 35 and has fixed checkerboard color, so $a$ and $\lfloor b/2\rfloor$ determine $b$ there. All marks have the required color in the opposite child because their parent sums have residue $c$ modulo four.

The recursion exhausts all possibilities by induction. Only a top-level existence query can stop at its first witness. For each of the 140 square queries the solver supplies a maximizing set for one residue. The final counter totals **3,823,313,333** child-pattern comparisons including the base of (2). The number of comparisons alone gives no proof of completeness.

Run the following commands in this directory with assertions enabled.

~~~sh
g++ -O3 -std=c++17 check.cpp -o check
./check > local.txt
diff -u record.txt local.txt
python3 -B examples.py 28 0
~~~

The last command checks the witness points in [record.txt](record.txt) by direct determinants, checks the table parameters and prints both examples on side 28. It does not certify the exclusions by itself. Use [examples.py](examples.py) with a side from 1 to 35 and a color to obtain the diagonal examples for other sizes.

## Splitting by column parity

In either part write $x=2X+i$, $y=2Y+j$ with fixed $i,j\in\{0,1\}$. A pair interacts precisely when $\nu(\Delta X)=\nu(\Delta Y)$. Indeed the ordinary primitive step for the pair has both coordinates odd exactly then. With both odd it preserves the board color while changing column parity. Otherwise one must double the step to preserve the color, so column parity never changes among sites of the color.

Count the four residue classes of $(X,Y)\bmod 2$ in a matrix
$\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)$. Pairs from opposite corners have their midpoint in the other part. With no interactions, all occupied cells must therefore be in one row or column of this matrix. Their original $x$ or $y$ coordinates agree modulo four, so there are at most $2\lceil n/4\rceil$ sites per part. On side 28 [examples.py](examples.py) supplies 14 sites in each part and checks the union. For $n\ge9$ we have $4\lceil n/4\rceil\le n+3<\alpha n-2$. The cases 7 and 8 follow directly.

### How many pairs force a missing midpoint?

For one part let $k=a+b+c+d$. The row and column sums are each at most $R=2\lceil n/4\rceil$. Match opposite corners independently. This gives
$$
 \min(a,d)+\min(b,c)=\tfrac12(k-D),\qquad
 D=|a-d|+|b-c|.
$$
Here $D$ is the larger of the absolute row imbalance and the absolute column imbalance, by $|s|+|t|=\max(|s+t|,|s-t|)$. Consequently $D\le 2R-k$. For the two parts together at least $m-2R$ disjoint pairs have a midpoint in the other part. The midpoints need not be distinct.

At side 28 this forces **15 disjoint pairs** in any 43-set. There must also be **at least 92 pairs** of this type without a disjointness requirement. For $k=15,\ldots,28$ the minima of $ad+bc$ subject to these margins are
$$
 1,4,9,16,25,34,43,52,60,68,76,84,91,98.
$$
This small calculation loops over $0\le a\le14$, $0\le b,c\le14-a$ and takes $d=k-a-b-c$ if $0\le d\le14-\max(b,c)$. Adding the bounds for $k$ and $43-k$ proves the claim.

## At the conjectured density

Write $m=\alpha n+o(n)$. This includes any family reaching the target, by the known upper bound. In the column split, opposite corners alone force more than **$0.7249n$ disjoint pairs** and more than **$0.15237n^2$ pairs overall**, for all sufficiently large $n$.

We use the [four-direction price estimate](../../concentration/residues.pdf), Section 1. Put $A=\alpha/2$, $L=1-A+h$ and $h=(342-438t-40t^2)/1203=0.06350478\ldots$, where $t\in(0.57609,0.57610)$ solves $t^3+12t^2+24t-18=0$. Up to $o(n)$ empty slots, each column with $|2x+1-n|>Ln$ and each corresponding row contains two sites. Indeed these prices are positive on compact subintervals of $(L,1]$ and a discarded strip of width $\epsilon$ has only $O(\epsilon n+1)$ slots. Let $\epsilon$ tend to zero.

Each row and column of either residue matrix therefore has sum at least $(1-L)n/2-o(n)$, by counting one fixed residue modulo four. Thus $D_i\le k_i-(1-L)n+o(n)$ for each part $i$. This gives the matching bound since $1-L>0.7249$. It also gives
$$
 D_0+D_1\le 2hn+o(n).
$$

For one part,
$$
 4(ad+bc)=(a+d)^2+(b+c)^2-(a-d)^2-(b-c)^2
            \ge k^2/2-D^2 .
$$
Write $k_0=(A+z)n$ and $k_1=(A-z)n+o(n)$. Then $|z|\le h+o(1)$ and the two upper bounds on $D_i$ are $(h\pm z)n+o(n)$. Hence the total pair count divided by $n^2$ is at least
$$
 \frac{A^2+z^2}{4}-\frac{h^2+z^2}{2}-o(1)
      \ge \frac{\alpha^2}{16}-\frac{3h^2}{4}-o(1)>0.15237 .
$$
These are necessary empty midpoints for a legal set. Counting incidences this way does not count distinct empty sites.

## How many distinct sites must stay empty?

This argument works in any planar lattice. Take $m$ sites with no three collinear and fix a prime $p$. Use lattice coordinates. Up to renaming the parts there are $p+1$ partitions by nonconstant linear forms modulo $p$. For each partition count the distinct lattice sites lying strictly between selected endpoints of one part but belonging to a different part. Every such site is unselected.

**Theorem.** For at least $p$ of these partitions, the number of such sites is $\Omega_p(m^{3/2})$. In a convex board all of them belong to the board. In particular at least two of the three parity splits of a checkerboard color have this property. Here one uses lattice coordinates $(u,v)$.

### Long segments

For a pair let $g$ be the gcd of its two coordinate differences. It counts primitive steps along the segment. For a positive integer $q$, at least $(m^2/q^2-m)/2$ pairs have $q\mid g$, by Cauchy's inequality on the $q^2$ residue classes. Put $B=\lfloor\sqrt m/2\rfloor$. For $B/2<q\le B$ this is at least $3m^2/(8q^2)$.

Weight this estimate by Euler's totient $\varphi(q)$ and sum over those $q$ divisible by $p$. We have
$$
 \sum_{B/2<q\le B,\ p\mid q}\varphi(q)
 \ge \sum_{B/(2p)<j\le B/p}\varphi(j)\gg_p B^2 .
$$
Here $\varphi(pj)\ge\varphi(j)$ and $\sum_{j\le x}\varphi(j)\sim3x^2/\pi^2$, the standard coprime-pair count by Möbius inversion. A given pair has total weight at most $\sum_{q\mid g}\varphi(q)=g$. Thus the pairs with $p\mid g$ and $g>B/2$ have total $g$ at least a constant times $m^2$ depending only on $p$.

The primitive step is nonzero modulo $p$, so exactly one partition is constant along it. At most one partition loses more than half the total weight this way. In each of the others the endpoints of every remaining pair are in one part and exactly $(1-1/p)g$ interior sites are in other parts.

## Counting incidences

Fix one of these partitions. Let $N$ be the number of distinct intervening sites just counted and $J$ the number of the remaining pairs. Their lines are distinct since no three selected sites are collinear. The number $I$ of incidences counted on the open segments satisfies
$$
                I\gg_p m^2,\qquad J=O_p(I/\sqrt m).
$$
The Szemerédi–Trotter bound gives $I=O((NJ)^{2/3}+N+J)$. The last term can be absorbed for large $m$. If the linear term in $N$ suffices, then $N\gg_p m^2$. Otherwise
$$
           N\gg I^{3/2}/J\gg_p \sqrt{mI}\gg_p m^{3/2}.
$$

### An elementary incidence proof

Join consecutive counted sites on each segment with straight edges. There are $E=I-J$ edges. They form a simple graph because a pair of sites determines its line. Any intersection with a vertex in the interior of a drawn edge must also be a counted site for that segment to use this drawing argument. To ensure this, first include every incidence of the $N$ sites with the closed segments, including sites from the same part as their endpoints. This only increases $I$, and no selected endpoint is among the $N$ sites. Use this augmented value to define $E$.

At most $\binom{J}{2}$ pairs of edges cross in their interiors. Retain each vertex independently with probability $s$, keeping edges between surviving vertices. Delete at most one edge per crossing pair to make the drawing planar. The planar edge bound gives
$$
              s^2E\le 3sN+s^4 J^2/2.
$$
This uses four distinct endpoints at each crossing. If $E\le6N$ the bound follows directly. Otherwise use $s=6N/E$ to obtain $E^3\le36N^2J^2$. This proves the incidence estimate used above.

### Scope

The forced sites are allowed vacancies. A large number of them alone does not contradict the proposed lower bound. The obstruction concerns how to combine independently constructed parts. A construction coordinating choices across the parts remains possible.

Research draft for independent checking. Computations and arguments developed with OpenAI Codex. No claim of priority.
