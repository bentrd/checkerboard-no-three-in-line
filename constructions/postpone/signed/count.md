# Counting placements from the total number of triples

Use the [signed tile adjustments](README.md) with mass coefficient $C=1.1481192846932344\ldots$ on one checkerboard color. This argument depends on the angular certificate there, including its external input, and the [orbit counting lemma](../../symmetry/count.md). No effective starting side follows.

**Result.** For either color of every sufficiently large square of side $n$, at least
$$
                n^{0.108233 n}
$$
different legal placements have size at least $\lceil1.148119n\rceil$. Even requiring symmetry across the main diagonal gives at least $n^{0.0541165n}$ placements of at least that size. These are counts of labeled sets. The proof uses the entire density profile, improving the earlier count based on a short initial segment.

### Counting via a triple sum

Let $g=1$ without symmetry and $g=2$ for reflection. The density and clock are symmetric in $x,y$. The order of the postponed groups respects transposition. Break ties to keep the members of each orbit consecutive, as in [Section 9 of the orbit argument](../../symmetry/sweep.md). The upper estimates for earlier-pair mass hold under these tie choices.

Let $m_i$ denote the mass assigned to site $i$ and let $T$ be the sum of $m_i m_j m_k$ over unordered triples of distinct collinear sites. The [counting argument](../../symmetry/count.md) gives, with logarithms of counts taken to base $n$, at least
$$
     \frac{1}{g}\left(Cn-\frac{T}{\log n}\right)-o(n) \tag{1}
$$
for the logarithm of the number of placements of size at least $(C-o(1))n$. Here $\log n$ in the denominator is natural. To see the cost term, use as $r_v\log n$ the physical earlier-pair mass at the first site in orbit $v$ counted only over strictly preceding orbits. This bounds the sum used in Section 7 of the orbit argument. Its value is the same at each member if one uses the same strictly preceding orbits. The preliminary geometric deletions preserve symmetry and can only reduce the triple costs. Multiplying by the common site mass, summing over orbits and multiplying by $g$ counts each contributing triple at its unique last orbit. Thus the cost is at most $T$. The deleted mass is $o(n)$. This proves (1) from the exponent $\sum_v(1-r_v)m_v-o(n)$ in that argument.

### Computing the total cost without using the clock

Let $\rho$ be the final density on the unit square **before** multiplication by $\gamma=73478515264/51957118025$. It is zero off the square. For $0<t\le1$ let
$$
    F_t(z)=\int_0^1\rho(x,z+t(x-1/2))\,dx,\qquad
    A(t)=\int_{\mathbb R} F_t(z)^3\,dz .
$$
Define $A^-(t)$ using $\rho(x,1-y)$ in place of $\rho(x,y)$. We claim
$$
 \frac{T}{n\log n}\le
 \frac{\gamma^3}{4\pi^2}\mathcal I+o(1),\qquad
          \mathcal I=2\int_0^1 [A(t)+A^-(t)]\,dt . \tag{2}
$$

Take every site as pivot and use the [angular transfer](../README.md#angular-criterion) with the full final density, without an ordering restriction. This bounds the sum of products of masses at unordered pairs on lines through a pivot $p$ by
$$
     \frac{3\gamma^2}{2\pi^2}J_p(\rho)\log n+O(1),
$$
where $J_p$ integrates the squared full chord through $p$ in each of the four slope charts. The transfer applies since the support has a fixed finite subdivision into constant tiles. Multiplication by the pivot mass and summation count every triple three times. On the chosen color, summing the products of pivot mass with $J_p$ gives $(\gamma n/2)\int\rho(p)J_p(\rho)\,dp+o(n)$. This is a Riemann sum. The density is piecewise constant and $J_p$ continuous by dominated convergence over the directions where chords vary continuously. Omitting mesh edges changes the sum by $O(1)$.

For the first chart use $z=y-t(x-1/2)$ to integrate in the pivot. The integral of the pivot density along its line multiplies $F_t^2$ by $F_t$. The negative chart uses the reflected density, and transposition gives equal totals for the two other charts. This proves (2).

## Certifying the angular integral

Both chord functions are bounded by $L=8$. In every coarse column of the initial $160$ by $160$ array use the largest height in that column and sum these maxima. The resulting bound is $114738457/(160\cdot10^5)$. The changes add at most $5/160$ since they are at most one in a box of that width. The same estimate applies after reflection.

Extend the density by zero. Write $d_{ij}$ for its mixed corner difference on the $M=3840$ mesh, taking the value just above and to the right, subtracting its two neighbors across the edges and adding the opposite value. Put $V=\sum |d_{ij}|=1570.61046$. The sum of the signed differences vanishes, so the positive ones sum to $V/2$. Integrating the step representation of the density gives
$$
       t F_t(z)=-\sum_{i,j} d_{ij}
                  \big(z-j/M+t(i/M-1/2)\big)_+. \tag{3}
$$
For example, integrate the quadrant $x\ge i/M$, $y\ge j/M$ along the line, cutting off $x$ at a common sufficiently large upper bound. The lower limit is the larger of two affine thresholds in $x$. Upon summing, the linear terms cancel by the zero sums of the differences on each row and column. The sign and hinge in (3) follow.

For a fixed positive slope the knots in $z$ are explicit. Between knots the function is linear. For consecutive heights $a,b$ and width $h$ the integral of the cube is $h(a+b)(a^2+b^2)/4$. Rounding each endpoint up and then the integral up gives a certified bound.

### Between successive slopes

Take $a>0$, $b=a+D$ and $t=a+rD$ with $0\le r\le1$. Compare $F_t$ to the function
$$
     Z=\frac{(1-r)a F_a +r b F_b}{t}.
$$
For each hinge in (3), interpolation in $t$ dominates its actual value by convexity. The integrated error over $z$ is
$$
     \frac{r(1-r)}2 D^2(i/M-1/2)^2.
$$
Indeed the difference is triangular between the two knots, with height $r(1-r)$ times the knot separation. Only positive $d_{ij}$ can contribute to excess of $F_t$ over $Z$. Thus
$$
       \int (F_t-Z)_+\,dz\le \frac{V r(1-r) D^2}{16a}.
$$
Both functions lie in $[0,L]$. Cubing costs at most a factor $3L^2$ in this one-sided error. Jensen bounds $Z^3$ by the same weighted average of endpoint cubes. The weight $rb/t$ of the second endpoint exceeds $r$ by $r(1-r)D/t$.

If the endpoint integral bounds are $P,Q$ in order, integrating over $r$ now bounds the **mean** of $A$ over the interval by
$$
         (P+Q)/2+\frac{D}{6a}(Q-P)_+
                      +\frac{3L^2VD^2}{96a}. \tag{4}
$$
This uses nonnegative endpoint weights before the difference is taken. Apply the same rule to the reflected chart. In the first interval, from zero to $2^{-20}$, simply use $A\le L^2\int\rho$.

## Numerical checks and consequences

The slope mesh uses denominator $B=2^{20}$. From numerator one take steps of one, doubling the step each time the numerator equals four times the square of the current step. This gives 3,070 positive samples including the right endpoint. Reflection reverses and negates the corner differences in the second coordinate. In the calculation the knots are translated by a common amount and multiplied by $MB$. Thus at slope $k/B$ the integer knots are $Bj-ki$. The cumulative slope of the hinge sum is updated by $-10^5 d_{ij}$ at each knot. Divide the resulting integer value by $k M\cdot 10^5$ for the chord mass. Endpoint heights and final cube integrals are rounded up to the nearest multiple of $10^{-6}$.

Summation gives
$$
         \mathcal I<14.51442,\qquad
         \frac{\gamma^3\mathcal I}{4\pi^2}<1.039887,\qquad
         C-\frac{\gamma^3\mathcal I}{4\pi^2}>0.10823 .
$$
Substitution in (1) gives a count for sets of size $(C-o(1))n$. In fact we can retain **exactly** $\lceil1.148119n\rceil$ sites without the symmetry requirement, or the smallest even size at least that large in the reflection case. In the latter case the sweep avoids the axes and produces two-site orbits.

### A counting formula at any smaller density

For any fixed $0<z<C$, let $k$ be the smallest multiple of $g$ at least $zn$. There are at least
$$
      n^{(z-0.687108 z^3)n/g}
$$
legal sets of **exactly** $k$ sites with the chosen symmetry, for all sufficiently large $n$. In particular the exponent coefficient for $z=1.148119$ exceeds $0.108233/g$. At exactly $n$ sites without a symmetry requirement it is $0.312892$.

To prove this choose a fixed $z/C<\lambda<1$ and multiply every site mass by $\lambda$. All upper conditions are preserved. The total triple cost scales by $\lambda^3$. The sweep produces sets of size $(\lambda C+o(1))n$ by the concentration part of the counting lemma. Delete whole orbits to reach $k$. Each resulting placement has at most
$$
         n^{((\lambda C-z)/g+o(1))n}
$$
preimages by the binomial bound for choosing the removed orbits among at most $n^2$. The exponent remaining per $n$ is at least $(z-\lambda^3\gamma^3\mathcal I/(4\pi^2))/g-o(1)$. The rational check gives $\gamma^3\mathcal I/(4\pi^2 C^3)<0.687108$. Thus choosing $\lambda$ sufficiently close to $z/C$ proves the assertion with room to absorb the error.

## Reproduction

Run the following commands with the parent sweep inputs. The [angular certificate](README.md) is a separate dependency.

~~~sh
g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all energy.cpp -o energy
./energy ../upstream/m160.dat profile.dat > local.txt
diff -u energy.txt local.txt
python3 -B count.py ../upstream/m160.dat
~~~

[energy.cpp](energy.cpp) checks the finite grid and produces the [slope bounds](energy.txt). For these inputs the total absolute corner difference in integer units is below $2.2\cdot10^8$ and knot separations are below $8.1\cdot10^9$. Each product used to update chord values therefore fits in signed 64 bits. The chord value is at most $12kM\cdot10^5$ before rounding and the numerator of the cubic integral is at most $8.1\cdot10^9\cdot4(12\cdot10^6)^3$, within signed 128 bits. The [rational check](count.py) verifies the two input fingerprints, the column bound, (4) integrated over the entire mesh, the numerical inequalities and a lower bound for $\pi$ by Machin's formula. Printed decimals are diagnostic.
