# How many further line constraints are needed at side 28?

On either checkerboard color, start by requiring at most two sites on every row, column and diagonal of either slope. If additional line constraints of the same form rule out all 43-site sets, then they must include at least

- **294 individual lines**
- **17 distinct directions**, identifying parallel lines
- **5 distinct slope classes**, identifying slopes up to sign and reciprocal.

All three counts concern lines outside the initial four directions. The three lower bounds may use different weights. They apply to the mathematical relaxation obtained by keeping a fixed subfamily of the original line constraints. They do not bound the length of arbitrary proofs or a dynamically generated solver trace. They do not rule out a legal 43-site set.

## Verification

Run `python3 -B check.py` in this directory with assertions enabled. Only the standard library is needed.

Each row in proof.json consists of three nonnegative integer weights and a list of 43 distinct even-color points, encoded as 14x + floor(y/2) for coordinates from 0 through 27. Use four images of the list, counting repetitions if present, by applying transposition and the half-turn independently. Reflecting across a horizontal midline transfers the conclusion to the other color.

The checker computes the lines violated by each list. A primitive direction (a,b) has a positive first nonzero coordinate. The third entry of the line key is a y − b x. A line containing t points occurs in the pair table exactly t(t−1)/2 times, so a count of at least three detects precisely the violations. No list violates any of the four initial families.

For the weighted bounds, charge each image's weight to each distinct violated item of that type. If the chosen extra constraints suffice, then every image violates some chosen item. Thus the sum of weights is at most the number of chosen items times the largest load on any item. Rounding the resulting ratio up proves the bounds 294, 14 and 5, respectively. The script computes each numerator and maximum load using only integers. The denominator field is an auxiliary upper bound on the load.

The lists were discovered by searching legal partial placements, then completing them to 43 while enforcing the four initial families. A linear program suggested weights. Neither the search nor the optimization is needed for verification.

To sharpen 14 to 17, the script tests whether 16 directions could meet all the lists of bad directions. A row is the set of all directions in which one configuration violates the cap. A direction meets exactly the rows containing it. Any k+1 pairwise disjoint remaining rows preclude a cover by k directions. Otherwise the script branches over every direction in one particular remaining row, deleting all rows met by that direction. Reaching no remaining rows would give a successful cover. The exhaustive recursion finds none. Rows are represented by positions in a bit mask.

## If only seventeen extra directions are used

The supplementary command `python3 -B classify.py` enumerates all sets of 17 directions meeting these examples. It uses the same recursion, retaining every successful combination. There are exactly 78 such sets, all containing the following eight primitive directions on color zero.

~~~
(1, −5)  (1, −3)  (1, 3)  (3, −1)  (3, 1)  (3, 5)  (5, −1)  (5, 3)
~~~

Negate the second component for color one. The 78 possibilities only cover this finite collection of examples. No claim is made that any one of them rules out every placement.
