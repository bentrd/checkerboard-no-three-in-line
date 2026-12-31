# A shortest odd cycle of length at most 23 on side 28

Suppose a legal 43-set exists on one color of the 28 by 28 square. Form a graph by joining two of its sites if they share a row, column or diagonal of slope $\pm1$. Call these the principal lines. **This graph must contain an odd cycle of length at most 23.** The existence of such a set remains open.

The [two-pair result](../odd28/README.md) and [retraction lemma](../odd28/girth.md) already give a shortest odd cycle of length at most 25. Here we exclude equality. A cycle of length 25 can still occur if there is a shorter odd cycle.

## Why three consecutive groups are necessary

If the shortest odd cycle has length 25, the graph maps to that cycle with edges going between consecutive layers. The [gap classification](../odd28/girth.md#what-equality-at-25-would-require) gives either seven singleton layers with five or six short gaps between successive singletons, or eight with seven short gaps. A short gap consists of two layers of two sites each. There are at most two other gaps. With at least five short gaps split between at most two runs, some run has length at least three.

A short gap together with its endpoints forms one block of six sites. With layer sizes $1,2,2,1$, every edge between successive layers occurs, and no other edge occurs within the block. Each of the four middle sites has degree exactly three in the entire graph, as proved by the two-pair calculation. The three consecutive blocks share endpoints and give **16 sites** with layer sizes
$$
                      1,2,2,1,2,2,1,2,2,1 .
$$
Each shared endpoint must use two directions from each block. Any further site must avoid every principal line of the fourteen interior sites and every secant through any two of the sixteen.

## Prices and unavoidable losses

By reflection it suffices to use the even color. Let $p_\ell$ be the positive part of the corresponding integer price from [prices.py](../prices.py), and put $w_i=\sum_{\ell\ni i}p_\ell-694$. These are nonnegative, checked directly in [chains.cpp](chains.cpp). For any legal 43-set $T$,
$$
  \sum_{i\in T} w_i + \sum_\ell p_\ell(2-|T\cap\ell|)
               = 2\sum_\ell p_\ell - 43\cdot694 = 762.
$$

Give each block a charge equal to $w_i$ at each endpoint and $2w_i$ at each middle site, plus twice the price of the unused principal direction at each middle site. A shared endpoint contributes only twice across a chain. A middle site's unused line is a singleton in $T$, so no other site pays for that vacancy. The combined charge of the three blocks is therefore at most 1,524.

After joining two or three blocks, form $U$ consisting of the selected sites $J$ and every remaining site avoiding the forbidden principal lines and secants of the current chain. For each family of parallel principal lines it is necessary that
$$
             \sum_{\ell\text{ in family}}\min(2,|U\cap\ell|)\ge43.
$$
It is also necessary that
$$
             \sum_{i\in J}w_i+\sum_\ell p_\ell(2-|U\cap\ell|)_+\le762.
$$
This second test starts afresh. It makes no additional deduction for a middle site's singleton vacancy already included in this sum.

## Exhaustion

Label sites by $14x+\lfloor y/2\rfloor$ with $0\le x,y\le27$. The C++ program first fixes the two sites of the first double layer in increasing index order. Both sites of the second double layer and the initial singleton are common neighbors of that pair. The final singleton is a common neighbor of the second pair. These choices exhaust every directed block with both internal pairs sorted. The program checks all six sites for the required principal edges and nonedges and tests for collinearity by integer determinants. Exactly 1,810,128 directed blocks pass the individual charge bound.

Bucket the blocks by initial site and pair of directions used there. Extend a chain by looking up its last site and the complementary pair of directions. All new sites must avoid old secants and principal lines through old sites other than the shared endpoint. Check each old site against the new secants as well. This enforces the full no-three condition across blocks. When testing arbitrary completions instead of additional blocks, allow principal lines through either exposed endpoint.

The first endpoint can be made the smallest index among the images of both outer endpoints under the four color-preserving symmetries, by reversing the chain and applying one symmetry. Ties are retained. The [recorded trace](trace.txt) gives the following counts. These count branches, without requiring unique symmetry representatives.

| Blocks | Within charge | Pass site mask | Pass symmetry and all secants | Pass remaining capacity and prices |
|---:|---:|---:|---:|---:|
| 1 | 485,776 | 485,776 | 485,776 | 485,776 |
| 2 | 58,177,941 | 6,556,622 | 5,584,131 | 1,715,600 |
| 3 | 114,240,929 | 848,657 | 321,871 | 24 |

## The last 24 certificates

For each surviving chain $J$, let $V=U\setminus J$. Give each principal line a nonnegative integer $q_\ell$ and take $D=100000$. For every subset of $V$ that can be added legally, the number of additions is at most
$$
 \frac1D\left(\sum_\ell q_\ell(2-|J\cap\ell|)
             +\sum_{i\in V}\left(D-\sum_{\ell\ni i} q_\ell\right)_+\right).
$$
Indeed, the incident prices and the positive shortfall cover $D$ per added site. Even allowing fractional weights from zero to one on the remaining sites, with principal line capacity two, this bound holds. The maximum bound across the certificates, **including** the sixteen original sites, is $42.34949$. This excludes all completions to 43 and proves the claim.

The prices were found by linear programming. Verification needs only integer arithmetic. Each [candidate](candidates.txt) begins with the sixteen indices, followed by the combined charge and the number of remaining sites. Each [certificate](bounds.txt) gives the sixteen indices and 111 prices in order of increasing $x$, $y$, $(x+y)/2$ and $13+(x-y)/2$ within their respective families.

## Reproduction

Run in this directory with Python 3.10+ and GCC with C++17.

~~~sh
python3 -B check.py
python3 -B check.py --replay
~~~

Both commands verify the last 24 certificates, independently rebuilding the allowed sites and checking all triple determinants, layer adjacencies and line prices. The second also compiles the exhaustive search with signed overflow checks, compares the four recorded counts at each depth and checks all resulting chains. For the input structural lemmas see the [earlier replay](../odd28/README.md#replay).
