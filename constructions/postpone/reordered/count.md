# Counting by thinning the early part of the sweep

Use the [reordered profile](README.md) with $C=1.1481213209187595\ldots$. This result also uses the [orbit counting lemma](../../symmetry/count.md) and its concentration statement.

**Conclusion.** Fix $0<z<C$. On either checkerboard color let $g=1$ for unrestricted placements or $g=2$ for reflection symmetry in the main diagonal. For all sufficiently large $n$, at least
$$
          n^{(z-P(z)^3)n/g}
$$
different legal placements have size exactly the smallest multiple of $g$ at least $zn$, where
$$
 P(z)=
 \begin{cases}
     0.842133 z, & 0<z\le1,\\
     0.842133+(1.0129913-0.842133)\dfrac{z-1}{C-1}, & 1\le z<C .
 \end{cases}
$$
In particular, at $z=1.148121$ the coefficient in the exponent exceeds $0.108639/g$. At exactly $n$ points without symmetry, it exceeds $0.402769$.

## Two ordered densities

Let $\rho$ be the final density of the reordered sweep, before multiplication by $\gamma/n$. For the second density, change the original integer heights in the lower left of the board according to
$$
 h'_{ij}=\left\lfloor h_{ij}
      \frac{100000-650\max(0,120-i-j)}{100000}
    \right\rfloor,\qquad 0\le i,j<160 .
$$
Keep every postponed tile and its adjustment unchanged. The two regions are disjoint. The result $\rho'$ has mass coefficient
$$
 C'=\frac{2394616954017325908563}{2394183998592000000000}=1.0001808363206757\ldots .
$$
These changes reduce density where many long chords pass through the same points.

Normalize the second density by $\widehat\rho=\rho'/C'$. Thus $0\le\widehat\rho\le\rho$ pointwise, with mass coefficient exactly one. For $z\le1$ take $\rho_z=z\widehat\rho$. For $1\le z\le C$ interpolate linearly from $\widehat\rho$ to $\rho$ using parameter $(z-1)/(C-1)$. The resulting densities have mass coefficient $z$, respect transposition, and inherit the line and earlier-pair estimates in the same order by pointwise domination.

## Computing the cost

We use the [triple sum calculation](../signed/count.md) for each profile. The order and density still respect transposition, and we may keep two-site orbits consecutive. For the weighted triple sum $T$, that calculation gives
$$
 \frac{T}{n\log n}\le \frac{\gamma^3\mathcal I}{4\pi^2}+o(1),\qquad
 \mathcal I=2\int_0^1(A(t)+A^-(t))\,dt .
$$
Here $A(t)=\int F_t(z)^3\,dz$ for
$F_t(z)=\int_0^1\rho(x,z+t(x-1/2))\,dx$, with $\rho$ the final density extended by zero. The superscript minus reflects the density in the second coordinate. Two refinements tighten the old integral estimate.

### Bounding chords by narrow strips

Bound $F_t$ and its reflection by $L$ as follows. In coarse cell units write the line as $y=tx+c$ and take $k/K\le t\le(k+1)/K$, $z\le c\le z+1$ for integers $0\le k<K$ and $-K\le z<K$. This covers every relevant slope and intercept in this chart. In column $i$, every intersected open cell has row index between
$$
 z+\lfloor ki/K\rfloor
 \quad\text{and}\quad
 z+\lceil(k+1)(i+1)/K\rceil .
$$
For each pair $(k,z)$ sum the maximum original integer height of such a cell in each column, using zero if none is present, and repeat for the reflected table. Divide the largest sum by $KS$ and add $5/K$ for the possible increase on the postponed box. The resulting bound for either profile is $L=35498361/8000000$.

### Using the locations of the corners

For the mixed corner differences $d_{ij}$ of the final density in [the hinge identity](../signed/count.md#certifying-the-angular-integral), define
$$
 W=\frac12\sum_{i,j}|d_{ij}|(i/M-1/2)^2.
$$
For each fixed $i$ the differences sum to zero. Consequently $W$ is also the sum with $(d_{ij})_+$ replacing $|d_{ij}|/2$, and the reflected chart has the same value.

Take successive sampled slopes $a>0$, $b=a+D$ and write $t=a+rD$. With $Z=((1-r)a F_a+r b F_b)/t$, a single hinge has integrated interpolation error $r(1-r)D^2(i/M-1/2)^2/2$. This is the area of a triangle between the two hinge locations. Only positive $d_{ij}$ can increase $F_t$ over $Z$. Thus
$$
 \int(F_t-Z)_+\,dz\le\frac{W r(1-r)D^2}{2a}.
$$
Both chord functions lie between zero and $L$. Cubing costs at most $3L^2$ times the last error. Averaging over $r$ and bounding $Z^3$ by Jensen's inequality gives the following upper bound on the mean of $A$ over this interval, using upper bounds $P,Q$ at the two endpoints,
$$
        \frac{P+Q}{2}+\frac{D}{6a}(Q-P)_+
                         +\frac{L^2 W D^2}{4a}.
$$
Indeed, the second weight $rb/t$ exceeds $r$ by $r(1-r)D/t$. On the initial interval from zero to the first positive slope we use $A\le L^2\int\rho$.

## Finite calculation and count

The [integer integration program](../signed/energy.cpp) uses the new [profile](profile.dat) and slope denominator $2^{22}$. For the reduced table we keep the earlier denominator $2^{20}$. All other formulas are unchanged. The checked integer total of absolute corner differences is below $2.2\cdot10^8$. Knot separations are at most $2M\cdot2^{22}<3.23\cdot10^{10}$, so products with the cumulative slope fit in signed 64 bits. Chord values before rounding are at most $12\cdot2^{22}MS$. The cubic numerator is at most $3.23\cdot10^{10}\cdot4(12\cdot10^6)^3$, within signed 128 bits.

| Density | Positive slopes | Nonzero corner differences | $W$ |
|---|---:|---:|---:|
| Full | 6,142 | 28,170 | $37784448029891/368640000000$ |
| Reduced | 3,070 | 28,164 | $6349344671911/73728000000$ |

The rational bounds give
$$
   \mathcal I(\rho)<14.508778,\qquad
   \frac{\gamma^3\mathcal I(\rho)}{4\pi^2}<1.0394822<1.0129913^3,\qquad
   \frac{\gamma^3\mathcal I(\rho')}{4\pi^2(C')^3}<0.842133^3.
$$
In particular $\gamma^3\mathcal I(\rho)/(4\pi^2 C^3)<0.686838$ for the full profile.

The cube root of $\mathcal I$ is an $L^3$ norm of the chord functions, which depend linearly on the density. The triangle inequality and homogeneity therefore give
$$
        \frac{\gamma^3\mathcal I(\rho_z)}{4\pi^2}<P(z)^3.
$$
For exact sizes take $z'>z$ sufficiently close to $z$ with $z'<C$. The [counting proof](../signed/count.md#a-counting-formula-at-any-smaller-density) applies to $\rho_{z'}$, with ties broken to keep complete orbits consecutive. The sweep produces sets of size $(z'+o(1))n$. After deleting orbits down to the requested size, each image has at most $n^{((z'-z)/g+o(1))n}$ preimages. The remaining base-$n$ logarithm is at least
$$
     \frac{n}{g}\left(z-\frac{\gamma^3\mathcal I(\rho_{z'})}{4\pi^2}\right)-o(n).
$$
Continuity in $z'$ and the strict inequality at $z$ give the claimed bound.

## Reproduction

Run these commands after obtaining the inputs in the [sweep instructions](README.md#reproduction).

~~~sh
python3 -B count.py
python3 -B count.py --replay
~~~

The [checker](count.py) computes $L$ and $W$ directly and verifies the arithmetic of the [original](energy.txt) and [reduced](thin.txt) samples. Full replay makes a temporary copy of the earlier integration program, varies only the denominator and recomputes all samples with signed-overflow checks. Both commands accept `--upstream PATH`. See [count.txt](count.txt) for the output.
