# Centroid and covariance conditions on a single color

The first result uses only capacities on rows, columns and diagonals. The second uses the unrestricted 43-point profile exclusions. These are necessary tests. They do not prove existence or nonexistence of a placement.

## A general bound

Take $m$ points on a single color of an $n$ by $n$ board, with at most two on each line. Assume $3\le m < 2n$. Let $G$ be the centroid, $B$ the board center, and let
$$
 M=\sum_p (p-G)(p-G)^{\mathsf T}
    =\begin{pmatrix}A&C\\ C&D\end{pmatrix}
$$
be the scatter matrix. Put $v=2n-m$ and
$$
 f(2r)=\frac{r(r^2-1)}6,\qquad
 f(2r+1)=\frac{r(r+1)(r^2+r+1)}{3(2r+1)}.
$$
This is the minimum centered sum of squares of integers with multiplicity at most two. Indeed, fix the actual mean of a list and replace its entries by the closest available integers with two copies of each. Recenter to decrease or preserve the sum of squares. The closest entries form consecutive pairs with at most one singleton at an endpoint, allowing ties to be settled in that form. Direct summation gives $f$.

Each of the two unit diagonal projections has centered sum of squares at least $L=2f(m)$, because on one color consecutive projected levels are $\sqrt 2$ apart. The full two-slot list of column labels has sum of squares $n(n^2-1)/6$ around the board center. Its $v$ vacancies have centered sum of squares at least $f(v)$ and their mean differs from the center by $-m(G_x-B_x)/v$. Subtract their contribution and recenter the occupied slots. With $U=n(n^2-1)/6-f(v)$ this gives
$$
 A\le U-\frac{2mn}{v}(G_x-B_x)^2,
 \qquad D\le U-\frac{2mn}{v}(G_y-B_y)^2.
$$
Consequently $2L\le T=A+D\le2U$ and
$$
 \|G-B\|^2\le\frac{v(U-L)}{mn}.
$$
The diagonal projections also imply $2|C|\le T-2L$. Together with $|A-D|\le2U-T$ this bounds the eigenvalue gap by $2(U-L)$, using $\sqrt{a^2+b^2}\le |a|+|b|$. When $2L>U$ we obtain
$$
 \frac{\lambda_{\max}(M)}{\lambda_{\min}(M)}\le\frac{U}{2L-U},
 \qquad |\rho|=\frac{|C|}{\sqrt{AD}}\le 1-\frac{L}{U}.
$$
Indeed $AD\ge U(T-U)$ since $(U-A)(U-D)\ge0$, and $(T-2L)^2/(T-U)$ increases on $[2L,2U]$.

At $(n,m)=(28,43)$ we have $U=46900/13$ and $L=142604/43$. The ratio of the two principal variances is below $1.193$. If $m/n\to\alpha=1.57682339687380845\ldots$, then $U/L\to R=(8-(2-\alpha)^3)/(2\alpha^3)$. Hence the limiting upper bounds on the ratio, absolute correlation and normalized centroid displacement $\|G-B\|/n$ are respectively
$$
 R/(2-R)<1.02142,\qquad
 1-1/R<0.01049,\qquad
 \sqrt{(R-1)\alpha^2(2-\alpha)/24}<0.02156.
$$
These elementary bounds make no assumption on a continuum limit of the placements. The [weighted moment estimate](moments.pdf) sharpens the correlation and centroid bounds using the diagonal prices.

## A centroid gap and low correlation for 43 points at side 28

After reflecting one coordinate if necessary, use the even color. On a diagonal profile put $S=x+y-27$ and $H=x-y$. Let $a=\sum S$, $b=\sum H$, $s=43\sum S^2-a^2$, $d=43\sum H^2-b^2$. Both sums and both square sums are determined by the two lists of counts. Reversals of either list preserve $a^2,b^2,s,d$. Reflecting just one coordinate swaps the diagonal statistics up to signs, so absolute bounds apply to either color. Direct expansion gives
$$
 86^2\|G-B\|^2=2(a^2+b^2),\qquad
 172 C=s-d,\qquad 172(A+D)=2(s+d).
$$

The [moment sieve](../sieve28/moment.md), [complete line counts](../alternative28/README.md) and [shared searches](../cluster28/README.md) give
$$
 202\le 2(a^2+b^2)\le17170,\qquad |s-d|\le37976
$$
on all 54,769 remaining profiles. Thus the centroid must be between $\sqrt{202}/86$ and $\sqrt{17170}/86$ grid units from the center, approximately $0.16526$ to $1.52366$. In particular the nearest positions allowed by parity alone, at distance $\sqrt2/86$, are ruled out.

For an exact correlation bound, let $q=|s-d|$ and $K=620524\ge172U$. Since $s,d\ge43\cdot4 f(43)=285208$,
$$
 172(A+D)\ge 4\cdot285208+2q,\qquad
 172^2 AD \ge K(4\cdot285208+2q-K).
$$
The second bound follows by expanding $(K-172A)(K-172D)\ge0$. Therefore
$$
 \rho^2\le \frac{q^2}{K(4\cdot285208+2q-K)}
 < (1/16)^2.
$$
The fraction increases with $q\ge0$. The script checks the last inequality by integer arithmetic. In particular the verifier checks that the three formerly outstanding cases with $q>37976$, IDs 73960, 3441 and 3431, are absent.

Run these commands from the project root.

~~~sh
python3 -B sieve28/check.py --emit >profiles
python3 -B sieve28/moments.py --all-prices --records-only --emit >living
python3 -B geometry/geometry.py profiles living
~~~

This computation assumes the correctness of the list of remaining IDs. Verifying its provenance requires the separate full search replays.

### Central diagonals

**Any legal 43-set on the even color occupies all 19 central diagonals and doubles at least 18 of them.** With coordinates numbered 0 through 27, the ten odd labels of $S=x+y-27$ from −9 to 9 carry at least 19 points. The nine even labels of $H=x-y$ from −8 to 8 carry at least 17. These counts can overlap. Reflecting a coordinate interchanges the families for the other color.

The two independent profile reversals change signs only. In the 55,400-profile list only ID 3133 has a zero among the inner 17 entries, at $H=8$. Its exclusion is in [center.txt](../alternative28/center.txt). The [eighth batch](../alternative28/rings.txt) excludes ID 73023, the last case missing a line at absolute label 9. There were still eleven profiles with two vacancies among those 19 lines in the 54,791-profile list. The [guided search](../guided28/README.md) excludes all eleven. The computation in `sieve28/moments.py --all-prices` checks the before and after counts. The following table counts singles on the inner 19 lines.

| Single central sum lines | Single central difference lines | Profile pairs |
|---:|---:|---:|
| 0 | 0 | 48,732 |
| 0 | 1 | 2,653 |
| 1 | 0 | 3,384 |
| 1 | 1 | 0 |

The [search with both diagonal populations fixed](../unsplit28/README.md) excludes ID 41230, the last profile with two singles on the inner 17 lines. The two labels are −7 and −8 in its stored orientation.

### The ten shortest diagonals

A diagonal of absolute label t has 28−t sites. Among the ten diagonals with t ≥ 23, **at most two can each contain a pair**. In the 54,791-profile list only three profiles had three or more such pairs. The [individual searches](../unsplit28/outer.txt) exclude all three, IDs 48973, 49011 and 56682. The number of surviving profiles with zero, one and two such pairs is 38,767, 15,099 and 903, respectively.

### Points in central diamonds

Let $D_t$ count selected points at Manhattan distance at most $t$ from $(13.5,13.5)$. This distance is exactly $\max(|S|,|H|)$. Also $|S|+|H|\le27$, so for integer $t\ge13$ every site lies on at least one line with absolute label at most $t$. Write $v_t$ for the total unused capacity on these $2t+1$ lines. Counting incidences gives
$$
 43+D_t=4t+2-v_t.
$$
The tally script checks the extreme values of $v_t$ over the surviving necessary profiles. Thus every hypothetical 43-set obeys the bounds below, without assuming any profile actually has a realization. In particular between 9 and 11 points lie in the radius-13 diamond. The rings of radius 14 through 27 therefore contain between 32 and 34 points.

| Radius | Minimum required | Maximum allowed |
|---:|---:|---:|
| 13 | 9 | 11 |
| 14 | 13 | 15 |
| 15 | 16 | 19 |
| 16 | 20 | 23 |
| 17 | 24 | 27 |
| 18 | 27 | 31 |
| 19 | 30 | 35 |
| 20 | 33 | 39 |
| 21 | 35 | 42 |
| 22 | 37 | 43 |
| 23 | 39 | 43 |
| 24 | 40 | 43 |
| 25 | 41 | 43 |
| 26 | 42 | 43 |
| 27 | 43 | 43 |

The [flexible axial search](../unsplit28/README.md) excludes the final three profiles with three sites outside radius 25, IDs 2523, 2524 and 30588. Thus of the six outermost sites of the prescribed color at most two can be selected. The same calculation excludes ID 22629, the last profile with only 12 sites within radius 14. At radius 26 the bound of 42 also prevents selecting both opposite corner sites of the chosen color.

### A modular obstruction

The centroid gap extends to every grid point and every center of a unit square. The same script checks
$$
 86^2\operatorname{dist}(G,\mathbb Z^2)^2\ge 244,\qquad
 86^2\operatorname{dist}(G,(1/2,1/2)+\mathbb Z^2)^2\ge 202 .
$$
Thus the centroid lies at least $\sqrt{61}/43$ from every integer site and at least $\sqrt{202}/86$ from every unit-square center. Indeed $86G=(1161+a+b,1161+a-b)$, so reduce each entry modulo $86$ to its representative of least absolute value for the first distance. For the second, subtract $43$ from each entry before reducing. Reversals of either profile and board reflections preserve both lattices.

The [fourth batch](../alternative28/further.txt) first gives the bounds 244 and 170 by excluding four of the preceding 58,247 pairs. IDs 35884, 41229 and 44816 had smaller distances to integer sites. ID 35943 had a smaller distance to a unit-square center. In the later 54,791-profile list only IDs 35941 and 35919 fall below 202 in the second test, with values 170 and 194 respectively. The [guided records](../guided28/profiles.txt) exclude both.

In particular the sum $w=\sum_p p$ is nonzero modulo $43$. The least absolute residues of its two coordinates have squared sum at least $61$. This rules out several forms of modular construction.

* Over the field of order 43, at most one projective direction of linear forms can map the points to all 43 residues, because such a form must annihilate $w$. Thus at least 43 of the 44 directions have a collision.
* If an affine map $p\mapsto Fp+t$ permutes the sites modulo 43, then $Fw=w$. This excludes modular central symmetry about any center, even if the reflection wraps around the board, and every affine permutation whose linear part has no eigenvalue 1.
* The sites modulo 43 cannot be parameterized by $(P(t),Q(t))$ for all $t$ in the field with both polynomials of degree at most 41. The sum of each such polynomial over the field vanishes by the power-sum identity, including the constant term. At least one coordinate of any polynomial parameterization has degree 42 after reduction modulo $t^{43}-t$.

All three implications use the nonzero sum alone.

### Short independent proof of the modular obstruction

None of the search ledgers are needed for the nonzero sum or its three consequences. Use the single finite vector in prices.py, with site fee $694$. It has nonnegative axial prices, and each sum of four prices is at least the fee. The vacancy charge for a diagonal of price $t$ and count $k$ is $2\max(t,0)-kt$. The total charge on the two diagonal families is at most $762$, by summing the site inequalities and bounding each axial line by two.

For the sum family and difference family separately, keep a table $F(m,r)$ giving the minimum charge at population $m$ and signed sum $r$ modulo 43. Start with only $F(0,0)=0$. For a label $q$ of price $t$, each $k=0,1,2$ updates
$$
 F_{\rm new}(m+k,r+kq)\gets
 \min\big(F_{\rm new}(m+k,r+kq), F(m,r)+2\max(t,0)-kt\big).
$$
Allowing two sites on each extreme sum line relaxes the problem. Discarding entries above $850$ is harmless since all charges are nonnegative. At $(43,0)$ the two minima are $476$ and $374$. Their sum $850$ exceeds $762$. But if $w=0$ modulo 43 then both diagonal sums vanish modulo 43, which is impossible.

In fact the two tables alone force the least absolute coordinate residues of $w$ to have squared sum at least $9$. The short independent check uses
~~~sh
python3 -B geometry/modular.py prices.py
~~~
from the project root.
