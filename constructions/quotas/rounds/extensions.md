# Extensions of the repeated-trial proof

This note uses the notation, proof and numbered references of [rounds.md](rounds.md). The ordered form in Section 2 keeps the exponent arbitrarily close to $2/3$ at small tested heights and allows the angular coefficient $4.9995$ from [5]. Section 1 treats the rectangle result separately.

## 1. More potentially saturated directions, including rectangles

One may replace the four basic directions by any fixed set of $R\ge4$ directions including them, and replace $3d$ by $(R-1)d$ in the hypothesis. Include those directions among the short ones by raising $H_0$ if necessary. Only the exponents in the deterministic and line concentration estimates change. The two bounds (6) are now $O(n^r s^{-R})$ and $O(n^r s^{-(R-1)})$ respectively, with $\beta=n^{-1+r+(R-1)d+\theta}$. In (8) replace powers $s^{-2},s^{-3},s^{-3}$ by $s^{-(R-2)},s^{-(R-1)},s^{-(R-1)}$. Thus in the first row $D_*P_*=O(n^{-1+r+\theta+(R-3)d})$, and the exponent condition is exactly what is needed for the same concentration thresholds. The correction for a pair of required selections applies on each such basic line, since capacity there is still two. All remaining arguments apply with constants allowed to depend on this set.

**Rectangular consequence.** Suppose $M\le N\le 2M$ and a color of the $M$ by $N$ board admits nonnegative masses supported on it of total $2M$, at most $C/M$ per site and at most two on every line. Embed the board in the $N$ by $N$ square. If every nonbasic line has a fixed margin below two, the no-four and $N^{o(1)}$ local tested-line result applies with loss $O_\epsilon(M^{2/3+\epsilon})$ from $2M$. Indeed multiply the original masses by $1-N^{-d}$ and apply the main result with $n=N$, fixed site constant $2C$, and $d<1/3$. The [companion rectangle construction](../../rectangle/threshold/sharp.pdf) gives the needed input, with site bound approximately $20.28/(M+3)$ (for our purposes $21/M$ suffices) and nonbasic loads at most $1.56+60.84/(M+3)$, on the stated range
$$
     M\ge136,\qquad
     N\ge (3+\sqrt{33})(M+3)/6+3
$$
within $M\le N\le 2M$. For $M\ge301$ the displayed nonbasic load bound is below $1.77$. We take the existence of those input weights as a separate premise and the rounding statement still requires $M$ sufficiently large. If $N>2M$, one can apply this rounding result to an $M$ by $2M$ subboard. Any prescribed local bound on extra tested lines must still be measured in terms of $M$ in this last case.

Even without the fixed nonbasic margin one obtains $2M-O(M^{1-d})$ with some fixed $d>0$. Take all primitive directions through height $\max(1,\lceil4C\rceil)$ as basic and denote their number by $R$. Every other line has mass at most $(2N/h)(2C/N)=4C/h<1$. Take any fixed $0<d<1/(R-1)$. In both cases each site can be given its scaled mass as inclusion probability. Tested lines include all basic directions and any predetermined family with at most $N^{o(1)}$ lines through each site. Extra directions in the fixed set only strengthen the conclusion. In particular at least $M-O(M^{1-d})$ of the $M$ columns are filled twice in a realization of size at least the expectation.

## 2. A fixed sequence of blocks with line reserves

Use the original four basic directions, site and line hypotheses. Write the masses as a sum of $b$ nonnegative vectors $\xi_{a,i}$ in ordered blocks $1\le a\le b$, where $b$ is fixed. Write $T_i$ for the last block of a positive slot at $i$. Assume that whenever $a>1$, every basic line with a positive block-$a$ mass has block-$a$ mass at least a constant $\lambda>0$. No such condition is required for block 1. Replace the whole-set pair condition only by
$$
  \sum_{\substack{\{i,j\}:i,j,v\ {\rm distinct}\\
          \text{on a common tested line}}}
    \left(\sum_{a\le T_v}\xi_{a,i}\right)
    \left(\sum_{a\le T_v}\xi_{a,j}\right)\le r_0\log n,\qquad
                            r_0<1-3d .                              \tag{10}
$$
Then the same conclusion holds. Here is a proof giving the changes to rounds.md.

**Slots and line monitors.** Run the dyadic rounds separately within each successive block, using $\xi_{a,i}$ in place of $x_i$ for its slot masses. Multipliers and line factors continue across blocks. A physical site's multiplier and $I_v$ are followed through the end of its last block $T_v$. The line statistics use the same common $F_L$ and omitted weights $U_v=W_v/F_L$ while needed.

Split the line monitors into components for each block. Let $A_{La}=\sum_{v\in L}\xi_{a,v}$, and write $q_{a,v}$ for the remaining slot mass from block $a$. Let $S_{La}$ accumulate the same increments as $S_L$ but only at slots from block $a$, so that $S_L=\sum_a S_{La}$. Use
$$
  M_{La}=S_{La}+\sum_{v\in L}q_{a,v}U_v,\qquad
  Z_{La}=\sum_{v\in L}\xi_{a,v}U_v .
$$
Start each at $A_{La}$ and monitor through the end of its block or the first freeze of the line or process. For $Z_{La}$, keep the omitted multipliers of block-$a$ sites live to the end of block $a$, even after their last slot. Accordingly the cutoff for $I_v$ is the **end of the last block $T_v$**, including the other slots of that block. Freeze the ordinary weights after that block. Each site can still be selected only once, and future selections are subject to all line capacities. For basic components require $M_{La}\le A_{La}+c n^{-d}/(4b)$ and $|Z_{La}-A_{La}|\le n^{-\theta}$. For nonbasic components require $M_{La}\le A_{La}+n^{-\theta}/b$. The aggregate $S_L$ bounds used in (7) are unchanged since the last $M_{La}$ for a completed block equals $S_{La}$ on a line still live.

**Deterministic estimates.** Suppose the current block is $j$ and its round has parameter $s$. On any live basic line $L$ containing a site with remaining support in a later block $a>j$, the whole $Z_{La}$ is still in the pending part of $M_{La}$. This pending mass is at least $\lambda-n^{-\theta}$. Thus $2-S_L$ is bounded below by a positive constant. If there is no later support but some current-block support, the pending part from $j$ is at least $s Z_{Lj}/2$ before that block's last round. For $j>1$ this suffices since $A_{Lj}\ge\lambda$. For $j=1$ the original estimate applies since there is no later support. In the last round use $2-S_L\ge 3cn^{-d}/4$ as before. On a line where no current or later support exists, no estimate on $F_L$ is needed for individual site multipliers. For (7) the universal lower bound $2-S_L\ge 3cn^{-d}/4$ suffices up to the last pre-slot value.

Consequently (6) holds on all current or later sites whose weights are still followed, with a stronger $W_v,U_v=O(n^r)$ whenever $T_v>j$. Indeed for the latter sites all four basic lines have a positive future component. We have kept the cost threshold and increased the number of slots per site by at most a constant factor. The calculation of $\beta$ and (7) follows as before. In the bound following (7) that sums $p_i A_{vi}$, include only slots through the end of $T_v$. The counter for site $v$ is needed only within this time range.

**Products and counts.** Every specified slot is still within the active period of its site's multiplier. Thus the product estimates and both counts in (4) are unchanged. The high-height argument for $I_v$ uses only terms with slots through the end of block $T_v$. Summing their deterministic weights for tested terms uses (10). For untested terms the coarser estimate by entire-line cubes still suffices.

**Concentration.** For the component of block $a$ during that same block, use (8) and (9) exactly as before with $x_v,q_v$ replaced in the statistics by $\xi_{a,v},q_{a,v}$. During any earlier block all contributing sites satisfy $T_v\ge a>j$. In this case $D_*=O(n^{-1+r+\theta})$ and $P_*=4$ suffice for either statistic, by the strengthened deterministic estimate. The counter argument proving (9) applies without change. At a slot on $L$ in an earlier block there is no deterministic mass transfer for component $a$, and its omitted weight still updates by the same supermartingale rule. The bound on the drift of $Z_{La}$ follows from the same (7). The thresholds for all three types of components therefore hold up to the required tails, since $b$ is fixed. Arbitrary score tilts multiply every piece at a site by the same $1\pm n^{-2}$ or one, maintaining the conditions with relaxed fixed parameters. This proves the extension.

## 3. Geometric refinement of an angular calculation

The fixed-block result applies to the bounded density and the 23-round enclosure of [5]. It gives, for fixed $d>0$ and $u,v\ge0$ satisfying
$$
                         4.9995(u+v)+3d<1 ,
$$
a placement of size at least $\alpha n-O(n^{1-d})$ on either color with no four collinear. It forbids triples in all primitive directions of height at most $n^u$ or at least $n^{1-v}$, plus any specified line family with at most $n^{2u+o(1)}$ lines through each site. For example $u=v=1/20$ and $d=1/6$ work, giving loss $O(n^{5/6})$ and excluding triples in both height tails simultaneously. The same loss is possible with $u=1/10$ and $v=0$. Even $u=1/5,v=0$ permits $d=1/40000$ since $4.9995/5+3/40000=0.999975$.

We justify the reserve assumption without new angular calculations. Use the density and masses of rounds.md, with the original 23 blocks ordered as in [5]. Cells on the finitely many original edges can simply be given zero mass, costing $O(1)$ in total. The pair estimate of [5] through a site's own removal block holds with coefficient $4.9995(u+v)+o(1)$, including its whole block, since the angular calculation takes the region present before the removal round. Its fixed contraction factor can be dropped, using the uncontracted angular estimate there. As in [5] take cutoffs $A_0=n^{u+o(1)}$ and $B_0=n^{1-v+o(1)}$ to cover the required directions with the extra local tests outside these ranges costing $O(1)$. The added constant-height directions cost only $O(1)$ too.

Subdivide the positive interior of each original block into finitely many open polygons on each of which $f$ is affine and positive. For arbitrary fixed $\tau>0$ retain a finite union of closed octagons strictly inside these polygons, with uncovered area at most $\tau$. The octagons must have an edge of positive length parallel to each of the four basic directions on each side. For instance use translates and positive dilations of the square with each corner cut off by a diagonal at one quarter of its side length. Existence of the finite cover follows by covering compact interior subsets with arbitrarily small such octagons and taking a finite subcover. Overlap is allowed. Each covered site belongs to its original block, counted just once. Put all uncovered sites in one new first block.

A basic line meeting an octagon has chord length bounded below by the shorter of the parallel boundary edges, by convexity. On each closed octagon the density is bounded below by a positive constant. Basic lines containing a supported site have site spacing at most $2/n$ on the chosen color, measured in the unit square. Hence an original block with any mass on such a line contains at least a fixed amount of mass on it, uniformly for large $n$. There are finitely many octagons. No reserve condition is required on the new first block.

It remains to bound the change in pair cost. The first-block density is supported in a finite union $E$ of polygonal regions of area at most $\tau$. If $p$ is any pivot and $l_+,l_-$ denote the lengths in $E$ of the two opposite rays of direction $\phi$, each ray has radial first moment at least $l_\pm^2/2$. Integrating $(l_++l_-)^2\le2l_+^2+2l_-^2$ yields
$$
     \int_0^\pi (l_++l_-)^2\,d\phi\le4\tau .
$$
In the four slope charts the squared-chord integral is identical, since the change of slope to angle cancels the chord conversion. The full angular norm of the added density is at most $2\|f\|_\infty\sqrt{\tau}$. The original norms are uniformly bounded. Thus all angular scores grow by $O(\sqrt{\tau})$ at most, by the triangle inequality. The new first block itself has score $O(\tau)$. The bounded-variation transfer of [4] applies to the fixed new regions, with errors allowed to depend on $\tau$. Take $\tau$ sufficiently small to preserve a strict margin in (10). This proves the asserted estimates, conditional on the geometric calculations of [3,5].

## 4. Optional prescribed extra individual lines

For constructions in Section 3, allow also any list of up to $O(n^{1-d+3u})$ additional lines, without any local restriction. An outcome meeting all their triple constraints is obtainable with the same size estimate, though the exact marginals are no longer asserted. Use the stopped law before the score tilt. Its expected size has at most a negligible additional loss, and by the fixed three-site product bound the expected number of triples on a listed line of height $h>n^u$ is $O(h^{-3})$. Listed lines of smaller height are already tested. Delete one point from each listed offending triple, at expected cost $O(n^{1-d})$. Choose a realization at least as large as the resulting expectation.
