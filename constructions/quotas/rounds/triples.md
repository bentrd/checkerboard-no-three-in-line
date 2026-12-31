# Testing individual triples and bounding every common step divisor

This note extends [rounds.md](rounds.md) and [extensions.md](extensions.md), using their notation and references. The angular input is the quoted bound from [5]. The common gap divisor below is bounded by an absolute constant, in place of the growing bound $(\log n)^2$ of the cited height construction.

## A concrete consequence

On either prescribed color of the $n$ by $n$ square, for sufficiently large $n$, there exists a set of size at least
$$
                      \alpha n-O(n^{19/20})
$$
with no four collinear and no three on any of the four basic directions. **Every** collinear triple in it, measured in ordinary primitive lattice steps with successive positive gaps $a,b$, satisfies
$$
                  \gcd(a,b)\le 4 .
$$
Thus the restriction to any one residue pair modulo any integer $q\ge5$ has no collinear triple, simultaneously for all such $q$. The same size bound permits testing any $n^{o(1)}$ directions, or even testing all heights through $n^{1/10000}$ and from $n^{1-1/10000}$ onward, and requiring both gaps and $(a+b)/\gcd(a,b)$ to exceed $n^{1/10000}$.

These placements still allow triples. The conditions concern actual integer sites, not modular collinearity of their images.

## 1. The probability argument for individual triple tests

In the two preceding notes replace the tested lines by any fixed-in-advance set of forbidden collinear triples, including all triples on the basic lines. Require at most three sites on every line in addition to those prohibitions. In the pair sum at $v$ count $\{i,j\}$ exactly when $\{v,i,j\}$ is forbidden. Under the same bounds, including the block reserves in the ordered version, all conclusions about the resulting distribution hold.

Include every triple on short lines, at a constant cost in each pair sum. On a long line, make $a_{vi}$ equal to one if either

* there are at least two previous selected sites on it distinct from $v,i$, or
* there is an earlier selected $j$ distinct from $v,i$ with $\{v,i,j\}$ forbidden.

Otherwise use zero. Use this same monotone indicator as $A_{vi}$ on long lines. The indicator remains symmetric in $v,i$ because the forbidden triples are unordered and witnesses exclude both endpoints. The sites of a forbidden triple cannot all be selected, since the second selection on that triple kills the multiplier of the third. The third selection on any long line kills all pending sites there.

The following changes verify the estimates when different sites on a long line have different killing rules.

**Omitting a long line.** The short lines and their factors do not change. On a long line $L$ use a separate multiplier $U_v$ for each site of $L$, starting at one, updated by (2) except that slots in $L$ other than the site's own slots give no update. Keep the own-site update. For a live component on $L$, $U_v$ continues even if a slot on $L$ killed $W_v$. It is a martingale until the line or process or its active block period freezes. A positive $U_v$ implies $v$ has not been selected. Set
$$
          \Delta S_L=z_iU_i \qquad(i\in L),
$$
using the slot mass and pre-slot omitted multiplier. Use the same assignment of increments to components in the ordered version. This still moves a term of $Y_L$ into $S_L$ before the omitted multiplier update, exactly as required in the proof. Long lines only use the upper bound on $M_L$.

Even without a common $F_L$, the estimate on $U_v$ needed for a nonbasic line holds directly. Its product omits some of the long updates and hence its long-factor growth is at most $\exp((1+2\beta)I_v)$. The short factors and the own-slot contributions are bounded as before. Thus $U_v=O(n^r s^{-4})$ or $O(n^r)$ at a future site with a reserved later block, just as needed for (8). No division by a dead factor is used.

To check (7), write $P=\sum_{i\in L}p_i$ over previous slots. Up to the next slot on the line, $W_i\le U_i\exp(2P)$ by bounding every omitted multiplier by $\exp(2p_j)$. Consequently
$$
           p_i\le e^{2P}\Delta S_L,\qquad
           e^{-2(P+p_i)}\ge e^{-2P}-2\Delta S_L .
$$
This gives $e^{-2P}\ge1-2S_L$. On long lines $A_L\le 2C/H_0<1/5$, so $S_L<1/3$ by the monitor, including a possible overshoot $O(n^{-1+r+3d})$ from one slot. This yields $P=O(S_L)=O(1/h+n^{-\theta})$, as required. At long-line saturation all remaining probabilities there are zero.

**Witness counts and moments.** A positive long-line indicator still requires at least one earlier witness, so (1), (4) and the two product estimates still apply. In the large-height part of (5), include $X_j p_i$ whenever $\{v,i,j\}$ is forbidden and also $X_j X_l p_i$ on **every** long line for the cap of three. Again take distinct physical sites and ordered slots. The deterministic pair cost is now the stated forbidden-triple sum. The cube error stays $O(1/H)$. In bounding excluded terms replace the factor three for a trial on a line by six, counting up to three single witnesses and three pairs. This only changes a constant. Smaller heights still use a single witness. All other estimates, including the counter potential for (9), follow unchanged. This proves the claimed extension.

## 2. Arithmetic on a line

Let $h$ be ordinary height and put $s=1$ for both primitive entries odd, $s=2$ for opposite parity. (Here $s$ denotes the parity spacing, not the round parameter.) Relative to a pivot $p$ on the prescribed color, number the sites of that color on the line by integer offsets $t$ in units of $s$ primitive steps. If $i,j$ have distinct nonzero offsets $t_i,t_j$, the gcd of the ordinary successive gaps of the triple is
$$
                     s\gcd(|t_i|,|t_j|).
$$
Indeed taking differences or changing signs does not change the gcd of the two offsets.

Use the fixed polygonal, piecewise affine density prefixes of Section 3 of extensions.md, with masses $O(1/n)$. Write $A$ for the mass of one such prefix on our line, including the pivot if present. For every integer $m\ge1$ the mass at offsets divisible by $m$ is $A/m+O(1/n)$, uniformly. In fact summation along this progression has the same integral main term divided by $m$ and the same bounded variation error, independent of the spacing. Omitting offset zero costs $O(1/n)$. Hence the mass of unordered pairs of distinct nonzero offsets both divisible by $m$ is
$$
         C_m=\frac{A^2}{2m^2}
                   +O\left(\frac1{nhm}+\frac1{n^2}\right).
$$
The diagonal terms removed are bounded by the maximum site mass times the progression mass. For a fixed $k\ge1$, the weight of pairs of offset gcd exactly $k$ equals
$$
  \sum_{l\le n/(hk)} \mu(l) C_{kl}
    =\frac{A^2}{2k^2\zeta(2)}
           +O_k\left(\frac{1+\log(n/h)}{nh}\right).
$$
Here $\mu$ denotes the Möbius function. The tail of the main series is $O_k(1/(nh))$ by $A=O(1/h)$, even when the sum is empty. The error over all heights and all directions at a pivot is $O_k(1)$, since each height contributes $O(h)$ lines and $\sum_{h\le n}(1+\log(n/h))=O(n)$.

Fix an integer $D\ge2$ and put
$$
             p_j=1-\frac{6}{\pi^2}\sum_{k=1}^j k^{-2},
       \qquad P_D=\frac{2 p_D+p_{\lfloor D/2\rfloor}}{3}.
$$
The cost of forbidding ordinary gap gcd greater than $D$ is therefore a factor $p_{\lfloor D/s\rfloor}$ times the full squared-mass bound $A^2/2$, up to errors totaling $O_D(1)$. The two parity types in [4] contribute respectively $2/3$ and $1/3$ of the logarithmic coefficient, giving the factor $P_D$ on any logarithmic interval.

## 3. Combining tests

As in Section 3 of extensions.md, forbid all triples through heights $n^u$ and from heights $n^{1-v}$ onward, for fixed $u,v\ge0$ with $u+v<1$. In the middle range forbid triples whose ordinary gap gcd exceeds $D$. Take any fixed $d>0$ with
$$
      4.9995\left[P_D+(1-P_D)(u+v)\right]+3d<1 .                     \tag{11}
$$
This leaves a fixed angular margin. Indeed the full tests cost logarithmic length $(u+v)\log n+O(1)$ and the middle tests use the complementary logarithmic length times $P_D$. The extra first block in the octagon argument may be taken sufficiently small after fixing this margin. Thus condition (10) holds for the new pair sum. As before one can also test any extra line family with at most $n^{2u+o(1)}$ lines at each site by enlarging the lower cutoff by a factor $n^{o(1)}$.

At all remaining heights also forbid ordinary gaps at most $D n^v$. At a pivot on a line of height $h$ there are $O_D((n/h)n^v)$ offending pairs, since either one offset is small or the two offsets differ by at most $D n^v$. At weight $O(n^{-2})$ per pair, summing over $O(h)$ directions per height through $n^{1-v}$ gives only $O_D(1)$. Consequently both gaps and the reduced sum exceed $n^v$ in every remaining triple. The distribution resulting from Section 1 has the scaled site probabilities from the angular construction and hence a realization of size $\alpha n-O(n^{1-d})$ or larger.

For $D=4$ the expression is $P_4=1-(2(1+1/4+1/9+1/16)+1+1/4)\cdot 2/\pi^2<0.16973$ using $\pi<3.141593$. Taking $u=v=1/10000$ and $d=1/20$ in (11) gives an upper bound
$$
            4.9995(0.16973+0.83027/5000)+0.15<0.9995.
$$
This proves the concrete consequence, subject to the geometric input. It leaves all untested triples of small common divisor as possible obstructions.
