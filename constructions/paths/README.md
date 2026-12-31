# Paths with a bounded number of collinear triples

Take one of the listed starting placements and insert a new site of the
same color. Keep the resulting number of sites fixed. One move replaces
up to a specified number of sites simultaneously with distinct new sites
of that color. Count unordered collinear triples separately, so a line
with four points contributes four triples.

| Side | Starting size | Target size | Sites replaced per move | Triples allowed at every state |
| ---: | ---: | ---: | ---: | ---: |
| 28 | 42 | 43 | 1 to 3 | 3 |
| 30 | 45 | 46 | 1 to 3 | 4, with a restriction on three-site moves |

On side 30, replacing three sites requires **at most three triples at
both ends of that move**. Single and double replacements allow four.
All three types of moves may be mixed in one path.

For the starts below, **no path of any length under these rules reaches
a legal target**. The triple bound includes the state immediately after
the insertion. Moreover, whenever deleting one point of a reached state
gives a legal set, that set is among the listed starts, including their
images. The result therefore allows any number of such legal deletions
and restarts.

These are restrictions on paths from particular starting sets. A legal
target could lie in another connected component.

After restoring all images the search reaches 170,672 states on side
28 and 272,974 on side 30. On side 30 every reached state has at
least two triples.

## Starting sets and counts

A point on the even color of a side-$n$ board has index
$(n/2)x+\lfloor y/2\rfloor$, using coordinates from zero to $n-1$.
Include transposition, the half-turn and their composition. Reflection
across one midline transfers all statements to the other color.

* [28.txt](28.txt) contains 305 legal sets and gives 968 with images.
  These include the previous 852 sets and 116 more. The 305
  representatives have distinct multisets of squared distances.
* [30.txt](30.txt) contains four legal sets and gives sixteen with images.
  These are the examples in [board30/odd](../board30/odd/README.md).

The new side-28 starts were found by exploring paths through configurations
with a few collinear triples and checking one-site deletions. The fourth
side-30 start came from [a search over symmetric cores](../board30/odd/README.md#search).

## Replay

Run `python3 -B check.py` for direct determinant checks of the starting
placements. Add `--root ..` from a folder next to `board30` to compare
with the earlier sets. Run `python3 -B check.py --full` for the path
proof. The full command compiles [path.cpp](path.cpp) with GCC and
requires AVX-512, including vector population count, on the host.

Use `--side 28` or `--side 30` to restrict these checks to one size.
[trace28.txt](trace28.txt) and [trace30mixed.txt](trace30mixed.txt)
record the two breadth-first searches. The full side-30 check also
replays the earlier [trace30.txt](trace30.txt) using only single
replacements and the first three representatives in [30.txt](30.txt).
That search reached 174,610 states after restoring images.

We start with the listed representatives only and apply the color-preserving motions after the
search. These motions preserve every edge, so this gives the full
reachable set for the starts with images. The first line counts the
representatives and the distinct initial states. Each numerical line
gives a distance from an initial state and the cumulative number of
states before and after expanding that layer. The first equal counts
prove closure when the transitions below are checked. The line
`images` counts starts and reached states after applying all motions.
The last two lines count reached states by number of triples, starting
at one, and directed edges by the number of replacements, starting at
one. Both lines refer to the search before applying motions.

## Why the enumeration covers every move

We group pairs by their full line, using determinants to find the
remaining sites on that line. A mask has one bit per site. Lines with
only two sites can never contribute a triple and have empty masks.
The visited table compares entire masks, including in a hash collision.

For each state, sum over all selected pairs the masks of their lines
with the two endpoints removed. The sum at a selected site is the
number of triples containing it. The sum of those counts divided by
three gives the triple count of the state. At a vacant site the sum
is the number of new triples its insertion would create. The program
adds these masks as binary digits in parallel, with four low bits
and a persistent overflow bit. Counts above 15 can be ignored in
threshold tests since the largest initial threshold used is eleven.

Start from the allowed number of triples for the destination.
Subtract the number of current triples, then add back every current
triple meeting the deletion set. Add the number through each deleted
point, subtract the number through each pair of deleted points and,
for three deletions, add one if the three are collinear. The number
through a pair is the number of other selected points on its line.
That number may be two on side 30. For three deletions we always
use a destination limit of three and skip starting states with four
triples, so all occupied lines in such a move have at most three points.

Write $A_t$ for the mask of originally vacant sites whose insertion
cost into the current retained set is at most $t$. Deleting a point
$p$ releases pairs consisting of $p$ and a still retained partner.
At a vacant site $q$ the number of released pairs is the number of
such partners on the line through $p,q$. If $U_j$ means at least $j$
such partners, the new mask is

$$
A'_t=A_t\cup(A_{t+1}\cap U_1)\cup(A_{t+2}\cap U_2)
     \cup(A_{t+3}\cap U_3).
$$

The last term applies only to side 30. For a second deletion,
on the line through both deleted sites, reduce the original number of
partners by one. Thus on this line the new threshold masks use the
old masks for thresholds two, three and four, the last being empty.
Off this line the thresholds stay unchanged. Starting with twelve
masks, indexed 0 to 11, two reductions leave six exact cost masks,
indexed 0 to 5. For a third deletion each point has at most two
partners on any line. Reduce its count on each of the lines to
the first two deletions. Where both coincide, no partner remains.
This gives the four cost masks needed for the final three-site move.
Each subset of up to the allowed number of deleted points is
considered once.

Suppose there are $k$ new sites to insert with a remaining budget $b$.
Their separate insertion costs are nonnegative. Further costs consist
of one triple for each pair of new sites and collinear retained site,
plus one if all three new sites are collinear. Thus every completion
must include some member of $A_{\lfloor b/k\rfloor}$. Try each such
first member, excluding earlier choices in subsequent branches to
avoid repetition. Apply the same rule to the remaining sites after
deducting known costs. The program checks the pair and triple costs
before accepting a move. Originally occupied sites are excluded from
all insertions, so a move with some unchanged sites is considered at
its actual number of replacements.

At each reached state the program stops if there are no triples.
It also checks every deletion of a point incident to all triples
against the full list of starts including images. Neither test relies
on a limit on the number of states or moves.

## Legal replacements

There is a separate graph in which every vertex is legal. Start on side 28 with any of the 968 named placements of size 42. A move replaces between one and eight selected sites simultaneously and must preserve legality. **All reachable vertices are among those 968 placements**, however many moves are made. The same holds for the sixteen named placements of size 45 on side 30.

| Side | Isolated vertices | Components of size 2 | Size 3 | Size 4 | Size 5 | Total vertices |
|---:|---:|---:|---:|---:|---:|---:|
| 28 | 720 | 30 | 48 | 6 | 4 | 968 |
| 30 | 4 | 6 | 0 | 0 | 0 | 16 |

These are complete components of the graph of **all** legal placements of the specified size. We have no count of other components. On side 28 there are 180, 30, 12, 6, 8, 0, 0 and 8 undirected edges at replacement distances 1 through 8 respectively. On side 30 there are two edges of distance 3 and four of distance 5.

Every named placement is maximal under insertion. Thus a legal 43-point placement on side 28 would intersect **each** of the 968 named placements in at most 33 sites. Otherwise remove one new point. The remaining 42 would be at distance at most eight from the named placement, so would be on the list, contradicting maximality. This gives a bound for every listed placement at once. Some individual placements have stronger [separate bounds](../legal42/README.md). The same argument on side 30 bounds the overlap of a hypothetical 46-set with each of the sixteen starts by 36.

In particular, one 43-point solution would imply at least 1,140 labeled 42-point placements on each color. Its 43 deletions are extendible and hence outside the list. The four color-preserving images of the original set give 172 distinct deletions because the [affine bound](../affine/affine.pdf) precludes even 39 shared sites with a nonidentity image.

### Verifying closure

Run the following command from the project root for a complete replay using the same machine requirements as the path proof.

~~~sh
python3 -B paths/neighbors.py --full
~~~

Without the flag this checks the ledgers against the edges internal to the lists. The compiled search is needed to show that no edge leads outside. The two ledgers [legal28.txt](legal28.txt) and [legal30.txt](legal30.txt) give a zero-based representative index, number of replacements, deleted site indices and added site indices. Each last line gives the number of inputs processed.

For every seed, [exchange.cpp](exchange.cpp) counts for each vacant site the pairs of selected sites collinear with it. These pairs form a matching since the seed is legal. All counts are positive, verifying maximality. Enumerate subsets of up to eight deletions in increasing order. Each deletion removes at most one conflict per vacant site. To decrement only affected sites, take the union of the lines to all partners and remove the lines to partners already deleted. Distinct lines through a selected site cannot intersect at a vacant site. Four masks store binary digits of the conflict counts. Initially replace counts above eight by 15 and use 15 for ineligible sites, so none can reach zero. The last deletion can be skipped if fewer than eight sites have count zero or one before that deletion.

At each depth k, try all sets of k additions from the originally vacant sites whose conflicts are now zero. Choose in increasing order, ruling out all lines formed by any new point with a retained point or with a previous addition. This tests all triples. Restoring a deleted point would give a move at a smaller replacement distance, already covered. The loop includes every distance from one to eight. Symmetry gives coverage of the images. The verifier compares all recorded moves to the known sets and counts the resulting components.
