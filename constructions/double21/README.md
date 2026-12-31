# Two disjoint shortest odd cycles on side 28

Suppose a legal 43-set on one color has principal graph $G$ of odd girth 21. **If two disjoint 21-cycles occur, then $G$ retracts onto a 21-cycle.** In particular this covers the case where the complement of a shortest odd cycle is nonbipartite. This lemma by itself gives no conclusion when the complement is bipartite.

We use only that the graph comes from the four principal directions with no three collinear, has [at least 69 edges](../odd28/README.md#at-least-69-edges-by-second-moments), and contains [at least eleven vertices of degree four](../extras28/one.md). Call a vertex of degree four full. The following proof uses a small enumeration with integer arithmetic. Run `python3 -B check.py` from this directory. It imports the earlier [direction test](../odd28/dense.py).

## Arranging the cross edges

Write the cycles $C_i,D_i$ with indices modulo 21 and denote the last vertex by $z$. Both cycles are chordless, since a chord would give a shorter odd cycle. On each cycle $z$ has at most two neighbors, and if two then they are at distance two. Indeed an odd arc between any two neighbors must have length at least 19. At least $69-42-4=23$ edges go between the two cycles.

For any two paths from $C_i$ to $D_j$ and from $C_{i'}$ to $D_{j'}$ of total length $r$, put $a=i-i'$, $b=j-j'$ using representatives in $[0,20]$. Then at least one of $a-b,a+b$ lies modulo 21 in
$$
                       \{-r,-r+2,\ldots,r\}.
$$
If $a+b+r$ is even, the mixed choices of arcs joining the paths give odd closed walks of lengths $21+r\pm(a-b)$, both at least 21. Otherwise the two other choices give odd closed walks of lengths $r+a+b$ and $r+42-a-b$, again both at least 21. This works even when endpoints coincide.

Represent a cross edge $C_iD_j$ by
$$
             (A,B)=((i-j)/2,(i+j)/2)\pmod {21}.
$$
Division by two here is modular. For two cross edges, $r=2$ shows that either the $A$ coordinates or the $B$ coordinates are at cyclic distance at most one. If two $A$ coordinates have distance at least three, their $B$ coordinates are adjacent or equal, and every $B$ coordinate is within one of at least one of these two. Hence there are at most four $B$ coordinates. If both projections have a pair at distance at least three, there are at most $4\cdot4=16$ edges, a contradiction.

Reverse one cycle if needed to ensure the $A$ coordinates all have pairwise distance at most two, and thus lie in three consecutive residues. Shift the indices to make the middle coordinate zero. If only two adjacent residues occur, choose the more frequent to be zero. If there are two residues at distance two, each of them occurs at most three times by the condition on $B$, and the middle must occur. In every case at least eight edges have $A=0$. These are the possible rungs $C_jD_j$.

Let $P$ and $Q$ be the sets of $B$ coordinates with $A=1$ and $A=-1$ respectively. Thus the remaining cross edges are
$$
               C_{p+1}D_{p-1}\ (p\in P),\qquad
               C_{q-1}D_{q+1}\ (q\in Q).
$$
Every $p$ and $q$ have distance at most one. When both sets are nonempty, their combined size $k$ is at most four. If both have size at least two they must be the same adjacent pair, since two distinct residues have at most two common neighbors when self-neighbors are allowed.

## Extending the retraction

Whenever $C_a,D_b$ are neighbors of $z$, compare the two-edge path through $z$ with each rung. With $r=3$ we obtain
$$
                 a-b\in\{-3,-1,1,3\}.
$$
Indeed the alternative on the sum coordinate can hold for at most four rungs, since their index sums are distinct.

For $t\in\{-1,1\}$ try mapping $C_i$ to itself and $D_j$ to $C_{j+t}$. This respects the rungs. It respects all cross edges when $P$ is empty and $t=-1$, or when $Q$ is empty and $t=1$. The map extends to $z$ if every neighbor pair on opposite cycles satisfies $a-b-t\in\{-2,0,2\}$. All neighbor images then have pairwise differences zero or $\pm2$, so lie within the neighbor set of one vertex. The same holds if $z$ has neighbors on only one cycle.

Suppose there is no such retraction. If $P,Q$ are both empty there is a choice of $t$, since the set of differences $a-b$ cannot contain both 3 and $-3$. Indeed any two differences differ by zero, $\pm2$ or $\pm4$. If exactly one set is nonempty, exchange the cycles so $Q$ is empty. Failure at $t=1$ gives $a-b=-3$ for some neighbor pair. Shift both cycles together to take $a=0,b=3$. Comparing this path with the edges indexed by $p$ gives $2p-3\in\{-3,-1,1,3\}$ since $2-(-3)=5$ fails the difference test. Thus $P\subseteq\{0,1,2,3\}$.

In all remaining cases $k\le4$. Each full cycle vertex requires at least one incidence from an edge indexed by $P,Q$ or an edge through $z$. With $d=\deg(z)$,
$$
                     11\le 2k+d+\mathbf{1}_{d=4}.
$$
Hence $d\ge3$.

If both $P,Q$ are nonempty and $d=4$, the differences $a-b$ form a three-term progression of step two inside $\{-3,-1,1,3\}$. Exchange the cycles to ensure $-3$ occurs and shift as before. Again $P\subseteq\{0,1,2,3\}$. In all cases so normalized, the neighbors of $z$ consist of $C_0,D_3$ and one or both of $C_2,D_1$. Also $Q\subseteq\{-1,0,1,2,3,4\}$ by proximity to $P$. The program enumerates these small sets with the distance restriction, allowing nonempty $Q$ only when $d=4$. For each index add its rung whenever both endpoints have fewer than two incidences beyond their cycle edges. This maximizes the number of full vertices since the rungs are disjoint. The 56 choices for degree four and 15 for each pattern of degree three give at most **nine** full vertices, a contradiction.

## Both sets nonempty and degree three

The bound on full vertices requires $k=4$ and equality throughout. Thus every incidence beyond the cycle edges and rungs lies at its own full cycle vertex, and every such vertex has its rung. Up to exchange of cycles and simultaneous shift, either
$$
        P=\{-1,0,1\},\ Q=\{0\},\qquad\text{or}\qquad
        P=Q=\{0,1\}.
$$

In both cases the vertices of each cycle at indices $-1,0,1$ together induce a $K_{3,3}$. They have the four cycle edges, three rungs and both diagonally crossing edges between indices $-1$ and 1. In the first case $D_{-2},C_2$ each have two neighbors in this core, in opposite parts. In the second case the same holds for $D_2,C_2$. These endpoints may themselves be adjacent.

The [eight-site calculation](../odd28/README.md#at-most-nine-indispensable-sites) still gives a contradiction when the endpoint edge is optional. The verifier repeats the same 576 assignments to the thirteen required edges, this time ignoring the pair of endpoints entirely when testing whether an unwanted principal equality is forced. All 108 assignments of rank 12 and 468 of rank 13 force such an equality elsewhere. This finishes the proof.
