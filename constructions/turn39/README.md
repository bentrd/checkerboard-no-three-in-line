# Quarter-turn overlap at side 28

Suppose $S$ contains 43 distinct sites on one checkerboard color with no three collinear. For **every** quarter-turn $F$ of the plane,
$$
 |S\cap F(S)|\le38.
$$
This uses the [centered](../edges28/README.md) and [displaced](../offset19/README.md) half-turn results and the [unrestricted diagonal sieve](../sieve28/README.md). It requires no point-set symmetry.

Run `python3 -B replay.py` from this folder. It regenerates the canonical profiles, runs the integer-only search, and compares all rows with records.txt. Python 3.10+ and GCC 14 or a compatible C++17 compiler with libstdc++ suffice. A witness prints its 43 sites and stops the search with exit code 42.

## If 39 points match

Write $h(F)=|S\cap F(S)|$. Inclusion-exclusion inside $F(S)$ gives $2h(F)-43\le h(F^2)$. The half-turn results imply $h(F^2)\le36$. Indeed, a fixed center would be collinear with any opposite pair. Thus a counterexample has $h(F)=39$ and $35\le h(F^2)\le36$. There are opposite pairs, so the center is absent and $h(F^2)$ is even. This forces 36.

Partition the four-cycles around the center by how many members are present. Let $a,b,c,d,e$ be the counts of singletons, adjacent pairs, opposite pairs, three-element subsets and full cycles. Counting sites missed by the two rotations gives
$$
 a+b+2c+d=4,\qquad a+2b+d=7.
$$
It follows that $b=3+2c$ and $a+d+4c=1$. Since $b+2d+4e=39$, the only possibility is
$$
 (a,b,c,d,e)=(1,3,0,0,9).
$$

A matched source and target force the translation part of the quarter-turn to be integral. Write the motion as $(x,y)\mapsto(-y+k,x+l)$, using the inverse if necessary since it has the same overlap. Same-color matching forces $k+l$ even. The center $(c_x,c_y)=((k-l)/2,(k+l)/2)$ is therefore integral. It is on the board because it is the average of a complete orbit.

Reflecting one coordinate if necessary puts $S$ on color zero. Transposition and half-turn about the board center then give $0\le c_x\le13$ and $c_x\le c_y\le27-c_x$. The code tests all 210 such centers. For each of the 74,047 profiles it restores all four orientations by independently reversing each diagonal list.

## The seven points outside full cycles

Use signed diagonal coordinates
$$
 U=x+y-c_x-c_y,\qquad V=x-y-c_x+c_y.
$$
The turn sends $(U,V)$ to $(V,-U)$. An adjacent pair, and hence a full cycle, contributes identical histograms of $|U|$ and $|V|$. A singleton must explain their entire difference. If the two lists agree, its two absolute coordinates must be equal. If they differ, the two nonzero discrepancies must be $+1$ and $-1$, fixing both absolute coordinates. Try all compatible signs.

For a full cycle with one member $(a,b)$ in diagonal coordinates, both signed lists receive $a,b,-a,-b$. The nine full cycles therefore determine 18 nonnegative radii with multiplicity. For a positive radius $j$, the multiplicity cannot exceed the minimum of the two residual populations at $+j$ and $-j$ in each of the two families. Radius zero uses two occurrences of zero in each list. The code enumerates every allowed multiplicity vector of total 18 by distributing the excess above 18 over the radii.

After subtracting these counts the six remaining $U$ slots must be the $a_i,b_i$ of three adjacent pairs $(a_i,b_i),(b_i,-a_i)$. Try all choices of three $a_i$ slots. The remaining three slots give the $b_i$. Require that the residual $V$ list agree with the multiset of $b_i,-a_i$. Try every bijection between the two triples. This can repeat cases when slots are equal. Reject out-of-range sites, the center, repetitions and any collinear triple by exact determinants. Permitting an unintended match across different pairs at this stage only enlarges the search.

## Testing the nine full cycles

Deduct the costs of these seven sites from the residual [price budget](../README.md#the-finite-price-identity), which already accounts for all diagonal vacancies. An axial radius $j>0$ uses one slot on each of $x=c_x\pm j$ and $y=c_y\pm j$. The radius capacity is the minimum remaining count over these four levels, with zero outside the board. Radius zero uses two slots on each central line, so halve the minimum of their remaining counts and round down. At least 18 axial slots are required. The cost of all available row and column slots, less the price of filling every one of these radius capacities, is a lower bound on the final axial vacancy charge. Reject a case if the remaining budget cannot cover it.

Choose a diagonal radius with unmet demand. Some full orbit in a completion must use it. Each full orbit has a member $(c_x+x,c_y+y)$ with $x>0$, $y\ge0$, both offsets at most the minimum distance from the center to any board edge. Enumerate those members of color zero. Use axial slots $x,y$ and diagonal slots $x+y,|x-y|$, counting both uses on coincidences. Reject exceeded capacities, repeated points and every collinear triple. Recurse on the enlarged set. Each branch adds four sites and no branch reaches size 43.

The transcript retains the 18 centers passing the first filter at least once. After the center coordinates come nine counts, in order of application.

1. Oriented profiles passing the absolute-count discrepancy and initial capacity tests.
2. Singleton choices.
3. Singleton choices with enough remaining capacity.
4. Full-cycle radius vectors.
5. Splits into three sources and three targets matching the signed lists.
6. Assignments giving a legal seven-site set.
7. Such assignments within the site budget.
8. Cases passing the axial test.
9. Recursive visits.

Only $(13,13)$ and $(13,14)$ reach the recursive search. The totals are 902 starts and 762,306 visits.
