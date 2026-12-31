# Counting legal placements on rectangles

Choose either checkerboard color on an $M$ by $N$ lattice rectangle, $M\le N$. A legal set has no three collinear in any direction. The conclusions below hold for all sufficiently large $M$, with no explicit threshold. They depend on the [orbit counting lemma](../../symmetry/count.md) and [quadratic strip estimates](quadratic.pdf). They do not require the external angular certificate used for the larger square coefficient.

**At the proposed target.** Write $\alpha=1.57682339687\ldots$ for the middle root of $401x^3-1744x^2+2240x-768$. For exactly $\lfloor\alpha M\rfloor-1$ sites the following are lower bounds on the number of different labeled legal sets.

| Minimum $N/M$ | Without symmetry | Mirror pairs with at most one unmatched site |
|---:|---:|---:|
| 2.15 | $M^{0.23523M}$ | $M^{0.117615M}$ |
| 2.20 | $M^{0.264M}$ | $M^{0.132M}$ |
| 3.43 | $M^{0.70379M}$ | $M^{0.351895M}$ |

The mirror is through the middle column of the first $m$ columns, where $m$ is the largest odd integer at most $M$. Our sets fit inside those columns and avoid the mirror. With even size we use only complete pairs.

## A formula at smaller sizes

Let $g=1$ without symmetry and $g=2$ for the mirror condition. Use any applicable row of the next table. For each fixed $0<z\le z_0$ (strictly less than 2 in the third row), and any integer size $k=zB+O(1)$, the number of legal sets at exactly that size is at least
$$
                      M^{(z-\kappa z^3)B/g}. \tag{1}
$$

| Condition on $N/M$ | Scale $B$ | $z_0$ | $\kappa$ |
|---|---:|---:|---:|
| At least 2.15 | $M$ | 1.577 | 0.342191 |
| At least 2.20 | $M$ | 1.5955 | 0.334855 |
| At least 3.43 | $M$ | 2, excluded | 0.222679 |
| $[1,1.16]$ | $\sqrt{MN}$ | 1.059 | 0.705807 |
| $[1.16,1.5]$ | $\sqrt{MN}$ | 1.063 | 0.714231 |
| $[1.5,2]$ | $\sqrt{MN}$ | 1.069 | 0.723525 |
| $[2,3]$ | $\sqrt{MN}$ | 1.0744 | 0.734541 |
| $[3,3.43]$ | $\sqrt{MN}$ | 1.078 | 0.758763 |

The exact maximum $2M$ at $N/M\ge3.43$ for sufficiently large widths is a separate existence result using prescribed column counts. At this exact maximum, the [extension proof](../../templates/full.md) uses the integral below in a quota sweep. It gives at least $M^{0.2185M}$ full placements even for a prescribed legal seed of at most $(1-\varepsilon)\sqrt N$ sites when $3.43M\le N\le 1000M$ and $\varepsilon>0$ is fixed.

## Proof

Use the rectangle embedding and vertical reflection from the [earlier rectangle count](../../symmetry/rectangles.md). Work with width $m$ and height $\ell$. For one of the first three rows take $\ell=\lfloor sm\rfloor$ at the listed minimum ratio $s$. For the last five take $s=N/M$ and the same rounding rule. These choices fit and give $m/M=1+O(1/M)$ and $\ell/m=s+O(1/M)$. In an ambient square of odd side $\ell$ or $\ell+1$ center the short coordinate and translate the color as necessary. The base of the counting bound can be changed to $M$ at cost $o(M)$ in the exponent since the ambient side is comparable with $M$.

In the notation of the quadratic paper write $X=2x/m-1$ and $t=y/\ell$. For the first three rows use $\gamma=1$, and otherwise $\gamma=\sqrt s$. The mass per site is $2\gamma f(X,t)/\ell$, where $f=q+p(X^2-1/3)$ and $q,p$ are constant in each of $n$ equal height intervals. Center the horizontal coordinate by replacing $x$ with $x+1/2$ in $X$. This changes $f$ uniformly by $O(1/m)$ and makes the masses exactly symmetric. It affects all limiting estimates by $o(1)$ since the finitely many profiles have a positive minimum. The same applies to rounding the aspect ratio. Use increasing row order, keeping whole orbits consecutive in each row.

Write $C=\int_0^1q(t)\,dt$. The total mass is $CB+o(M)$ and $C>z_0$. An upper bound for the coefficient of $\log M$ in the earlier-pair cost at a site is
$$
      r(t,X)=\frac{12\gamma^2 R(t,X)}{\pi^2s}
           =(1-X^2)r(t,0)+X^2r(t,1),
$$
up to a uniform $o(1)$, by the quadratic paper, pages 2 and 3. Pairs on the current row contribute only $O(1)$. The upper coefficient is strictly below one. The total weighted cost in the exponent, divided by $B$, is at most $A+o(1)$ where
$$
  A=\int_0^1\left[
 \left(\frac{2q}3-\frac{4p}{45}\right)r(t,0)
 +\left(\frac q3+\frac{4p}{45}\right)r(t,1)\right]dt .
$$
Indeed the expression in brackets is the average of $f(X,t)r(t,X)$ for uniform $X$ on $[-1,1]$. Both coefficients are positive by their representations as averages of $(1-X^2)f$ and $X^2 f$. The Riemann sums converge on each color. The integral is independent of the exact ratio within each of the last five intervals because $\gamma^2/s=1$ there.

The checks give $A/C^3<\kappa$. Multiply all weights by a constant $\lambda$ slightly larger than $z/C$ but below one. In the third row also require $\lambda C<2$, possible since $z<2$. This gives strict slack in columns there since $\int p=0$. All other line bounds retain slack. Under this change each earlier-pair cost falls by the factor $\lambda^2$. The [counting lemma](../../symmetry/count.md) thus yields at least
$$
             M^{(\lambda C-\lambda^3 A-o(1))B/g}
$$
sets of size $(\lambda C+o(1))B$. Delete complete orbits down to $k$, or to $k+1$ followed by one site if $g=2$ and $k$ is odd. The one-site deletion costs at most a polynomial factor in preimages. By the binomial bound for choosing the deleted whole orbits among $O(M^2)$ options the loss of exponent is at most $(\lambda C-z+o(1))B/g$. Choose $\lambda$ sufficiently close to $z/C$ to get (1) with strict slack. Taking $z=\alpha$ in the first three rows gives the target table.

## Checks

Run the [ordinary strip checks](README.md) first, then run `python3 -B multiplicity.py` in the same folder with assertions enabled. [multiplicity.py](multiplicity.py) requests upper bounds for the mean normalized risk in each strip at each horizontal endpoint. For positive left endpoint $l$, the second derivative estimate on page 4 of the paper bounds the graph by the linear interpolant plus $B_*h^2/(720l)$. For the mean use the average of the endpoint values in place of their maximum, retaining the entire curvature allowance. For $B_*=0$ simply average the two endpoints of the strip. At a left endpoint zero with $B_*>0$ retain the original constant bound. For this integration only, subdivide to depth at least three in the nonconvex case. This gives bounds for the integrals in $A$ by rational arithmetic.

The [output](multiplicity.txt) shows $C$, the upper bound for $A$, the resulting lower bound for $C-A$ and the upper bound for $A/C^3$ in table order. The displayed decimals are for convenience only.
