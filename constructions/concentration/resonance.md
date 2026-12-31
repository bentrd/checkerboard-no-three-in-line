# More than two and a half residue pairs per modulus unit

Consider $S_n$ on one color of the $n\times n$ square with $|S_n|=\alpha n+o(n)$ and at most two on each horizontal, vertical and slope $\pm1$ line. Write $N_q(S)$ for the number of distinct pairs $(x\bmod q,y\bmod q)$ represented. Use
$$
 A=\alpha/2=0.7884116984\ldots,\qquad h=0.06350478436\ldots
$$
from Sections 1–2 of [Residue pairs on a near-optimal checkerboard](residues.tex).

**Theorem.** Uniformly for odd integers $q$ with $q/n\to A/5=0.15768233968\ldots$,
$$
 N_q(S_n)\ \ge\ \big(3/2+25h/(2A)-o(1)\big)q
       =(2.5068468113\ldots-o(1))q.
$$
Even if the points are first moved by $o(n)$ each, uniformly, to distinct sites on a common color of the board, the moved set satisfies
$$
 N_q\ \ge\ \big(20h/A+3/4-o(1)\big)q
       =(2.3609548981\ldots-o(1))q .
$$
No capacity hypothesis is imposed on the moved set. In particular two arbitrary modular graphs, even with separate affine changes of coordinates, cannot cover all sites at such a modulus. The unperturbed result requires at least $(3A/10+5h/2-2A/5-o(1))n>0.0799n$ sites outside any prescribed $2q$ residue pairs, and the same conclusions hold for the proposed target size. For every sufficiently large n there are odd choices of q within one of $An/5$. Every strictly weakened numerical constant (such as 2.5 in the first assertion) holds in an open interval about this ratio, by a subsequence argument.

## Geometry at the chosen modulus

We recall the limiting-distribution lemma of Sections 1–2 of the cited note. Work with the four signed coordinates
$$
 U=(x+y+1-n)/n,\qquad V=(x-y)/n,\qquad X=U+V,\qquad Y=U-V .
$$
Each family has level spacing $2/n$ on the chosen color. Each level holds at most two sites, so each limiting one-coordinate measure with normalization $1/n$ has density at most one. Set $a=A/2+h$, $b=A/2-h$, $L=1-A+h$ and $E=[A-h/2,A+h/2]$. In a weak limit there are two types.

* **Middle** points have both diagonal magnitudes $|U|,|V|$ in $[b,a]$ and one axial magnitude $|X|$ or $|Y|$ in E. Their mass with our normalization is $4h$.
* **Outer** points have one diagonal magnitude in $[a,A]$ and the other in $[0,b]$. Both axial magnitudes lie in $J=[L,1]\setminus E$.

These facts hold up to null sets. The moved point measures have exactly the same weak limits. We may ignore $o(n)$ points in the argument below. More explicitly, on a convergent subsequence discard all points that fail to lie in the stated regions and all points in shrinking neighborhoods of their boundaries. This costs $o(n)$ since the limiting measure is carried by the two regions and each boundary lies on finitely many coordinate levels. The same applies to the finitely many extra level cutoffs introduced below. This justifies using strict inequalities and limit cutoffs throughout.

Put
$$
 P_n=2q/n\to P=2A/5,\quad t=h/P,\quad c=1/4-t,\quad e=1/2-t/2.
$$
Hence $0.2013<t<0.2014$, $0.0486<c<0.0487$, $0.3993<e<0.3994$, $2t>e$, $0.872<L/P<0.873$ and $3.170<1/P<3.172$. These inequalities follow by substitution of the cited constants. Measure the four coordinates in units of $P_n$. A residue pair fixes the four resulting fractional parts, called phases. Indeed the difference of two points in that pair is $q(i,j)$ with $i,j$ of like parity because q is odd and the points share a color. The four coordinate differences in these units are $(i+j)/2,(i-j)/2,i,j$. Each axial family has q phases spaced by $1/q$. In either axial family call a phase marked if its distance from the nearest integer is greater than e. The total number of marked phases in the two families together is
$$
                 R=2t q+o(q).
$$

All intervals below are in these units. The endpoint statements use $P_n\to P$ with boundary points discarded as above. For complete precision the shrinking neighborhoods can have widths much larger than $|P_n-P|$, and include preimages of every phase cutoff and half-integer under each coordinate divided by P. There are finitely many such preimages since the coordinates are bounded.

## Each middle point uses a different residue pair

A middle diagonal is in the positive interval $[5/4-t,5/4+t]$ or its negative. Both intervals have length less than one and their images modulo one are disjoint, since $t<1/4$. Thus each diagonal phase specifies at most one middle level. The two diagonal coordinates specify the entire site, proving the assertion. Each such pair has at least one marked axial phase because its E label has magnitude in $[5/2-t/2,5/2+t/2]$.

Write M and B for the numbers of remaining middle and outer points. Then
$$
 M=(8t+o(1))q,\qquad B=(10-8t+o(1))q.
$$
Any outer point with a marked axial phase has its corresponding axial magnitude in J. For a fixed marked phase the only possible J levels are the two levels near $\pm3/2$. Indeed those near $\pm1/2$ lie below $L/P$, those near $\pm5/2$ lie in E, and the rest exceed $1/P$. In the original set that gives at most four outer sites per marked phase. For the moved set we have the same **aggregate** bound
$$
 \#\{\text{marked axial incidences of outer points}\}\ \le\ 4R+o(q) . \tag{1}
$$
This follows directly from the limiting axial densities: the two signed intervals about $\pm3/2$ each have length $tP$ before scaling. Hence there are at most $4tP n+o(n)=4R+o(q)$ incidences over both axes.

## Pairs used only by outer sites

Let K count the additional residue pairs after those already used by middle points. Every outer site in a middle pair has at least one marked incidence, and thus at most one unmarked incidence. By (1), at least
$$
                 2B-8R-o(q)                                      \tag{2}
$$
unmarked axial incidences of outer points belong to the K additional pairs: first remove all marked incidences, then the unmarked ones in middle pairs.

We show that in the original set **every residue pair contains at most eight outer sites**. For either diagonal coordinate take its phase at distance $s\in[0,1/2]$ from an integer. The entire allowed range $[-5/2,5/2]$ provides five levels in that phase. Their magnitudes are $s,1-s,1+s,2-s,2+s$. Classify them by the small interval $[0,5/4-t]$ and the large interval $[5/4+t,5/2]$. Their numbers are
$$
\begin{array}{c|ccc}
 &s<c& c<s<1/2-c &s>1/2-c\\ \hline
 \text{small}&3&2&2\\
 \text{large}&2&2&3.
\end{array}
$$
If either coordinate is in the middle column of the table, at most four levels in it can be used, giving eight sites. If both are in the first column, at most four large levels in total can be used, and every outer site needs one. If both are in the last column, use the four small levels. In the remaining case one diagonal phase is within c of an integer and the other within c of a half-integer. Thus both axial phases have distance at least $1/2-2c=2t>e$ from an integer. Each then allows at most four outer sites, finishing the proof.

For each **unmarked** axial phase v let $k_v$ be its degree among the K additional pairs. At most $8 k_v$ outer sites of these pairs can use v. They also number at most 12: J comprises four signed intervals, the inner positive one of length $5/2-t/2-L/P<2$, and the outer positive one of length $1/P-5/2-t/2<1$, and their negatives. Thus at most six levels occur, each holding at most two. The integer $k_v\ge0$ satisfies
$$
                  \min(8k_v,12)\le 4+4k_v.
$$
Since $\sum k_v\le 2K$, (2) gives
$$
        2B-8R-o(q)\le 4(2q-R)+8K .
$$
Consequently $K\ge(3/2-3t-o(1))q$. Adding M yields $(3/2+5t-o(1))q$, as claimed.

## If points move

The table of eligible outer levels still applies, since it is a geometric statement. In the moved set we can no longer bound the number on one level by two. But there are at most 12 possible pairs of small and large levels in one residue pair, except when the two phases are in the opposite extreme columns of the table. Indeed the count is small times large plus large times small. In the opposite extreme case both axial phases are marked, so at most four sites are possible by the two permitted axial levels on each axis. These counts use distinctness of the moved sites.
Call a diagonal phase exceptional when it belongs to one of the extreme columns of the table. Give each outer point weight $1-j/5$ where j counts its exceptional diagonal phases. For $j=0,1,2$ the table bounds the number of outer points in that residue pair by $8,10,12$ respectively, with the opposite extreme case already addressed. Thus the total weight in any one pair is at most eight.

By the limiting diagonal density bound, each family has at most $40cq+o(q)$ points in exceptional phases. Indeed these phases cover a fraction $4c$ in each period, and there are five full periods in the allowed signed interval of length $5P$ before scaling. Hence both families together contribute at most $80cq+o(q)$ exceptional incidences. By (1), at least $B-4R-o(q)$ outer points are in additional pairs, so
$$
 8K\ \ge\ B-4R-16cq-o(q)=(10-16t-16c-o(1))q=(6-o(1))q .
$$
Adding M proves the second assertion.

## An explicit interval

For all sufficiently large n, simultaneously at every odd q with
$$
                 |q/n-A/5|\le 10^{-6},
$$
we have $N_q>2.5q$ in the original set and $N_q>2.35q$ after the allowed movements. To verify this, put $\varepsilon=10^{-6}$ and pass to a subsequence on which $P_n$ converges. Replace the four signed coordinates by $P/P_n$ times their old values. Their differences from the old values are at most $7\varepsilon$ since $|P_n-P|\le2\varepsilon$ and their old magnitudes are at most one. Discard points within $7\varepsilon$ of either sign of $a,b,A$ in either diagonal coordinate or either sign of $L, A-h/2, A+h/2,1$ in either axial coordinate. There are 28 boundaries and each band costs at most $(14\varepsilon+o(1))n$ by the density bound. Thus the remaining points have the same classifications in the new coordinates, measured now in units of P. Phase boundaries of zero limiting mass can be omitted as before. In particular
$$
 M\ge(8t-3000\varepsilon-o(1))q,\qquad
 B\ge(10-8t-3000\varepsilon-o(1))q .
$$
Indeed $392\varepsilon n<2490\varepsilon q$ and converting the original masses into q units introduces the factor $P/P_n$ within $7\varepsilon$ of one. All upper bounds on counts in fixed phase intervals are unchanged: an interval of length u in the rescaled coordinates before dividing by P has original length $uP_n/P$, hence count at most $2qu/P+o(q)$. The preceding proofs therefore lose at most $3750\varepsilon q+o(q)$ in the original bound or $3375\varepsilon q+o(q)$ in the moved bound. Both displayed conclusions follow.
