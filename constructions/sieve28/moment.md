# Completing diagonal counts by exact moments at side 28

Consider the 74,047 pairs of sum and difference profiles left by the price sieve for 43 points on the even color. The first column in moment_records.txt gives zero-based row indices in the output of check.py --emit. The next columns give the number of complete axial alternatives tested and the number of recursive calls. No point-set symmetry is imposed. The checker completes all four line families by integer arithmetic before testing triples of other slopes.

## Reproduction

Run in the sieve28 directory with Python 3.10+ and GCC with libstdc++ on a 64-bit machine. Keep assertions enabled.

~~~sh
python3 moments.py --records-only
python3 moments.py --smoke
python3 moments.py --fast
~~~

The first command verifies the initial price sieve and reads the moment ledger. The second checks 32 short cases with the scalar traversal. The third is the full moment replay on x86-64 with AVX-512BW and AVX-512DQ. Omit --fast for the slower scalar traversal. Add --emit to write the unexcluded IDs to standard output. The four cases from twelve.py require their own separate replay.

The checker regenerates all choices and compares the output one line at a time against the supplied counts. Neither count records nor the smoke test certify exhaustion. The list comes from trials with caps, followed by full replays of the completed cases. The distributed code is uncapped. A witness prints site indices and causes exit status 42. A line with zero visits indicates that the price and moment tests already ruled out every axial alternative.

## Missing slots

Put $u_i=2i-27$ for $0\le i<28$. At a point $(x,y)$ let
$$
 X=u_x,\qquad Y=u_y,\qquad
 S=(X+Y)/2,\qquad D=(X-Y)/2 .
$$
Thus the 28 sum labels are $2i-27$ and the 27 difference labels are $2j-26$, indexed from zero. A diagonal profile fixes the sums of $S,D,S^2,D^2$ over all points.

Write $a_i=2-\#\{x=i\}$ and $b_i=2-\#\{y=i\}$ for the column and row vacancies. Both vectors have entries in $\{0,1,2\}$ and total 13. Since $X=S+D$, $Y=S-D$ and $X^2+Y^2=2(S^2+D^2)$, one must have
$$
 \sum_i u_i a_i=-\sum(S+D),\qquad
 \sum_i u_i b_i=-\sum(S-D),\qquad
 \sum_i u_i^2(a_i+b_i)=4\sum_i u_i^2-2\sum(S^2+D^2).
$$
Furthermore $\sum_{i\ {\rm odd}}a_i=\sum_{i\ {\rm odd}}b_i$ because each point satisfies $x\equiv y\pmod2$.

The dynamic program processes levels in the order $1,-1,3,-3,\ldots,27,-27$ of their $u_i$ values. Its state records the number of vacancies, their signed sum, the number on odd indices and their square sum. At each new level the choice of zero, one or two vacancies determines the increments. Drop a state if the remaining count is impossible or if even placing every remaining vacancy at the current absolute coordinate would exceed the square-sum limit 2658. The latter is verified on every input profile as a bound on the **combined** sum. Each list has a square sum congruent to 5 modulo 8, since 13 odd squares have that residue. So division by eight with truncation uniquely indexes the final square sum.

All predecessor edges are retained, even for merged states. A given state and last choice have at most one predecessor by subtraction. The checker traverses the predecessor lists for both axes at every split of the combined square sum and every common odd-index count. Each traversal ends with the original empty state. This covers all possible axial counts.

## Price filters

Reflect each of the 207 price rows in the two long diagonals independently, including both reflections together and neither. Each resulting row is checked on every site. Its site cost is the sum of all four line prices and is nonnegative. Its axial prices are nonnegative as well.

For one price row the budget is the sum of the two prescribed diagonal bills plus twice every axial price. In any solution it equals the sum of selected site costs plus the price of all axial vacancies. The checker uses sixteen rows with smallest budget divided by the greater of 1 and the largest axial price. The choice only affects speed.

Every partial vacancy bill must fit the budget simultaneously on all sixteen rows. When generating row vacancies, subtract from each budget the minimum corresponding bill among generated column alternatives for that split. The minima need not be realized by the same vector, since these are just necessary lower bounds. Then pair the full vacancy vectors, retaining only pairs whose combined bills still fit all sixteen budgets.

For each such pair all 111 populations are exact. Remove all sites on levels of zero population. Each budget, after subtracting the costs of both vacancy vectors, equals the sum of the costs of all selected sites at that price. Selecting a site subtracts its cost from every remaining budget. A choice exceeding any remaining budget is forbidden.

To help prune future choices we also filter the available sites by the sixteen remaining budgets. This filter uses rounded-up thresholds. For each price row choose the least $s\ge0$ with maximum site cost less than $256\cdot 2^s$. Keep zero as its own threshold. At a positive budget $b$ use bucket
$$
 j=\min(255,\max(1,\lfloor b/2^s\rfloor))
$$
and keep sites costing at most $(j+1)2^s-1$. Either the threshold covers the entire range of costs or it is at least $b$. The exact budget test at selection is unchanged. The vector version omits a mask update if the new budget is at least the largest cost admitted by the old mask. In this case every site previously admitted still fits.

All supplied line prices have magnitude at most two million. Totals for 86 diagonal and 112 axial incidences, costs of the 26 vacancies and all four-price site costs fit in signed 32-bit integers. Ratio comparisons use signed 64-bit products. The scalar recursion recomputes free counts by intersection. The vector recursion updates 111 byte counts by removing the incidence vectors of deleted sites. Every count starts at most 28 and decreases as sites are removed. A negative requirement or a free count below the requirement is impossible.

## Completing exact counts

With $f$ available sites on a line and $r>0$ sites required, reject if $f<r$. Otherwise choose a line minimizing $2(f-r)-r$. The earliest chosen site in its ordered list must be among the first $f-r+1$. Branch once on each option, removing the chosen site and earlier alternatives on the line. Decrease each of the four counts through it and remove all sites on newly filled lines. For each earlier chosen point, remove all sites collinear with it and the new point by exact cross products. The first-available partition is exhaustive and all slopes are checked. Success requires all counts to vanish.

The initial sieve and this calculation together are partial restrictions on an unrestricted 43-point configuration. They do not prove that none exists.

## Replayed calculation

The unbounded replays for the supplied list used 701,153,734 recursive visits over 11,290,354 complete axial alternatives. They excluded 10,677 pairs of diagonal profiles. The four separate exclusions using [twelve.py](README.md) leave 63,366 pairs.

## A restriction on radial spread

The sum $Z$ of the two vacancy square sums in the moment identity satisfies
$$
 Z=29232-4\sum_{(x,y)\in S} ((x-13.5)^2+(y-13.5)^2).
$$
Every one of the 378 initial survivors with $Z<858$ has been excluded. Consequently a legal set of 43 would have sum of squared distances from the center at most 7,093.5. The script recomputes this threshold from the remaining indices. Its validity is independent of the orientation of the diagonal profiles, because squared coordinates are unchanged on reversal.

## Further exact populations available for pruning

These identities are supplementary and are not needed by moment.cpp.

For $i,j$ modulo 3, write $X_i,Y_j,S_{i+j},D_{i-j}$ for the counts of $x,y,x+y,x-y$ in the indicated residue classes, respectively. Then the number with $x\equiv i,y\equiv j$ modulo 3 is exactly
$$
 \frac{X_i+Y_j+S_{i+j}+D_{i-j}-43}{3}.
$$
The four residue lines through $(i,j)$ in the affine plane over three elements contain that site four times and each other site once.

Eight additional counts are determined modulo 4. Let $P,Q$ count odd values of $(x+y)/2,(x-y)/2$ respectively, and $O$ count odd $x$. Then $t=(P+Q-O)/2$ counts sites where both halves are odd, because $x$ is odd precisely when their parities differ. Let $N_{ij}$ count $x\equiv i,y\equiv j$ modulo 4. We have
$$
 N_{02}+N_{20}=t,\qquad N_{11}+N_{33}=P-t .
$$
Each of the even and odd two-by-two tables is now determined by its row and column sums and the displayed equations. For example $2N_{00}=X_0+Y_0-t$ and $2N_{11}=X_1+Y_1+P-t-O$, where the margins in these formulas are modulo 4. A nonintegral or negative entry rules out the profile. Otherwise each residue level can be enforced as an exact count throughout the search.

## After the first moment search

See the [additional price certificates](extra.md) for the later reduction to 62,227 profiles and the strengthened distance limit of 7,091.5.

The table below gives the 63,366 profiles left after combining this stage with the separate twelve.py result. The [complete-margin searches](../alternative28/README.md), [shared searches](../cluster28/README.md), [flexible axial search](../unsplit28/README.md) and [guided search](../guided28/README.md) give the current count of 54,769. The first column counts levels with exactly one point in both diagonal families together. It is always even. These are counts of profile pairs, not counts of point sets.

| Singly occupied diagonals | Remaining profiles |
|---:|---:|
| 2 | 3,322 |
| 4 | 20,971 |
| 6 | 29,007 |
| 8 | 9,475 |
| 10 | 591 |

No surviving profile has budget below 34 on the original integer price scale. The full moment calculations were performed in batches with the same integer recursion. The most expensive cases can require orders of magnitude more work than the simplest ones. For instance, the last five cases at vacancy square sum 850 alone required 396,700,569 recursive visits.
