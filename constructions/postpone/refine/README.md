# More mass in the postponed squares

Research draft for checking, 29 December 2026.

**Claim.** With the same two external inputs as [Postponing small squares](../README.md), for either color of the square,

$$
 \liminf_{n\to\infty}\frac{D(n,e)}n\ \ge\
 C=\frac{1374401683337416018747}{1197091999296000000000}
 =1.1481170070017095\ldots .
$$

This gives at least $\lceil1.148117n\rceil$ sites for all sufficiently large $n$. The count excludes triples in every direction. There is no effective starting size. The increase over the previous certificate is about $1.39\times10^{-6}$ per unit side.

## What changes

Use the parent construction with $K=160$, $D=24$, $M=KD=3840$, $S=100000$, $\gamma=73478515264/51957118025$. Keep the original sweep clock, the list of postponed tiles and their order. In **every** row $(i,j,b)$ of the [parent table](../proof.dat) replace $b$ by $b+700$. This adds $0.007$ to the density on each of 4,134 tiles, before the common scaling $\gamma/n$.

The original sites left in place have exactly the same predecessors as in the previous certificate. The new boosts remain at most one and are supported in the same box. Thus the original angular bound at these sites and the line capacity bounds on the whole board still hold. The coefficient is

$$
 \frac{\gamma}{2M^2S}
 \big(24^2\cdot4156569442+28815902+700\cdot4134\big)=C.
$$

We check the new angular loads of all postponed groups below, with the old common upper bound

$$
 J_*=\frac{26950559920549541}{8192\cdot10^{12}} .
$$

The [parent proof](../sweep.pdf) gives the transfer to discrete lines. The earlier-pair bound is $(3\gamma^2J_*/(2\pi^2))\log n+O(1)$ and the limiting line bound is strictly below $1.999$. Therefore Theorem 2 of [Prellberg's ordered sweep argument](https://arxiv.org/abs/2612.12629) gives the claimed coefficient. The assumption on the original geometric records is unchanged.

## Increasing a whole prefix at once

Fix a postponed pivot. Use the field through its group, with all later groups zero. Write $J$ for the squared angular chord integral in the parent note. It is also the integral over unoriented angles of the squared Euclidean chord mass. The arclength conversion squared cancels the slope-to-angle Jacobian in each of the four charts.

Suppose two fields differ by increasing the density by $\delta$ on a set $E$ of area $A$. At each unoriented angle write $a,b$ for the lengths of intersection of $E$ with the two rays starting from the pivot. A subset of a ray of length $a$ has first radial moment at least $a^2/2$, by comparison with the initial interval. Thus polar integration gives

$$
 \int_0^\pi (a+b)^2\,d\theta
 \le 2\int_0^\pi (a^2+b^2)\,d\theta\le4A .
$$

The triangle inequality in $L^2$ gives $\sqrt{J_{\rm new}}\le\sqrt{J_{\rm old}}+2\delta\sqrt A$. This does not require $E$ to be convex, connected or star shaped.

First enclose every group using the intermediate boosts $b+650$. If the prefix up to and including that group has $g$ tiles, the remaining increment is $\delta=50/S$ on area $g/M^2$. With intermediate score $a$ after normalization, put $d=4g\delta^2/M^2$. Accept if

$$
 J_*-a-d\ge0,\qquad (J_*-a-d)^2\ge4ad.
$$

These inequalities suffice for 2,052 groups. Check the other 49 directly with $b+700$ and finer bins. The final two requiring refinement have indices $(0,14)$ and $(0,12)$.

## Finite enclosures

Each pass uses the [same chord calculation](../README.md) with $N$ slope bins per chart. Divide the recorded integer score by $N\cdot10^{12}$. A terminal square is accepted in the geometric recursion at the internal cutoff $(N/8192)\cdot26950500000000000$, or recorded even if larger when the depth limit is reached. The Python check uses the resulting scores, so no passing inequality is inferred solely from stopping the recursion. All passes update the field through every group, skipping the angular calculation only for groups absent from the current mask.

| Pass | Added units | Groups tested | Bins per chart | Maximum subdivision factor |
|---|---:|---:|---:|---:|
| [Coarse](coarse.txt) | 650 | 2,101 | 8,192 | 4 |
| [Fine](fine.txt) | 700 | 49 | 32,768 | 8 |
| [Final](final.txt) | 700 | 2 | 65,536 | 16 |

The [checker](verify.py) verifies the upstream hashes and arithmetic, the parent line bounds, the coefficient, the groups needing refinement, the angular inequalities and the risk comparison. An optional full replay compiles [refine.cpp](refine.cpp) with signed overflow checks, recomputes all new scores and compares both scores and subdivision counts byte for byte. It does not recompute the upstream angular geometry.

From this directory, with the pinned inputs in the parent's upstream directory, run the following commands. The first is needed only if the input files are missing.

~~~sh
python3 -B ../inputs.py ../upstream
python3 -B verify.py
python3 -B verify.py --replay
~~~

Both verification commands also accept an alternative upstream directory with the option shown in the parent instructions. The arithmetic output is in [audit.txt](audit.txt).

## Further consequence

Conditional also on the transfer theorem in [A modular parabola inside a near-full ordered sweep](../../templates/anchors.md), the same stronger numerical benchmark $\lceil1.148117 n\rceil$ applies when keeping an independent random fraction $10^{-100}$ of any prescribed modular parabola in that theorem, with probability tending to one. Indeed the present line and risk margins meet its hypotheses and the site heights are at most $1.42(10.13989+1)/n<100/n$.
### Arithmetic range

Here is a separate bound for the signed 64-bit arithmetic on the supplied data. The sum of absolute corner coefficients is at most $133\cdot10^6$ for the original table. For a postponed tile its correction is either minus the old height or its signed increment. By the triangle inequality four times the larger absolute value suffices for its contribution. The checker verifies a combined bound $1154\cdot10^6$ including the original table.

At subdivision factor $f\le16$ and $N\le65536$ each affine hinge argument has absolute value at most $2RfN$, with $R=3840$ for the original corners and $R=120$ for the corrections, since the latter and the pivot are in the same box. Put $W=3840\cdot133\cdot10^6+120\cdot1154\cdot10^6$. The affine stream entries, partial sums and evaluations before the final factor of ten are bounded by $2WfN$. Indeed an individual corner occurs at most once in any one difference-array entry or active prefix. The coefficients in each table sum to zero, so the positive corners contribute at most $WfN$. A negative corner used on the strength of the central sign can contribute positively only by a sign change. Between the center and an endpoint the argument changes by at most $3840f/2+N$, by changing the slope first and then the two pivot coordinates. Consequently the nonnegative upper envelope multiplied by ten is at most

$$
10\big(WfN+(3840f/2+N)\cdot1154\cdot10^6\big)<7\cdot10^{18}<2^{63}.
$$

The zero bin uses only the height bound, box width and mesh scale. Squared endpoint terms use a checked cap of $10^8$ before squaring and are accumulated in 128 bits. Full sums are checked below $2^{62}$ before conversion. The optional replay also enables the compiler's signed overflow checks.
