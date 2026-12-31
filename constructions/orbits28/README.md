# Matching a known placement by moving each point independently

This calculation concerns the 388 named placements of size 42 in the
[four input files](../pools/check.py) on the even color of the 28 by 28
board. For each point choose independently any one of the four
color-preserving symmetries of the square. These are identity, half-turn,
transposition and reflection across the other diagonal.

**Claim for review.** From any one named placement, at most **37** points
can be moved this way onto distinct points of a legal 43-point placement.
Thus a search starting from one of these placements has to drop at least
five points and add at least six, even after allowing separate symmetry
choices for all the retained points. Reflecting across a horizontal midline
gives the identical claim on the odd color for the reflected inputs.

The calculation imposes no symmetry on the 43-point placement. It leaves
open whether any such placement exists. The bound concerns matching
distinct points. Several points of the target might lie in a symmetry
orbit represented only once in the input.

## Multisets of orbits

Write a site as $(x,y)$ with coordinates from 0 to 27 and $x+y$ even.
Its orbit label is $14a+b$ where

$$
 a=\left\lfloor\frac{|x+y-27|}{2}\right\rfloor,\qquad
 b=\frac{|x-y|}{2}.
$$

In the two centered diagonal coordinates $(x+y-27)/2,(x-y)/2$ the
group acts by independent sign changes. Thus $a+b\le13$ and an orbit has
four sites if $b>0$, two if $b=0$. Let $c_h(P)$ count occurrences
of label $h$ in $P$. The number of points that can be matched under the
rule above is precisely

$$
                 \sum_h\min(c_h(P),c_h(Q)).
$$

The 388 inputs give 157 distinct multisets of labels. We enumerate possible
target multisets with at least 38 matches, then test whether each multiset
can be realized on the board.

## Enumerating possible targets

The diagonal sieve and its companion exclusions leave a list of profile
pairs. Each pair gives the counts on the two families of signed diagonal
levels, up to independent reversals. Combining levels of equal absolute
centered coordinate removes the reversal ambiguity. The 61,982 pairs used
here give 8,285 distinct pairs of folded counts $U_a,V_b$.
The compressed file profiles.gz records these pairs. The first integer
on each row is an unused price budget. The replay verifies that the file
covers every profile remaining under the companion ledgers.

For a second necessary condition, collect the rows and columns according
to $r=\lfloor|2x-27|/2\rfloor$ or the same expression in $y$.
Each group has two rows and two columns, hence at most eight incidences.
A point of label $14a+b$ contributes one incidence to each of

$$
               a+b,\qquad \left\lfloor|2a+1-2b|/2\right\rfloor .
$$

Indeed the two absolute axial distances to the center are the sum and
absolute difference of the absolute diagonal coordinates. The two
incidences coincide in one group exactly when $b=0$.

For each input multiset the search in enumerate.cpp removes every
submultiset of size $d$ from 0 through 4. Regard what remains as the
exact multiset intersection with the target. No removed label can be added
back. For each folded profile pair dominating the retained multiplicities
on both diagonal families, there are $d+1$ missing entries in each family,
including repetitions. The program pairs these entries in all ways,
requiring $a+b\le13$, the orbit size bound and the eight-incidence
bound. It skips profiles in which a missing entry has no possible partner.
Sorting the new $b$ values within each group of equal $a$ avoids duplicate
permutations. Every target with at least 38 matches has such an exact
intersection for one of these deletion counts.

| Removed | Target multisets before deduplication |
|---:|---:|
| 0 | 6 |
| 1 | 134 |
| 2 | 1,999 |
| 3 | 29,563 |
| 4 | 396,013 |

## Realizing the signs

For one target multiset, lift.cpp uses all sites of the required orbits.
If an orbit of size four has required multiplicity one, its point can be
fixed by one global symmetry. Only the first such orbit is fixed. Each
orbit has an exact demand. A diagonal of a pair of total $k$ has demand
at least $k-2$. The unpaired middle difference diagonal needs its full
count. Any row or column of an axial group of total $k$ needs at least
$k-6$. Only positive demands need to be stored.

Choosing a point removes it, all other sites of a now full orbit and
all sites on lines through this point and any previously chosen point.
The line table uses primitive steps on the checkerboard lattice. Divide
the ordinary coordinate difference by its gcd and double the result if
the coordinate sum of this reduced step is odd. Start a line only at its
first site in this direction and require at least three sites.

For each demand track $d$, the amount still needed, and $h=f-d$ where
$f$ is the available count. Selecting a site of that constraint reduces
$d$ by one. Removing an unselected site reduces $h$ by one. A negative
$h$ proves failure. Otherwise branch on a constraint with $d>0$ minimizing
$h$. An unfinished orbit always exists until all 43 sites are chosen,
so the minimum is at most three. The first selected site must lie among
the first $h+1$ available sites in that constraint. Each child excludes
all earlier sites in this order. This partitions the possibilities, and
the removal rule enforces every collinearity constraint.

| Batch | Distinct multisets in batch | Recursive calls | Greatest depth |
|---|---:|---:|---:|
| 0 through 3 deletions | 31,261 | 103,008,282 | 29 |
| 4 deletions | 391,001 | 1,244,157,241 | 30 |

The two batches are deduplicated separately. No realization was found. A depth of 43 would print
the witness in site indices $14x+\lfloor y/2\rfloor$ and exit with
status 42.

## Replay

Run from the parent directory with Python 3.10+ and GCC 14 or a
compatible compiler using libstdc++. The fast build uses AVX-512BW.

~~~sh
python3 -B orbits28/replay.py --fast
~~~

Omit --fast for the slower scalar sign search. Both use the same
branch order. The --batch option takes 0 or 1 to repeat one batch.
The --inputs-only option checks the input files. The --generate-only
option regenerates the multisets and checks their counts and digests.
Neither of these two partial options checks the sign search.

By default the script runs these two commands internally. If their output
files are already available, pass --saved followed by the two paths.

~~~sh
python3 -B sieve28/check.py --emit > diagonals
python3 -B sieve28/moments.py --all-prices --records-only --emit > ids
~~~

This uses the earlier exclusion ledgers as inputs. To verify those
exclusions as well, run the separate checks in
[sieve28](../sieve28/README.md) and
[alternative28](../alternative28/README.md).
