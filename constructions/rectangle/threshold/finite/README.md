# Exact fractional thresholds through width 188

Use columns `0 <= x < M` and rows `0 <= y < N`, with `N >= M`.
On color `e = (x+y) mod 2` place weights in [0,1] with sum at most
two on every straight line. The columns bound the total by $2M$.
Write $F_e(M)$ for the first height at which that total is attainable.
Every larger height works by appending empty rows.

Put $r=(3+\sqrt{33})/6$ and $H=\lceil rM\rceil$.

| Width | $F_0(M)$ | $F_1(M)$ |
| --- | ---: | ---: |
| 1 | 3 | 4 |
| 2, 6, 24, 59, 94 | $H+1$ | $H+1$ |
| 13 | $H+1$ | $H$ |
| All other widths through 188 | $H$ | $H$ |

For $2\le M\le188$, put $T=3H(H-M)-2M^2$. The rows requiring
$H+1$ are exactly those with $T\in\{1,3,9\}$ or with $T=4$ and
$M$ odd, apart from $(M,e)=(13,1)$. In particular $188\times274$
has $T=4$ and even width, and admits full columns in both colors.

The lower bounds also apply to ordinary point sets. Fractional
witnesses need not yield ordinary point sets. For the general result
see [Full columns on a rectangular checkerboard](../sharp.pdf).

## Replay

Run `python3 check.py` in this directory. The standard library suffices.
The checker reads [thresholds.tsv](thresholds.tsv) and the compressed
rational witnesses [cert.xz](cert.xz). It checks both colors for all
188 widths and excludes every smaller admissible height using integer
arithmetic. To extract one witness, run e.g. `python3 check.py 13 1`.
The first line gives the common denominator. The remaining lines list
the nonzero numerators with their coordinates.

## Excluding smaller heights

Any column with fewer than two available sites is an obstruction.
For the remaining test write $m=M$, $n=N$ and divide the weights by
two, so every line has capacity one and every column has mass one.
For any integer shifts $a,b$ put

$$
X=2x+1-m-a,\quad Y=2y+1-n-b,\qquad U=X+Y,\quad V=X-Y .
$$

Write $S(Z)$ for the sum of $Z^2$ against the divided weights.
On levels $t+4\mathbb Z$ with capacity one per level and integer
total mass $k$, the least possible second moment is

$$
L(k,t)=\frac{4k(k^2-1)}{3}
       + k\,\operatorname{dist}(t+2(k-1),4\mathbb Z)^2.
$$

Indeed, fill the $k$ levels closest to zero, breaking ties to obtain
consecutive levels. Their midpoint is the closest possible to zero.
Summing the squares around the midpoint gives the first term.
The formula also gives zero at $k=0$.

On the selected color each diagonal family has levels in just one
residue class modulo four, so

$$
S(U)\ge L(m,2e+2-m-n-a-b),\qquad
S(V)\ge L(m,2e+n-m-a+b).
$$

The columns give $S(X)=m(m^2-1)/3+ma^2$. The total vacancy in rows
of parity $j$ equals the number of those rows less the number of
columns of parity $j\oplus e$ (addition modulo two), namely

$$
k_j=\left\lfloor\frac{n+1-j}{2}\right\rfloor
 -\left\lfloor\frac{m+1-(j\oplus e)}{2}\right\rfloor .
$$

A negative vacancy is impossible. Each row vacancy lies in [0,1].
Subtracting its moment from that of the full rows gives

$$
S(Y)\le n(n^2-1)/3+nb^2-\sum_{j=0}^1 L(k_j,2j+1-n-b).
$$

The identity $2(S(X)+S(Y))=S(U)+S(V)$ now gives a necessary
inequality. The checker tries all $a,b\in\{-1,0,1,2\}$, using any
strict violation to rule out the proposed height.

## Verifying the witnesses

The certificate is XZ-compressed ASCII, one example per line. Each
line begins with `M N e D`, followed by integer weight numerators with
common denominator `D`. The sites are visited in lexicographic order
of $(x,y)$ on the selected color. Store one numerator per orbit, at
its first visited site, under all combinations of the two coordinate
reflections that preserve color. If a board for color one is omitted,
reflect the color-zero board across an even dimension to switch colors.
The checker expands both colors explicitly.

All numerators must lie between zero and $D$ and every column must
sum to $2D$. Let $W$ be the largest numerator and $s=\lfloor2D/W\rfloor$.
Only lines containing at least $s+1$ same-color sites can violate
capacity. In a primitive integer direction $(p,q)$, consecutive lattice
sites of that color have step $t(p,q)$, where $t=1+((p+q)\bmod 2)$.
Thus it suffices to check directions with $st|p|<M$ and $st|q|<N$.
For each such direction up to sign, sum the numerators by the line
index $qx-py$ and compare each sum to $2D$.

To find the examples we used symmetry-reduced linear programs with
extra constraints for violated directions and rounded within columns.
An integer program on a denominator-three grid supplied the tight
example at $(M,N,e)=(13,19,1)$. At $188\times274$ the shifted
moment inequality is tight. Here we imposed the required line sums
as equalities and corrected the rounding errors by integer elimination
on a set of independent columns of the constraint matrix. The resulting
common denominator is $524288$. No optimization software or numerical
tolerance enters the replay.
