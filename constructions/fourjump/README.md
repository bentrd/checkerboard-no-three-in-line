# A 26 by 28 construction and four-site jumps

On a 26 by 28 board **each color admits 41 sites** with no three collinear. Files [26x28-0.json](26x28-0.json) and [26x28-1.json](26x28-1.json) give the coordinates. Each row or column has zero-based indices. The verifier checks all 10,660 determinants on each color. This is a lower bound.

There are **2,945 labeled legal placements of 41 sites** on one color of a 27 by 28 board in the search below, with at least 1,469 Euclidean congruence classes. Distinct multisets of squared distances certify this last count. Exactly one of the 1,474 listed representatives fits in a translated 26 by 28 board.

The square search gives **2,164 labeled legal placements of 42 sites** in **604 mutually noncongruent classes** per color on the 28 by 28 board. Any hypothetical legal 43-set shares at most **35 sites** with every reached placement, including the 201,384 square 41-sets in the table below. This last assertion uses additional tests beyond the component searches.

Unrestricted existence of a 42-set in the 27 by 28 rectangle or a 43-set in the square remains open here.

## Verification

Run the following in this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B check.py
python3 -B check.py --full
~~~

The static check covers the placements, maximality under single additions, counts of listed representatives and consistency with the traces. The second runs the component searches and additional overlap tests. It needs GCC with C++17 and AVX-512, including VL and VPOPCNTDQ. Only the replay checks exhaustiveness. No external data files are needed.

## Results per color

| Board | Minimum size m | Inputs after symmetry reduction | Reached m-sets | Reached (m+1)-sets | Reached (m+2)-sets |
| --- | ---: | ---: | ---: | ---: | ---: |
| 27 by 28 | 40 | 3,549 | 599,639 | 2,945 | 0 |
| 28 by 28 | 41 | 3,524 | 201,384 | 2,164 | 0 |

An input stands for its entire symmetry orbit. In each row placements have at least m sites, and successive placements must share at least m−4. The table counts every reached legal set, with the extensions to intermediate placements with violations described below.

For the rectangle, start with the first 40 indices from each listed 41-set of [rectstarts.txt](rectstarts.txt) and the first 40 of each sorted symmetry image from [all42.txt](all42.txt), discarding duplicates up to reflection. The square inputs have at most two sites in the last column, so their first 40 indices survive that boundary trim. This gives exactly [rect40.txt](rect40.txt). The rectangle outputs of size 41 are in [rectsets.txt](rectsets.txt). For each image the verifier checks that at most one site on the omitted edge can be added. If there were two available, both could be added together since their common line is the empty column.

For the square, start with the first 41 indices from each of the 602 square representatives in all42.txt and all images of the rectangle 41-sets, discarding repeats up to square symmetries. The outputs of size 42 are in [squaresets.txt](squaresets.txt). Two more classes arise here.

The first line of each component trace gives the input count, number of reached components after identifying symmetries and number of m-set orbits. The second reports labeled counts at sizes m and m+1, then the number of (m+1)-set representatives. The final line groups the labeled m-sets by the number of sites that can be added individually, with a final bin for seven or more.

## Why the overlap bound also applies to the square

On the rectangle, every legal 42-set must share at most 35 sites with any reached placement by the component result. For a hypothetical square 43-set, trim the last column. At least 41 sites survive, and any shared sites with a rectangle placement survive. If 36 are shared, the trimmed placement is reached in the rectangle. It cannot have 42 sites. If it has 41 it cannot have two available additions on the trimmed edge, again impossible. This argument applies to images under every square symmetry.

On the square the component result first gives an overlap limit of 36. To check equality, suppose a reached legal 42-set S and a legal 43-set T share exactly 36 sites. Then T drops six sites from S and adds seven. Each newcomer must have between three and six blocking pairs in S. At most six follows from the matching property below. If a newcomer has at most two blockers, remove at most two sites of S outside T, one per blocker, and add it. The resulting legal placement has size at least 41, is reached from S, and shares 37 sites with T. This contradicts the component result.

The program [six.cpp](six.cpp) therefore enumerates six deletions for each reached 42-set representative and tests seven additions from the sites with three to six initial blockers. It finds none. For reached 41-sets with an available addition, any 36 shared sites would survive on passing to a reached 42-set, already excluded. For the other reached 41-sets, the FIVE mode of [closure.cpp](closure.cpp) tests five deletions and seven additions. A newcomer would need at least two blockers, since removing at most one blocker endpoint and adding the newcomer gives the same contradiction. Neither test assumes the hypothetical 43-set lies in the searched components.

Both programs use four bit planes for the remaining blocker counts, setting a sentinel of 15 for excluded candidates. A single deletion removes at most one blocker per candidate. The sentinel therefore cannot reach zero. The mask for deleting an old site consists of its original blocking incidences except for any involving previously deleted partners. Before the last deletion, at least seven candidates must have count at most one. After the last deletion at least seven must have count zero. For these, recursive insertion tries sites in order and removes all later sites collinear with any pair containing the inserted point. The supplementary trace fields count inputs or maximal 41-set orbits, final deletion choices after the first filter, then calls to the insertion routine after the second filter.

A sparse search can compute connected components of legal one-color placements of size m under replacement of up to four sites. It need not enumerate all the edges.

In the 27 by 28 run m = 40, all sites have even coordinate sum, and the index of (x,y) is 14x + floor(y/2) for 0 ≤ x ≤ 26 and 0 ≤ y ≤ 27. The nontrivial color-preserving symmetry is reflection about x = 13. Reflection about y = 13.5 gives results for the other color. In the 28 by 28 run m = 41 and the four color-preserving symmetries are generated by half-turn and transposition.

## The graph represented by the search

Fix the maximum jump r in {3,4}. In each component, allow legal sets of any sizes at least m provided successive sets share at least m−r sites. A move of this kind can be simulated on m-sets. Extend any shared m−r sites to an m-subset on each end. These m-subsets are equal or adjacent. The m-subsets of any legal set are themselves connected via single replacements. Thus one m-subset per seed suffices.

At every reached m-set check all compatible pairs of available additions. Two available additions work together precisely when their line contains no member of the m-set. If no pair works, no legal (m+2)-set shares m−r sites with any reached placement. This does not exclude other components.

More generally put d(B) = sum over all lines of max(0, |B on the line| − 2). The same conclusion holds when intermediate sets B need only satisfy |B|−d(B) ≥ m and have a legal common (m−r)-subset across each move. In particular any pair of consecutive sets of this kind with at most r deletions and r insertions works. Its intersection I satisfies |I|−d(I) ≥ m−r, so one can remove excess sites from lines to find a legal common subset.

Indeed, inside B every legal set of fewer than m sites can be extended one site at a time to m sites. The outside sites blocked by two selected points lie on lines already occupied twice, so there are at most d(B) of them. All legal m-subsets of B are connected by one-site replacements. For each line with excess, mark exactly that many of its sites. The unmarked sites form a legal set of size at least m. Any legal m-subset avoids the marks under some choice. Choices can be changed one mark on one line at a time. Consecutive choices leave at least m−1 common unmarked sites, so their two connected families of m-subsets coincide in a vertex or have adjacent vertices.

## Reducing the edges that must be tested

Write a move as S → T = S − X + Y, where X and Y are disjoint k-sets of removed and inserted sites. If nonempty proper subsets X′ of X and Y′ of Y, of equal size, yield a legal S′ = S − X′ + Y′, then the path S → S′ → T uses two strictly smaller jumps. By induction on k we only have to generate an edge when there is no such shortening.

A point p outside legal S is blocked by a matching of pairs in S, namely the pairs collinear with p. Two different blocking pairs sharing a site would give three collinear sites in S. Write b(p) for the size of that matching. If p is in Y its matching must be hit by X, hence b(p) ≤ k. If b(p) = 0 or 1, dropping just one suitable site of X suffices to admit p. Thus in a jump of length k ≥ 2 without a shortening every newcomer has 2 ≤ b(p) ≤ k.

For each such p choose one endpoint of every blocking pair. Each of the 2 to the power b(p) choices is a release set R. Store p in the list E(R), indexed by the chosen old sites R. An outside candidate p with at least two blockers is individually admissible after dropping X precisely if it is in some E(R) for R contained in X. For each candidate X generated below form the union of those lists or a union restricted to the indicated sizes. Check k-tuples of distinct available sites by rejecting pairs on a line with a retained old site and rejecting collinear triples among the newcomers.

### One, two and three replacements

* At one replacement try all free sites and all sites with one blocker containing the deleted site.
* For two replacements both newcomers must occur in the same list E(X) on two old sites. Their mutual line must avoid S. If it contains a deleted old site, then that old site is one of the two chosen blocking endpoints for each newcomer. Its blocking partner is retained because the other deletion must hit a different matching edge. This contradicts legality.
* For three replacements try every nonempty three-site list and the lists on its three pairs. This covers any case with b = 3. Otherwise choose a releasing pair for each newcomer inside X. The three pairs are either a triangle or include a repeated pair. Generate all triangles of nonempty pair lists, and for each list containing at least two sites try every third deletion.

### Four replacements

* If any b = 4, use the nonempty four-site lists and all sublists.
* If all b ≤ 3 and some b = 3, start with a nonempty three-site list on R and try a fourth deletion completing R. Include the two- and three-site lists inside X.
* If all b = 2, choose a releasing pair for each of the four newcomers. Four distinct pairs on four old sites give a triangle or a four-cycle. For each triangle of nonempty pair lists, try any fourth deletion. For each four-cycle, check the union of the six pair lists on its vertices.
* If two newcomers use the same release pair P, their mutual line has to hit S, or deleting just P and adding that pair of newcomers gives a shortening. For each P with this conflict in its list, try every third deletion and then any fourth deletion.

For efficiency the fourth-deletion loop uses a necessary condition. For R of size three let h be the number of distinct candidates already released on R by lists of sizes two and three. When adding d to R, the only new lists of those sizes are the three pairs and three triples using d. If h ≥ 4, try every d outside R. Otherwise at least 4−h newly released candidates are needed. Include every d for which some new list contains more than one candidate. For every other d require at least 4−h nonempty new lists. Membership masks over d allow the six-list test by bit operations. This is a safe upper estimate even if a candidate occurs in several lists.

## Implementation and counting

The program closure.cpp uses bit planes for the matching sizes and one bit mask per selected site showing where that site occurs as a blocking endpoint. At a fixed selected site, different selected partners give distinct lines and the lists of remaining sites of those lines are disjoint. A removal subtracts this mask and toggles the affected pair lines from the retained partners' masks. An insertion reverses the update. Slopes through a candidate are normalized by the greatest common divisor and sign. Packing the primitive direction (a,b) as 100a+b distinguishes the directions since |b| ≤ 27. This pairs the matching endpoints.

Each column has at most two occupied sites. Their sorted positions in the column, padded with 15, fit in a byte. A lookup uses the smallest hash over the symmetry images and breaks ties by comparing the full arrays of column bytes. It compares all bytes before discarding any state as already seen. The hash affects only ordering and lookup speed. All reached representatives are expanded. Depth-limited calls put pending states on a stack. Storage limits and index bounds abort the computation if exceeded. Assertions must remain enabled.

Include the symmetry images of every seed. Moves and legal extensions commute with symmetries. Each reached orbit contributes its size by orbit-stabilizer, with a stabilizer test comparing complete boards. Each labeled (m+1)-set is counted m+1 times as a one-site extension of a reached m-set. All of its m-subsets lie in the same component, proving the multiplicity.

The counts and the absence of a witness refer only to the searched components.
