# A modular parabola inside a near-full ordered sweep

Research draft. This result is structural. The tiny numerical improvement in the corollary spends pre-existing slack. A tiny uniform scaling of the previous construction already gives a larger numerical improvement without modular structure.

## Transfer theorem

On sites of one prescribed color of the n by n board, suppose we have nonnegative weights $x_v\le C/n$, total order on the positive support, line masses at most $2-\sigma$ and
$$
R_v(x)=\sum_{j<i<v,\ i,j,v\ \text{collinear}} x_i x_j\le (1-\sigma)\log n.
$$
Here $1\le C\le 100$, $\sigma=10^{-11}$. Let $\theta=10^{-100}$. Prescribe any prime $n\le p<2n$ and **any** modular parabola $y=ax^2+bx+c\bmod p$ with $a\ne0$. Let S consist of its sites on the prescribed color, and let A be obtained by keeping each element of S independently with probability $\theta$. Then with probability tending to one there is a set T on the original support off that parabola such that
$$
|A|\ge\theta n/10,\qquad |T|\ge\sum x_v-\theta n/100,\qquad A\cup T\text{ is legal}.
$$
The word legal requires no three on any Euclidean line. Bounds are uniform in the parabola, prime and input sweep. The numerical constants are solely for transparent comparisons. Fixed larger C and smaller positive slack can be accommodated by shrinking $\theta$ and the auxiliary exponents and increasing the fixed short-line cutoff as needed.

For the data of *Postponing small squares*, the hypotheses hold for large n, conditional on its original angular enclosure. In particular its bound on $\max\rho/8$, its extra height at most one and $\gamma<1.42$ give the mass bound here. Its original mass is $cn+O(1)$ with
$$
c=\frac{1374400022148920151847}{1197091999296000000000}.
$$
Thus the conclusion gives at least $(c+5\cdot10^{-102})n$ with at least $10^{-101}n$ on a modular parabola. The structure is the point. In particular one could instead start from that data scaled up by $1+10^{-12}$, since the cited earlier-pair bound is $(1-2\cdot10^{-11})\log n$ and the line bound is strictly below 1.999 for large n.

## A template with few costly pivots

Write $h(L)$ for the maximum absolute coordinate of a primitive direction of L, and abbreviate $h(v,i)=h(L_{vi})$. A line has at most $2n/h$ sites and there are at most $8h$ directions per height. In all line estimates consider lines determined by at least two board sites. Use all sites except where support or color is specified.

The set S is legal by restriction to a line over the field, since grid sites have distinct reductions and the line has nonzero reduced direction. It has at most n sites, and
$$
 |S|=\frac{n^2+O(1)}{2p}+O(\sqrt p\log^2p)\ge n/5
$$
for large n. Indeed count the two matching pairs of parity classes of the prescribed color. Each coordinate class is an arithmetic progression of step two, so its normalized Fourier coefficients over the prime field have $\ell^1$ norm $O(\log p)$ by the geometric series bound (permute frequencies by two). In the sum of the two indicator functions' product along the parabola the zero-frequency pair gives the product of class sizes divided by p. Every other complete sum is zero or has modulus $\sqrt p$ by the quadratic Gauss sum identity. The latter follows by squaring the absolute value and grouping by the difference of the arguments: every nonzero difference gives a nonconstant linear phase.

S also has distinct ordered differences between unequal sites. Indeed the horizontal difference is nonzero modulo p, and after fixing that difference the vertical difference is affine with nonzero slope in the starting abscissa. This lets us obtain bounds on the whole board with no randomness in the curve.

Set
$$
 B_z=\sum_{i\in S\setminus\{z\}}1/h(z,i),\qquad
 E_z=\#\{\{i,j\}\subset S\setminus\{z\}: z,i,j\ {\rm collinear}\}.
$$
Write $g(u)=1/h(0,u)$ on the nonzero integer displacements in $[-n+1,n-1]^2$, zero elsewhere. The direction count gives $\sum g\le32 n\log n$ for large n, counting both signs of each direction. Thus
$$
 \sum_{z\in S} B_z\le32 n\log n,\qquad
 \sum_{z\text{ on board}} E_z\le32 n^2\log n,\qquad
 \sum_{z\text{ on board}} B_z^2\le1100 n^2\log^2 n .
$$
For the first bound use distinct differences, and for the second count at most $2n/h(i,j)$ pivots on the joining line of each unordered pair. For the third, expand the square and sum over all integer z. The diagonal contributes $|S|\sum g^2$, at most $n\sum g$. Each off-diagonal difference contributes its nonnegative autocorrelation at most once, so their total is at most $(\sum g)^2$.

From the original support remove **all** sites of the parabola, then remove z with
$$
B_z>\theta^{-3/4}\log n\quad\text{or}\quad E_z>\theta^{-3/2}\log n.
$$
Lost mass is at most $C+1200C\theta^{3/2}n$, by the preceding bounds, and hence at most $\theta n/1000$ for large n. Further deterministic deletions of $o(n)$ mass will be made below. We discard no candidate from S.

## Directions at a site of the parabola

For each $z\in S$ and dyadic $1\le H\le n$ the number of partners $b'\in S\setminus\{z\}$ with $H\le h(z,b')<2H$ is
$$
 O\big(\min(H^2,\sqrt{nH})\big). \tag{A}
$$
The first bound follows from legality and the direction count. For the second, write $b'=z+t(u,v)$ in a primitive direction with $u>0$, using that S is a graph, so $1\le u<2H$, $|v|<2H$ and $0<|t|\le n/H$. Substituting in the parabola and cancelling t gives
$$
 v\equiv (2az_x+b)u+a u^2 t\pmod p.
$$
Fix u and let k count its distinct solutions $(t,v)$ coming from these partners. The box for these solutions has area at most $8n$. Partition it into a fixed number of subboxes each of area less than $p/2$. In any subbox all solutions are collinear over the integers: the determinant from three points is divisible by p and has absolute size less than p by that area bound. If k exceeds a fixed constant, some subbox contains $\gg k$ points, so two consecutive points there have nonzero difference $(s,r)$ with
$$
 |s|=O(n/(Hk)),\qquad |r|=O(H/k),\qquad r\equiv a u^2 s \pmod p .
$$
Indeed consecutive spacings on the common line scale both coordinates in the same proportion. Enlarge the fixed threshold on k to make both upper bounds less than p. Then neither difference coordinate is zero modulo p, as $0<u<p$ for a realized direction. Consequently there are $O(n/K^2)$ possible u with $k\ge K$ for K above this threshold, by counting $(s,r)$ and taking at most two square roots per ratio. There are also $O(H)$ possible u. Summing the smaller bound over positive K, splitting at a constant multiple of $\sqrt{n/H}$, gives $O(\sqrt{nH})$. This proves (A). Summing (A) divided by H and splitting at $n^{1/3}$ gives $B_z=O(n^{1/3})$ uniformly on S.

## Incidences of the template

Fix $H_0=10^{20}$. Say short for heights at most $H_0$. For every z in the surviving support or S write $U_z$ for the supported sites $i\ne z$ such that $L_{zi}$ is short or contains some member of $S\setminus\{z\}$. We use the following bounds:
$$
\begin{aligned}
 |U_z|&\le n^{1+o(1)} &&(z\text{ supported}),\\
 |U_z|&\le n^{4/3+o(1)} &&(z\in S),\qquad \sum_{a\in S}|U_a|\le n^{2+o(1)},\\
 |L\cap U_z|&\le n^{o(1)}\sqrt{n/h(L)} && (z\notin L),\\
 |(U_z\cap U_w)\setminus L_{zw}|&\le n^{0.975+o(1)} &&(z\ne w,\ w\text{ supported}).
\end{aligned} \tag{1}
$$
All implicit constants may depend on the fixed parameters. For the size bounds sum $2n/h$ on the contributing rays, using the B bounds.

For the line intersection, the finitely many short rays cost $O(1)$. Otherwise take $i\in L$ and $b\in S\setminus\{z\}$ on $L_{zi}$. Write $b-z=(r/s)(i-z)$ in lowest terms with $s>0$. Then s divides both coordinates of $i-z$ and hence the fixed nonzero integer $\det(i-z,d_L)$ for a primitive direction $d_L$ of L. Its size is at most $2n^2$, hence there are $n^{o(1)}$ choices by the ordinary divisor bound. Group by $R\le\|i-z\|_\infty<2R$ dyadically. For each s, $|r|\le ns/R$ and each fixed ratio allows at most two choices by intersecting the homothetic image of L with S. Conversely $i\equiv z\bmod s$ restricts the integer parameter on L to a single residue by primitivity, giving $O(1+R/(s h(L)))$ choices. Taking the smaller bound proves the line intersection claim.

For the final bound first count via rays L from w of height at most $n^{0.95}$, omitting $L_{zw}$. Each contributes at most $n^{-0.025+o(1)}(n/h(L))$ by the line intersection claim. The sum of $n/h$ over these rays is $n^{1+o(1)}$ by B and the finite short family. If z is supported, do the same at z. If $z\in S$ instead, count its rays up to height $n^{0.65}$. By (A) there are $O(n^{0.825})$ such rays including the fixed short family. Each intersects the remaining high rays of w in at most $O(n^{0.1})$ eligible sites, as follows.

On any remaining ray from w, $i=w+\mu(b'-w)$ for $b'\in S$ and a nonzero rational $\mu$ with numerator and denominator of absolute size at most $n^{0.05}$ by primitivity. It is not one because the support avoids S. These facts hold also modulo p for large n. Thus i lies on one of $O(n^{0.1})$ modular parabolas homothetic to the original, each meeting a fixed line in at most two sites, proving the preceding estimate.

For both heights larger than their cutoffs, similarly $i=z+\lambda(b''-z)$ with absolute numerator and denominator at most $n^{0.35}$. There are $O(n^{0.8})$ pairs of scales. Modulo p the two homothetic parabolas are distinct. Their leading coefficients are $a/\lambda$ and $a/\mu$. For equal scales, their linear coefficients determine the x-coordinate of the center since $2a(1-\lambda)\ne0$, then the constant coefficients determine its y-coordinate. So at most two intersections are possible per pair. This proves (1).

A consequence for any distinct z,w in these sets is
$$
\sum_{i\in U_z\setminus L_{zw}}1/h(w,i)\le n^{5/6+o(1)}. \tag{2}
$$
For heights through $n^{2/3}$ use the line intersection bound of (1) on at most $8h$ rays per height, for a total $n^{o(1)}\sum_{h\le n^{2/3}}\sqrt{n/h}\le n^{5/6+o(1)}$. Above that cutoff use $|U_z|\le n^{4/3+o(1)}$.

Call a pair of support sites i,j exceptional if some $a\in S$ off $L_{ij}$ has $i,j\in U_a$. The number of incidences of exceptional pairs with support pivots v on their line is at most
$$
 \sum_{a\in S}\sum_{i\in U_a}2n
 \sum_{j\in U_a\setminus L_{ia}}1/h(i,j)\le n^{3.84+o(1)}
$$
by (2) and $\sum_{a\in S}|U_a|\le n^{2+o(1)}$. Remove pivots with more than $n^{1.9}$ incident exceptional pairs. This costs $o(n)$ mass. Retain all previously defined bounds and classifications when restricting to the new support.

## Random anchors and compensation

Pivots $v,w$ in estimates (4) through (9) are surviving ordinary sites. In the sweep track only lines meeting the surviving positive support, so each has residual capacity at least one.

Select each candidate $a\in S$ independently with probability $\theta$, indicator $X_a$, obtaining A. On a line L write $j_L=|S\cap L|$, $N_L=|A\cap L|$. Define the factors by the following rule.
$$
 F_L=\begin{cases}
 (2-N_L)/(2-j_L\theta)&L\ {\rm short},\\
 {\bf1}_{N_L<2}/(1-\theta^2)&L\ {\rm long},\ j_L=2,\\
 1&\text{otherwise}.
 \end{cases}
 \qquad y_i=x_i\prod_{L\ni i}F_L .
$$
Each factor has mean one, and factors at i are independent as $i\notin S$. Thus $\mathbb E y_i=x_i$, and y vanishes on lines already full. Short factors together are bounded by a fixed constant. The others inflate by at most $\exp(2\theta^2 E_i)$, so for $d=3\sqrt\theta$ and sufficiently large n,
$$
0\le y_i\le n^{-1+d}.
$$
Only $O(\log n)$ indicators influence any given $y_i$, since each long secant contributes two and there are finitely many short directions. Changing $X_a$ can influence only sites of $U_a$.

The following estimates hold simultaneously with probability tending to one. The concentration arguments all use the bounded differences inequality with absolute sensitivities $c_a$ independent of the actual draw, and the bound $\sum c_a^2\le(\max c_a)\sum c_a$.

* Total y-mass differs from the remaining x-mass by $o(n)$. Indeed the maximum sensitivity is $n^{1/3+d+o(1)}$ by (1), and their sum is at most $n^{1+d+o(1)}$ using the per-site influence count. Also $|A|\ge\theta n/10$ by the ordinary binomial estimate.
* For every line with $h\le n^{0.9}$,
$$
\left|\sum_{i\in L}y_i-F_L\sum_{i\in L}x_i\right|\le n^{-0.01}/h. \tag{3}
$$
Condition on all indicators on L. The conditional mean is as displayed. For the scaled sum multiplied by h, the maximum remaining sensitivity is $n^{d+o(1)}\sqrt{h/n}$ by (1), and their sum is $n^{d+o(1)}$. This gives the uniform bound including a union over all lines. At larger h the deterministic bound $2n^d/h$ suffices. Thus all line masses are at most $4C/h$ for $h\le n^{0.9}$, and at most $4C/h+n^{-0.8}$ in general. After removing zero sites, each applicable short line has y-mass at most $(2-N_L)-\sigma/3$ by its factor and original slack. Each long line has mass below $1/4$.
* For every pivot v,
$$
 R_v(y)\le(1-\sigma/2)\log n . \tag{4}
$$
Here and below use the original order restricted to the surviving sites. Put $\xi=10^{-20}$. Heights through $n^\xi$ cost at most $64 C^2(\xi\log n+1)$ by (3), below $(\sigma/100)\log n$ for large n. On larger heights the expectation for each nonexceptional pair is at most $(1-\theta)^{-1}x_i x_j$ because the only shared indicators can be on $L_{ij}$, and $\mathbb E F_L^2\le(1-\theta)^{-1}$. Exceptional pairs cost at most $n^{1.9}n^{-2+2d}=o(1)$ even deterministically. To concentrate the larger heights, changing $X_a$ has sensitivity at most a constant times
$$
 n^{-2+2d}\left(n^{2-2\xi}+2n\sum_{i\in U_a\setminus L_{av}}1/h(v,i)\right)
$$
by separating $L_{av}$ and counting possible partners. This is at most $n^{2d-2\xi+o(1)}$ by (2). Total sensitivities are $n^{2d+o(1)}$ by the per-site influence count and $O(n^2\log n)$ possible pairs through v. Hence deviations by 1 have superpolynomially small probability, proving (4).
* Anchor pressure on long lines through each pivot satisfies
$$
 P_v=\sum_{\substack{a\in S\\ h(v,a)>H_0}}X_a
      \sum_{i\in L_{va}\setminus\{v\}}y_i\le(\sigma/40)\log n . \tag{5}
$$
For heights above $n^\xi$ the expectation is at most $4C\theta B_v\le4C\theta^{1/4}\log n$, by conditioning on the indicators on each joining line. Changing $X_a$ has direct cost at most $2n^{d-\xi}$. The change via y is bounded by $2n^{-1+d}$ times the size of $U_a\cap U_v$ on the relevant rays. Off $L_{av}$ use (1), and on this line the cost is at most $4n^{d-\xi}$. Total sensitivities are at most $n^{d+o(1)}$ since each $i\in U_v$ occurs on one ray with at most two candidates, and has $O(\log n)$ influencers. Again deviations by 1 have superpolynomially small probability. For $H_0<h\le n^\xi$ apply (3), bounding the sum by the independent sum of $4CX_a/h(v,a)$ there. Its mean is at most $4C\theta^{1/4}\log n$. At $\lambda=1000/\sigma$ each coefficient times $\lambda$ is below one, so the exponential moment is at most $\exp(8\lambda C\theta^{1/4}\log n)$. The tail at $(\sigma/100)\log n$ is $O(n^{-9})$, sufficient simultaneously.

Fix A and y realizing these conclusions and discard all zero sites. It remains to justify the ordered sweep with these fixed anchors.

## The sweep with anchors fixed

We give details because the ordinary sweep criterion does not apply directly. In particular its site bound is violated and there can be linearly many occupied lines through a pivot. We follow the singleton arguments of *Prescribed line counts in an ordered sweep* and Prellberg's [ordered sweep](https://arxiv.org/abs/2612.12629), with different common-event estimates and a separate treatment of anchored singletons.

At an ordinary positive site v maintain a multiplier $W_v$, initially one. Freeze it as $Z_v$ at its own step, draw its indicator $Y_v$ with conditional probability $p_v=y_vZ_v$. For each later site w use $L=L_{vw}$ and let m count ordinary successes on L before v. The residual capacity is $k_L=2-N_L\ge1$. On a short line set $q_{wv}=1/(k_L-m)$ for $m<k_L$. On a long line set $q_{wv}=1$ for $m=k_L-1$. Otherwise use zero. Update
$$
 W_w\leftarrow W_w\frac{1-q_{wv}Y_v}{1-q_{wv}p_v}.
$$
Filling a line kills all later weights on it. Put $D_{vi}=1$ when $L_{vi}$ is short, anchored (contains A), or has a previous ordinary success before trial i, and zero otherwise.

Write $G_L$ for the running line multiplier generated by the updates on L, beginning at one. Use the running statistic $S_L=\sum_{i\in L}p_i/G_L(i)$ with pre-update denominator, stopping on saturation. Until saturation
$$
 G_L=(k_L-m)/(k_L-S_L)\quad (L\text{ short}),\qquad
 1-S_L\le1/G_L\le1\quad (L\text{ long}).
$$
Indeed the first identity is preserved by adding $Y_i$ to m and $p_i/G_L(i)$ to $S_L$. On a long line the reciprocal stays one until one slot remains, then decreases on failures by $p_i/G_L(i)$. Hence $G_L\ge 1/2$ before filling.

Put $\eta=\sigma/100$, $b=n^{-\eta/4}$, $e=n^{-\eta/100}$, $\beta=n^{-\eta}$. Stop immediately after the first step violating any of
$$
 S_L\le\sum_{i\in L}y_i+e,\quad
 I_v=\sum_{i<v}p_iD_{vi}\le(1-10\eta)\log n,\quad
 Q_{vw}=\sum_{\substack{i<v,w\\i\notin L_{vw}}}p_iD_{vi}D_{wi}\le b \quad(v\ne w),
$$
using processed trials only. Freeze all multipliers on stopping, set untried probabilities and indicators to zero. A last-step failure also counts. The bounds $W_v\le n^{1-2\eta}$ and $p_i\le\beta$ hold through the stopping step by induction. Given the multiplier bound, $d<\eta$ gives the probability bound. Conversely
$\log W_v\le (1+2\beta)I_v$ on positive multipliers, with overshoot of $I_v$ at most $\beta$. The same overshoot applies to Q. Line budgets overshoot by at most $2\beta$. The line identities and slack now imply, uniformly through stopping,
$$
 G_L\le K,\qquad
 \sum_{i\in L}p_i\le K(1/h(L)+e),\qquad
 \sum_{i\in L}p_i\le2(\sum_{i\in L}y_i+e+2\beta)\quad(L\text{ long}). \tag{6}
$$
K and all implicit constants may depend on the fixed parameters.

### Mixed products

For a fixed list of r distinct ordinary sites choose one factor at each site from
$$
 p_i/y_i,\quad Y_i/y_i,\quad p_i/(y_iG_L(i)).
$$
The last is set to zero for untried sites or after saturation, and omits the joining line L from consideration at that site. Then the product M has
$$
 \mathbb E M\le\exp\left(K'\left[r^2 b+
       \sum^*_{i<j}(1/h(i,j)+e)\right]\right), \tag{7}
$$
where the star excludes each pair for which either factor omits its joining line.

To see this, run each factor as $W_i$ until its trial, suppressing updates on any omitted line but setting it to zero on ordinary death, including death on that line. At its trial replace it by the specified quotient. On cancellation set untried factors to zero. Extra decreases may be ignored. On steps without a substitution the conditional joint multiplier has mean at most one if at most one varying factor is updated. With s updates, $s\ge2$, bounding all numerators by one costs at most $\exp(4p_i\binom{s}{2})$. Each affected pair pays only in Q or on its joining line when neither omits it. On a substitution step the substituted factor has the current factor as its conditional mean, or is zero. The other multipliers increase together by at most $\exp(2r\beta)$. There are at most r substitutions. All costs before exponentiation are predictable, so multiplying by the exponential of minus their running sum gives a supermartingale. Use (6) and the Q bounds to obtain (7).

For each line, take $k=\lceil n^{\eta/20}\rceil$, expand $S_L^k$ and bound repeated summands by $2\beta$, retaining only the first at each site. All first factors omit L, so (7) gives
$$
 \mathbb E S_L^k\le \exp(K'k^2 b)\left(\sum_{i\in L}y_i+2k\beta\right)^k .
$$
This follows by successively summing the deterministic charges for each next index, with at most k old indices. Markov at the budget gives $\exp(-\Omega(ke))$, since $k b+k\beta=o(e)$ and the masses are at most two.

### Common events and terminal estimates

We need $Q_{vw}\le b$ and also, for each v and $L\not\ni v$,
$$
 \sum_{i<v,\ i\in L}p_iD_{vi}\le b . \tag{8}
$$
The latter is only a terminal estimate, with no stopping test. For each of these estimates we prove failure probability $O(n^{-B})$ for arbitrary fixed B via a sufficiently high fixed moment.

In the expansion, bound $D_{vi}$ by the deterministic indicator of a short or anchored joining line plus the sum of $Y_j$ over earlier ordinary witnesses j on the line. In terms with both v,w the lists of witnesses for a trial i are disjoint, since i is off their joining line and each witness is strictly earlier than i. For a complete tuple retain the first occurrence of each site and use (7), costing its y-weight times one overall $O_k(1)$ factor. Later occurrences of a trial there cost $\beta$ each, later occurrences as witness cost one. These are valid pointwise bounds before applying (7) to the retained factors. Sum these deterministic charges successively.

Old trial indices cost $O_k(\beta)$ per next term, since each witness list has bounded total charge by the line masses and $O(k)$ old sites. For a new trial i, witness charge at v is bounded up to $O_k(1)$ by
$$
 f_v(i)=1/h(v,i)+n^{-0.8}
          +{\bf1}_{i\in U_v}+{\bf1}_{i\in \mathcal L_v},
$$
where $\mathcal L_v$ is the union of $O(k)$ lines through v and old indices other than v. This also covers any overlap with old trials. For (8) the sum of $f_v$ on L is $O(n^{0.5+o(1)})$ by (1), the single intersections with old-index lines, and the bound $\sum_{i\in L}1/h(v,i)=O(\sqrt n)$ by distinct directions split at $\sqrt n$. Multiplying by $\max y_i\le n^{-1+d}$ gives sufficient decay.

For Q we have
$$
 \sum_{i\notin L_{vw}} f_v(i) f_w(i)\le n^{0.975+o(1)} . \tag{9}
$$
Indeed products of the two U indicators use (1), and their products with the opposite reciprocal height use (2). The $O(k)$ extra lines on either side use the estimate for (8) since lines containing both v,w are excluded. Terms with $n^{-0.8}$ use $\sum f_v\le n^{1.2+o(1)}$ from (1) and the direction count. For the product of reciprocal heights split according to the smaller height, say $h=h(v,i)\le h(w,i)$. The $O(h)$ lines through v cancel $1/h$. On each, different sites have different directions from w, so summing $1/h(w,i)$ costs $O(\sqrt{n/h})$ and also $O(n/h^2)$ by the height restriction. Sum the first through $n^{1/3}$ and the second afterwards for $O(n^{2/3})$. This proves (9). With the site bound, the cost per term for both tests is $O_k(\beta+n^{-0.02})$. Taking the fixed moment sufficiently large and using Markov at b proves the assertions.

### Individual costs

Let $H=\log^{12}n$ and $J=\log^4 n$. Short lines cost $O(1)$ in $I_v$ by (6). Anchored long lines of height at most H cost at most $2P_v+o(1)$ by (6), since there are $O(H^2)$ directions and including the pivot's own y-mass on each adds only $O(H^2 n^{-1+d})=o(1)$. For unanchored long lines up to H use the upper bound
$$
 \sum_{L\ni v,\ H_0<h(L)\le H}
    K(1/h(L)+e)\sum_{j\in L,\ j<v}Y_j.
$$
This bound may include anchored lines unnecessarily, which is harmless. It follows by charging every affected trial to an earlier ordinary selection on its line. Each increment is bounded by a fixed constant. By (6), its sum of conditional means is bounded pathwise by $\sum K^2(1/h+e)^2=O(\log\log n)$ over these lines. For any fixed $\lambda>0$, bound $\exp(\lambda t)\le1+C_\lambda t$ on the increment range, then iterate after subtracting $C_\lambda$ times each conditional mean in the exponent. The tail at $\eta\log n$ is $\exp(-\lambda\eta\log n+O_\lambda(\log\log n))$, as small as needed.

Above H sum the following two kinds of terms.
* a singleton $p_i$ for each earlier trial i on an anchored line through v,
* a pair $Y_jp_i$ for $j<i<v$ on an unanchored line through v.

Their deterministic comparison sum, replacing each trial and witness by its y-weight, is at most $P_v+R_v(y)\le(1-47\eta)\log n$ by (4) and (5). A failure of the $I_v$ test outside the preceding tail forces actual total weight at least $(1-17\eta)\log n$, since $2P_v\le5\eta\log n$.

Choose $k=\lceil K_1\log n\rceil$ terms successively, excluding all terms with an endpoint on a line of height at most J through a previously used endpoint, thereby excluding repeated sites. After any number of choices there are $O(kJ^2)$ such forbidden lines. Each contains at most two successful witnesses, by legality, each contributing at most $O(1/H+e)$ on its joining line to v by (6). A forbidden line through v has no trials of the required height. On any other forbidden line trial cost is at most twice (8), since a successful witness implies $D_{vi}=1$ and there are at most two witnesses on the joining line. Anchored singletons also satisfy $D_{vi}=1$. Thus off the failure event of (8), the excluded total is $O(kJ^2(1/H+e+b))=o(1)$.

The sum over ordered separated k-tuples of their product weights therefore exceeds $((1-18\eta)\log n)^k$ on a failure under consideration. The deterministic list of all such tuples uses at most $2k$ distinct endpoints per tuple with all joining heights above J, including within pairs. By (7), its expected sum is at most
$$
 (1+o(1))((1-47\eta)\log n)^k
$$
since $k^2(b+1/J+e)=o(1)$. Choose the fixed $K_1$ sufficiently large. Markov and a union bound over polynomially many tests imply stopping probability $O(n^{-6})$.

Finally each frozen multiplier is a martingale from initial value one until trial or cancellation, by the singleton update. Thus $\mathbb E Y_v\ge y_v(1-n^{1-2\eta}\Pr(\text{stop}))$, subtracting the possible lost frozen value on untried sites. The legally selected T has expected size at least $\sum y_i-o(n)$, which proves the theorem by taking one realization. No conditioning on a future successful sweep was used.
