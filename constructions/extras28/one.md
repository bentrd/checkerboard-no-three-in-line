# At least eleven full points on side 28

**Every legal 43-point set on one color of the 28 by 28 board has at least eleven full points.** The 14 restricted searches finished with 4,733,085,249 recursive visits in total. This gives at least 35 ways to remove two full points simultaneously and at least 27 ways to remove three, retaining all four partners of every removed point.

A point is full when its row, column and both diagonals each contain two selected points. A single is a line in one of these four directions containing exactly one selected point. A selected point is nonfull precisely when it meets a single.

## Why these 14 searches suffice

A 43-set with at most ten full points has at least 33 nonfull points, hence at least 33 singles. Each direction has an odd number of singles, since the total is 43 and a line holds at most two points. The combined count is even, so there must be at least 34 singles. The [margin enumeration](holes.md) using the initial 74,047 diagonal profiles gives exactly 14 assignments in this range up to the board symmetries. Each has exactly 34 singles.

For any site v let w(v) count the singles through it. The sum of w(v) over the nonfull points is 34. Hence the sum of w(v)−1 over these points is at most one. Every site with w≥3 is forbidden, and at most one site with w=2 may be selected. Conversely, in any of the 14 assignments these restrictions force at least 33 nonfull points. They cover both nine and ten full points and require no earlier exclusion ledger.

## Replay

From the repository root, with assertions enabled, use Python 3, GCC, libstdc++ and a processor with AVX-512BW and AVX-512DQ.

~~~sh
python3 -B extras28/one.py
~~~

For a single assignment, for example the seventh, run

~~~sh
python3 -B extras28/one.py --case 7
~~~

The script regenerates the 74,047 profiles with [the initial sieve](../sieve28/README.md), passes them to [holes.py](holes.py) and checks the resulting assignments against the ledger. The five fields in one.txt are the one-based assignment number, the zero-based profile ID, the nonnegative-budget indicator, the search-tree indicator and the number of recursive visits. Several assignments have the same profile ID. The assignment number determines the full vector of 111 line counts.

The replay unpacks the verified integer price bank, builds [one.cpp](one.cpp) and runs each requested assignment to completion. The driver uses the [complete-margin search](../alternative28/README.md) with the fixed populations in place of its outer enumeration. Both versions use the same affordability, residue, line-capacity and collinearity tests. The two indicators must both be one, and the actual number of recursive visits must equal the recorded count. A witness ends the search with exit code 42. A visit count never limits the search.

## The two branching rules

Call a site with w=2 special and one with w≤1 ordinary. Remove the sites with w≥3 at the start. In assignments 7, 8 and 9 the basic version searches the combined mask. Selecting a special site immediately deletes every remaining special site.

For the other assignments the build adds `-DSPLIT_OVERLAP` and uses [branch.h](branch.h). It maintains disjoint masks of available ordinary and special sites. The availability counters cover ordinary sites only. The demands count how many more sites of either kind must be selected. There are also exact demands on the residue classes modulo 3 and 4.

* If any demand exceeds its ordinary availability, the one allowed special site must belong to every deficient class or line. Intersect the special mask with all of them and try each surviving site. Continue with the ordinary search, leaving out every other special site. Any deficit that persists after this selection is impossible.
* Otherwise choose a line with positive demand r and f available ordinary sites. Order the ordinary candidates on this line. Branch once for each of the first f−r+1 candidates, requiring it to be the earliest chosen ordinary site in that order. In each branch discard all preceding candidates. For each selection, update both masks. If the special mask empties, the ordinary search suffices.
* The remaining possibility skips all f−r+1 candidates, leaving only r−1 ordinary sites for this line. This requires a special site on the line. If any is available, recurse at the same depth with the reduced ordinary mask. The line now has a deficit, so the first rule applies immediately.

These cases cover every completion, including those using no special site. The same-depth call cannot repeat indefinitely. Every step either selects a site or removes at least one ordinary candidate.

## Simultaneous removals

Take any eleven full points and join two when they share one of the four lines. Each direction gives a matching of size at most five, so the edge count e is at most 20. At least 55−20 = 35 pairs are independent.

Write t for the triangle count and d(v) for the degrees. Each vertex of degree at most three belongs to at most d(v) triangles. For degree four, its closed neighborhood has five vertices. The four matchings give at most eight edges there, of which four touch the vertex. Again at most d(v) triangles contain it. Hence 3t≤2e.

An edge belongs to nine triples, two incident edges determine one triple, and three edges in a triple form a triangle. The inclusion–exclusion formula therefore gives the number of independent triples as

~~~text
165 − 9e + Σ_v binom(d(v),2) − t
    ≥ 165 − 9e + 6e − 66 − 2e/3
    = 99 − 11e/3 ≥ 25⅔.
~~~

Here binom(d,2)≥3d−6 for every integer d. This gives at least 26 independent triples.

In fact **26 is impossible**. Equality after rounding would require e=20 and equality in the binomial bound at every vertex, since one extra unit would give at least 27. Thus seven vertices have degree four and four have degree three. Substitution in the exact formula gives t=13. The sum over vertices of the degree minus the number of incident triangles is then 40−39=1, with each summand nonnegative. At least three of the degree-three vertices therefore have three incident triangles. Each lies in a four-clique.

A four-clique has at least two edges to the other seven vertices, since the four matchings give at most twelve edges among those seven. Consequently the clique contains at most two vertices of degree three. We need at least two four-cliques. Distinct four-cliques are disjoint, since one or two shared vertices would have degree greater than four, and three shared vertices would give nine edges on five vertices.

Two disjoint four-cliques contain at least three degree-three vertices between them, leaving at most five incidences with edges going outside the respective cliques. Each clique vertex has at most one outside neighbor. Any triangle meeting a clique without lying inside must therefore use two vertices of that clique. An outside vertex has at most two neighbors in the clique by the eight-edge bound on five vertices, so each such triangle consumes two distinct outside incidences that no other such triangle can use. There are at most two such triangles, eight triangles inside the cliques and at most one on the three other vertices. This contradicts t=13.

There are therefore at least 27 independent triples. Removing such a triple leaves a legal 40-set. Each removed site still has a partner on each of its four lines, and the three sites use distinct lines within each direction. This conclusion concerns removals from a hypothetical 43-set. These restricted searches alone do not exclude an unrestricted 43-set.
