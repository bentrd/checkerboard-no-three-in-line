# Signed changes to the postponed squares

Research draft for checking, 29 December 2026.

[Illustrated proof and counts](results.pdf) · [Square counting formula](count.md) · [Rectangular counting formula](../../rectangle/quadratic/multiplicity.md)

**Claim.** With the same external inputs as [Postponing small squares](../README.md), for either color $e$,

$$
 \liminf_{n\to\infty}\frac{D(n,e)}n \ge
 C=\frac{1374404409943717381229}{1197091999296000000000}
 =1.1481192846932344\ldots .
$$

This gives at least $\lceil1.148119n\rceil$ sites for all sufficiently large $n$, excluding triples in every direction. There is no effective starting size. The gain over the original postponed profile is about $3.67\times10^{-6}$ per unit side.

## Construction

Use the [parent sweep](../sweep.pdf) with $K=160$, $D=24$, $M=KD=3840$, $S=100000$, $\gamma=73478515264/51957118025$. Replace the original table with [profile.dat](profile.dat). As before, each row $(i,j,b)$ postpones the open tile with lower left corner $((150D+i)/M,(150D+j)/M)$ and side $1/M$ together with its transpose, if distinct. Omit sites on the fine mesh lines. Keep the original sweep clock for the unlisted sites. Visit the listed groups in file order at the end, using any order inside each group.

The new feature is that $b$ can be negative. Add $b/S$ to the original density of a listed tile. Of the 2,101 groups, 300 decrease in height. This frees angular capacity for larger increases elsewhere. The increments range from $-0.073$ to $0.24259$, and the final densities on all listed tiles are at least $0.057$. All densities are nonnegative. The new mass at a site is $\gamma/n$ times its final density.

The 4,134 listed tiles have total signed change $36459466/S$. By counting sites of the required color in each open tile, the total mass is $Cn+O(1)$ where

$$
 C=\frac{\gamma}{2M^2S}\big(24^2\cdot4156569442+36459466\big).
$$

To find this profile, we grouped the tiles by both time and location. We estimated angular loads at the four vertices of each pivot square and their first variations with respect to the group heights. A linear program raised and lowered heights to increase total mass under these approximate constraints. The search was heuristic. Only the integer profile enters the verification.

## Why signed changes work

The predecessors of an unlisted site form a subset of its original predecessors with unchanged masses, so the upstream angular bound still applies. For full lines the previous estimate uses only an upper bound of one on each increment and support of the changes in the box $[148,153]^2$ in $K$-cell units. The signed changes preserve that estimate. On the first angular bin the same upper bound by the old heights plus the largest positive increment over the box remains valid.

For each listed pivot group, use the field through and including that entire group, with later groups absent. This majorizes the earlier sites because each final density is nonnegative. The corner formula, its bin bounds and the transposition symmetry are unchanged. Corner signs in the computation are taken after forming each field's finite differences, separately for the original table and for its correction. We certify every pivot square against the old upper bound

$$
 J_* = \frac{26950559920549541}{8192\cdot10^{12}} .
$$

The [parent proof](../sweep.pdf) transfers this angular estimate to discrete lines. The earlier-pair bound is $(3\gamma^2J_*/(2\pi^2))\log n+O(1)$, with leading coefficient below $1-3\cdot10^{-11}$. The limiting full-line bound is below $1.999$. Therefore Theorem 2 of [Prellberg's ordered sweep argument](https://arxiv.org/abs/2612.12629) gives the claim, conditional as before on the upstream geometric scores.

## Finite enclosures

Each pass uses the [same chord calculation](../README.md) with $N$ slope bins per chart. Divide the recorded integer score by $N\cdot10^{12}$. The angular calculation subdivides into four squares when the integer score exceeds $(N/8192)\cdot26950500000000000$, down to the maximum depth of that pass. The Python check uses the resulting scores against $J_*$. Only groups that fail this comparison pass to a finer calculation. All passes update the field through every group.

| Pass | Groups tested | Bins per chart | Maximum subdivision factor |
|---|---:|---:|---:|
| [Coarse](coarse.txt) | 2,101 | 8,192 | 4 |
| [Fine](fine.txt) | 155 | 32,768 | 8 |
| [Final](final.txt) | 3 | 65,536 | 16 |

The [checker](verify.py) verifies the upstream hashes and arithmetic, the parent line bounds, the coefficient, the groups needing refinement, the angular inequalities and the risk comparison. An optional full replay compiles [refine.cpp](refine.cpp) with signed overflow checks, recomputes all new scores and compares both scores and subdivision counts byte for byte. It does not recompute the upstream angular geometry. The [spot check](spot_profile.py) independently recomputes groups 1, 527, 1,394 and 1,955 with the parent Python implementation and arbitrary-precision integers. The last three have negative adjustments.

From this directory, with the pinned inputs in the parent's upstream directory, run the following commands. The first is needed only if the input files are missing.

~~~sh
python3 -B ../inputs.py ../upstream
python3 -B verify.py
python3 -B verify.py --replay
python3 -B spot_profile.py
~~~

The verification commands also accept an alternative upstream directory with the option shown in the parent instructions. See [audit.txt](audit.txt) and [spot.txt](spot.txt) for the outputs.

### Arithmetic range

Here is a separate bound for the signed 64-bit arithmetic on the supplied data. The sum of absolute corner coefficients is at most $133\cdot10^6$ for the original table. For a postponed tile its correction is either minus the old height or its signed increment. By the triangle inequality four times the larger absolute value suffices for its contribution. The checker verifies a combined bound $1154\cdot10^6$ including the original table.

At subdivision factor $f\le16$ and $N\le65536$ each affine hinge argument has absolute value at most $2RfN$, with $R=3840$ for the original corners and $R=120$ for the corrections, since the latter and the pivot are in the same box. Put $W=3840\cdot133\cdot10^6+120\cdot1154\cdot10^6$. The affine stream entries, partial sums and evaluations before the final factor of ten are bounded by $2WfN$. Indeed an individual corner occurs at most once in any one difference-array entry or active prefix. The coefficients in each table sum to zero, so the positive corners contribute at most $WfN$. A negative corner used on the strength of the central sign can contribute positively only by a sign change. Between the center and an endpoint the argument changes by at most $3840f/2+N$, by changing the slope first and then the two pivot coordinates. Consequently the nonnegative upper envelope multiplied by ten is at most

$$
10\big(WfN+(3840f/2+N)\cdot1154\cdot10^6\big)<7\cdot10^{18}<2^{63}.
$$

The zero bin uses only the height bound, box width and mesh scale. Squared endpoint terms use a checked cap of $10^8$ before squaring and are accumulated in 128 bits. Full sums are checked below $2^{62}$ before conversion. The optional replay also enables the compiler's signed overflow checks.

## Further consequence

Conditional also on the transfer theorem in [A modular parabola inside a near-full ordered sweep](../../templates/anchors.md), the same stronger numerical benchmark $\lceil1.148119 n\rceil$ applies when keeping an independent random fraction $10^{-100}$ of any prescribed modular parabola in that theorem, with probability tending to one. Indeed the present line and risk margins meet its hypotheses and the site heights are at most $1.42(10.13989+1)/n<100/n$.
