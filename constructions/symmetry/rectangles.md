# Many placements on a rectangle

Let $M\le N$, and choose either checkerboard color. Every set in this note has **no three collinear in any direction**. Count labeled sets, using coordinates from zero. Let $m$ be the largest odd integer at most $M$. A reflected set here is invariant under $x\mapsto m-1-x$, uses only columns $0,\ldots,m-1$, and has no site on the reflection axis. Thus even widths leave one column empty. This convention is needed because reflection about the middle of an even width exchanges the colors.

**Area and side bounds.** Fix any $\epsilon>0$. For all sufficiently large $M$, uniformly for $N\ge M$, there are at least $M^{0.1M}$ reflected sets with size at least
$$
             \min\{1.051\sqrt{MN},(2-\epsilon)M\}.
$$
For $N\le3.44M$ we can increase the count to $M^{0.1\sqrt{MN}}$ and use the area term alone. The following further guarantees each hold for at least $M^{0.1M}$ reflected sets, separately.

| Minimum ratio $N/M$ | Size at least |
|---|---:|
| $2$ | $1.5151M$ |
| $2.16$ | $1.5769M$ |
| $2.20$ | $1.5913M$ |
| $3.44$ | $(2-\epsilon)M$ |

Without requiring reflection, every count here holds with $0.2$ in place of $0.1$. The constructions for different guarantees may differ. The exact unrestricted maximum $2M$ for sufficiently large $M$ at $N\ge3.44M$ in the [area paper](../rectangle/area/bound.pdf) uses a separate quota theorem. These counting statements give no multiplicity assertion for that exact maximum.

**Exactly the proposed size.** At $N\ge2.16M$ take $k=\lfloor\alpha M\rfloor-1$, with $\alpha=1.57682339687\ldots$ as in the [orbit theorem](sweep.md). There are at least $M^{0.1026M}$ different legal sets of size exactly $k$ made of mirror pairs and at most one unmatched point. Without that requirement the count is at least $M^{0.2052M}$. All conclusions here use the strip certificates, independently of the angular certificate for the larger square coefficient.

## Why the same construction applies

Use the area paper with width $m$ and length $l$ comparable to $m$. Embed the rectangle with centered short coordinate in a square of odd side $n=l$ or $l+1$, translating the color if necessary. Then $n=O(m)$, and reflection in the vertical axis of that square acts as the required reflection. Applied with this group, the orbit theorem uses $g=2$. Take $g=1$ to count unrestricted sets. The process discards $o(m)$ weight, including the reflection axis.

The horizontal-strip order is increasing in $y$, so whole orbits may be consecutive. The weights of the window construction already respect reflection. In the area construction the continuum correction exchanges the two diagonal offsets under $X\mapsto1-X$. On the finite board we can average the weights over reflection. This preserves total mass and fixed line slack, and the same uncorrected row bounds apply at every site. The bound for earlier pairs uses only these upper bounds. Ties on the current row contribute $O(1)$ to the cost, as in the area proof.

Write $s=l/m$ and use relative height $t=y/l$. The weight per site before diagonal correction is $2q(t)/l$. By Sections 1 and 2 of the area paper the earlier-pair cost at this height is bounded by
$$
 \frac{12}{\pi^2s}J_q(t)\log n+O(1),\qquad
 J_q(t)=\int_0^t q(a)\frac{\int_a^t q(b)\,db}{t-a}\,da .
$$
For an initial strip $0\le t\le u$ of constant height $Q$, this has leading coefficient $rt$ with $r=12Q^2/(\pi^2s)$. When $ru<1$, the [counting argument](count.md) saves at least
$$
                 \frac{m}{g}\,Q(u-ru^2/2)-o(m)
$$
in the exponent in base $M$, before correction and scaling. Indeed the strip at $t$ has physical mass $mQ\,dt$, each orbit contributes $1/g$ of that and $\log n/\log M\to1$. The saving outside this initial strip can be ignored. A fixed sufficiently small uniform reduction for strict slack only decreases the displayed saving by its scaling factor. The unscaled risk estimate remains valid.

## The window certificates

Use $l=\lceil s_0 m\rceil$ at the desired threshold $s_0$. This always fits and $s\to s_0$. Take the corresponding row of [windows.txt](../rectangle/area/windows.txt). At $3.44$ first rescale the heights by $2/\int q$, and in every case reserve an arbitrarily small fixed slack. The computations in [check.py](check.py) give the following strict lower bounds for the coefficient before the final reserve, using the original heights for the risk.

| $s_0$ | Initial fraction $u$ | Saving per $m/g$ |
|---|---:|---:|
| $2$ | $6/64$ | $0.20402$ |
| $2.16$ | $10/108$ | $0.20546$ |
| $2.20$ | $5/64$ | $0.20008$ |
| $3.44$ | $5/86$ | $0.20534$ |

Each entry exceeds $0.2$. The total masses in the first three rows strictly exceed the respective requested coefficients times $m$, so the reserve and the difference $M-m\le1$ are harmless. At $3.44$ we may take the reserve small enough for any fixed $\epsilon$.

For the exact-size assertion choose the reserve at $2.16$ small enough to retain a saving strictly above $0.20546$ per $m/g$ and a mass strictly above $1.5769m$. The [concentration step](count.md) restricts the outputs to sizes below $1.57691M$ for large $M$. Delete complete orbits down to $k$, breaking a single pair by deleting one point if needed. Since $\alpha>1.57682$, at most $0.00009M/g+O(1)$ whole orbits were deleted. A fixed result has at most
$$
                  M^{(0.00009/g+o(1))M}
$$
possible preimages, by the binomial bound for choosing that many or fewer orbits from $O(M^2)$ candidates in the cropped board. An unmatched point determines its missing partner. Subtracting these exponents gives both exact-size claims.

## The area correction

Use $l=\min(N,\lfloor3.44m\rfloor)$ in the range $N\le3.44M$, so $l=N+O(1)$. Take the first profile in [area.txt](../rectangle/area/area.txt), with $q=\sqrt{s}f$, $f=1.99999$ on $[0,u)$ and $u=13/64$. Its initial risk is bounded by $rt$ with $r=48/\pi^2$. Thus in units of $\sqrt{ml}/g$ the uncorrected saving is at least
$$
               1.99999\,D,\qquad D=u-ru^2/2<0.103 .
$$

Use the notation of Section 4 in the area paper. The integral of the diagonal excess is $I<0.004$, its support has chord lengths at least $4/5$ and $B=65$. In $(X,Y)=(x/m,y/m)$ coordinates the subtraction of the two direct terms integrated over $X$ at any fixed $Y$ is at most $2(5/4)I<0.01$. Their weighted loss is at most $0.01sD$ since $Y=st$. For the product term charge its entire integral $BI^2$. The correction is piecewise Lipschitz with bounded pieces on a fixed number of polygons uniformly in $s$, so the same estimates hold up to $o(1)$ for the lattice sums in these units. Averaging over the reflection keeps the mass of each row. Therefore the retained saving per $\sqrt{ml}/g$ is at least
$$
        1.99999 D-0.01(3.44)D-65(0.004)^2-o(1)>0.2009 .
$$
The area certificate gives a uniform strict margin above $1.051$ for the mass factor. Hence the final small reserve is possible. For $N>3.44M$ use the last window construction, which suffices for the stated minimum. This finishes the proof.

## Reproduction

Run the two rational verifiers [in the area folder](../rectangle/area/README.md), then run the following from the project root.

~~~sh
python3 -B symmetry/check.py
~~~

The additional switch `--tiles path/to/m160.dat` checks the optional reflection input for the separate square result in [count.md](count.md). It is unnecessary for these rectangular bounds. No effective starting width follows from this argument.
