# An odd cycle of length at most 19 on side 28

Suppose a legal 43-set exists on one color of a 28 by 28 square. Form its graph $G$ by joining sites sharing a row, column or diagonal of slope $\pm1$. **The graph must contain an odd cycle of length at most 19.** Existence of the 43-set remains open.

The [distinguished-site proof](../deletion28/README.md) already gives a shortest odd cycle of length at most 21. We show that equality would give a homomorphism to a 21-cycle, meaning a labeling modulo 21 with the labels on each edge differing by $1$ or $-1$. The [five-block search](../map21/README.md) rules out any such labeling.

Assume the shortest odd cycle has length 21. We use the [69-edge lower bound](../odd28/README.md), the [eleven degree-four sites](../extras28/one.md), and the degree bound of four from the four principal directions. A closed odd walk of length less than 21 is impossible, since it contains an odd cycle of at most that length.

## From a failed labeling to an odd subdivision

Fix a shortest odd cycle $C$. Its 21 vertices have no other edges among themselves. If the graph outside $C$ is nonbipartite, its 22 vertices contain another 21-cycle. The [two-cycle lemma](../double21/README.md) gives the desired homomorphism.

Otherwise use the construction in the [retraction lemma](../odd28/girth.md). For each connected component $H$ outside $C$, replace each edge to $C$ by a leaf attached to the same vertex of $H$, keeping the old cycle label on the leaf. Lift each leaf label to a residue modulo 42 of the parity given by a bipartition of $H$ with its new leaves. For any two leaves the circular distance $D$ of the lifted labels is at most their graph distance $d$. Indeed if $D>d$, the arc of length $21-D$ on $C$ closes their path to an odd walk of length less than 21. This works also for antipodal labels, using a zero-length arc. If the labels lie in a **closed** semicircle, unwrap that semicircle. The formula in the retraction lemma gives a labeling of this component. Components missing $C$ map to any edge.

Suppose then that one component has labels outside every closed semicircle. Either three labels surround the center strictly, or the labels are confined to two antipodal pairs. To see this, without antipodes triangulate their convex hull. With an antipodal pair, there must be labels in each open half. Any two from opposite halves that are not antipodes form a triangle strictly surrounding the center with one of the original endpoints. If every such choice is antipodal, there are just the two pairs.

The two-pair exception gives at most four attachments from that component, since the four lifted labels represent just two vertices of $C$, each having two cycle edges. Leaves with antipodal labels have distance at least 21. A shortest path between their parents in $H$ is induced and uses at least 20 vertices. At most two vertices lie outside this path and $C$. There are at most $21+21+4+2\cdot4=54$ edges in all, impossible.

For three strictly surrounding labels, let the three successive gaps on the circle of length 42 be $d_1,d_2,d_3$. Each is strictly between 0 and 21 and they sum to 42. On reducing modulo 21 the three corresponding arcs in reverse orientation have lengths $21-d_i$. They sum to 21, partitioning $C$. In a spanning tree of the component with its attached leaves, the three leaves have a common branching point and three internally disjoint arms. Restore the leaves to $C$. The cycle and these arms give a subdivision of $K_4$ in which **all four triangles have odd total length**. Indeed each two-arm length has parity $d_i$ for its corresponding pair. We call this an odd subdivision.

## A smallest odd subdivision

Take an odd subdivision with the least number $n$ of vertices in $G$. Its six paths have positive lengths and $n+2$ edges in total. The four triangle lengths sum to $2(n+2)$. Each is at least 21, so $40\le n\le43$. Write the lengths of the triangles as $21+2k_i$ with $\sum k_i=n-40\le3$. Each path occurs in two triangles whose lengths sum to at most 48. Since they include four other positive paths, the shared length is at most 22.

In [check.py](check.py) the six lengths are in the order $01,02,03,12,13,23$. Try the first three lengths and the four $k_i$. These determine the remaining lengths. Retain the lexicographically least list under the 24 permutations of branch vertices. For a minimal list the initial length is least and the first three are nondecreasing. Number internal vertices from four in path order.

Call an additional edge on these vertices a chord. At most $4(43-n)$ edges involve vertices outside the subdivision, so there must be at least
$$
                      69-(n+2)-4(43-n)=3n-105
$$
chords. The verifier computes shortest walks of each parity via two copies of each vertex, changing copies at every edge. A chord cannot close an even walk shorter than 20. Two chords together cannot close paths whose total is odd and below 19. Both endpoint pairings are tested.

Minimality gives additional exclusions. With a proposed chord present, try deleting a path and suppressing degree-two vertices, adding path lengths at each suppression. A smaller odd subdivision is certified only when fewer than $n$ vertices are used before suppression and what remains after suppression is a simple $K_4$ with four odd triangle sums. For six particular pairs of chords with length list $(1,1,19,21,1,1)$ the verifier does the same with two path deletions. The pairs are listed in the code and their exclusions are verified at runtime. These are sufficient tests. Missing a possible shortening only leaves more cases to check.

| Subdivision size | Lists | Enough candidate chords | Enough after single-chord shortening |
|---|---:|---:|---:|
| 40 | 37 | 10 | 10 |
| 41 | 33 | 9 | 0 |
| 42 | 130 | 69 | 19 |
| 43 | 154 | 128 | 0 |

All chords present in $G$ must lie in some maximal clique of the compatibility graph after these exclusions. The verifier uses the Bron–Kerbosch enumeration with a pivot. Every maximal extension contains either the pivot or a vertex not adjacent to it, giving the branches in the code. Earlier branches are then excluded.

## Completing the two cases

* At $n=40$ there are eleven retained maximal cliques, each of size 18. The [Möbius ladder calculation](forty.md) excludes every one. It uses the optional endpoint test from the two-cycle lemma.
* At $n=42$ there are two retained maximal cliques of size 21, eight of size 22 and twenty of size 40. The next calculation shows that all possibilities either map to the 21-cycle or fail the degree and edge requirements.

For $n=42$ add the final vertex $z$. Try every subset of at most four neighbors in the subdivision, excluding pairs linked by an odd walk shorter than 19. At least 25 edges are needed between the chords and these attachments, in addition to the 44 base edges.

First attempt to map the subdivision with **every** chord of the maximal clique present. If successful, the same map works after omitting any of them. A labeling extends to $z$ whenever all neighbor images differ pairwise by zero or $\pm2$, since these labels then lie in the two neighbors of a single residue. This works for 5,060 cases. Otherwise recompute parity distances with $z$ and all its incident edges, discarding chords that would close an even walk shorter than 20. This leaves too few edges in 2,462 cases. Another 102 cases admit a map with all remaining chords. The routine verifies every edge of every returned map directly.

For the other 1,760 cases, 1,448 have fewer than eleven vertices of degree at least four even before omitting any chords. In each remaining case at most two chords can be omitted while retaining 69 edges. The program tries every such omission. None respects the maximum degree of four and retains eleven full vertices. This completes the proof.

## Verification

Run the following here with Python 3.10 or later and NumPy, keeping assertions enabled. The first command includes the optional endpoint test. The second runs the subdivision and ladder computations and should match [trace.txt](trace.txt).

~~~sh
python3 -B ../double21/check.py
python3 -B check.py
~~~

The earlier linked proofs have separate replay instructions. In particular the 301 distinguished-site searches and the five-block search are separate calculations.
