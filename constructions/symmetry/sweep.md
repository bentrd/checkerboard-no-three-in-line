# Selecting whole symmetry orbits on a checkerboard

Research draft for checking, 29 December 2026. Developed with OpenAI Codex. The compensated sweep method comes from Prellberg [1]. We give a version in which an entire orbit shares a single trial.

## 1. Statement

Use one color $x+y\equiv e\pmod2$ of the square of integer sites from $0$ to $n-1$ on each axis. Let $G$ be any subgroup of its color-preserving square symmetries. Fix $C>0$ and $0<\sigma<1/4$. Give every supported site $v$ a weight $0<x_v\le C/n$, constant within each orbit, and totally order the orbits. Take zero off the support. Suppose
$$
 \sum_{i\in L}x_i\le 2-\sigma,\qquad
 \sum_{\{i,j\}\text{ earlier than }v,\ i,j,v\text{ collinear}}
             x_i x_j\le (1-\sigma)\log n .                         \tag{1}
$$
The first test is on every physical line. The second uses every unordered pair of distinct physical sites whose orbits both strictly precede the orbit of the supported site $v$.

**Orbit theorem.** For sufficiently large $n$ there is a $G$-invariant set on the support of size at least $\sum x_v-o(n)$ with at most two points on any straight line. We can avoid all four axes of reflection. The estimate is uniform for fixed $C,\sigma$.

One may instead prescribe any invariant family of tested lines containing the four principal directions (horizontal, vertical and both diagonals). Use only those lines in the second test. Then every tested line has at most two selected sites and every other line at most three.

**Consequences for either color.**

* With reflection in the main diagonal we obtain $(1.1481156193151\ldots-o(1))n$, conditional on the angular certificate in [2,3]. It applies also to even sides.
* With every color-preserving symmetry at once the all-direction bound is $(\pi/\sqrt{12}-o(1))n$. For odd sides this gives full eightfold orbits. For even sides it gives fourfold orbits under the two diagonal reflections and their product.
* Under the relaxation, the same full symmetry gives $(\alpha-o(1))n$ sites with no four collinear and no three on any prescribed family having $n^{o(1)}$ lines through each site. This uses the bounded fractional density of [4]. Here $\alpha=1.57682339687\ldots$ is the middle root of $401x^3-1744x^2+2240x-768$.

These statements are asymptotic. None gives the proposed $\lfloor\alpha n\rfloor-1$ in all directions. For example, reflection is already too restrictive at side 28 [5].

## 2. Passing from sites to orbits

Work in centered coordinates, doubling if necessary for integer coordinates. The height $h$ of a direction is the larger absolute entry of its primitive step. There are $O(h)$ directions of height $h$ and $O(n/h)$ sites per line of that height. When using an exponent below, fix
$$
 \eta=\sigma/1000,\qquad \delta=\eta/1000,\qquad
 \beta=n^{-\eta},\quad b=n^{-\eta/4},\quad e_0=n^{-\eta/100}.
$$
Delete the center, all four reflection axes and all sites whose ray from the center has height below $n^{1-\delta}$. This costs $O(n^{1-\delta})$ mass, by summing $O(h)n/h$ up to the cutoff and multiplying by $C/n$. Every remaining orbit has size $|G|$. A circle contains each orbit, so no orbit itself contains a triple.

It suffices to track physical lines determined by two board sites. In the relaxed version also test all lines of height at most $J=(\log n)^4$. This adds $O(\log\log n)$ to the second test since each direction costs $O(1/h^2)$. We can use $1-\sigma/2$ in place of $1-\sigma$ from now on.

Call every line through the center, and every nonprincipal line containing two sites of one remaining orbit, exceptional. On each exceptional line forbid any two distinct orbits from being selected together. Call such pairs incompatible. In particular any pair of orbits having representatives on the same radial line is incompatible.

**Few incompatible neighbors.** Each orbit has at most $n^{2\delta}$ such neighbors for large $n$. Indeed the radial line through each representative has $O(n^\delta)$ sites. Two distinct representatives on a nonprincipal, nonradial line must be related by a quarter-turn $R$, since a reflection gives a principal chord and a half-turn a radial line. The direction of $Rz-z$ has height at least half the radial height of $z$, by applying the integral adjugate of $R-I$, whose determinant has absolute value two. Each such line thus contains $O(n^\delta)$ sites. Through a given site $v$ there are only $n^{o(1)}$ such lines. The equation
$$
                 \det(z-v,Rz-v)=0
$$
is a circle equation with quadratic part $\pm\|z\|^2$ and integral linear coefficients of order $n$. Completing the square gives an integer sum of two squares of size $O(n^2)$, with $n^{o(1)}$ representations by the divisor bound. A zero radius gives at most one solution. This proves the estimate.

Identify each tested nonexceptional line with its images under $G$. Its orbit is a constraint $L$ on the site orbits it meets. At a fixed physical representative of $L$, each incident orbit supplies the same number $z_L$ of sites. This is one except on principal lines invariant under reflection in their perpendicular central axis by an element of $G$, when it is two. Indeed two representatives there must be related by reflection, since a quarter-turn gives a principal chord only for a point on a reflection axis. Set $k_L=2/z_L$. With $x_i$ now denoting the common per-site weight on orbit $i$ we have
$$
           A_L=\sum_{i\in L}x_i\le k_L-\sigma/2,\qquad A_L=O(1/h(L)).
$$
Two different constraints share at most $|G|$ orbits, by intersecting the physical lines. Two different site orbits share at most $|G|$ constraints, by fixing one representative and joining to all representatives of the other.

We give the sweep proof in detail. A complication of the quotient is that two different lines can carry the same earlier witness. Section 6 bounds this effect directly.

## 3. Trials and stopping tests

Indices now denote site orbits. Visit each once in the given order, assigning success indicator $Y_i$ with conditional probability $p_i=x_i W_i$. Each pending multiplier starts at one. Update it by
$$
 W_v\ \longleftarrow\ W_v\,\frac{1-a_{vi}Y_i}{1-a_{vi}p_i}.             \tag{2}
$$
Call lines up to a fixed height $H_0>20C+10$ short. Take $a_{vi}$ to be the maximum of zero and these coefficients.

* Use one for an incompatible pair.
* On each shared short constraint with $m<k_L$ previous successes use $\ell=1/(k_L-m)$.
* On each shared long constraint use $\ell=1$ when one place remains, zero otherwise.

Ignore saturated constraints, whose remaining multipliers already vanish. Thus every prefix respects the tested constraints and incompatibilities. Lines outside the tests are treated in Section 8.

On each line constraint $L$ track the factor $F_L$ obtained by (2) using only its coefficient $\ell$ on trials in $L$, starting at one. Let $S_L$ accumulate $p_i/F_L$ there, using the pre-trial value. Until saturation
$$
 F_L=\frac{k_L-m}{k_L-S_L}\quad\text{on short lines},\qquad
 1-S_L\le1/F_L\le1\quad\text{on long lines}.
$$
These follow by induction. On long lines the reciprocal remains one until only one place remains, then decreases on failures by $p_i/F_L$. Use $U_v=W_v/F_L$ for pending $v\in L$ and track
$$
              M_L=S_L+\sum_{v\in L\text{ pending}}x_v U_v .
$$
On a trial $i\in L$ move $x_i U_i$ into $S_L$ first. At a filling success freeze the other omitted factors at their pre-trial values. Freeze the statistic after saturation.

Write $D_{vi}=1$ for an incompatible pair, a pair on a short constraint, or a pair on a shared long constraint with an earlier selected witness $j$ different from $i,v$ compatible with $i$. Use zero otherwise. For $p_i>0$ this dominates $a_{vi}$ since an earlier incompatible selection kills $i$. A pair $v,w$ is called radial if some representatives are collinear with the center. Write $B(v,w)$ for all orbits meeting any physical line joining representatives of $v,w$, including those on exceptional or untested lines.

Stop after any step violating
$$
\begin{aligned}
 M_L&\le A_L+e_0,\\
 I_v=\sum_{i<v}p_i D_{vi}&\le(1-10\eta)\log n,\\
 Q_{vw}=\sum_{\substack{i<v,w\\i\notin B(v,w)}}p_iD_{vi}D_{wi}
       &\le b\qquad (v\ne w,\ \text{nonradial}).
\end{aligned}                                                        \tag{3}
$$
Use only processed indices. On stopping freeze all multipliers and skip future slots with $p_i=Y_i=0$. The estimates below always include the stopping trial. As usual all constants can depend on $C,\sigma$.

Inductively $W_v\le n^{1-2\eta}$ and $p_i\le\beta$. Indeed a positive multiplier has logarithm at most $(1+2\beta)I_v$ allowing overshoot $\beta$, and $x_i\le C/n$. As long as the line is live, $1/2\le F_L\le K$ with $K$ fixed by the slack and the bound on $S_L$ before the step. On any physical line the total trial probability summed over incident orbits satisfies
$$
                         \sum_{i\in L}p_i\le K'(1/h(L)+e_0).         \tag{4}
$$
For tested nonexceptional lines this follows by summing $F_L\,\Delta S_L$, with $S_L\le A_L+e_0+2\beta$ at the final step by its own increment, even if $M_L$ fails. For exceptional lines the $O(n^\delta)$ sites and probability bound suffice. Here and below a physical line that is neither tested nor exceptional needs a separate convention. We track it as an **auxiliary constraint** through the whole sweep with coefficient zero and $F_L=1$, without stopping at two selections. Include its $M_L$ in (3). This proves (4) there as well. In auxiliary constraints the $U_v$ are simply $W_v$.

## 4. Products for distinct trials

For $k$ distinct orbits with no radial pair take one factor at each from $Y_i/x_i$ and $p_i/x_i$. Write $d(i,j)$ for the minimum height of any joining line over representatives. The expectation of their product is at most
$$
 \exp\left(K''\left[k^2(b+e_0+\beta)+
                  \sum_{i<j}\frac1{d(i,j)}\right]\right).             \tag{5}
$$
In particular this is bounded for fixed $k$. It is at most $1+o(1)$ for $k=O(\log n)$ when all $d(i,j)>J=(\log n)^4$. For products of selection indicators alone the fixed-$k$ estimate also holds for lists containing radial pairs, since such a product is zero.

Run each factor as $W_i$ up to its trial and then substitute the specified factor. On cancellation set untried factors to zero. At each substitution the factor has conditional mean equal to its current value and other changing factors increase by at most $\exp(2k\beta)$ together. At a different trial $i$, if only one factor changes the joint update has mean one when the product was positive. With $s\ge2$ factors affected, bound all numerators by one for an increase of at most $\exp(4p_i\binom{s}{2})$. Each affected pair pays at most $O(b+\beta)$ off its joining lines by (3), including overshoot. On those lines it pays $O(1/d+e_0)$ by (4). All charges are predictable. Divide by the exponential of their cumulative sum to give a nonnegative supermartingale, proving (5).

## 5. Triggers along one line

For a fixed physical site $v$ outside a physical line $L$ and for distinct physical sites $v,w$ use
$$
 \sum_{i\in L}\frac1{h_{vi}}\le n^{o(1)},\qquad
 \sum_{i\notin L_{vw}}\frac1{h_{vi}h_{wi}}\le n^{o(1)} ,              \tag{6}
$$
where $h_{vi}$ is the primitive height of the joining line. These are the divisor estimates of [6]. For the first, the gcd of the coordinates of $i-v$ divides a fixed nonzero determinant of size $O(n^2)$ formed with the primitive direction of $L$. For fixed gcd the points of height at most $T$ are in a single residue class of the integer line parameter modulo that gcd, and number $O(1+T/h(L))$. Sum dyadically over heights and use the divisor bound. For the second, put the two heights in dyadic ranges starting at $A\le B$ after an interchange. Each of $O(A^2)$ lines through $v$ contributes at most $n^{o(1)}O(B/A)$ choices by the first count applied from $w$. Multiply by $1/(AB)$ and sum.

With failure probability $O(n^{-D})$ for any fixed $D$, the following holds simultaneously for each physical line $L$ and each orbit $v$. Among the orbits meeting $L$, at most $n^{\eta/8}$ have a trigger with $v$ **via a different line orbit**, or via incompatibility. Here a trigger may use any successful witness by the end of the stopped process, ignoring the order, but distinct from the two orbits.

To see this, fix the representative on $L$ for each incident orbit and allow every image of $v$. A representative of $v$ on $L$ gives only the same line, unless the incident orbit has another representative on $L$, which still gives the same line. For exceptional $L$ its entire size suffices. For each representative off $L$, short lines meet $L$ at most once each. Incompatible neighbors cost at most $n^{2\delta}$. Each other trigger needs a selected witness on the joining line, of total possible weight $O(1/h)$ on that line. One witness orbit works for at most eight indices for the fixed representative, by intersecting the rays to its images with $L$. A violation thus supplies $\Omega_k(n^{k\eta/8})$ ordered lists with $k$ different witnesses for some fixed representative. Their expected number is $n^{o(1)}$ for fixed $k$, by (5) for selections and the first estimate in (6). Take $k$ sufficiently large. This argument also applies to the trial that first violates a monitor.

## 6. Two affected orbits

We show that $Q_{vw}$ fails with probability $O(n^{-D})$ for each fixed $D$. Take $v,w$ nonradial as required by the test. Incompatibilities involving the trial itself cost $O(n^{2\delta}\beta)$. For short constraints through $v$, Section 5 applied from $w$ bounds the number of simultaneous triggers by $O(n^{\eta/8})$ outside $B(v,w)$. The same applies interchanging $v,w$. It suffices to bound the sum of terms
$$
                        p_i Y_j Y_l,                                  \tag{7}
$$
where $i$ is outside $B(v,w)$, $j,l$ are earlier compatible witnesses for $i$ on the respective lines, and possibly $j=l$ as orbits. For the latter use just one factor $Y_j$. We may take the two witnesses nonradial to one another when distinct. Otherwise the product vanishes.

**Coincident witnesses.** For fixed representatives $v,w$ the simultaneous conditions
$$
             v,i,j\ \text{collinear},\qquad w,i,g j\ \text{collinear}
$$
with fixed $g\in G$ describe at most $O(n^{1.9})$ possible physical pairs $i,j$ under the restrictions in (7). We always arrange the same physical representative of $i$ by transforming the second line. If either joining height is at most $n^{0.9}$, there are $O(n^{1.9})$ possible $i$ by the direction count. For each, the two lines on which $j$ must lie are distinct. Coincidence would put $i$ on the joining line of $v,g^{-1}w$, contrary to $i\notin B(v,w)$.

Otherwise write $j=(1-r)v+r i$ and $gj=(1-s)w+s i$. Both rational parameters differ from zero and one and have numerator and denominator $O(n^{0.1})$ in lowest terms, by counting primitive steps. For fixed $r,s$ the system
$$
           (r g-s I)i=(1-s)w-(1-r)g v
$$
has at most $O(n)$ integer solutions in the board. Indeed rank zero requires $g=I$ or $-I$. Consistency would make the representatives identical or radially aligned, respectively. The parameter choices cost $O(n^{0.4})$. This proves the claimed bound.

**Summing moments.** Expand a fixed $k$th moment of (7), with the sum taken before exponentiation. In each ordered term retain a factor at the first occurrence of an orbit, except that an orbit radially related to any previously encountered orbit is treated as old too. Order factors within a term with the trial first. Bound old trial factors by $\beta$, old witness factors by one. The retained factors are covered by (5), costing an overall constant times the product of their $x$ weights. This removal and charging is pointwise before applying the expectation estimate. For fixed $k$, the set of old or radially related indices at any stage has size $O_k(n^{2\delta})$ by Section 2.

We give the deterministic cost of adding a term for any fixed past list.

* An old trial costs $O_k(n^{2\delta}\beta)$ summed over its choices. For either witness the sum of new weights is bounded by the mass of its line, and there are at most $O_k(1)$ old choices on that line. Indeed it is nonradial and meets each of the boundedly many radial lines of the old list in at most one point. There are boundedly many choices of images throughout.
* For a new trial and distinct witnesses, a witness is old only from the past list, since both are compatible with $i$ and cannot be radially related to each other. In physical coordinates the charge on the $v$ side is at most a constant times
$$
          1/h_{vi}+\sum_{a\text{ old}}{\bf1}_{i\in L_{va}}.
$$
Here exclude $a=v$ as a physical point since it cannot be its own witness. The same holds for $w$. Multiply, sum over $i\notin B(v,w)$ and use (6) on the first three products. In a cross term an old line containing both representatives contributes nothing off $B(v,w)$. For the last product two old lines meet at most once off $B(v,w)$. This costs $O_k(n^{-1+4\delta+o(1)})$ including the trial weight.
* For a coincident witness, a new one costs $O(n^{1.9}/n^2)$ including the new trial. An old one allows $O(1)$ trials for each choice of images by intersecting the two lines, again off $B(v,w)$. This costs $O_k(n^{-1+2\delta})$.

All costs are $O_k(n^{-\eta/2})$. Repeated summation and Markov's inequality at $b/2$ prove the claim for sufficiently large fixed $k$.

## 7. The cost at a single orbit

In $I_v$ the incompatible indices cost $o(1)$ and the short lines cost $O(1)$ by (4). Put $H=(\log n)^{12}$. For tested lines through $v$ of height between $H_0$ and $H$ bound the cost by
$$
       \sum_L K'(1/h(L)+e_0)\sum_{j\in L,\ j<v}Y_j .
$$
Each successful trial contributes a bounded increment, since two site orbits share at most eight line orbits. The sum of conditional means is $O(\log\log n)$ pathwise by (4) and the sum of squared bounds over directions. For any fixed $\lambda>0$ the exponential of $\lambda$ times a bounded nonnegative increment $t$ is at most $1+C_\lambda t$. Iterating conditional expectations after subtracting the predictable costs in the exponent bounds the tail at $\eta\log n$ by $\exp(-\lambda\eta\log n+O_\lambda(\log\log n))$. This gives arbitrary inverse powers by choosing $\lambda$.

For heights above $H$ fix a physical representative of $v$. Bound the remaining cost by summing
$$
                               p_i Y_j                                  \tag{8}
$$
over physical pairs on a tested line with that representative, in chronologically ordered distinct orbits $j<i<v$, with $i,j$ compatible. Each line orbit giving a trigger is represented because the supporting line can be transformed to pass through the fixed representative. Indices with a previous incompatible selection have zero trial probability. Replacing the factors in (8) by their weights gives a sum at most $(1-\sigma/2)\log n$ by (1).

**Internal separation.** Discard from this high-line sum the terms in which $d(i,j)\le J$. Their random total is at most $b$ with failure probability $O(n^{-D})$ for any fixed $D$. To count possible pairs fix images, $g\in G$, and a direction $a$ of height at most $J$ parallel to $i-gj$. Below joining height $n^{0.9}$ from $v$ there are $O(n^{1.9})$ possible $i$, and for each at most one $j$ by intersecting the high and low lines. Above that height write $j=(1-r)v+r i$ as before. Then
$$
                 \det((I-rg)i-(1-r)gv,a)=0.
$$
For each $r$ this is a proper affine equation or is inconsistent. Indeed degeneracy of its linear part requires $r=-1$ since $r=1$ is excluded and $g$ is orthogonal. For a reflection the direction $a$ must then be its fixed axis, and consistency forces $v$ on that axis. For $g=-I$ it forces $v$ on a radial line of height at most $J$. Both are impossible. Thus there are $O(n^{1.9}J^2)$ physical pairs overall. Use the fixed-moment argument of Section 6. Two new factors cost $O(n^{-0.1}J^2)$, an old trial costs $O_k(n^{2\delta}\beta)$ including witness choices, and an old witness permits $O(J^2)$ trials per witness by intersecting the high and low lines. These estimates give the stated tail.

**Separation between terms.** Choose $k=\lceil K_1\log n\rceil$ terms successively, excluding later endpoints on all lines of height at most $J$ through any image of an earlier endpoint. Also exclude the radial lines of all those images. This excludes repeated orbits. There are $O(kJ^2)$ forbidden physical lines. Each contains at most two successes by the preliminary enlargement of the tested family and the radial exclusion. A forbidden successful witness contributes $O(1/H+e_0)$ by (4) on its line through the pivot. For a forbidden line containing an image of the pivot, trials on its low line through that image may still take part via another line orbit. Section 5 bounds these other triggers by $n^{\eta/8}$, and the low line itself cannot be the high line. For a radial line the entire number of indices is $O(n^\delta)$. The same Section 5 bound applies when no image of the pivot lies on the forbidden line. For each trial the number of successful witnesses per tested line is at most two. Therefore the cost discarded at each step is
$$
               O\big(kJ^2(1/H+e_0+\beta n^{\eta/8})\big)=o(1).
$$

If the $I_v$ test fails outside the previous tail events, the sum of product weights over ordered separated $k$-tuples is at least $((1-20\eta)\log n)^k$, by sequential summation. The deterministic list of all such tuples has expectation for this sum at most
$$
          (1+o(1))\big((1-\sigma/2)\log n\big)^k
$$
by (5). Indeed no two endpoints are radial and all joining heights exceed $J$. Apply Markov's inequality with $K_1$ sufficiently large. This proves an arbitrarily high inverse polynomial bound.

## 8. Line concentration and completion of the proof

Fix a tested or auxiliary nonexceptional $L$. Off $L$, an omitted factor follows (2). On $L$ when $\ell<1$ its update ratio for $a=a_{vi}\ge\ell$ has conditional expectation
$$
       \frac{1-\ell p_i}{1-a p_i}
           \left(1-\frac{p_i(a-\ell)}{1-\ell}\right)\le1 .
$$
For $\ell=1$ the omitted factor does not change, by the freezing convention. Thus $M_L$ is a supermartingale, with no error from moving a slot into $S_L$.

Let $T_i$ be the sum of $x_v U_v$ over the remaining indices $v$ of this line whose coefficient in (2) differs from its line coefficient (taken as zero off $L$). Count only nonzero trial probabilities and live statistics, and omit the trial itself. A change requires another trigger, by a different line orbit or an incompatibility. By Section 5, except on its negligible failure event, at most $n^{\eta/8}$ terms contribute. Each has $x_v U_v\le 2\beta$, using $W_v\le n^{1-2\eta}$ and $F_L\ge1/2$. Apply the following argument with an auxiliary predictable stop just before the first $T_i>2\beta n^{\eta/8}=:T_*$. This does not condition expectations on future success.

The conditional centered increment of $M_L$ is bounded in absolute value by $O(T_i)$ and has conditional variance $O(p_iT_i^2)$, since on a success the changed ratios are bounded, on a failure they differ from one by $O(p_i)$, and the only positive $\ell<1$ is $1/2$. We next show that $\sum_i p_i T_i=O(\log n)$ with high probability. A bound on each $I_v$ alone would leave the variation in $U_v$ uncontrolled.

For each component $m_v=x_vU_v$ on $L$, start an account at $m_v(0)=x_v$ and freeze it just before its own transfer or after the last applicable update on saturation or stopping. Before drawing $Y_i$, put $d_v=p_i$ for the indices counted in $T_i$ and zero otherwise. Increase $c_v$, initially zero, by $d_v$. Then $c_v\le I_v\le B=2\log n$ and $\sum_v d_v m_v^{\rm pre}=p_iT_i$. Use the auxiliary statistic
$$
       Z=\sum_v (B-c_v)m_v+\sum_{\text{steps so far}}\sum_v d_v m_v^{\rm pre}.
$$
The second term exactly cancels the predictable decrement of the first due to charges. Indeed $\Delta Z=\sum_v(B-c_v^{\rm pre}-d_v)\Delta m_v$. Thus $Z$ is a nonnegative supermartingale. It starts at $BA_L\le 2B$ and dominates the cumulative $\sum p_iT_i$. Its centered increments are bounded by $O(B T_*)$ with conditional variances $O(B^2 p_i T_i^2)$. Stop this auxiliary analysis after the first time $\sum p_i T_i>4B$, including overshoot at most $T_*$. The total conditional variance is $O(B^3 T_*)$.

By Freedman's inequality the chance of this last crossing before the other stops is at most $\exp(-\Omega(1/(B T_*)))$. On the process with both auxiliary stops the centered increments of $M_L$ have total conditional variance $O(BT_*)$. The probability of exceeding $A_L+e_0$ is at most $\exp(-\Omega(e_0^2/(B T_*)))$. These tails beat every inverse power. This proves the needed high-probability bound, without assuming that any pending weight is monotone. In both applications one may sum the centered increments as a martingale because the predictable drift is nonpositive.

A union bound over polynomially many monitors now gives stopping probability $O(n^{-6})$. Each $W_v$ follows a martingale until its trial or cancellation. On cancellation before its trial the frozen value is at most $n^{1-2\eta}$. Consequently
$$
             \mathbb E Y_v\ge x_v(1-n^{1-2\eta}\Pr(\text{stop})).
$$
Multiply by orbit sizes and sum. In the all-direction case this proves the theorem.

In the relaxed case each possible quadruple on an untested nonexceptional line involves four distinct orbits. By (5) its probability is $O(n^{-4})$. There are $O(nh)$ lines per direction of height $h$, $O(h)$ directions of that height and $O((n/h)^4)$ quadruples on each line. Thus the expected number of quadruples beyond height $J$ is $O(\sum_{h>J} n/h^2)=o(n)$. Delete one whole orbit per surviving quadruple, at cost at most eight times that number. This preserves invariance and proves the assertion by expectation.

## 9. Inputs for the three bounds

**Reflection.** In [2,3] the unmodified tile heights and the piecewise affine clock are invariant under transposition. The changed tiles are postponed in transposed pairs with equal new heights. Within clock ties or one postponed group take the orbits consecutively. At the first member of an orbit all preceding orbits have already appeared, so (1) follows from the earlier-pair bound there. The site bound, total mass and fixed line slack are unchanged. The coefficient is
$$
                    \frac{1374400022148920151847}
                         {1197091999296000000000}.
$$
Only the geometric and arithmetic inputs are used. The probability argument is given above.

**Full symmetry.** Fix $0<c<\pi/\sqrt{12}$ and use constant weight $2c/n$ on the prescribed color. Line masses are at most $2c$. Visit orbits in increasing maximum distance from the center. For any pivot $p$ the earlier sites belong to a centered square of side at most one in the unit board, with $p$ on the boundary. The squared chord integral in the four charts of [2,3] is at most two for this square at unit density. Indeed a direction other than a tangent has at most one ray entering the square. In polar coordinates about $p$ the squared Euclidean chord integral over unoriented angles is twice its area. In the chart $(1,t)$ the factor $1+t^2$ in squared length cancels the factor $1/(1+t^2)$ from the angular differential, and likewise in the other three charts. By the primitive direction sum of [2,3] the second test is bounded by
$$
             \frac{3(2c)^2}{2\pi^2}\,2\log n+O(1).
$$
The error is uniform since the chords have bounded variation on each chart, by integrating the indicator on each radial slice, and a degenerate earlier square has no earlier sites. This coefficient is strictly below one. The total mass is $cn+O(1)$ and we can take $c$ arbitrarily close to $\pi/\sqrt{12}$.

**Relaxation.** Use the site weights of [4,6], averaged over the color-preserving symmetries and scaled down by any fixed factor $1-\epsilon$ with $0<\epsilon<1$. They have mass $(1-\epsilon)\alpha n+O(1)$, site weight $O(1/n)$ and fixed slack below two on every line. Close the prescribed family under the group and include all principal lines. The local count $K=n^{o(1)}$ grows by at most a constant factor plus four. For every order, the pair cost is $O(1+\log(K+1))=o(\log n)$, summing $O(1/h^2)$ per line up to height $\sqrt{K+1}$ and using $O(1/(K+1))$ on each remaining line. Apply the relaxed statement and then let $\epsilon$ decrease.

## References and checks

1. Thomas Prellberg, [ordered-sweep preprint](https://arxiv.org/abs/2612.12629).
2. Alswek123, [angular enclosure](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/angle160).
3. [Postponing small squares](../postpone/sweep.pdf), in particular the angular transfer and the verification notes in [the accompanying folder](../postpone/README.md).
4. Alswek123, [checkerboard weights](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/checkerboard/wide/finite-rate.md).
5. [Exclusions at side 28](../isometries.md).
6. [Repeated trials](../quotas/rounds/rounds.md), in particular its divisor estimates and discussion of the fractional input.
