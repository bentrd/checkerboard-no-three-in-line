# More than 0.91n with all color-preserving symmetries

This argument uses the orbit theorem of *Selecting whole symmetry orbits on a checkerboard* and the ordinary primitive-direction transfer of the angular sweep. The small rational verification below uses no numerical geometry inputs.

**Claim.** For either prescribed color of the n by n square and all sufficiently large n there is a placement with at least $\lceil 0.910172 n\rceil$ sites, invariant under the entire color-preserving symmetry group, with no three collinear in any direction. We can avoid all four central reflection axes. Thus the points come in orbits of size eight for odd n and four for even n.

The corresponding uniform-density sweep gives $\pi/\sqrt{12}=0.90689968\ldots$. The new density uses only two heights. It is high in a central square and in four small corner squares, and lower in the intervening side strips. This improves the constrained result only.

## The construction

Use coordinates $((2i+1-n)/n,(2j+1-n)/n)$ in $[-1,1]^2$. Set
$$
 a=239/250,\qquad b=259/500,\qquad D=1-b .
$$
Let f be 1 where both absolute coordinates are below a or both are above a, and b otherwise. Values on dividing lines are immaterial for the angular integral. Give every site of the specified color mass $2c f/n$ and sweep the orbits by nondecreasing maximum absolute coordinate, breaking ties arbitrarily. Here $c<\pi/(\sqrt{12}a)<1$ is fixed sufficiently close to that bound. The total is
$$
 c\big(1-2a(1-a)D\big)n+O(1)
$$
and each line has mass at most $2c$. The script checks the limiting coefficient strictly exceeds 0.910172.

For a pivot on the boundary of $[-t,t]^2$ all earlier points lie in this square. By symmetry we may take the pivot to be $(t x,t)$ with $0\le x\le1$. Denote by $L(\theta)$ the integral of f over the chord through the pivot in direction $\theta$ in this square, with Euclidean length. It suffices to prove
$$
                      \frac18\int_0^\pi L(\theta)^2\,d\theta\le a^2. \tag{1}
$$
In fact, on returning to a unit square the squared lengths are divided by four. In each of the four major-coordinate slope charts the squared conversion factor to Euclidean length cancels the Jacobian of the angle. The primitive-direction sum, as in *Postponing small squares*, then bounds the earlier-pair cost at any pivot by
$$
   \frac{3(2c)^2}{2\pi^2} \,2a^2\log n+O(1).
$$
The error is uniform: the field is a bounded sum of indicators of constantly many rectangles, each giving bounded variation in slope by integrating the indicator on each radial slice. Discrete interval counting has bounded error per rectangle. The coefficient is strictly below one, giving fixed slack as required by the orbit theorem.

For $t\le a$ the unit density upper bound gives (1) directly: the pivot is on the boundary, so polar integration gives twice the area for the integral of squared chords, ignoring tangent directions. Henceforth $t>a$. Rescale the earlier square by $1/t$ to $[-1,1]^2$, and write
$$
 d=1-a/t,\qquad 0<d\le1-a .
$$
Let R be the left hand side of (1) in these rescaled coordinates. We must show $R(d,x)\le(1-d)^2$.

## Exact chord products

Let y now measure distance down from the top in the rescaled square. Use the three cutoffs and two coefficient lists
$$
 H=(d,2-d,2),\qquad C=(D,-D,1),\qquad B=(-2D,2D,-D).
$$
For a list M write $M(y)=\sum M_i{\bf1}_{y<H_i}$. Thus $C(y)$ takes values $1,b,1$ on the three successive intervals. This describes the two outer vertical strips. The inner vertical band has density $C(y)+B(y)$, with values $b,1,b$.

The two families of downward rays, going left and right, have respective horizontal distances to the wall $w=1+x$ and $w=1-x$. For a given w use the columns
$$
                     (w,C),\qquad (w-d,B),\qquad (w-2+d,-B)
$$
omitting all nonpositive widths. Indeed the ray meets the inner vertical band between horizontal distances $(w-2+d)_+$ and $(w-d)_+$. For a ray with horizontal displacement $ky$ at depth y, $k\ge0$, integrate in y. A column $(W,M)$ contributes $\sum_i M_i\min(H_i,W/k)$. The Euclidean factor squared cancels the angular Jacobian $1/(1+k^2)$.

Consequently $8R$ is the sum over both rays of all ordered products of columns and their entries. The product of entry i of $(W,M)$ and entry j of $(V,N)$ contributes
$$
 M_i N_j\,K(W H_j,V H_i),\qquad
 K(p,q)=m\left(2+\log\frac{\max(p,q)}m\right),\quad m=\min(p,q).
$$
This follows by integrating the two minima in k, splitting at $W/H_i,V/H_j$. Take the continuous extension zero if either argument vanishes.

## Reduction to three scalar inequalities

All columns on a given ray vary at equal speed in w. Holding d fixed, the second derivative in w of one kernel is
$$
 -\min(W H_j,V H_i)(1/W-1/V)^2.
$$
The formulas on the two sides agree at equality. For $V\le W$ the summed minimum with coefficients equals
$$
  V\int_0^2 M(y)N(Vy/W)\,dy .                                    \tag{2}
$$
In particular self-products on a column have zero curvature.

**Pivots over the inner band.** For $0\le x\le1-d$ both rays have only the first two columns, up to endpoints. In (2) put $W=w,V=w-d$. As $w\le2$, $(w-d)/w\le (2-d)/2$. The integral in (2) therefore equals
$$
 P(w)=D\left(\int_0^2 C(y)\,dy-
          2\int_0^{\min(2,dw/(w-d))} C(y)\,dy\right).
$$
It is nondecreasing. Apart from the fixed factor $-2d^2$, the second derivative of $8R$ in x equals $F(1+x)+F(1-x)$, where $F(w)=P(w)/(w^2(w-d))$. For $1\le w\le2$ we have $P(w)>0.8D$ and $P'(w)\le 2Dd^2/(w-d)^2<0.01D$ wherever differentiable. These follow from $d\le0.05$, $b>1/2$, and $dw/(w-d)\le1/19$. Hence F is decreasing on this interval. Wherever P is negative, F is increasing, by the positive increasing denominator.

It follows that the second derivative of R is nonpositive as long as $P(1-x)\ge0$. Thereafter it is increasing, so can change sign at most once, from negative to positive. Since the first derivative vanishes at zero by symmetry, the maximum occurs at $x=0$ or $x=1-d$.

**Pivots over an outer strip.** For $1-d<x<1$ the right ray has just one column. The left has three, with widths $w=1+x$, $r=w-d$ and $s=w-2+d$. Every cross product has nonpositive curvature. Indeed for the first two columns this follows from $P(w)>0$. For the first and third, $s/w\le d/2$, so $-B(sy/w)=D$ almost everywhere. For the last two, $s/r\le d/(2-d)$, so $B(y)(-B(sy/r))=D^2$ on the interval $(d,2-d)$, and the remaining intervals of total length $2d$ cannot cancel this contribution.

Thus R is concave as a function of $z=(1-x)/d$ on $[0,1]$. Its tangent at $z=2/3$ bounds the whole interval if it does so at the two ends. This also handles $x=1-d$ in the previous case. Only three inequalities remain: the value at $x=0$ and the two endpoint values of that tangent.

## Rational verification

Run `python3 -B check.py` with assertions enabled. It checks each of the three upper bounds for $8R-8(1-d)^2$ over the whole interval $0<d\le d_0=1-a$. There is no sampling. Here is how the enclosures work.

For $x=0$ both rays have widths $1,1-d$. For the tangent use right width $zd$ and left widths $2-zd,2-(1+z)d,(1-z)d$. At the expansion point, after interchanging arguments if necessary, the kernel always has $p\le q$ throughout the interval, checked by polynomial signs. Its value extrapolated by tangent over displacement $\Delta$ in z is
$$
          2p+\Delta p' + \Delta p\,q'/q
                    +(p+\Delta p')\log(q/p).
$$
Here primes mean derivatives in z. Taking $\Delta=0$ also handles the center. All p and q are products of positive affine factors in d. Each factor is either $v d$ or $u(1-\lambda d)$ with $u>0$ and $0\le\lambda d<1/20$.

The verifier collects all multiples of $\log d$ into one polynomial and collects like constant logarithms before rounding. For $r=\lambda d$, replace $\log(1-r)$ by $-\sum_{j=1}^4 r^j/j$ with absolute error at most $r^5$. For the rational term $q'/q$ use the first four terms of the geometric series for $1/(1-r)$ with error at most $2r^4$. Multiplying an absolute error by a polynomial uses the absolute values of its coefficients since d is nonnegative. Constant logarithms use inversion and powers of two to reduce to $1\le u\le2$. Put $v=(u-1)/(u+1)$ and sum $2v^k/k$ for positive odd k through 39. The omitted tail is between zero and $2v^{41}/(41(1-v^2))$.

The combined polynomial multiplying $\log d$ is nonnegative, so use the upper tangent $\log d_0+d/d_0-1$. All polynomial signs are checked in the Bernstein basis on $[0,d_0]$: for $P=\sum_{j=0}^m p_j d^j$ the coefficients are
$$
         \sum_{j=0}^i p_j d_0^j \binom{i}{j}/\binom{m}{j}
                     \quad(0\le i\le m).
$$
The basis functions are nonnegative and sum to one. Each final upper polynomial has degree at most seven with constant coefficient zero and all subsequent Bernstein coefficients strictly negative. This proves (1) and the claim.
