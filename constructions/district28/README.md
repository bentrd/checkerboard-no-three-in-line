# Two disjoint oblique triples on side 28

Each of the 25 placements in [near.txt](near.txt) consists of 43 even-color sites with exactly two collinear triples. The two triples have no site in common and neither is horizontal, vertical or diagonal. The 25 multisets of squared distances are distinct. Indices use $14x+\lfloor y/2\rfloor$ with zero-based coordinates.

**Any legal 43-set shares at most 33 sites with each of these placements.** Square symmetries preserving the color give the same conclusion for all their images. Reflection across a midline transfers the result to the odd color. This restriction leaves unrestricted existence open.

Run `python3 -B check.py` here for the direct checks and `python3 -B check.py --full` for the overlap proof. The latter requires GCC with AVX-512 including vector population count.

## Proof by enumeration

A legal target must drop at least one endpoint from each violating triple. Try all nine choices. Each leaves a legal 41-set. If the target retained 34 sites of the original placement, choosing two omitted endpoints leaves all 34 still present. At most seven additional sites of the 41-set must therefore be dropped. For each number $k$ of further deletions from zero to seven, the replay tests all ways of retaining exactly $41-k$ sites and adding $k+2$ outside the 41-set.

For any outside site its blocking pairs within the 41-set form a matching. Two overlapping pairs would already give a triple in the 41-set. Each deletion removes at most one blocker. The program stores the numbers of blockers for all sites in four binary masks. Counts over 15, sites in the 41-set and unused bits are initialized to 15. When deleting one site, remove its pairs except those with an already deleted endpoint. Distinct lines through this site intersect only there, so the union of the masks of pairs with deleted partners can be removed from its full mask. At the final deletion only sites with zero or one remaining blocker can become available. If there are fewer than nine, skip this branch.

Among the unblocked sites, insert in increasing order and exclude every site collinear with any new pair. This includes pairs joining a newly inserted site to a retained one. An actual solution would be checked by all determinants and printed. The replay compares each row of [trace.txt](trace.txt) with the resulting counts of calls to the insertion routine at deletion depths one through seven. No such legal set occurred.

The list came from searches near legal 40-sets and from earlier local optimizations. The proof uses the displayed coordinates independently of these heuristics.
