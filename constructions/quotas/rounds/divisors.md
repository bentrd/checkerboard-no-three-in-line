# Tightening the common divisor condition on every triple

This research draft applies the ordered repeated-trial argument in [rounds.md](rounds.md), [extensions.md](extensions.md) and [triples.md](triples.md). It uses a different, explicit density and ordering. The two smaller constructions are elementary. For the two larger ones the angular inequalities have short integer verification programs in [tiles](tiles/). The claims depend on the probability argument in the linked drafts. They do not use the optimal fractional density or its angular calculations.

## Result

Let $d=1/100000$. For every sufficiently large $n$, on either prescribed color of the $n$ by $n$ square, the following four guarantees hold separately. Each gives at least $cn-O(n^{1-d})$ sites, with no four collinear. Every collinear triple has ordinary successive gaps $a,b$ measured in primitive lattice steps. Write $g=\gcd(a,b)$ and let $s=1$ for a primitive direction with both entries odd, $s=2$ otherwise. Thus $s$ is the spacing of the prescribed color on that line, in the same units as the gaps.

| Restriction on every triple | $c$ | Guaranteed size for sufficiently large $n$ |
|---|---:|---:|
| $g=1$ | $469/400$ | $1.172n$ points |
| $g=s$ | $1401/1000$ | $1.4n$ points |
| $g\le 2$ | $24809/16000$ | $1.55n$ points |
| $g\le 3$ | $226103/144000$ | $1.57n$ points |

The last column follows by taking a coefficient strictly below $c$. In each case the ordinary height $h$, the larger absolute entry of the primitive direction, satisfies $n^d<h<n^{1-d}$ on every remaining triple. Both gaps and $(a+b)/g$ exceed $n^d$. One may also preclude triples on any predetermined family of lines with at most $n^{2d+o(1)}$ of them through each site.

**Protected pairs.** Write $\epsilon=10^{-9}$. The same placements can meet two more conditions simultaneously.

* Every pair at maximum-norm distance at most $\epsilon n$ is protected on its whole line. No third site lies on it.
* For every remaining triple $A,B,C$ in order and every $0<p<q$ with integer numerator and denominator,
$$
  \left\|B-\left(1-\frac pq\right)A-\frac pq C\right\|_\infty
                      >\frac{\epsilon n}{q^3}                         \tag{R}
$$
unless $B=(1-p/q)A+(p/q)C$ exactly and $q>\sqrt{\epsilon n/h}$. In particular the middle site stays more than $\epsilon n/8$ away from the midpoint for sufficiently large $n$. More generally the ratio $a/(a+b)$ stays farther than $\epsilon/q^3$ from every distinct rational $p/q$ in $(0,1)$, since $\|C-A\|_\infty<n$.

For example, the last two rows give no three collinear within *any* single residue pair modulo $q$, simultaneously for all $q\ge 3$ and $q\ge4$ respectively. Indeed the three sites are congruent in both coordinates modulo $q$ exactly when $q\mid g$, by primitivity. In the first row even $q=2$ is included. These are restrictions on integer collinearity of sites in a residue pair. The displayed estimates still allow collinear triples between residue pairs.

## The angular criterion

Scale the square to $[-1/2,1/2]^2$ and use a fixed bounded nonnegative piecewise constant density $f$ on finitely many open polygons, zero on their omitted boundaries. Put mass $2(1-n^{-d})f(p)/n$ at each prescribed-color cell center $p$. Their total is $(1-n^{-d}) n\int f+O(1)$. For a line, write $F$ for its density integral measured in the coordinate parallel to the larger direction component in absolute value. Bounded variation on intervals gives uncontracted mass $2F/(s h)+O(1/n)$ uniformly. Thus we need $F\le 2$ on the axes, $F\le 1$ on the diagonals and $F/(s h)$ uniformly below one in other directions.

Order from inside to outside by increasing maximum norm. For a pivot $p$ let
$$
   H(p)=\int_0^\pi\left(\int_{\mathbb R}
      f(p+t e_\theta)\,{\bf1}_{\|p+t e_\theta\|_\infty\le\|p\|_\infty}
      \,dt\right)^2\,d\theta,\qquad
   e_\theta=(\cos\theta,\sin\theta).
$$
In the four slope charts $(1,\pm t),(\pm t,1)$, $0<t<1$, this is the sum of the four integrals of the squared clipped $F$ with respect to slope. The angle Jacobian cancels the chord conversion.

Let $j_1,j_2$ bound $g/s$ when $s=1,2$ respectively. Zero forbids all triples of that type. Define
$$
   p_j=1-\frac6{\pi^2}\sum_{l=1}^j l^{-2},\qquad
   P=\frac{2p_{j_1}+p_{j_2}}3.
$$
It suffices to have a uniform $H(p)\le H_*$ on the support and
$$
              \frac6{\pi^2}H_* \left[P+(1-P)2d\right]+3d+43200\epsilon<1.       \tag{1}
$$

To justify this use finitely many thin square shells of maximum-norm width at most $\eta$ as ordered blocks. At a supported point, including its whole block adds at most $O(\eta)$ in area to its earlier square. Inside each block and density polygon use the finite covering by closed octagons in Section 3 of [extensions.md](extensions.md), assigning all uncovered supported sites to a new first block of area at most $\eta$. This ensures the fixed basic line reserve on every block after the first. The additional squared chord norm contributed by a set of area $A$ is at most $4\|f\|_\infty^2 A$ by the radial first-moment bound there. The triangle inequality increases $H_*$ by at most $O(\sqrt\eta)$, and the new first block itself has score $O(\eta)$. We can fix $\eta$ small enough to preserve (1).

For clarity the arithmetic transfer works uniformly for these finitely many polygonal prefixes. For a fixed pivot the projection of each polygon through it is of bounded variation as a function of chart slope, with a bound independent of the pivot. Indeed the slice of a convex polygon is an interval. Each half-plane cuts the major coordinate at a constant divided by an affine function of slope, after translating the pivot to zero. Split at the finitely many denominator zeros, clip each endpoint to the board's possible displacement range $[-1,1]$ and take maxima or minima. Each clipped function is bounded and monotone on each piece. Parallel exceptional slopes cost only bounded additional variation. Subdivision into triangles and exceptional line segments therefore suffices also for nonconvex polygons and arbitrary included or omitted edges.

For such a projection $F(t)$ in each chart, and for **each** admissible primitive parity pair $\rho$,
$$
    \sum_{\substack{A\le h\le B,\ 0<m<h\\ \gcd(m,h)=1,\ (m,h)\equiv\rho\bmod 2}}
        \frac{F(m/h)^2}{h^2}
       =\frac{2}{\pi^2}\log(B/A)\int_0^1 F(t)^2\,dt+O(1),
$$
uniformly over the pivots and $1\le A\le B$. Indeed without the coprimality restriction the numerator and denominator parities give coefficient $1/4$ by bounded-variation Riemann summation over the numerator and harmonic summation over the denominator. Inserting the odd common-divisor Möbius sum multiplies this by $\sum_{m\ {\rm odd}}\mu(m)/m^2=8/\pi^2$. The total error stays bounded by convergence of $\sum (1+\log m)/m^2$. Equivalently first sum up to $B$ and subtract the sum below $A$.

The full unordered pair cost is bounded by the square of the mass divided by two. With the line approximation above this gives the angular coefficient $6/\pi^2$ since the three parity weights $s^{-2}$ are $1,1/4,1/4$ and the summed line approximation errors are $O(1)$. Section 2 of [triples.md](triples.md) gives the additional multiplier $p_{j_s}$ when forbidding only triples with $g/s>j_s$, including the trivial full test when $j_s=0$. Thus the overall multiplier is $P$. The two height tails cost logarithmic fraction $2d$ with multiplier one. Raising the low cutoff by a subpolynomial factor as needed handles the extra local tests, and testing either gap at most $3n^d$ costs $O(1)$ by Section 3 there. Since $g\le3$, this gives the claimed reduced-sum bound.

**Protecting pairs and excluding near coincidences.** Forbid triples violating pair protection or (R). On a line of height $h$ put $M=n/h$. Relative to the pivot let $i,j$ be the other two offsets in ordinary primitive steps, integers of absolute value at most $M$. A close pair requires one of $i,j,i-j$ to have absolute value at most $\epsilon M$. This accounts for at most $3(2M+1)(2\epsilon M+1)$ ordered pairs.

For (R) there is no need to test $q>\sqrt{\epsilon M}$. Any nonzero difference on the left has norm at least $h/q>\epsilon n/q^3$ then. For smaller denominators test all $p=1,\ldots,q-1$ and all six orders of the three sites. In primitive steps the difference is a linear form in $i,j$ with at least one coefficient of absolute value $\ge 1/2$. Indeed, dropping the pivot coefficient leaves either $1$ or both $-p/q$ and $-(1-p/q)$. Fixing the other variable gives at most $4\epsilon M/q^3+1$ choices for the variable with large coefficient. Thus the number of ordered pairs to add for (R) is at most
$$
  6(2M+1)\sum_{2\le q\le\sqrt{\epsilon M}}
         (q-1)(4\epsilon M/q^3+1)
     \le 90\epsilon M^2,
$$
since $\sum_{q\ge 2}(q-1)/q^3\le\sum_{q\ge2}1/[q(q-1)]=1$ and $\sum_{q\le\sqrt{\epsilon M}}(q-1)\le\epsilon M$.

Combined, the count is at most $108\epsilon M^2+9M$. All four densities are below five, so each pair costs at most $100/n^2$. There are at most $4h$ directions per height. Summing gives at most $43200\epsilon\log n+O(1)$ extra cost. The midpoint case $q=2$ is tested for all surviving heights since $M>n^d$.

Equation (1) now permits the ordered individual-triple theorem, proving the result with $c=\int f$.

## Two elementary densities

Take a square annulus with inner square of side $a_0\in(0,1/2]$ centered on the board. Write $a=a_0$ in this section only. Use density $1/(1-a)$ on the annulus. Its mass is $1+a$. Every axis chord costs at most $1/(1-a)\le2$. A diagonal has major-coordinate length at most $1-a$ within the annulus, from subtracting the two concentric triangular chord profiles. All other directions have $sh\ge3$ and hence fixed slack.

For a supported pivot $p$ put $R=2\|p\|_\infty$. The earlier region is the annulus of outer side $R$ and inner side $a$. We claim that
$$
 (1-a)^2 H(p)
 \le 2R(R-a)+(R-a)^2\log\frac{R+a}{R-a}
 \le 2(1-a)+(1-a)^2\log\frac{1+a}{1-a}.                         \tag{2}
$$
In almost every unoriented direction at most one ray from $p$ meets the earlier square in positive length. For a ray crossing the hole denote the lengths before, inside and after it by $b,l,t$ respectively. Twice the radial first moment on the retained ray minus $(b+t)^2$ is $2lt$. On rays missing the hole the difference is zero. Integrating over the full circle therefore gives $2(R^2-a^2)$ minus a correction of $\int 2lt\,d\theta$ for the left side in (2). The far edge of the hole is at maximum-norm distance at least $(R-a)/2$ from the outer boundary. Thus $2t\ge(R-a)/\|e_\theta\|_\infty$ and the correction is at least
$$
             (R-a)\int_{[-a/2,a/2]^2}\frac{dq}{\|p-q\|_\infty}.
$$
By reflection write $p=(R/2,y)$. For fixed first coordinate of $q$ the integrand is an even decreasing function of the distance of its second coordinate from $y$. Its integral over a centered interval is minimized at $|y|=R/2$. At that corner the double integral equals
$$
      2\int_{(R-a)/2}^{(R+a)/2}\frac{z-(R-a)/2}{z}\,dz
         = 2a-(R-a)\log\frac{R+a}{R-a}.
$$
This gives the first inequality in (2). Its middle expression is increasing in $R>a$ by differentiation, proving the second. Use $a=69/400$ with $(j_1,j_2)=(1,0)$ and $a=401/1000$ with $(j_1,j_2)=(1,1)$.

## Two tiled densities

Partition each side into $K$ equal intervals, where $K=16$ or $24$. Use [two.txt](tiles/two.txt) or [three.txt](tiles/three.txt), respectively. The header records $K$, the scale $S=1000$ and $1000H_*$. Each subsequent row gives integer heights from one quadrant, starting from the corner. Reflect in the two midlines to fill the board and divide heights by $S$. The arrays are also invariant under transposition. Give grid lines zero density.

For a projection in direction $(h,m)$ with $h\ge m>0$ the offset in tile units is $h y-m x$. Each tile contributes a continuous piecewise linear function with all breakpoints integral, since the corners have integer coordinates in tile units using the lower left corner as origin. So test all integer offsets. In particular the diagonal maximum is given by the largest sum on a tile diagonal divided by $KS$. The axial bound uses the largest tile row sum divided by $KS$. The density is strictly below five. On all other directions with $s h<5$, up to symmetry it suffices to check $(2,1)$ and $(3,1)$, with respective caps four and three. The exact maxima are

| $K$ | $\int f$ | Axis | Diagonal | $(2,1)$ | $(3,1)$ |
|---:|---:|---:|---:|---:|---:|
| 16 | $24809/16000$ | $15997/8000$ | $7999/8000$ | $25851/16000$ | $671/320$ |
| 24 | $226103/144000$ | $23999/12000$ | $11999/12000$ | $16791/8000$ | $10483/4000$ |

### Enclosing the angular integrals

The program [angular.cpp](tiles/angular.cpp) checks
$$
          H_*=5.654\quad(K=16),\qquad H_*=6.650\quad(K=24).
$$
Here are details of the certificate method.

Use centered tile units. By symmetry take a pivot $(x,y)$ with $0\le y\le x\le K/2$. Start from the unit boxes $k-1\le x\le k$, $l\le y\le l+1$ for $1\le k\le K/2$ and $0\le l<k$. For its clipped square use grid coordinates
$$
        b_{-k}=-x,\qquad b_i=i\quad(-k<i<k),\qquad b_k=x .
$$
Denote the original integer tile heights on this clipped grid by $a_{ij}$ for $-k\le i,j< k$ using lower endpoints to index the tiles, and zero otherwise. The four charts reduce by symmetry to direction $(1,t)$ from $(P,Q)$ equal to $(x,\pm y)$ or $(y,\pm x)$.

For $0<t\le1$ let $F(t)$ be the clipped projection through $(P,Q)$ in the original unit-square scale. With $[u]_+=\max(u,0)$ it satisfies
$$
 t K S F(t)=
    \sum_{i,j=-k}^k C_{ij}\,[t(b_i-P)+Q-b_j]_+,\qquad
 C_{ij}=a_{i-1,j}+a_{i,j-1}-a_{i,j}-a_{i-1,j-1}.                 \tag{3}
$$
Indeed, the horizontal length inside one tile is a difference of lengths above its two horizontal boundaries. Above a given boundary the length is a difference of two positive parts of the signed vertical displacements at the left and right ends, divided by $t$. Collecting the four corner contributions gives (3).

At subdivision depth $r$ the box sides are $1/A$ for $A=2^r$. Use $N=\min(8192,64A)$ equal slope bins. On the first bin simply bound $F$ by $2k\max a_{ij}/(KS)$. On a bin $[j/N,(j+1)/N]$, $j\ge1$, each argument of a positive part is separately affine in the two pivot coordinates and $t$. Its value is therefore the trilinear interpolation from the eight vertices.

* For a positive coefficient in (3) use the positive part of the argument at every vertex. Convexity gives an upper bound by interpolation.
* For a negative coefficient, replace the positive part throughout this whole box and bin by its argument if the argument at the center is positive, or by zero otherwise. Either choice gives a pointwise upper bound after multiplication by the negative coefficient, now with exact trilinear interpolation.

These upper bounds sum to nonnegative values at every vertex. Divide each vertex bound by its own $tKS$ and round **up** to multiples of $10^{-5}$. For a fixed spatial vertex denote the two rounded endpoint bounds by $a,b$. At slope $(j+z)/N$ for $0\le z\le1$, division after interpolation gives weights $1-\lambda,\lambda$ on those values with
$$
    \lambda=\frac{z(j+1)}{j+z}=z+\frac{z(1-z)}{j+z}.
$$
Spatial weights are unchanged. By convexity of the square and integration over $z$, this vertex contributes at most
$$
                  \frac{a^2+b^2}{2}+\frac{[b^2-a^2]_+}{6j}
$$
to the **mean** squared chord on the bin. The spatial interpolation weights are the same in all bins and charts, so first total these bounds separately at each of the four spatial vertices, then maximize over vertices and divide by $N$.

For efficiency the program accumulates affine coefficients by differences along consecutive bins. At a spatial vertex and slope endpoint $e=0,1$, multiply the argument in (3) by $AN$ to get the integer affine function of the bin index
$$
          A(b_i-P)(j+e)+AN(Q-b_j).
$$
For each positive coefficient, use this affine function only where it is positive. For each negative coefficient, use it only where the sum of the eight vertex arguments is positive. Each test selects a single interval of bins, possibly empty. Thus two difference updates followed by prefix summation implement exactly the rules above. The endpoint denominator is $A(j+e)KS$. Energy is accumulated in units of $1/(2\cdot 10^{10})$, rounding the positive correction upward. Acceptance is tested after rounding the angular bound upward to thousandths.

If a box fails this test, subdivide into four equal boxes. Children missing $y<x$ may be discarded, since the closed remaining boxes cover the triangle by continuity. Equivalently, on $y=x$ take the limit from below in (3) for every $t>0$ and use bounded convergence. Failure beyond depth 15 aborts the certificate.

### Reproducing the checks

From the [tiles](tiles/) directory run the following, keeping assertions enabled.
~~~sh
python3 check.py
g++ -std=c++17 -O1 -ftrapv angular.cpp -o /tmp/angular
/tmp/angular < two.txt
/tmp/angular < three.txt
~~~

The integer runs give

~~~text
K=16 boxes=1748 leaves=1317 depth=7 H<=5654/1000
K=24 boxes=746 leaves=575 depth=5 H<=6648/1000
~~~

The script [check.py](tiles/check.py) checks the projection table and bounds the left side of (1) by $0.999901$, $0.998460$, $0.999500$, $0.993511$ respectively. It uses rational arithmetic with alternating series bounds in Machin's formula and a geometric tail bound for the logarithm in (2). For the tiled cases the pairs $(j_1,j_2)$ are $(2,1)$ and $(3,1)$. This completes the geometric and arithmetic checks.
