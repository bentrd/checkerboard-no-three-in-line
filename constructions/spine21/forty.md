### The 40-vertex case

Here a full site has degree four. Each retained maximal clique of 18 additional edges gives, together with the 42 edges of the subdivision, a Möbius ladder on 40 vertices. The [verifier](forty.py) recovers a cyclic order by removing the edges lying on two four-cycles, and directly checks the full list of edges against this order. The rim edges $i\sim i+1$ belong to the subdivision. The only possible omissions are antipodal rungs $i\sim i+20$, with indices modulo 40. At most three are omitted, since the three outsiders have degree at most four and the graph has at least 69 edges.

Write $T_i=\{i-1,i+1,i+20\}$ for the neighbors in the complete ladder. For two rim vertices $a,b$ use cyclic distance $d(a,b)$. We can certify a walk of length at most $t$ of the same parity as $t$ if the direct rim path works. For the other parity, a walk crossing the rung at $j$ has length
$$
      d(a,j)+1+d(j+20,b).
$$
If at least four distinct undirected rungs give a suitable walk, at least one such walk survives. We use only these sufficient tests.

An outsider cannot have two neighbors joined by a certified odd walk of length at most 17, since closing it would give an odd closed walk shorter than 21. Checking the 40 vertices gives exactly 40 possible triples of neighbors, namely the $T_i$, and no quadruple.

The graph on the three outsiders has at most two edges since it contains no triangle. With $t$ attachments between the outsiders and the ladder, at most $t$ ladder vertices are full. Reaching [eleven full vertices](../extras28/one.md) therefore permits only two cases.

* One edge among the outsiders and three attachments at each outsider.
* A path on the outsiders with attachment counts $3,2,3$ in path order.

Both attain the bound exactly. Consequently all attachments land at distinct ladder vertices of original degree three, so each of these vertices has its whole ladder neighborhood.

There are 700 unordered pairs of disjoint triples $T_i,T_j$. In every pair some two sites, one from each triple, have a certified odd walk of length at most 15. This rules out the path case, since the two end outsiders and the middle outsider would close it with four edges.

For the two adjacent outsiders $u,v$ in the one-edge case a certified even walk of length at most 16 would close with three edges. Just 60 pairs remain. Each has $i\sim j$ in the ladder. Write $T_i=\{j,x,x'\}$ and $T_j=\{i,y,y'\}$, named so that $x\sim y$. The verifier checks the induced edges on these eight vertices. The triples $\{i,u,y\}$ and $\{j,v,x\}$ form a complete bipartite graph. Site $y'$ meets exactly $j,v$ in that core, and $x'$ meets exactly $i,u$. The [optional endpoint test](../double21/README.md#both-sets-nonempty-and-degree-three) excludes this pattern regardless of whether $x'$ and $y'$ are adjacent. This finishes the 40-vertex case.
