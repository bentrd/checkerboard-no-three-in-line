# Affine and periodic transfers to side 28

The source is Achim Flammenkamp's catalog of ordinary no-three-in-line
placements at https://wwwhomes.uni-bielefeld.de/achim/no3in/download/all_known_solutions .
The file used contains 431,049 records. Its SHA-256 digest is checked by check.py.
Each line has a leading symmetry character followed by the two ordinate
digits at each successive abscissa in the alphabet in check.py.

Run `python3 -B check.py` for direct checks of the positive examples.
For a replay of the finite exclusions download the file, then run
`python3 -B check.py --catalog /path/to/all_known_solutions` with g++ on Linux.
Compile with assertions enabled. The affine extension and periodic searches
are internal exhaustive searches. Their aggregate output is checked by the
script, so trusting the finite exclusions also requires inspecting the C++.

## Real affine images

A legal one-color set of 42 on side 28 shares at most **34** sites with
any affine image of any catalog entry. For 41 the maximum overlap is 40.
For example transform row 191644 by (a,b) ↦ (a+b−7,13−a+b), keep the 40
points in the board and add (2,10). In sets41.txt points are encoded by
14x+floor(y/2) on the even color. The 21 examples use the four symmetries
preserving this color.

Reflect in y to make the target even. Write u=(x+y)/2, v=(x−y)/2.
Differences satisfy |Δu|+|Δv|≤27. If 35 points Q are shared then the
width of Q in every nonzero integer projection is at least 17 because
each projection level contains at most two points. Their differences
generate the full integer lattice. Indeed they have rank two. If the generated lattice
has index greater than one, some prime p dividing the index makes the reduced
differences lie in the span of a single vector w over F_p. Among pairs
in [0,floor√p]² two have equal dot products with w modulo p. Subtract
these to get h nonzero. The values h·Q are constant modulo p and span at
most 27 floor√p, hence use at most 14 levels, impossible.

The inverse affine map to ordinary coordinates consequently has integer
matrix B and integer offset. The forward map is nonsingular by
noncollinearity. For a row of B use signed permutations to write it as
(p,q) with p≥q≥0. Write L=n−1 for source side n. Two pairs in
[0,4] × [0,floor(p/5)] agree in cq+d modulo p. Subtract them to obtain a
nonzero integer form (c(pu+qv)+dv)/p of width at most 4L/p+27/5. Thus
p≤20L/58. Also gcd(p,q)·17≤L. For each tested projection the diamond of
differences further restricted by |pΔu+qΔv|≤L must allow width 17.

direct.cpp handles the identity and other.cpp the other possible matrices.
Signed permutations in u,v correspond to board symmetries up to shifts
and color. They allow first row a≥b≥0, with second row (c,d) oriented d>0
when b=0 or c>d when a=b. Source points must share a coset of B Z²,
tested via adj(B) modulo |det B|. Use a coset anchor to invert differences
and enumerate all integer translates of a 28-square covering at least
35 images. Such a window contains a consecutive block of 35 sorted x
values, then similarly in y within the selected columns.

There are 3,104,143 direct clips and 263 others, all size ≤40.
extend.cpp deletes up to |clip|−35 sites and fills from outside the clip
in increasing order. The pairs blocking a given outside site form a
matching by legality. Each deletion removes at most one surviving pair.
Counts saturated at seven still block after five deletions. The final
deletion can only free sites with at most one remaining blocker.
Search continues past each solution of size 41.

## Periodic supports

For each source P of side n≥9 take all board sites whose (u,v) reduced
modulo n lies in P after an arbitrary translation and optional coordinate
swap. Other signs are covered by board reflections or rotations.
Multiple lifts of one residue are allowed. No such support contains a
legal 43-set, and for n≥12 none contains a legal 42-set.

periods.txt columns give n, source count, oriented shift count, number
with enough sites, number passing four principal projection tests and
successes. There are 687,281,544 shifts. periodic.cpp uses cyclic interval
sums to count support size. For each projection the sum of min(2,available)
bounds the answer. Branch on retaining or deleting a site in an overloaded
line, propagating saturated lines. Disjoint deletion requirements add.
The sum of overloads divided by maximum incidence gives another bound.
For n≤11 the fixed nonnegative projection prices give an additional test.
The sum of incident prices on K chosen sites is at least that on forced
sites plus the cheapest required other sites. It is at most the sum, over
the four projections, of the top K line prices with multiplicities capped
at two and at the available line population.
