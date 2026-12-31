# Keeping 39 sites in common on the 28 by 28 board

On either checkerboard color, start from any of the listed 42-site placements. Use any sequence of legal placements of size at least 40, requiring only that consecutive placements share at least 39 sites. **No such sequence reaches 43.** Every reached placement shares at most 38 sites with any hypothetical legal 43-set.

The search gives **2,164 labeled 42-site placements in 604 mutually noncongruent classes** per color. These include the earlier [968 placements](../paths/README.md). Every listed placement meets all four edges and is maximal under insertion. The [site lists](sets.txt) and static checks give this lower bound independently of the exhaustive calculation.

These results describe the part of the graph reached from the specified starts. Whether some other component contains a legal 43-set remains open.

## Counts and verification

| Size | Number on one color |
|---:|---:|
| 39, as subsets of reached 40-sets | at least 18,503,334,488 |
| 40 | 539,496,278 |
| 41 | 2,322,392 |
| 42 | 2,164 |
| 43 | 0 |

Counts at sizes 40 through 43 refer to all reachable legal placements. A legal 43-set elsewhere would increase the known lower bounds at sizes 40, 41 and 42 by at least 49,364, 3,612 and 172 labeled placements respectively. In particular it would imply at least 2,336 labeled 42-sets and 647 mutually noncongruent 42-sets per color. See the last section for the geometric argument.

Run these commands from the project root with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B level40/check.py
python3 -B level40/check.py --full
~~~

The first command verifies the listed 42-sets by exact integer arithmetic, their four-edge spans, their maximality, and the distinct multisets of squared distances. It checks consistency of the [trace](trace.txt). The second reruns the [closure program](closure.cpp) and compares the entire set of representatives and the counts. The replay needs GCC with C++17 and AVX-512 including VL and VPOPCNTDQ. Allow 8 GiB of memory. A failed allocation or storage limit prevents completion.

Use coordinates from zero to 27 and even $x+y$. A site index is $14x+\lfloor y/2\rfloor$. Transposition and the half-turn generate the four color-preserving symmetries of the square. Include all their images. Reflection across a horizontal midline transfers the conclusions to the other color.

The search uses the 305 original representatives in [paths/28.txt](../paths/28.txt) and 26 additional representatives in [additional.txt](additional.txt). Starting from the full output list gives the same reachable states, because every output is reachable from these inputs. The replay processes these two batches separately. A common 40-set orbit would put an input 42-set orbit from each batch in the same component, forcing a repeated 42-set orbit in the combined output. The verifier checks the combined list for repetitions, so the two traversals are disjoint and their counts add. The first 305 inputs alone reach 531,455,030 labeled 40-sets, 2,282,212 labeled 41-sets and 2,060 labeled 42-sets in 578 classes.

The first line of the trace reports the number of input representatives, number of reached components after identifying symmetries, number of reached 40-set orbits and number of directed single-site replacements among the labeled 40-sets. The second gives labeled counts for sizes 40 through 42 and the number of 42-set representatives. The final line groups labeled 40-sets by how many individual sites they can add, from zero to five and then six or more.

## Why size 40 suffices

Consider the graph on legal 40-sets where a move replaces one site. All 40-subsets of a legal placement of size at least 40 are connected by such moves. If two placements share 39 sites, we can extend those sites to a 40-set within each placement. These two 40-sets coincide or are adjacent. Conversely, every legal superset of a reached 40-set is reachable. Thus a single 40-subset of each input suffices. The resulting graph gives the exact answer even if larger moves and changes of cardinality are permitted as in the opening statement.

At each reached 40-set, test every triple of available additions. None works. A larger legal superset would contain a 43-set and is therefore also excluded. The common-site condition precludes even 39 shared sites between any reachable set and a hypothetical legal 43-set.

## Allowing line violations during a path

The same result extends to intermediate placements with collinear triples. For any one-color placement $B$ put

$$
d(B)=\sum_L\max(0,|B\cap L|-2),
$$

summing over the straight lines containing at least three sites of $B$. For example, four sites on one line contribute two. Allow every intermediate placement with $|B|-d(B)\ge40$ and require consecutive placements to have a **legal** common 39-subset. It is sufficient that the intersection $I$ satisfy $|I|-d(I)\ge39$. This condition on $I$ is automatic for single-site replacement moves between allowed placements. In particular a path of single replacements at size 43 may have $d(B)\le3$ throughout.

To see this, on each overfull line independently mark exactly its excess number of sites. Deleting the union of the marks gives a legal subset, proving the sufficient condition for $I$. If $|B|-d(B)\ge40$, every legal 39-subset of $B$ extends inside $B$ to a legal 40-subset. A blocked site lies on a line already containing two sites of the subset. Such a line blocks at most its excess in $B$, and there are more than $d(B)$ sites outside the subset.

All legal 40-subsets of $B$ remain connected under single-site replacements. For each fixed choice of marks, the 40-subsets avoiding the marks are legal and connected. Every legal 40-subset occurs for some choice because it omits at least the excess on each line. Choices of marks are connected by changing one mark on one line at a time. At each change the two sets of unmarked sites have at least 39 sites in common, so the two families of 40-subsets coincide in a vertex or have adjacent vertices. This proves connectivity. The legal 39-subset shared across a move now connects these families as before. Thus every reached intermediate placement also shares at most 38 sites with any hypothetical legal 43-set.

## Enumerating replacements and additions

For a currently selected 40-set, the pairs blocking a vacant site $q$ form a matching. Two such pairs sharing a selected site would be collinear with one another, contradicting legality. Keep the number of blocking pairs in five binary masks, since the maximum is 20. The zero-count sites are precisely the available additions.

At selected site $p$ keep the mask of vacant sites blocked by a pair involving $p$. For each selected partner, its line through $p$ contributes every other site on that line. The contributions are disjoint because different partner lines meet only at $p$. When replacing $p$, first subtract its mask from the counts. For each retained partner toggle the old pair's contribution out and the new pair's contribution in. Then add the new site's mask to the counts. Pair lines are computed by integer determinants. The exact choices to replace $p$ are the zero-count sites together with the one-count sites on its mask. Every such move is tried.

At a reached 40-set a pair of available sites is compatible precisely when its line contains no selected site. Three available sites work together precisely when every pair is compatible and the three sites themselves are noncollinear. The program stops on finding any legal 43-set. It saves each legal 42-set by its lexicographically least list under the four symmetries.

For the visited table, every column has at most two occupied sites. The sorted indices within a column range from zero to 13. Padding with 15 gives two four-bit entries, so a complete board occupies 28 bytes. The table selects an image by the smallest hash over the four symmetries, breaking ties by the complete 28 bytes. It compares all 28 bytes before discarding a repeated board. The hash affects only ordering and lookup speed. At recursion depth 256 new boards go on a pending list instead of descending further. All pending boards are expanded before another input is processed. Symmetries preserve every edge, so this traversal suffices for all labeled states when all images of the inputs are allowed.

## Counting labeled placements

Each reached 40-set orbit contributes the group order divided by its stabilizer size. Weight each representative by this number throughout. Each legal extension by one site to size 41 is counted 41 times over labeled 40-sets. Each compatible pair extending to size 42 is counted $\binom{42}{2}=861$ times. All 40-subsets of the same legal set are reachable together, proving these multiplicities.

For size 39, let $r(T)$ be the number of reached 40-sets containing $T$, and sum over those $T$ with $r(T)>0$. Write $N$ for the labeled count of reached 40-sets and $E$ for the directed edge count. Then

$$
\sum_T r(T)=40N,\qquad \sum_T\binom{r(T)}2=E/2.
$$

The second identity holds since adjacent vertices have exactly one common 39-subset. If a 40-set has $f$ available additions and $g$ vacant sites blocked by just one pair, its degree is $40f+2g$. This is how the replay computes $E$.

The lower bound $40N-E/2$ admits a correction. For each $T$, the gap between 1 and $r(T)-\binom{r(T)}2$ is $\binom{r(T)-1}2$, at least one whenever $T$ lies inside a reached 42-set. A lower bound on the number of these latter $T$ is the sum of $\binom{42}3$ over reached labeled 42-sets, minus $\binom{|A\cap B|}{39}$ for every distinct unordered pair of such sets $A,B$. This gives a correction of 24,533,888.

## Consequences of a hypothetical 43-set

The [overlap bound](../isometries.md) says that a hypothetical legal 43-set shares at most 38 sites with any nonidentity Euclidean image of itself. Its four color-preserving square images therefore give $4\binom{43}{k}$ different labeled $k$-subsets for each of $k=40,41,42$. None is reachable. Even within one 43-set the 43 single deletions must be pairwise noncongruent.

None of those deletions could be congruent to a listed 42-set. By the tilted-grid argument in the same bound, a congruence matching 42 such sites has signed-permutation linear part. The listed sets span the entire board in both coordinates, so the congruence must map the whole square onto itself. This contradicts the verified maximality of every listed set. The additional counts claimed above follow.
