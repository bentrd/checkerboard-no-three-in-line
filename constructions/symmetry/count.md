# Counting large symmetric placements

Use the [orbit sweep](sweep.md), with the same references and assumptions. Each color is treated separately. We count labeled subsets. Identifying square symmetries only changes a count by a factor at most eight.

Let $g$ be the order of the chosen symmetry group. It is two for a single reflection and either four or eight for the full color-preserving group, according as the side is even or odd. It is one if no symmetry is imposed. Put $c_0=\pi/\sqrt{12}$ and let $c_1=1.1481156193151\ldots$ be the exact ratio in Section 9 of the proof.

* With the full color-preserving group, there are at least $n^{(c_0/(2g)-o(1))n}$ legal sets of size at least $(c_0-o(1))n$. More generally the same formula works with any subgroup and its corresponding $g$.
* For reflection in the main diagonal, there are at least $n^{(1/70-o(1))n}$ legal sets of size at least $(c_1-o(1))n$. Without imposing symmetry the exponent increases to $(1/35-o(1))n$. This uses the angular input of [2,3]. In particular it gives at least $n^{0.014n}$ reflected sets of size at least $1.148115n$ for every sufficiently large side.
* Suppose only a prescribed family of lines with at most $n^{o(1)}$ members through each site, together with the four principal directions, must avoid triples. For any group as above there are at least $n^{(\alpha/g-o(1))n}$ invariant sets of size $(\alpha+o(1))n$, with no four collinear anywhere. The leading exponent is best possible. This uses the fractional input of [4,6].

For any fixed positive tolerance the bounds hold with all the indicated losses below that tolerance for all sufficiently large $n$. There is no explicit threshold.

The [full triple sum calculation](../postpone/signed/count.md) applies the lemma below to a larger coefficient, with exponents $0.0541165$ for reflection and $0.108233$ without symmetry at size at least $1.148119n$. The [rectangle count](../rectangle/quadratic/multiplicity.md) uses the same lemma.

## Retaining the local cost in the exponent

Apply the orbit theorem at fixed slack. For each orbit $v$ let $r_v\log n$ upper-bound its earlier-pair sum after the preliminary tests, with $0\le r_v\le 1-\sigma/2$. Fix $0<u<\sigma/4$. Reduce $\eta$ to at most $u/1000$ in the proof if necessary. Replace the test on $I_v$ by the threshold
$$
                     (r_v+u)\log n.
$$
This strengthens the old test. Only its tail calculation needs a change. The discarded costs in Section 7 are at most $\eta\log n+o(\log n)$ outside events of arbitrarily small inverse polynomial probability. On failure each step of the separated sum would give at least $(r_v+u/2)\log n$ after exclusions. The expected product sum is bounded by $(1+o(1))(r_v\log n)^k$. The ratio of bases is uniformly bounded away from one. The same choice of a sufficiently large constant in $k=\lceil K_1\log n\rceil$ suffices. In particular every conditional selection probability satisfies
$$
                      p_v\le n^{-1+r_v+u+o(1)}.                  \tag{9}
$$

For any given deterministic weights $0\le z_v\le1$ the pre-deletion sum of $z_vY_v$ differs from $\sum z_v x_v$ by $o(n)$ in probability. Its mean has this estimate by the single multiplier calculation. For the second moment use (5) on pairs with all joining heights above $J$ that are nonradial, giving at most $(1+o(1))x_v x_w$ for the selection probability. Radial pairs cannot both be selected. For the other pairs the total product mass is $O(nJ)=o(n^2)$, since each $v$ sees $O(h)$ lines of height $h$ with mass $O(1/h)$ each. Apply the fixed-pair bound there and note that the diagonal terms total $O(n)$. This proves variance $o(n^2)$.

Use weights one and $1-r_v$ simultaneously. With probability tending to one the physical size is $g\sum_v x_v+o(n)$ and $\sum_v(1-r_v)Y_v=\sum_v(1-r_v)x_v+o(n)$. Both sums on the right are over the remaining orbits. Tested principal lines give at most $2n$ sites. By (9), the probability of any particular such outcome is at most
$$
         n^{-\sum_v(1-r_v)x_v+2un+o(n)}
$$
by multiplying the successive conditional probabilities, bounding failures by one. In the relaxed version the number of orbits deleted to remove quadruples is $o(n)$ in probability. We may restrict to a deterministic $o(n)$ cutoff holding with high probability by Markov's inequality, so each final set has at most $n^{o(n)}$ possible preimages. The initial geometric deletions also cost $o(n)$ weight. Letting $u$ decrease proves a lower bound with exponent $\sum_v(1-r_v)x_v-o(n)$ in base $n$.

## Three applications

**Square shells.** Use the constant $c<c_0$ of Section 9. At a pivot at maximum distance $R/2$ from the center in unit coordinates the earlier square has area $R^2$. Thus take $r_v=(c/c_0)^2R^2+o(1)$ uniformly, allowing the bounded transfer error. The mean of $R^2$ is $1/2$ because $R^2$ is uniformly distributed under area measure, also in the limit on either color. The exponent per $n$ is at least
$$
                   \frac{c}{g}\left(1-\frac{c^2}{2c_0^2}\right)-o(1).
$$
Take $c$ up to $c_0$.

**The transposed tiles.** For the mass before postponement, excluding the tiles to be moved, take the increasing sublevel sets of the original affine clock. Write $w=\gamma\rho$ on these sites in unit coordinates and zero elsewhere. Its supremum is at most $14.35$ by [2]. The amount $t=\tfrac12\int w$ increases continuously from zero to more than $1/17.5$. Indeed no clock triangle is flat, the original mass coefficient exceeds one and the removed tiles lie in a square of side $5/160$. Each sublevel region is a union of a bounded number of polygons. The discrete total weight is $tn+O(1)$ uniformly, since the total boundary length is bounded.

For a fixed pivot the integral of the squared chord of this prefix over the unoriented angles is at most $4\|w\|_\infty\int w$. In fact on one ray the square of the integral is at most $2\|w\|_\infty$ times the first radial moment, by expanding the square over the two ordered halves. Add the opposite ray with a factor two by Cauchy and integrate in polar coordinates. This is the same integral as the four charts of [3]. The angular transfer is uniform over these polygons by the bounded number of sides. Even lines contained in the clock level can be included by taking the closed sublevel. Therefore for each original pivot before the postponed groups
$$
        r_v\le\frac{3}{2\pi^2} \,8(14.35)t + o(1)
                  \le 17.5t+o(1),
$$
where we can always use the minimum with the original bound $1-\sigma/2$. Thus the saving in the exponent per $n$ is at least
$$
           \frac1g\int_0^{1/17.5}(1-17.5t)\,dt-o(1)
                      =\frac1{35g}-o(1).
$$
For instance, partition the prefix into fixed small mass intervals, apply the bound at each interval's right endpoint and then take the mesh to zero. This uses only the first portion of the sweep for the counting gain. The full size estimate still uses the complete angular cover.

**Relaxed placements.** In this case $r_v=o(1)$ uniformly. The result follows on sending the fixed fractional slack to zero. Conversely any orbit of size below $g$ lies on one of the reflection axes or at the center. Those axes are principal lines so there are at most a bounded number of such sites, contributing only a polynomial factor. For the full-size orbits there are at most $n^2$ choices per orbit before imposing constraints and ordering. Choosing $(\alpha/g+o(1))n$ of them gives at most $n^{(\alpha/g+o(1))n}$ by the binomial bound $\binom{N}{k}\le(eN/k)^k$. This proves sharpness of the leading exponent in the relaxed problem.
