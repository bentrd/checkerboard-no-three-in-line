# Coordinates and finite guarantees

[Cropping a modular hyperbola](crops.pdf) · [Proof source](crops.tex) · [Two translations](translations.pdf) · [Proof source](translations.tex)

All coordinates are zero based. A placement on color e uses only sites with x+y congruent to e modulo two. No three sites may lie on a Euclidean line in any direction. The two colors are considered separately.

## Choose a board

Use Python 3.10 or later with assertions enabled. From the project root run, for example,

~~~sh
python3 -B construct.py 25 --color 1 --points --direct
python3 -B construct.py 28
python3 -B construct.py 3000 4002
python3 -B construct.py 32768 --color 0 --points > board.txt
~~~

One argument selects a square. With two arguments the first bounds x and the second bounds y. With no color option the program prints one answer for each color. The --points option emits coordinates with a header beginning with #. The optional --direct check uses primitive integer directions and takes quadratic time in the number of sites. With no arguments the program checks 7,308 placements on boards of widths 1 to 42 with lengths between one and five times the width, and also checks transposition.

The [generator](../construct.py) keeps the largest placement it finds, stopping if it reaches an upper bound. It tries stored examples, smaller squares, a translated parabola, a full hyperbola and the two-window formula when applicable. It is a generator of lower bounds. A gap in the output does not imply that either endpoint is optimal.

For the parabola take the least odd prime p at least the width M, and use y congruent to x²+2c modulo p. In column x, write y=2j+h for the required parity h. Then j is congruent to (x²−h)/2+c modulo p. Use the first two available lifts at most. Distinct columns give distinct points of the modular parabola, so three distinct columns cannot give an integer triple. Two sites in one column determine that column. To maximize over c, count the available j in a column up to 2p and divide that count by p. The quotient contributes for every c, and there is a bonus of one on a cyclic interval of length equal to the remainder. Adding these interval counts by differences finds the best shift in linear time after the prime has been chosen.

The upper end of each interval uses the [second moment and elementary bounds](../rectangle/README.md). A few small boards also use separate results. Running the generator alone does not replay those proofs.

- At 7 by 11, 10 by 16 and 14 by 23 the [full-column search](../rectangle/full/README.md) excludes the last slot.
- At side 25 both colors have maximum 38. The [separate M25 proof archive](../boards/M25-proof.zip) contains the witnesses, proof draft, sources and full replay commands. The coordinate lists here are translations of the half-turn examples in its verification script.
- At sides 26 and 31 we use the upper bounds 40 and 48, and the witnesses of Seth Christopher, [Lean 4 proof and exact checker for D_mono(26) = 40 and D_mono(31) = 48](https://doi.org/10.6084/m9.figshare.35477224.v1), v1.0.0, 2026. See the [license](../boards/Christopher-LICENSE). The 31 example is on color one.
- At side 28 the [exclusion of 44 by Alswek123](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/checkerboard/boards/solver) is external. We give 42 and have no decision about 43. The 27 and 28 coordinates also come from that project. Further credits are in the [project guide](../README.md).

## Check the modular constructions

From this folder run

~~~sh
python3 -B crop.py
python3 -B crop.py 1689 --color 1 --direct
python3 -B windows.py
python3 -B windows.py 3000 4002 --color 0
~~~

The first program verifies 44 direct small examples, 5,199 pure crops and 381 crops with 15,435 additional sites. On each color the certified count is at least n + floor(√n) from side 6 through 4,096 and at least n through side 32,768. The second program checks 1,236 two-window placements in both orientations for odd primes through 103. For the sample rectangle, p=1999 and r=998 give a bound of 3,031. The first successful parameter is k=2, with a=499 and b=0, giving exactly 3,060.

In small.txt the fields are side, color and site indices x times side plus y. In cover.txt each row has the fields

~~~text
anchor last_side p k a b color [additional site indices]
~~~

The anchor square has side at most the first side covered. Consecutive rows cover consecutive intervals beginning at 28. Each extra index encodes x times anchor plus y. With no extra indices, the two strip sums in the paper bound the losses for both colors, and the stored color field is ignored. With additions the anchor is even, so reflecting it flips the color. For each new point, repeated directions to earlier points are forbidden. This tests all triples except those within the conic itself, whose legality is proved on page 1. The certificate search varied primes, shifts and nonzero parameters, minimizing column and row losses separately. It also tried adding available sites in order of decreasing distance from the center or increasing distance from a corner. The search order is irrelevant to verification.

The two-window theorem is a finite formula for certain rectangles. It is independent of the longer draft on two translations, which uses standard algebraic geometry results including Deligne's weight bound. That asymptotic draft concerns an explicit single-conic method and requires independent review. Neither paper settles the all-sizes question.

To rebuild the papers run XeLaTeX twice on each source. By default the sources use Latin Modern. For the typesetting in the PDFs put Source Serif 4 (Serif400.ttf, Serif700.ttf, Italic400.ttf) and Public Sans (PS400.ttf, PS700.ttf) in a fonts subdirectory.
