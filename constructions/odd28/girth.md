# A shorter odd cycle from the number of indispensable sites

On side 28 join sites of a hypothetical legal 43-set when they share one of the four principal directions. Assuming the [two-pair calculation](README.md), **this graph must contain an odd cycle of length at most 25**. The bound here concerns the original graph. After deleting one edge, or deleting a vertex while leaving some odd cycle, the new bound is 27.

The argument works by mapping a graph to its shortest odd cycle. In fact the following lemma applies to any simple graph, without geometric assumptions.

## A retraction lemma

Suppose a graph $G$ on $m$ vertices has shortest odd cycle $C$ of length $g$ and $m\le 2g-3$. Then $G$ admits a homomorphism to $C$ fixing every vertex of $C$. Consequently at least $2g-m$ vertices belong to **every** odd cycle in $G$.

**Proof.** The cycle $C$ has no chord, as that would create a shorter odd cycle. Label its vertices by the residues modulo $g$ in cyclic order. Each connected component $H$ outside $C$ is bipartite since it contains at most $g-3$ vertices. Components which miss $C$ entirely can map to any edge.

Consider one of the other components, of size $r\le g-3$. For every attachment edge to $C$, append a new leaf at its endpoint in $H$. Give the leaf the label of the other endpoint on $C$. Keep all these leaves distinct, including ones with repeated labels. Bipartition the enlarged component. Lift each leaf label to a residue modulo $2g$ of the parity prescribed by its bipartition class. This lift is unique because $g$ is odd.

For two leaves at distance $d$ the circular distance $D$ of the lifted labels is at most $d$. Indeed $d\le r+1<g$, and $D$ has the same parity as $d$. Reducing modulo $g$, the two arcs on $C$ have lengths $D$ and $g-D$, allowing a zero arc. If $D>d$, the arc of length $g-D$ and a path between the leaves give an odd closed walk of length $g-D+d<g$. It contains an odd cycle, a contradiction.

All lifted labels lie in a single open semicircle. Otherwise, since there is no antipodal pair, some three labels surround the center. This follows by taking their convex hull and triangulating it. The three pairwise circular distances then sum to $2g$. Take a spanning tree of $H$ and add the three leaf edges. The three tree distances sum to at most twice its number of edges, which is at most $2(r+2)<2g$. This contradicts the preceding distance inequality.

Unwrap the semicircle and write $b_\ell$ for the resulting integer labels. Their ordinary distances are now the circular distances. Assign every vertex $v$ in the enlarged component the integer
$$
       h(v)=\min_\ell \big(b_\ell+\operatorname{dist}(v,\ell)\big).
$$
This agrees with all leaf labels by the distance inequality. It changes by at most one on an edge, and every term at a given vertex has the parity of that vertex. Thus it changes by exactly one. Reduce modulo $g$ and identify each leaf with its prescribed vertex on $C$. Doing this independently for every component proves the homomorphism claim.

The image of an odd cycle must use every vertex of $C$, since omitting one confines the image to a bipartite path. At least $2g-m$ vertices of $C$ have singleton preimage, as only $m-g$ vertices can join the original cycle vertices in those preimages. Each singleton therefore lies on every odd cycle. This proves the lemma.

## Applying the lemma

Suppose $G$ is the principal graph of a finite no-three-in-line configuration, contains an odd cycle, and remains nonbipartite after deleting any one edge. The [indispensable-site bound](README.md#at-most-nine-indispensable-sites) says that the number $k$ of vertices common to all odd cycles satisfies $k\le2$ or $13k\le11m-5|E(G)|$. The lemma therefore gives the general inequality
$$
                g\le \max\left\{(m+2)/2,\ (24m-5|E(G)|)/26\right\}.
$$
Indeed when $2g>m+2$ one has $k\ge2g-m>2$ and the second term applies.

For a 43-set the graph has at least 69 edges and remains nonbipartite after deleting any one of them, by the two-pair calculation. If $g\ge27$, the retraction lemma gives at least eleven indispensable vertices. The upper bound is nine, so $g\le25$. Even the weaker upper bound of ten, which omits the eight-site test, suffices here.

## A direct bound using the two-pair calculation

There is a second proof that also handles single deletions. Suppose a graph on an odd number $m\ge11$ of vertices has at least two edges in every set of $(m+1)/2$ vertices. It is nonbipartite. Its shortest odd cycle satisfies
$$
                          g\le 3m/5 .
$$
For $2g\le m+2$ this follows immediately. Otherwise use the retraction lemma. A fiber is the set of vertices mapped to a given cycle vertex. Write $a_i$ for the fiber sizes and
$$
 d_i=\frac{m-1}2-\sum_{j=0}^{(g-3)/2} a_{i+2j}.
$$
The alternating sets in the sum are independent. Thus $d_i\ge0$, and $a_{i-1}=1+d_i+d_{i+1}$. In particular two singletons separated by just one fiber force that fiber to be a singleton. Adjacent singletons are impossible since deleting their only edge gives a map to a path and hence a bipartition. The larger part would have at most one edge in the original graph. Thus $2g-m\le g/3$, as required. At $m=43$ the largest possible odd value under this bound is 25.

## An odd cycle of length at most 27 after a deletion

Let $H$ be the graph after deleting one edge of the principal graph or after deleting one vertex, in the latter case assuming $H$ is still nonbipartite. In both cases its shortest odd cycle has length **at most 27**. This improves the degree bound of 29 in the [two-pair argument](README.md). In particular this improvement applies to at least 34 of the vertex deletions.

Write $n=|V(H)|$. For an edge deletion $n=43$ and $H$ has at least 68 edges. For a vertex deletion $n=42$ and $H$ has at least 65 edges. Suppose a shortest odd cycle $C$ in $H$ has length $g\ge29$. Use the retraction lemma on $H$.

**No three successive fibers are singletons.** Otherwise remove the middle vertex $v$. The remaining fibers alternate in two independent sets along a path. Restoring $v$ to either set adds at most one edge to that set in $H$.

* For a vertex deletion one of the sets has at least 21 vertices. Adding $v$ contradicts the two-pair conclusion.
* For an edge deletion the two sets have 21 vertices each, since 22 independent vertices of $H$ are impossible. Adding $v$ to either set gives 22 vertices. The deleted edge cannot be internal to both enlarged sets since they intersect only at $v$. Again the two-pair conclusion fails.

Let $L$ be the number of nonsingleton fibers, in $q$ runs around the cycle. There is at least one singleton. We have $2q\ge g-L$ and $L\ge g/3$. Let $r=n-g$. There are at most $r-L$ fibers of size three or more.

For the vertices outside $C$ put $\Delta=\sum_{v\notin C}(4-\deg_H(v))$. Each run of length one contributes at least two since every extra vertex there has only two possible neighbors. In a longer run an extra vertex at either end has at most three possible neighbors if the next fiber inside the run has size two. That end contributes at least one. Each fiber of size at least three can spoil at most two such end contributions. Hence
$$
  \Delta \ge 2q-2(r-L)\ge g+L-2r\ge 11 .
$$
The last inequality uses $g\ge29$, $L\ge10$, $r\le14$. The sum of degrees on $C$ is at most $2n$, since each vertex outside it has at most two neighbors on it. Therefore
$$
          2|E(H)|\le 2n+4r-\Delta\le6n-4g-11 .
$$
This gives at most 65 edges when $n=43$ and at most 62 when $n=42$, contradicting the lower bounds in both cases.

## What equality at 25 would require

For a shortest odd cycle of length 25, list the preimage sizes $a_i$ under the homomorphism in cyclic order. There are exactly three possible lists of the gaps between consecutive singletons, up to permutation. The table shows the intermediate sizes in each gap, omitting the two endpoints.

| Number of singletons | Gaps of type $(2,2)$ | Other gaps |
|---:|---:|---|
| 7 | 5 | $(2,2,2,2)$ twice |
| 7 | 6 | $(2,2,2,2,2,2)$ |
| 8 | 7 | $(2,3,2)$ |

To see this, write $d_i=21-\sum_{j=0}^{11} a_{i+2j}$. These alternating groups are independent sets, so $d_i\ge0$. Since the two groups starting at $i$ and $i+1$ cover all but fiber $i-1$, we have $a_{i-1}=1+d_i+d_{i+1}$. In other words, the 18 sites in excess of one per fiber come in adjacent pairs, repeated pairs allowed.

Two adjacent singleton fibers would make an edge indispensable. Indeed removing the only edge between them permits a homomorphism to a path. Two singletons with just one intervening fiber would force that fiber to be a singleton as well by the displayed identity. Thus singletons are separated by at least three edges. There are at least seven since there are only 43 sites, and at most eight by separation. In the case of seven, every other size is two and each gap is tiled by the adjacent pairs, so every gap has even length. With eight singletons there are seven gaps of length two and one of length three. The only surplus site above two must be in the latter gap, and the adjacent pairs force it into the middle.

**Six-site patterns.** In any run with sizes $1,2,2,1$, the six sites induce a complete bipartite graph with parts of size three and just one edge missing. Indeed deleting the first singleton leaves two alternating independent classes, each of size 21. Adding the singleton to either class forces at least two neighbors there. The degree bound gives exactly two in each, so it is adjacent to both sites of the following fiber. Similarly the last singleton joins both sites of the preceding fiber. Now in the graph missing the first singleton, each site of the first double fiber must have two neighbors in the opposite alternating class by the two-pair calculation. These must be the two sites of the second double fiber. No other edges are possible by the homomorphism. In particular all four middle vertices have degree exactly three in the entire graph.

Consequently at least twenty sites have degree exactly three, and there are at least three vertex-disjoint induced copies of this six-site graph. For the latter, mark the short gaps on the cycle of singletons. At least five edges are marked and at least one is unmarked by the table. The marked edges form paths, on which a matching takes at least half the edges. This argument imposes necessary conditions only.
