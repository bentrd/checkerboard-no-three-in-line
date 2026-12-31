# No homomorphism to a 21-cycle

Assume a legal 43-set exists on one color of the 28 by 28 board. Its principal graph $G$ joins two sites if they share a row, column or diagonal of slope $\pm1$. **There is no map assigning its vertices to 21 cyclically ordered layers with every edge going between consecutive layers.**

This is the geometric half of the [odd girth bound of 19](../spine21/README.md). It uses the [two-pair result](../odd28/README.md) and [distinguished-site search](../deletion28/README.md).

## Forced blocks

Suppose such a map exists. Every layer is used, otherwise $G$ maps to a path and is bipartite. A singleton layer would similarly make $G$ bipartite upon deletion of one vertex. Thus each layer has at least two sites. Let layer 0 have three and the other 20 layers have two each.

For each $i=1,\ldots,10$, omit layers $2i-1$ and $2i$ and take alternating layers of the remaining path, including both ends. This gives ten layers including layer 0, an independent set $I_i$ of 21 sites. Each omitted site has at least two neighbors in $I_i$, since every 22 sites have at least two principal edges. All those neighbors belong to the adjacent end of the path.

Consequently each pair of layers
$$
 (2,3), (4,5), \ldots, (18,19)
$$
induces a complete bipartite graph $K_{2,2}$, called a block here. For **each** of its four sites $v$ there is an $I_i$ excluding it in which the other pair of the block are exactly its two neighbors. This follows by omitting the successive layers ending or starting at the layer of $v$.

The distinguished-site search excludes a specified pair of directions at each tested site for precisely this situation. Its extension search made no assumption on the remaining 21 sites. Apply only the tested side of each split, transported by the four board symmetries preserving the even color. The program converts the bit order in the ledger (sum, difference, column, row) to (column, row, sum, difference). Only transposition and its composition with the half-turn swap column and row.

Between any two consecutive blocks the two boundary pairs must have a matching of size two. Otherwise every edge between those layers is incident to one common site, or there are no edges. Removing that site or none at all would give a homomorphism to a path.

## Prices and four successive links

Use the positive parts $p_\ell$ of the line prices from [prices.py](../prices.py), and the site costs $w(v)=\sum_{\ell\ni v}p_\ell-694\ge0$. At capacity one the total cost of the 21 sites of $I_i$ plus the prices of every missed line is 728. At capacity two for the full placement the analogous sum with a price per vacant slot is 762.

For a pair of sites in one layer of a block, consider the alternating set that omits that pair. Their four unused principal lines are distinct and missed by the alternating set. The four edges of the block therefore have prices summing to at least $2\cdot694-728=660$.

At each of the eight links between the nine blocks, charge the site costs of its four sites and the price of every unused principal direction at those four sites. All their possible neighbors are in the two blocks. An unused direction corresponds to one vacancy on a line containing only that site. These charges are disjoint between links. Some four consecutive links cost at most 381, by considering the first four and the last four. Choose the orientation so that the first two links cost at most 190, using integrality. The resulting chain contains **five blocks and 20 sites**.

## Exhaustion

The program sorts the two sites of each layer and constructs every ordered block satisfying the tests above. It links blocks in both orientations by generating the two possible matching assignments, keeping only the index-ordered assignment if both work. There are no principal edges between nonconsecutive layers. The tests for every new site against earlier pairs and every new pair against earlier sites forbid all collinear triples. The first pair can be moved by symmetry so that its smaller index is the minimum over its four images.

The 16 sites in the eight interior layers have no neighbors outside the chain. For each chain forbid their principal lines and every secant through two of the 20 sites. If fewer than 23 other sites remain, reject the chain. Otherwise charge the 20 sites and the prices of slots that can no longer be filled on each principal line. An additional site costing more than the remaining budget can be removed and the test repeated. The sum of available capacities in each direction must also reach 23.

The computation retained 241,016 directed blocks and 23,647,356 directed links. At length four it checked 228,972 chains. Exactly 199,938 were rejected by the site count and 29,034 by the price bound. Zero survived. See [the trace](trace.txt).

## Verification

Run the following here after checking the ledger in the neighboring deletion28 directory. The input reads only the site coordinates and the tested mask. The source requires GCC with libstdc++ and C++17.

~~~sh
python3 -B ../deletion28/replay.py --emit > /tmp/linked-input.txt
g++ -std=c++17 -O3 -march=native -ftrapv linked.cpp -o /tmp/linked
/tmp/linked < /tmp/linked-input.txt 2> /tmp/linked-trace.txt
diff -u trace.txt /tmp/linked-trace.txt
~~~

There are no time limits in the search. Assertions must stay enabled.
