# Reordering the last 2,101 groups

Research draft for checking, 29 December 2026.

**Bound on the square.** For either checkerboard color $e$, under the [same two external inputs](../README.md#dependencies-and-verification-status) as the parent ordered sweep,

$$
 \liminf_{n\to\infty}\frac{D(n,e)}n
 \ \ge\ C=\frac{2748813694986004713683}{2394183998592000000000}
 =1.1481213209187595\ldots .
$$

This implies at least $\lceil1.148121n\rceil$ sites of the prescribed color for every sufficiently large $n$, with no three on any line. The proof gives no explicit starting size. The gain over the [previous signed profile](../signed/README.md) is approximately $2.04\times10^{-6}$ per unit side. The [counting argument](count.md) gives at least $n^{0.108639 n}$ labeled placements of exactly $\lceil1.148121n\rceil$ points. At exactly $n$ points, reducing density near the lower left of the board increases the guaranteed count to $n^{0.402769 n}$.

## Change of order

Keep the original density, clock and 4,134 postponed tiles from the [parent construction](../README.md#construction). The data file [profile.dat](profile.dat) specifies **both a new order and new heights**. Use
$K=160$, $D=24$, $M=KD=3840$, $S=100000$ and $\gamma=73478515264/51957118025$.
A row $(i,j,b)$ represents the open tile of side $1/M$ at lower left corner
$((150D+i)/M,(150D+j)/M)$ and its transpose if distinct. Omit sites on the fine mesh lines. Process unlisted sites in their original clock order, followed by the groups in file order. Any internal order in each group works.

The listed tiles receive the signed density increment $b/S$. Among 2,101 groups, 489 have a negative increment. The increments run from $-0.26343$ to $0.41180$ and every listed tile finishes with density at least $0.01458$. Site mass is $\gamma/n$ times the final density. The checker sums the changes, including transposed tiles, to $40705691/S$. Each tile contains $n^2/(2M^2)+O_M(n)$ centers of either color. The total mass is therefore $Cn+O_M(1)$ where

$$
 C=\frac{\gamma}{2M^2 S}\big(24^2\cdot4156569442+40705691\big).
$$

We alternated two heuristic steps to find the profile. First, starting from the end of the order, select the group whose worst vertex has the largest estimated slack in the angular inequality. Remove that group and update estimates using first variations of the squared chord integrals. Second, holding the order fixed, assign changes by a linear program with variables for consecutive batches in time and small blocks in space. Rounded increments were then checked directly. No accuracy assumption on the search enters the proof.

## Verification

Every unlisted pivot sees a subset of its original predecessors with unchanged masses. The published original angular enclosure applies there. The [line calculation](../README.md#full-lines) needs only increments at most one in the box $[148,153]^2$ in $K$-cell units, and gives a limiting bound below $1.999$ on every line.

For a listed pivot, include its entire group and all preceding groups, taking later groups to be empty. This bounds predecessor masses from above since all final densities are nonnegative. The [signed-profile calculation](../signed/README.md#why-signed-changes-work) applies to any such order. The table gives the number of pivot groups tested at each resolution. Each score is divided by $N\cdot10^{12}$ for comparison with $J_*=26950559920549541/(8192\cdot10^{12})$.

| Score table | Groups tested | Bins per chart $N$ | Maximum subdivision factor |
|---|---:|---:|---:|
| [Coarse](coarse.txt) | 2,101 | 8,192 | 4 |
| [Fine](fine.txt) | 338 | 32,768 | 8 |

All groups pass, with further tests only on groups whose previous score exceeded $J_*$. The [angular transfer](../README.md#angular-criterion) bounds the earlier-pair sum by

$$
 \frac{3\gamma^2J_*}{2\pi^2}\log n+O_M(1)
$$

with leading coefficient below $1-3\cdot10^{-11}$. Theorem 2 of [Prellberg's ordered sweep argument](https://arxiv.org/abs/2612.12629) now gives the claim.

The [signed integer range argument](../signed/README.md#arithmetic-range) applies with $1177\cdot10^6$ in place of $1154\cdot10^6$ for the sum of absolute corner coefficients. With $W=3840\cdot133\cdot10^6+120\cdot1177\cdot10^6$, the endpoint bound $10(WfN+(3840f/2+N)\cdot1177\cdot10^6)$ is below $7\cdot10^{18}$ even at subdivision factor $f=16$ and $N=65536$.

## Reproduction

The same [enclosure program](../signed/refine.cpp) was used on this profile to compute every new record. The [checker](verify.py) verifies the upstream hashes and arithmetic, line estimates, mass, scores and run coverage. The spot check independently evaluates groups 1 and 190 with [Python integers](../spot.py), including one positive change and one negative change. The optional full replay enables signed-overflow checks and compares all scores and subdivision counts byte for byte. It does not recompute the original upstream geometric enclosure.

Run these commands here, omitting the first if the 33 pinned inputs are already present.

~~~sh
python3 -B ../inputs.py ../upstream
python3 -B verify.py --spot
python3 -B verify.py --replay
~~~

Both verification commands accept an alternate input directory via `--upstream PATH`. See [audit.txt](audit.txt) for the recorded output.
