# Why thinning an optimal profile can leave too many triples

Research draft for checking, 29 December 2026.

A natural idea for constructing a large no-three-in-line set on one checkerboard color is to start with fractional weights attaining the four-direction bound, reduce the weights, and then choose a good order for an ordered sweep. Here is an obstruction independent of that order. It also applies to mixtures of profiles and to weights much larger than $1/n$.

The conclusion concerns a sufficient condition for sampling. **It gives no upper bound for arbitrary legal sets.** In particular it leaves the proposed lower bound $\lfloor\alpha n\rfloor-1$ open.

## 1. Results

On one color of the $n$ by $n$ integer grid put nonnegative masses $m_i$. Define

$$
 M_n=\frac1n\sum_i m_i,\qquad
 T_n=\sum_{\{i,j,k\}\text{ distinct and collinear}}m_i m_j m_k .
$$

Write $\alpha=1.57682339687\ldots$ for the middle root of $401x^3-1744x^2+2240x-768$. Use a sequence with $M_n\to M>0$. The total triple test is

$$
 T_n\le (1+o(1))M_n n\log n. \tag{1}
$$

In any total order, charge a triple to its last site. Thus (1) is necessary if the sum of products of the masses of earlier pairs collinear with any positive site is at most $(1+o(1))\log n$ uniformly. This is the risk condition in [Prellberg's ordered sweep](https://arxiv.org/abs/2612.12629). The test includes arbitrary orders depending on residues, and does not require the masses to be balanced between residues.

Call masses **proportional to an optimal profile** if multiplying them by $\alpha/M_n$ gives mass at most $2+o(1)$ on every row, column and diagonal of slope $\pm1$, uniformly. This includes uniform thinning of any convex mixture of four-direction solutions of mass $(\alpha-o(1))n$ with uniform errors. Section 2 gives the weaker limiting conditions actually used.

**Theorem 1.** Suppose $0<\sigma\le1$ and $\max_i m_i\le n^{-\sigma+o(1)}$. If the masses are proportional to an optimal profile, then

$$
 \liminf \frac{T_n}{M_n n\log n}
 \ \ge\ \frac{81}{100}\,\sigma M^2. \tag{2}
$$

In particular (1) requires $M\le 10/(9\sqrt{\sigma})$. For site masses $O(1/n)$ the ceiling $10/9=1.1111\ldots$ is below the existing sweep construction at $1.148115\ldots$. Thus thinning or mixing optimal profiles in this way cannot even match that construction. At $M=\alpha$ with masses $n^{-1+o(1)}$ the ratio in (2) exceeds $2.01$.

The per-site risk condition is inherited by every pointwise smaller array with the same order. For example, in a sweep of mass at least $1.148115n$ with weights at most $n^{-1+o(1)}$, no subprofile accounting for $96.8$ percent or more of the mass can be proportional to an optimal profile, for all sufficiently large $n$. Otherwise, restricting to that subprofile and scaling down to mass $0.968(1.148115)n$ contradicts Theorem 1. This observation uses the per-site condition because (1) alone need not be hereditary.

**Theorem 2.** Suppose $M=\alpha$ and the four principal families have line masses at most $2+o(1)$, with no site mass hypothesis. If (1) holds, then for all sufficiently large $n$,

$$
 \sum_{i:\,m_i> n^{-0.497}} m_i> n/50000 .
$$

In particular $\sum_i m_i^2>n^{0.503}/50000$. The entropy of a site chosen proportionally to the masses is strictly below $1.864\log n$ for large $n$, as proved in Section 4. If the masses average $K$ equally weighted integral patterns with pairwise disjoint supports, this excludes $K\ge n^{0.497}$. This conclusion applies only if the resulting average must pass (1).

**Theorem 3.** A separate bound allows arbitrary redistribution within the two regions in Section 2, assuming only $o(n)$ mass outside every fixed neighborhood of their union, principal line masses at most $2+o(1)$ and the site mass bound of Theorem 1. Under (1) we have $M<1.18/\sqrt{\sigma}$.

The numerical constants use two small tables and rational verification. The projection calculation below starts directly from discrete lines. It needs no periodic reduction or assumption of an absolutely continuous spatial limit.

## 2. Geometry of the two regions

Use rotated coordinates at site $(x,y)$ given by

$$
 U=(x+y+1-n)/n,\qquad V=(x-y)/n,\qquad
 r=\max(|U|,|V|),\qquad s=\min(|U|,|V|).
$$

The board lies in $|U|+|V|\le1$. Let $\nu_n$ be the probability measure with weight $m_i/(M_n n)$ at each rotated site. Work along any subsequence with a weak limit $\nu$. For the geometry parameters, let $d\in(0.57609,0.57610)$ solve $d^3+12d^2+24d-18=0$ and put

$$
 \begin{aligned}
 A&=\alpha/2=1-(411-252d-34d^2)/1203,\\
 h&=(342-438d-40d^2)/1203,\qquad L=1-A+h,\\
 a&=A/2+h,\quad b=A/2-h,\quad e=A-h/2,\quad f=A+h/2,\\
 J_0&=[L,e]\cup[f,1].
 \end{aligned}
$$

The closed middle region $S_m$ and outer region $S_o$ are defined by

$$
 \begin{array}{ll}
 S_m:& b\le s\le r\le a,\quad r+s\in[e,f],\\
 S_o:& a\le r\le A,\quad 0\le s\le b,\quad r+s,r-s\in J_0.
 \end{array}
$$

The input for Theorems 1 and 2 is the limiting-distribution lemma in [Residue pairs on a near-optimal checkerboard, Sections 1–2](../concentration/residues.tex). It gives support on $S_m\cup S_o$ and, for continuous $u,v$,

$$
 \begin{aligned}
 \int [u(r)+u(s)]\,d\nu &=\frac{2}{A}\int_0^A u,\\
 \int [v(r+s)+{\bf1}_{S_o}v(r-s)]\,d\nu
    &=\frac{2}{A}\int_L^1 v. \tag{3}
 \end{aligned}
$$

Here is why the input applies to the present masses. After scaling to total mass $\alpha n$, divide by $1+o(1)$ if needed to ensure line capacities two. The price-slack argument in the cited proof is linear in site masses. Each pointwise excess contributes its mass times the excess, and each unused line slot contributes the price times the slack from two. The total is $o(n)$. The ensuing equality-set and marginal arguments require only nonnegativity and the four line capacities. The cited normalization has total mass $A/2$, so passing to probability multiplies by $2/A$. The two regions are disjoint because simultaneous membership would force $r=a,s=b$ and $r-s=2h<L$. The two diagonal incidences together fill $[0,A]$. The axial incidences above $L$ fill $[L,1]$, omitting precisely the small axial incidence $r-s$ of each middle site.

For Theorem 3 only support and **upper** bounds are needed. Both left sides of (3) are bounded above for nonnegative tests by the corresponding right sides with $2/A$ replaced by $4/M$. Indeed a single absolute coordinate on the chosen color has levels spaced by $2/n$ with two possible signs and capacity two per signed level. There are two coordinates in each sum. In the second sum retain only the indicated incidences. Endpoint masses vanish by the same level estimate.

## 3. A discrete projection inequality for diffuse masses

Here and below all logarithms are natural. Take a nonnegative function $H(t,w)$ on $[0,1]^2$ which is piecewise constant in $t$ on finitely many intervals and continuous piecewise linear in $w$ on each interval. Define

$$
 \begin{aligned}
 G&=\int_0^1\int_0^1 H(t,w)^{3/2}\,dw\,dt,\\
 P(r,s)&=\frac14\int_0^1\big[
 H(t,r+ts)+H(t,|r-ts|)+H(t,s+tr)+H(t,|s-tr|)\big]\,dt.
 \end{aligned} \tag{4}
$$

Assume $G>0$. In particular $P$ is continuous. For any fixed $0<\tau\le1$, allow removal of sites leaving masses $m_i'\le m_i$ with $\max m_i'\le n^{-\tau}$. Keep the **original** normalization $M_n n$ and write $\nu_n'$ for the resulting subprobability measure. Along the chosen subsequence let $Z$ be any positive lower bound for $\liminf\int P\,d\nu_n'$.

We claim

$$
 \liminf\frac{T_n}{M_n n\log n}\ \ge\
              \frac{4\tau M^2 Z^3}{\pi^2 G^2}. \tag{5}
$$

**Directions.** Take $B=\lfloor n^\tau\rfloor$. For $1\le j<k\le B$ coprime use the four normals $(k,\pm j)$ and $(j,\pm k)$ in the rotated plane. These are all distinct as unoriented directions. Set $t=j/k$. On a line normal to $(k,\pm j)$ use the signed offset $w=U\pm tV$, and interchange $U,V$ for the other sector. All offsets are in $[-1,1]$. On one color, $(U,V)$ belong to a translate of $(2/n)\mathbb Z^2$. The offset mesh therefore has spacing $2/(nk)$. Include all mesh offsets in the interval, padding by empty lines.

Let $B_\ell$ be the mass on line $\ell$ from the retained sites, and put $X_\ell=kB_\ell/(2M_n)$. Use the following sum as an integral, with normalization $C_n=\pi^2/(6\log B)$:

$$
 \langle F\rangle_n=C_n\sum_{k\le B}\frac1{k^2}
       \sum_{\substack{1\le j<k\\(j,k)=1}}
       \sum_{\text{four sectors}}\sum_\ell\frac{2}{nk}F_\ell .
$$

For a fixed interval $I\subseteq[0,1]$, the coprime count with $j/k\in I$ is $|I|\varphi(k)+O(d(k))$ by Möbius inversion, where $d(k)$ is the divisor count. Since $\sum d(k)/k^2<\infty$ and $\sum_{k\le B}\varphi(k)/k^2=(6/\pi^2)\log B+O(1)$, the normalized direction sum in each sector tends to uniform measure on $[0,1]$. The same convergence holds uniformly for tests of uniformly bounded variation, by the interval discrepancy bound.

Use $H_\ell=H(t,|w|)$. Riemann summation over offsets gives $\langle H^{3/2}\rangle_n\to8G$. The four sectors and the two signs of the offset account for the factor eight. Pairing $X$ with $H$ cancels the mesh factor and gives the integral against $\nu_n'$ of the normalized sum over directions. For any fixed location the four absolute offsets are exactly those in (4), in some order. The variation in $t$ is uniformly bounded in that location. Thus

$$
 \langle X H\rangle_n=4\int P\,d\nu_n'+o(1),\qquad
 \liminf\langle X^3\rangle_n\ge \frac{(4Z)^3}{(8G)^2}
        =\frac{Z^3}{G^2}
$$

by Hölder's inequality.

**Removing repetitions.** Write $Q=\sum_\ell B_\ell^3$ over all the lines and directions just used, with no weights in the sum. Directly,

$$
 \langle X^3\rangle_n=\frac{\pi^2 Q}{24 M_n^3 n\log B}.
$$

In the expansion of each cube, terms with a repeated site contribute at most $3 B_\ell\sum_{i\in\ell}(m_i')^2\le3 n^{-\tau} B_\ell^2$. There are $O(B^2)$ directions and $\sum_\ell B_\ell=O(nB^2)$. Cauchy's inequality gives

$$
 Q\le6T_n+3n^{-\tau}\sqrt{Q\sum_\ell B_\ell}
     \le6T_n+O(\sqrt{nQ}).
$$

Distinct triples occur in at most one direction. Since $Q\gg n\log n$ by the projection lower bound, the error is $o(Q)$, even at the endpoint $B=\lfloor n^\tau\rfloor$. This proves (5).

## 4. Using the numerical inequalities

For each table the verifier checks a number $z_0$ and two continuous piecewise linear functions $u,v$ such that throughout $S_m\cup S_o$,

$$
 P(r,s)\ \ge\ z_0+u(r)+u(s)+v(r+s)+{\bf1}_{S_o}v(r-s). \tag{6}
$$

For the first table use (3). For the second, $u,v\le0$, and we only need the case $M\ge1.18$. The upper marginal bounds from Section 2 give a lower bound for the right side of (6) integrated against $\nu$. In each case set

$$
 Z=z_0+c\left(\int_0^A u+\int_L^1 v\right),
 \qquad
 c=\begin{cases}
  2/A&\text{first table},\\
  4/1.18&\text{second table}.
 \end{cases}
$$

The exact checks show $Z>0$ and give these strict bounds:

| Data | Condition | $\pi G/(2Z^{3/2})$ |
|---|---|---:|
| [full.dat](full.dat) | Optimal profile | $<10/9$ |
| [cap.dat](cap.dat) | Support and capacities, $M\ge1.18$ | $<1.18$ |

For Theorems 1 and 3 take the full masses in (5) with any $\tau<\sigma$, then let $\tau\uparrow\sigma$. Weak convergence suffices by continuity of $P$. The argument applies on every weakly convergent subsequence. This proves both theorems.

For Theorem 2 take $\tau=0.497$ and remove the sites above the cutoff. If these sites have total mass at most $n/50000$ on a subsequence, the new lower bound on the integral of $P$ is $Z-20/(50000\alpha)$, since the first test is bounded by 20 everywhere. Substituting it into (5) gives strictly more than one, as checked by the script. This contradicts (1).

### An entropy bound without a pointwise cutoff

Let $\pi_i=m_i/(M_n n)$ and $\gamma_i=\min(1,\max(0,\log(1/m_i)/\log n))$ at each positive site. Put

$$
 W_n(y)=\sum_{\gamma_i\ge y}\pi_i P(r_i,s_i).
$$

For the first test, with no hypothesis on $\max m_i$, the same argument gives the stronger scale-sensitive inequality

$$
 \frac{T_n}{M_n n\log n}
 \ \ge\ \frac{4M_n^2}{\pi^2G^2}\int_0^1 W_n(y)^3\,dy-o(1). \tag{9}
$$

To see this, fix a positive integer $D$. For $j=1,\ldots,D$ use the direction heights $n^{(j-1)/D}<k\le n^{j/D}$ only, retaining the sites with $m_i\le n^{-j/D}$ in this band. The direction normalization now uses $(\log n)/D$ in place of $\log B$. Coprime counts apply by subtraction, and the repetition estimate uses the upper endpoint of the band. Passing to a subsequence on which the finitely many $W_n(j/D)$ converge, the contribution to the lower bound is as in (5) with $\tau$ replaced by $1/D$ and $Z$ by the limiting $W_n(j/D)$. For a zero limit use the trivial bound zero. Disjoint bands count no triple twice. Summing and taking $D$ arbitrarily large proves (9), since $W_n^3$ is nonincreasing and at most $20^3$, with right Riemann sum error at most $20^3/D$.

Now assume the hypotheses of Theorem 2. Jensen's inequality, (1) and (9) give

$$
 \limsup_n \sum_i\pi_i\gamma_i P(r_i,s_i)
 \le \left(\frac{\pi^2G^2}{4\alpha^2}\right)^{1/3}<0.792Z.
$$

Here $Z$ uses the first table. The verifier also checks $Z>1.97$ and $P\le3$ throughout $S_m\cup S_o$. Thus $\sum_i\pi_i(P(r_i,s_i)-3)_+=o(1)$ by continuity and support. Subtract the preceding display from the lower bound $Z$ on the limiting mean of $P$. It follows that

$$
 \liminf_n\sum_i\pi_i(1-\gamma_i)\ge \frac{(1-0.792)Z}{3}>0.136.
$$

The entropy $\mathcal H_n=\sum_{i:\pi_i>0}\pi_i\log(1/\pi_i)$ equals $\log(M_n n)+\sum_i\pi_i\log(1/m_i)$. Truncating the second logarithm to $[0,\log n]$ can reduce its mean by at most $1/(\mathrm e M_n)$, since $x\log(1/(nx))\le1/(\mathrm e n)$ and there are at most $n^2$ sites. Therefore

$$
                 \limsup_n\frac{\mathcal H_n}{\log n}<1.864.
$$

For example, consider a mixture of equal-size integral patterns with disjoint supports. Sampling a site with probabilities $\pi_i$ is equivalent to choosing a pattern according to the mixture weights, then a uniform site in it. The site determines its pattern. Subtracting the logarithm of the pattern size shows that the entropy of the mixture weights has limsup after division by $\log n$ strictly below $0.864$ under these same hypotheses.

## 5. Verifying the spatial inequality

The tables are independent witnesses. Their discovery used numerical optimization, which is not an input to verification. The header gives $K,H_0,J$ and $10^4 z_0$. The next $K$ rows give the ordinates of $H$ on the $H_0+1$ equally spaced knots in $w$ for consecutive equal intervals of $t$. The final two rows give the ordinates of $u,v$ on $J+1$ equally spaced knots. All ordinates are integers in units of $10^{-4}$. Extend the angular test evenly in the offset and constantly beyond either endpoint. Extend $u,v$ constantly past their endpoints.

Use squares of side $1/N$ with $N=J$ initially and double $N$ on subdivision. Only squares possibly meeting the relevant support are retained. The test widens the algebraic endpoints outwards in units of $10^{-6}$. The square with lower corner $(i/N,j/N)$ is divided by both diagonals into four triangles. On each, every term involving $u,v$ in (6) is affine. Indeed each linear form $r,s,r+s,r-s$ meets a knot only on a grid edge or a diagonal of that square. Thus those terms need no interpolation allowance. The five vertices are the four corners and the center.

### Exact angular integration

Let $H_k(w)$ be the even test on the $k$th angular interval $[t_k,t_{k+1}]$, $t_k=k/K$, for $0\le k<K$. Write $F_k(x)=\int_0^x H_k(y)\,dy$. Put

$$
 I(r,s)=\frac14\int_0^1\left(H(t,r+ts)+H(t,r-ts)\right)dt,
 \qquad P(r,s)=I(r,s)+I(s,r).
$$

For $s>0$,

$$
 4sI(r,s)=\sum_{k=0}^{K-1}\left[
 F_k(r+t_{k+1}s)-F_k(r+t_ks)+F_k(r-t_ks)-F_k(r-t_{k+1}s)
 \right]. \tag{7}
$$

At $s=0$ use the original integral. For an integer argument ratio $x/d$, the routine named **primitive** computes $2H_0d^2\,10^4 F_k(x/d)$ by summing whole trapezoids and the final linear piece. With denominator $d=KN$ and integer $sN$, dividing the combined numerator by $8H_0 K^2N(sN)$ in (7) gives $10^4 I$. The verifier rounds both parts down and the sum of the subtracted spline terms up.

### A bound inside each triangle

Let $L_k$ be the Lipschitz bound for $H_k$ and let $\bar L$ be their average. Let $D_k$ bound the Lipschitz constant of $H_{k-1}-H_k$ for $1\le k\le K$, setting $H_K=0$. All are obtained directly from the slopes. For every triangle of a retained square we bound the shortfall of $I(r,s)$ from the affine interpolation of its vertex values by

$$
 \frac1N\min\left(\bar L,\ \frac{\bar L+\sum_k D_k}{4j}\right), \tag{8}
$$

using only the first entry at $j=0$. For $I(s,r)$ interchange $i,j$.

First, the oscillation of $I$ across the whole square is at most $\bar L/N$ by its integral formula. For the other bound, telescope (7) into terms

$$
 (F_{k-1}-F_k)(r+t_ks)-(F_{k-1}-F_k)(r-t_ks),
 \qquad 1\le k\le K,
$$

with $F_K=0$. Each primitive difference has derivative of Lipschitz constant at most $D_k$. With a random vertex drawn using the barycentric weights of an interior point, either linear argument has range at most $2/N$ and variance at most $1/N^2$. The absolute interpolation error for each primitive difference is at most $D_k/(2N^2)$ by Taylor's inequality about the mean. Summing the two signs and all $k$ bounds the interpolation error for $4sI$ by $\sum D_k/N^2$.

There is also a covariance when replacing the vertex mean of $sI$ by $s$ times the vertex mean of $I$. Its magnitude is at most $\bar L/(4N^2)$ by the two ranges. Dividing by $s\ge j/N$ gives (8). This verifies a continuous inequality, including triangles meeting support boundaries. For the upper check $P\le3$ on the first table the same error bounds apply with the opposite sign. Add two rounding units to the sum of the two rounded-down vertex values of $I$, take the maximum over the five vertices and add the two interpolation allowances.

## 6. Reproduction

Run the following commands in this directory.

~~~sh
g++ -O3 -std=c++17 check.cpp -o check
python3 -B verify.py
~~~

[check.cpp](check.cpp) uses signed 128-bit integers for the scaled primitives. The integer inputs have $K\le24$, $H_0=112$, $J=56$, ordinate magnitudes at most 200,000 and evaluation denominators $N\le2\cdot56\cdot2048$. The primitive arguments have denominator at most $24N$, and absolute numerator at most twice that. The scaled primitives and their sums have magnitude below $10^{25}$. All other integer calculations fit in signed 64 bits.

[verify.py](verify.py) checks the parameter enclosures and the scalar inequalities using rational arithmetic. The integral of a linear interpolant between nonnegative heights $x<y$ to power $3/2$ is $2(y^{5/2}-x^{5/2})/(5(y-x))$. For equal heights use $x^{3/2}$. The script encloses the square roots by integer square roots and uses $\pi<355/113$ via Machin's identity. It integrates the two price splines at rational approximations differing from $A,L$ by at most $10^{-10}$ each. Subtracting $10^{-7}$ covers both resulting errors since both splines are bounded by 20. The [recorded output](result.txt) shows 281,556 spatial boxes tested for the first table and 302,342 for the second. Printed decimals serve only as diagnostics.
