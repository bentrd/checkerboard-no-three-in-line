# Repeated trials and a power saving for near-saturated lines

Research draft for checking, 29 December 2026. Developed with OpenAI Codex. The compensated sweep follows Prellberg [1] and the companion quota proof [2]. The ingredients added here are repeated trials, a joint selection correction on lines close to capacity, an arithmetic estimate for simultaneous effects, and concentration of the unused mass in dyadic rounds. This is a proposed proof, not an independently reviewed result.

## The claim

Take all lines through two sites of the $n$ by $n$ integer square. Call the two axial and two diagonal directions basic. Use primitive step height $h$, the larger absolute entry of the primitive step. Designate an arbitrary deterministic family of *tested* lines including the basic lines. A placement must have at most two sites on every tested line, at most three on each other line.

Let $C,c>0$ be fixed and let $0<d<1/3$. Assign each site a mass $0\le x_i\le C/n$. Omit sites of zero mass. Suppose

* $\sum_{i\in L} x_i\le 2-c n^{-d}$ on every basic line and $\le 2-c$ on every other line.
* For every supported $v$,
$$
 R_v=\sum_{\substack{\{i,j\}\,:\,i,j,v\ {\rm distinct}\\
          \text{on a common tested line}}} x_i x_j
      \le r_0\log n,\qquad 0<r_0<1-3d .
$$

**Claim.** For sufficiently large $n$ there is a distribution on placements satisfying the two capacity conditions and having every site probability exactly $x_i$.

The pair sum uses the **whole** set because all sites are revisited at successive times. An ordered version and an application to rectangles are given in [extensions.md](extensions.md). An extension to individual triple tests is given in [triples.md](triples.md).

## Consequences on the checkerboard

Use the bounded density in [3] with each triangle contribution set to zero on its boundary. Assign mass $2(1-n^{-d})f(p_i)/n$ on the prescribed color at scaled cell centers and zero on the other color. As shown in [3,4], the mass sum is $(1-n^{-d})\alpha n+O(1)$ where $\alpha=1.5768233968\ldots$ is the middle root of $401t^3-1744t^2+2240t-768=0$. All basic lines have mass at most $2(1-n^{-d})+O(1/n)$, and all other lines have a fixed margin below two. Indeed the projection bounds hold at every offset by lower semicontinuity and the line sums have uniformly bounded interval errors by bounded variation.

For either color, given $\epsilon>0$, one can therefore take
$$
          \alpha n-O_\epsilon(n^{2/3+\epsilon})
$$
sites with no four collinear and no three on any of the four basic families or any further specified family of lines with at most $n^{o(1)}$ of them through each site. In particular every direction through any subpolynomial height can be tested. For the proof take $0<d<1/3$ with $1-d\le 2/3+\epsilon$. The mass of any line is $O(1/h)$ and there are $O(h)$ directions of height $h$. Testing $K$ lines at a site adds $O(1+\log(1+K))$ to its pair sum by splitting at $\sqrt{K+1}$. A realization at least as large as the expectation exists.

A concrete polynomial variant uses only the rough projection estimate in [3]. Take $u,v\ge 0$ with
$$
                        548(u+v)+3d<1 .
$$
For the same size $\alpha n-O(n^{1-d})$, test all heights up to $n^u$ and from $n^{1-v}$ onward, and any extra lines with at most $n^{2u+o(1)}$ through each site. Indeed, raise the lower range's endpoint to $n^{u+o(1)}$ to dominate the square root of the local list size. The extra lines outside these ranges then cost $O(1)$. The logarithmic length of the two ranges is at most $(u+v+o(1))\log n$. The four full projection integrals in [4] are each bounded by $15^2$ by [3] and the coefficient $(6/\pi^2)4\cdot 15^2$ is below $548$. Equivalently a normal of height $h$ has line mass at most $30/(s h)+O(1/n)$ where $s=1$ for both entries odd and $s=2$ otherwise. Squaring, halving and summing gives the stated bound by the parity-weighted primitive direction sum $3/\pi^2$ per chart from [4]. For instance choose $d=1/4,\ u=v=1/5000$.

These statements use the fixed bounded density as an external input. The constructions in [4,5] already attain the limiting coefficient with larger tested families. The new aim here is a **polynomial error** under simultaneous restrictions, also keeping every site marginal. The unrestricted conjecture remains open.

## A divisor estimate

In the rest of the proof all constants can depend on the fixed parameters. For distinct sites $v,i$ write $h_{vi}$ for the height of their joining line $L_{vi}$. Uniformly for a line $L$ not containing $v$, and for distinct $v,w$,
$$
 \sum_{i\in L}h_{vi}^{-1}\le n^{o(1)},\qquad
 \sum_{i\notin L_{vw}}(h_{vi}h_{wi})^{-1}\le n^{o(1)}.                 \tag{1}
$$
Sums are over board sites. To see the first assertion, write $i=i_0+ta$ on $L$, with $a$ primitive of height $H$. Then $g=\gcd(i-v)$, the gcd of the two coordinates, divides the fixed nonzero integer $\det(i_0-v,a)$ of size at most $2n^2$. There are $n^{o(1)}$ possible $g$ by the divisor bound. For fixed $g$, $t$ is in one residue class modulo $g$ by primitivity. Among $h_{vi}\le B$ the points are within distance $gB$ of $v$ in maximum norm. Thus there are at most $n^{o(1)}(1+2B/H)$ such points. Sum over dyadic height bins with weight $O(1/B)$. For the second assertion take $h_{vi}\le h_{wi}$ and use dyadic ranges $[A,2A)$ and $[B,2B)$ with $A\le B$. There are $O(A^2)$ possible lines through $v$. Each misses $w$ and contributes at most $n^{o(1)} O(B/A)$ choices of $i$ by the same count. Weight by $1/(AB)$, sum, and interchange $v,w$.

## The process

Choose fixed numbers
$$
 r_0<r<1-3d,\qquad 0<100\theta<1-r-3d .
$$
We may increase $r_0$ slightly before fixing $r$, and decrease $c$ to assume $0<c<1/2$. Fix a constant $H_0>10C+10$ and include all lines of height at most $H_0$ among the tested lines at $O(1)$ extra cost. Call these short. All other lines are long and have total mass at most $2C/h<1/2$.

Let $m=\lfloor d\log_2 n\rfloor$. For $a=0,\ldots,m$ put $s=2^{-a}$. In round $a$ visit every site in a fixed order, once. Its slot has mass $z_i=x_i s/2$ in rounds $a<m$ and $z_i=x_i s$ in round $m$. Thus the remaining mass of a physical site at the start of the round is $sx_i$. We use the same subscript for its slots when there is no ambiguity. Start each multiplier $W_i$ at one. At a slot of site $i$ select it with conditional probability $p_i=z_i W_i$ using pre-slot values. Denote the indicator by $X_i$. Update **all** multipliers by
$$
 W_v\leftarrow W_v\frac{1-a_{vi} X_i}{1-a_{vi} p_i}.
                                                               \tag{2}
$$
At $i=v$ use $a_{ii}=1$. Otherwise on $L=L_{vi}$ write $N$ for its previous number of selections.

* On a short line use $a_{vi}=1/(2-N)$ if $N<2$.
* On a long line use $a_{vi}=1$ when $N$ is one below its capacity (two if tested, three otherwise).
* In all other cases use zero.

The update at a success kills its own site, so the same physical site cannot be selected twice. Filling a line kills all its sites. Every prefix already respects the capacities. Stop on any failed monitor below, including in the last slot. After stopping freeze the multipliers and skip slots with $p_i=X_i=0$. The ordinary multipliers are martingales since there is just one Bernoulli trial per slot.

## Line statistics

For line $L$ of mass $A_L=\sum_{v\in L}x_v$, take $F_L$ initially one, the product of the **line** multipliers in (2) due to slots on $L$. For this product use the line coefficient even at the slot's own site. Let $S_L$ accumulate $p_i/F_L$ with the pre-slot factor, for slots on $L$. Before saturation,
$$
       F_L=(2-N)/(2-S_L)\ \text{on short lines},\qquad
       1-S_L\le1/F_L\le1\ \text{on long lines}.                      \tag{3}
$$
The identities follow by induction, with long lines unchanged until the first time one below capacity. All the bookkeeping on $L$ stops after the slot filling it.

For $v\in L$ use the omitted factor $U_v=W_v/F_L$ while $L$ is live. For a slot $i\notin L$ it updates by (2). In a slot $i\in L$ all these factors are unchanged except at $v=i$, where
$$
 U_i\leftarrow U_i (1-X_i)\frac{1-a p_i}{1-p_i},
$$
using the line coefficient $a$. Use this rule even at a filling success and then freeze statistics on $L$. This defines the factors without division at zero. They are nonnegative supermartingales.

Let $q_v$ be the remaining *deterministic* slot mass at $v$, including the current slot before it is tried. Track
$$
       Y_L=\sum_{v\in L}q_v U_v,\qquad
       M_L=S_L+Y_L,\qquad Z_L=\sum_{v\in L}x_v U_v .
$$
When a slot on $L$ is tried its contribution $z_i U_i$ moves from $Y_L$ to $S_L$ before updating $U_i$. Thus $M_L$ and $Z_L$ are supermartingales, initially $A_L$. Upon a line or process freeze all these statistics use the frozen remaining masses. Require on basic lines
$$
  M_L\le A_L+c n^{-d}/4,\qquad |Z_L-A_L|\le n^{-\theta} ,
$$
and on every other line require $M_L\le A_L+n^{-\theta}$. No $Z_L$ test is needed there.

## Witness and cost monitors

For distinct $v,i$ set $A_{vi}=1$ on short lines. On a long line set it to one when there is at least one previous selected witness if tested, or at least two if untested, on that line distinct from both $v,i$. Otherwise use zero. These indicators are monotone. Whenever the trial has positive probability and $W_v>0$, they dominate the actual coefficients. All indices in (4) and all pairs $v,w$ there may be restricted to the physical support. In (5) use supported $v$ only. Require
$$
 \#\{i\in L:A_{vi}=1\}\le n^\theta\quad(v\notin L),\qquad
 \#\{i\notin L_{vw}:A_{vi}A_{wi}=1\}\le n^{2\theta}
 \quad(v\ne w).                                                   \tag{4}
$$
Also require for every $v$ the cumulative sum over processed slots
$$
             I_v=\sum_{i\ne v:\ h_{vi}>H_0}p_i A_{vi}\le r\log n .   \tag{5}
$$
In (5) take indicators just before the respective slots. Check all monitors after every slot.

## Deterministic estimates up to and including the stopping slot

Write
$$
                       \beta=n^{-1+r+3d+\theta}\le n^{-99\theta}.
$$
We obtain $p_i\le\beta$ throughout. To justify the induction, assume earlier probabilities satisfy this. For a live basic line in round $s$ the denominator $2-S_L$ is at least a constant times $s$. Indeed before the last round $Y_L\ge s Z_L/2$, so
$$
      2-S_L\ge2-A_L-cn^{-d}/4+(s/2)(A_L-n^{-\theta}) .
$$
In the last round use $2-S_L\ge 3cn^{-d}/4$ and $s<2n^{-d}$. Consequently $1/2\le F_L\le O(1/s)$ on basic lines. Short nonbasic factors lie between $1/2$ and $O(1)$ and long factors between $1$ and $O(1)$ by (3). These bounds hold before each step and persist for live lines through a final step since $S_L$ increases by at most $2\beta$ there. For basic lines the relative increase in $S_L$ measured against $2-S_L$ is at most $p_i$ by (3), even if $2\beta$ exceeds the slack.

For a positive $W_v$, the product of short-line effects is bounded by the product of the corresponding $F_L$ since the extra own-site failures in these line products only increase them. There are four basic directions and constantly many other short ones. Own-site effects in (2) cost at most $\exp(O(\beta\log n))$. Long-line effects cost at most $\exp((1+2\beta)I_v)$. Therefore in round $s$,
$$
 W_v\le O(n^r s^{-4}),\qquad
 U_v\le O(n^r s^{-3})\quad\text{if }L\text{ is basic}.              \tag{6}
$$
Indeed in the latter case the factor on $L$ cancels. On a nonbasic line $U_v\le 2W_v$. This proves $p_i\le C s W_i/n\le\beta$ for large $n$ and justifies the induction. Bounds on the pre-slot values suffice for all step estimates.

We will use
$$
 \sum_{i\in L}p_i=
 \begin{cases}
 O(\log n),&L\text{ basic},\\
 O(1/h+n^{-\theta}),&L\text{ nonbasic},
 \end{cases}                                                     \tag{7}
$$
where sums include every slot tried. In the first case each $p_i\le 2\,\Delta S_L/(2-S_L)$ with the pre-slot denominator. Sum by integration using the lower bound just proved, also at a filling step. In the second use the bounded factor and the $S_L$ estimate. The overshoot in $S_L$ is at most $2\beta=o(n^{-\theta})$ on these lines. At a filling step or monitor failure these estimates allow the last increment. Finally the sum of $p_i A_{vi}$ over all slots with $i\ne v$, including short lines, is $O(\log n)$ by (5),(7). Each physical site's own slots cost $O(\beta\log n)$.

## Products of trials and selections

Choose distinct physical sites, one specified slot at each, with a factor $X_i/z_i$ or $p_i/z_i$ there. Write $k$ for the number of sites. Two estimates suffice.

1. For fixed $k$ and selection factors only, the expected product is $O_k(1)$ without any geometric restriction.
2. With $k=O(\log n)$, if every pair of sites has joining height greater than $J=(\log n)^4$, the expected product is at most $1+o(1)$, uniformly.

To prove this, run each factor as $W_i$, substituting its final value at the specified slot and freezing that factor. On cancellation set all future substitutions to zero. Once a product is zero it cannot contribute later. There are several predictable multiplicative costs.

At a slot at one of the $k$ physical sites, all other changing factors grow by at most $\exp(2k p_i)$, regardless of the outcome. The factor at the slot itself updates with mean its old value or is already frozen. These slots cost $\exp(O(k^2\beta\log n))$ in all.

At any other slot, if at most one varying factor is affected, conditional expectation does not increase. Otherwise for $l\ge 2$ affected factors bound the ratio by
$$
          (1-p_i)^{-l}\le\exp\left(4p_i\binom{l}{2}\right)
$$
and charge the pairs of affected factors. For a pair $v,w$ the total exponent charged off $L_{vw}$ is $O(n^{2\theta}\beta\log n)$ by (4). In fact the indicators were monotone and the pre-slot active indices through the stopping slot are covered by the final pre-slot set. For a nonbasic joining line (7) bounds the additional exponent by $O(1/h_{vw}+n^{-\theta})$.

For assertion 2 these are all costs, totaling $o(1)$. For assertion 1 a further correction is necessary. Three specified selections on a basic line have probability zero, so consider each basic line $L$ containing exactly two specified sites. While both factors are still varying multiply the running product by
$$
                       \mathbf{1}_{\{N_L=0\}} .
$$
If a selection has already been made on $L$ before the first specified slot on it, both required selections are impossible. This includes selection of one of their sites at an earlier slot. Thus a zero correction can be treated as permanent zero. At a substitution removing a correction the pre-slot correction on any positive path was one. The bound at a slot of one of the $k$ sites is therefore unchanged.

At an ordinary slot, if the only affected varying factors are such a pair and the trial is on their common basic line, the mean multiplier including the correction is
$$
                          \frac{1-p_i}{(1-p_i/2)^2}\le1 .
$$
If three or more varying factors are affected, and no affected pair can be charged by the other rules, all affected factors would have to be on the very same basic line through the trial. Indeed, relative to one affected site the line to the trial is unique. This is impossible. Thus in all remaining cases charge any eligible pair with $O_k(p_i)$, using the crude bound on growth. This gives total exponent $O_k(1)$.

In both arguments divide the product by the exponential of its cumulative predictable costs. The result is a nonnegative supermartingale starting at one. This proves both estimates. In particular any $k$ distinct specified physical sites, for fixed $k$, are selected with probability $O_k(1)\prod x_i$ by summing their choices of slots.

## The two counts in (4)

Every failure probability below can be made $O(n^{-B})$ for arbitrary fixed $B$, prior to polynomial union bounds. Use terminal selected witnesses in the stopped process, ignoring which slot produced them.

For the first count in (4), at most $O(1)$ indices are on short lines through $v$. Each other active $i\in L$ needs some selected witness on $L_{vi}$ distinct from $v,i$. Different $i$ use distinct witnesses because $v$ is excluded. The deterministic sum of witness masses is
$$
             O(1)\sum_{i\in L}1/h_{vi}\le n^{o(1)}
$$
by (1). For any fixed $k$ the expected number of ordered $k$-tuples of distinct such active indices is at most $n^{o(1)}$ by the selection bound, summing over one witness per index. A failure supplies $\Omega_k(n^{k\theta})$ tuples. Take $k$ large.

For the second count, remove the $O(n^\theta)$ indices on short lines through $v$ or $w$, using the first count applied from the other point to each such line. Here we may restrict the failure event to histories on which the first count holds everywhere, without conditioning any expectations. Each remaining index $i$ needs distinct witnesses $j,l$ on $L_{vi},L_{wi}$ respectively, neither equal to $i$ and different from $v,w$. The total deterministic cost is at most
$$
                O(1)\sum_{i\notin L_{vw}}\frac1{h_{vi}h_{wi}}
                        \le n^{o(1)} .
$$
Each used witness can occur for at most $2n^\theta$ further indices, by the first count on its two lines through $v,w$ (a line equal to $L_{vw}$ gives none). Thus on failure at least $\Omega_k(n^{2k\theta})$ ordered $k$-tuples with $2k$ distinct selected witnesses can be extracted, by deleting indices with already used witnesses. Count instead all such tuples by the product bound and the deterministic cost. Their expectation is at most $n^{o(1)}$ for fixed $k$. Taking $k$ large proves the claim. These are simultaneous terminal estimates, so they also cover the first failure at any earlier slot by monotonicity.

## The cost in (5)

Put $H=(\log n)^{12}$. For $H_0<h\le H$ it suffices to count a single witness even on untested lines. For each line $L$ through $v$ in this range put $B_L=K(1/h+n^{-\theta})$ from (7). Its cost is bounded by $B_L$ times the number of selections on it other than $v$. Sum this bound as weighted Bernoulli increments with weights bounded by a constant. The sum of conditional means is at most $\sum_L B_L^2=O(\log\log n)$ pathwise. For each fixed $\lambda>0$, conditional moment generating functions are bounded by the exponential of a constant $C_\lambda$ times these conditional means, by convexity on a bounded interval. Subtracting these predictable costs gives a supermartingale estimate. Thus exceeding any fixed positive multiple of $\log n$ has arbitrarily small inverse polynomial probability, on choosing $\lambda$ large.

For $h>H$, dominate the cost by a sum of terms with all listed sites distinct and collinear with $v$. Each term uses fixed slots in chronological order:
$$
         X_j p_i\quad\text{if tested},\qquad
         X_j X_l p_i\quad\text{if untested}.
$$
Witness sites exclude $v,i$. On failure outside the small-height tail, this sum is at least $r_1\log n$ for fixed $r_0<r_1<r$. Choose $k=\lceil K_1\log n\rceil$ terms successively, excluding any later term having a site on any line of height at most $J$ through any previous endpoint. This excludes repeated physical sites, even at different slots. There are $O(kJ^2)$ excluded lines.

On any excluded line at most three sites can have been selected, since these low-height lines need not all be tested. Each of these that could be a witness determines its high line through $v$, where it may have at most two other selected witnesses as partners. Thus by (7) excluding terms using those witnesses costs $O(1/H+n^{-\theta})$ per excluded line. For trial sites on an excluded line through $v$ the height prevents any loss. For one missing $v$, the cost removed is at most
$$
              3\sum_{i\in L} p_i A_{vi}=O(n^\theta\beta\log n)
$$
by (4) and the number of slots per site. The bound three counts the possible ordered-in-time witness pairs on a line of capacity three. Altogether the cost removed at each step is $o(1)$.

Fix $r_2$ with $r_0<r_2<r_1$. On the failure event the sum $F$ of products over all ordered $k$-tuples of separated terms is at least $(r_2\log n)^k$ by successive summation. The tuple list itself is deterministic. Its factors involve at most $3k$ distinct physical sites whose joining heights all exceed $J$. By the second product estimate,
$$
 \mathbb E F\le(1+o(1))
 \left(R_v+\sum_{\substack{L\ni v\\h>H}}A_L^3\right)^k
 \le (1+o(1))(r_0\log n+O(1/H))^k .
$$
For each unordered pair of physical sites, each choice of a slot at each site has just one chronological order. Hence the sum of tested deterministic weights is at most $R_v$, without a factor of two. Use $O(h)$ lines of mass $O(1/h)$ at each height for the cubes. Taking $K_1$ sufficiently large and applying Markov proves the required tail.

## Concentrating the line statistics

We give details because a fixed slack argument alone loses the power saving. Fix one line $L$. Analyze $M_L$ on any line and $Z_L$ on a basic line. At each step put
$$
 D_i=
 \begin{cases}
 \sum_{v\in L} q_v U_v A_{vi},&i\notin L,\\
 q_iU_i,&i\in L ,
 \end{cases}
$$
using pre-slot values. For $Z_L$ replace every $q_v$ here by $x_v$. In either case use zero after the statistic freezes. In round $s$, bounds (4) and (6) imply $D_i\le D_*$, with
$$
\begin{array}{c|c|c}
 \text{statistic}&D_*&P_*\\ \hline
 M_L,\ L\text{ basic}& O(n^{-1+r+\theta}s^{-2})&4s\\
 Z_L,\ L\text{ basic}& O(n^{-1+r+\theta}s^{-3})&4\\
 M_L,\ L\text{ nonbasic}&O(n^{-1+r+\theta}s^{-3})&4 .
\end{array}                                                       \tag{8}
$$
Here $P_*$ bounds the sum of the pending weights at round start if still live. The first row uses the $Z_L$ monitor and $q_v=sx_v$ at that boundary. In the bound on $D_i$ for $i\notin L$, use the first count in (4) with pivot $i$. The indicators $A_{vi}$ and $A_{iv}$ agree since the witness definition excludes both endpoints. The last uses $Y_L\le M_L$. Start with zero potential and make no changes if already frozen.

Conditional fluctuations of the statistic are at most $O(D_*)$ in absolute value with conditional variance $O(p_i D_i^2)$. In fact the two branches differ by $O(D_i)$ by (2) and the omitted update. At $i\in L$ the mass transfer to $S_L$ is deterministic. We now show
$$
            \sum_{\text{round}}p_i D_i=O(P_*\log n)                  \tag{9}
$$
except with probability smaller than any inverse polynomial.

For this purpose start a counter $C_v=0$ at the beginning of the round for each $v\in L$. On a slot off $L$ increment it by $p_i A_{vi}$. On a slot of $L$ increment only $C_i$, by $p_i$. Up through the stopping slot $C_v\le B/2$ with $B=K\log n\ge2$ for a fixed sufficiently large $K$, by (5),(7) and the own-slot bound. Follow the nonnegative potential
$$
             P=\sum_{v\in L} q_v U_v(1-C_v/B),
$$
using $x_v$ instead of $q_v$ for $Z_L$. Freeze it when the statistic freezes. Its initial value is at most $P_*$. The conditional expected change is at most $-p_iD_i/B$. Off the line this follows by the martingale update and the predictable increment of $C_v$. On the line $U_i$ is a supermartingale and any decrease of $q_i$ only helps. This potential also has conditional fluctuations $O(D_*)$ and conditional variance $O(p_iD_i^2)$ by the same two-branch argument.

Stop this auxiliary estimate at the first time $\sum p_iD_i\ge 2BP_*$ in the round. The overshoot is at most $D_*$. At such a crossing, nonnegativity forces the centered martingale for $P$ to have an upward deviation at least $P_*$. Its predictable quadratic variation through the crossing is $O(D_*(BP_*+D_*))$. The maximal Freedman inequality [6] bounds the crossing probability by
$$
             \exp(-\Omega(P_*/(B D_*))) .
$$
Indeed $D_*/P_*\le O(n^{-1+r+3d+\theta})$ in all rows of (8). This proves (9).

Applying Freedman again gives for the centered fluctuation of the actual statistic, up to any time in the round, a two-sided tail at $t>0$ bounded by
$$
      2\exp\left(-\Omega\left(\frac{t^2}{D_* P_*\log n+D_* t}\right)\right)
$$
plus the exceptional probability from (9). This is a joint tail, with no conditioning on future outcomes. For basic $M_L$ use $t=n^{-d-2\theta}$, and for each other test $t=n^{-2\theta}$. In the first row $D_*P_*=O(n^{-1+r+\theta+d})$, and in the two other rows $D_*P_*=O(n^{-1+r+\theta+3d})$. Thus all tails are smaller than every inverse polynomial by $1-r-3d>100\theta$.

The $M_L$ drift is nonpositive. For $Z_L$ only slots in $L$ can create negative drift. Its total magnitude over all rounds is at most
$$
       \sum_{i\in L} x_i U_i p_i
          \le O(n^{-1+r+3d}\log n)
$$
by (6),(7), with the sum over slots. This is $o(n^{-\theta})$. Summing the centered bounds across the $O(\log n)$ rounds proves all line monitors with the required probability. All arguments were for the stopped process, including its last update, and the number of lines, sites, pairs and rounds is polynomial. Hence the total stopping probability is $O(n^{-B})$ for each fixed $B$.

## Exact marginals

At every deterministic pre-slot time the multiplier, frozen values included, has unconditional expectation one by (2) and stopping. It is polynomially bounded by (6) and one final growth factor at most $(1-\beta)^{-1}$. In the stopped process each slot therefore selects with probability between $(1-O(n^{-B}))z_i$ and $z_i$ for each fixed $B$, by using a sufficiently strong stopping bound. Each site's selection probability is in the corresponding interval with $x_i$ replacing $z_i$. The stopped process always gives a valid placement.

To achieve exact equality fix any real scores $b_i$ and repeat with masses $x_i(1+n^{-2}\operatorname{sgn} b_i)$. All hypotheses still hold uniformly with slightly relaxed fixed constants. The expected total score is at least $\sum b_i x_i$ by the last bounds, with $B>2$. Thus no linear functional strictly separates $x$ from the convex hull of the incidence vectors of valid placements. This proves the claim.

## References and scope

[1] T. Prellberg, [ordered sweep theorem](https://arxiv.org/abs/2612.12629v1), source of the blocking compensation method.

[2] Companion draft, *Prescribed line counts in an ordered sweep*. The separated product and witness arguments above adapt Sections 3–13. The short-line identity, product estimates and stopping estimates needed here have been given explicitly.

[3] Alswek123, [A bounded optimal density in every lattice direction](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/checkerboard/wide/solid.md). This is the numerical input for the checkerboard applications. No new replay of its geometric computation is claimed here.

[4] Alswek123, [parity transfer and bounded variation](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/directions.md#2-geometry-and-the-sweep-constant).

[5] Alswek123, [height ranges](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/local/heights.md), and [fixed-direction rounding](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/checkerboard/wide/rounding.md).

[6] D. A. Freedman, *On Tail Probabilities for Martingales*, Annals of Probability 3 (1975), 100–118. We use the bounded-increment maximal inequality, with predictable quadratic variation.

These applications do not improve the unrestricted coefficient. Triples in untested directions are still permitted.
