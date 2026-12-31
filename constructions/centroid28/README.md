# Centroid and covariance on side 28

These searches concern the full square on one checkerboard color. Every legal 43-set with centroid $G$ on a square with center $B$ would satisfy
$$
     \|G-B\|\ge\sqrt{250}/86,\qquad
     |\operatorname{Cov}(x,y)|\le 37632/86^2 .
$$
Here covariance uses the population convention, dividing by 43. The earlier bounds, from the [geometric calculation](../geometry/geometry.md), use 202 and 37976 respectively. The newer statement depends on the exhaustive ledgers.

Let $S=x+y-27$ and $H=x-y$. Put $a=\sum S$, $b=\sum H$, $s=43\sum S^2-a^2$, $d=43\sum H^2-b^2$. Expanding the sums gives
$$
       86^2\|G-B\|^2=2(a^2+b^2),\qquad
       86^2\operatorname{Cov}(x,y)=s-d.
$$
Both right sides are determined by the two lists of diagonal populations. Independent reversals preserve both quantities. Reflecting one axis exchanges the colors, preserving the distance and changing the sign of the covariance.

The absolute coordinate correlation is below **0.061903**. In the [earlier correlation inequality](../geometry/geometry.md#a-centroid-gap-and-low-correlation-for-43-points-at-side-28), put $K=620524$. The bound increases with $q=|s-d|$. The exclusions give $q\le37632$ and
$$
 \rho^2\le\frac{37632^2}{K(4\cdot285208+2\cdot37632-K)}
       <\left(\frac{61903}{1000000}\right)^2 .
$$

## Central diagonals

On color zero let $P_t$ be the number of sites with $|S|=t$ for odd $t$ or $|H|=t$ for even $t$. Exchange $S,H$ on color one. These counts use a pair of opposite lines, except at zero where the two coincide. For every remaining profile the following lower bounds hold simultaneously.

| $t$ | 0 | 1 through 10 | 11 through 16 | 17 through 18 |
|---|---:|---:|---:|---:|
| $P_t$ at least | 1 | 3 | 2 | 1 |

## Reproduction

The [moving diamond ledger](../windows28/README.md) left 54,762 candidate profiles of the original 74,047. The [new ledger](cases.txt) excludes 31 more profiles in 17,035,940,128 search visits. This leaves **54,731 candidates**. No symmetry of the placement or empty edge is required. The search uses the exact [guided method](../guided28/README.md) with the same five fields and CPU requirements. The order used to select the profiles for search has no role in the proof.

~~~sh
python3 -B check.py --inputs-only
python3 -B check.py
~~~

Both commands regenerate the earlier lists in records-only mode, check the population and price inputs and evaluate the displayed bounds. Only the second repeats the new exhaustive searches. Use the separate earlier replay instructions for the previous exclusions.
