# Full square symmetry on odd sides through 55

We count subsets of one checkerboard colour with no three collinear,
invariant under all eight square symmetries. Each subset is counted
once. Write colour 0 for even coordinate sum, colour 1 for odd.
For comparison with the asymptotic count, call a placement **free**
if every orbit in it has size eight. Equivalently, it avoids all
four reflection axes.

On the 55 by 55 board, the even colour has a **unique** maximum
of 76 points. Its orbit representatives in centred coordinates are

~~~
(7,3) (14,2) (18,4) (21,13) (22,20)
(23,17) (24,24) (25,1) (26,6) (27,9)
~~~

The diagonal orbit of (24,24) has size four. Each other orbit has
size eight. The odd colour has three maxima, each of size 72, all free.
On the even colour the largest free placements also have size 72,
and there are two of them.

Here is a comparison near the end of the enumeration. The threshold
is the ceiling of πn/√12. These finite counts use that threshold only
as a benchmark. The last column counts free placements among those
in the preceding column.

| Side | Colour | Maximum | Number attaining it | Threshold | At least threshold | Free |
|---:|---:|---:|---:|---:|---:|---:|
| 51 | 0 | 68 | 3 | 47 | 4,066,679 | 227,211 |
| 51 | 1 | 68 | 5 | 47 | 643,881 | 403,273 |
| 53 | 0 | 72 | 7 | 49 | 3,240,537 | 51,503 |
| 53 | 1 | 68 | 47 | 49 | 922,691 | 81,987 |
| 55 | 0 | 76 | 1 | 50 | 12,046,836 | 238,984 |
| 55 | 1 | 72 | 3 | 50 | 3,520,811 | 373,513 |

At side 37 the maximum is 48 on both colours. On colour 0 only
one of the 16 maxima is free. The other 15 each use two distinct
size-four orbits. On colour 1 all four maxima are free.

## Files and replay

From this directory, with Python 3.10 or later and GCC with libstdc++,
run

~~~sh
python3 -B replay.py
~~~

The script compiles the complete search, reproduces all four tables
and checks every witness directly by integer determinants. Through
side 11 it also tries every subset of orbits independently. It uses
333/106 < π < 355/113 to check every threshold by integer comparisons.
The search needs no external data, LP solver or special instruction
set. Keep assertions enabled.

All files use decimal integers separated by spaces. The first two
columns give side and colour.

* [counts.txt](counts.txt) continues with size, number of size-four
  orbits and number of placements. Missing entries have count zero.
  Each colour includes the empty set.
* [maxima.txt](maxima.txt) continues with maximum size, number of
  maxima, number of placements of all sizes and one maximum witness.
  Read the remaining entries as successive pairs of centred coordinates.
* [free.txt](free.txt) has the same format as maxima.txt with the
  additional condition that every orbit has size eight.
* [threshold.txt](threshold.txt) continues with threshold, number
  reaching or exceeding it, and number of free placements doing so.

## Why this enumerates exactly

On side n = 2m+1 subtract m from both coordinates. This preserves
the colour. Generate every orbit from its unique representative
(a,b) with 0 ≤ b ≤ a ≤ m by independent sign changes and swapping
coordinates. To return to the original board, add m to both
coordinates after expanding the orbit.

An orbit with 0 < b < a has eight points. For a > 0 either b = 0
or b = a gives four. The centre has one point, and cannot accompany
any other orbit because of diametrically opposite pairs. Two
different orbits with b = 0 would put four sites on a central axis.
Two different positive orbits with b = a would do the same on a
central diagonal. Hence there are at most two size-four orbits,
and the search permits one of each kind. An individual orbit lies
on a circle and cannot contain a collinear triple.

For every pair of distinct orbit indices i < j, fix the representative
of i and try every point of j. Walk the joining line in both
directions by the primitive integer step, recording in `ban[i][j]`
the orbit of every other site of the specified colour. This list is
complete because a single square symmetry takes any chosen point
of i to its representative, preserves all orbits and preserves
collinearity.

If this mask includes i or j, the two orbits cannot coexist.
The mask `later[i]` records the remaining compatible j > i.
The recursion starts with all indices available. Upon selecting i,
intersect the available set with `later[i]` and remove every
`ban[h][i]` for earlier choices h. Thus a newly selected orbit
cannot create a triple involving either one or two previous
orbits. Conversely none of these deletions can remove the next
member of a legal increasing list. Every visited node is itself
a legal set, and every such set occurs once in increasing order.

The ordering has nondecreasing a. A nonempty set first fits at
radius equal to the last a. Count each node at this radius, with
the empty set assigned radius zero. Prefix sums and running maxima
then give all smaller concentric odd sides in the same traversal.
All count increments and prefix sums check for 64-bit overflow.
