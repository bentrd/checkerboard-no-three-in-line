# How many further line constraints are needed at side 28?

On either checkerboard color, start by requiring at most two sites on every row, column and diagonal of either slope. If additional line constraints of the same form rule out all 43-site sets, then they must include at least

- **433 individual lines**
- **21 distinct directions**, identifying parallel lines
- **6 distinct slope classes**, identifying slopes up to sign and reciprocal.

All three counts concern lines outside the initial four directions. The three lower bounds may use different weights. They apply to the mathematical relaxation obtained by keeping a fixed subfamily of the original line constraints. They do not bound the length of arbitrary proofs or a dynamically generated solver trace. They do not rule out a legal 43-site set.

## Verification

Run `python3 -B check.py` in this directory with assertions enabled. Only the standard library is needed.

Each row in proof.json consists of three nonnegative integer weights and a list of 43 distinct even-color points, encoded as 14x + floor(y/2) for coordinates from 0 through 27. Use four images of the list, counting repetitions if present, by applying transposition and the half-turn independently. Reflecting across a horizontal midline transfers the conclusion to the other color.

The checker computes the lines violated by each list. A primitive direction (a,b) has a positive first nonzero coordinate. The third entry of the line key is a y − b x. A line containing t points occurs in the pair table exactly t(t−1)/2 times, so a count of at least three detects precisely the violations. No list violates any of the four initial families.

For the weighted bounds, charge each image's weight to each distinct violated item of that type. If the chosen extra constraints suffice, then every image violates some chosen item. Thus the sum of weights is at most the number of chosen items times the largest load on any item. Rounding the resulting ratio up proves the bounds 433, 19 and 6, respectively. The script computes each numerator and maximum load using only integers. The denominator field is an auxiliary upper bound on the load.

Some configurations came from legal partial placements completed to 43 under the four initial families. A tabu search found others by relocating sites and penalizing collinear triples. The checker verifies the four initial families independently. A linear program suggested weights. Further searches increased the penalty for triples on lines with a high dual price or in candidate covering directions. Neither the search nor the optimization is needed for verification.

To sharpen 19 to 21, the script tests whether 20 directions could meet all the lists of bad directions. A row is the set of all directions in which one configuration violates the cap. A direction meets exactly the rows containing it. Any k+1 pairwise disjoint remaining rows preclude a cover by k directions. Otherwise the script branches over every direction in one particular remaining row, deleting all rows met by that direction. Reaching no remaining rows would give a successful cover. The exhaustive recursion finds none. Rows are represented by positions in a bit mask.

A row containing another can be dropped because any choice hitting the smaller row also hits the larger one. The script caches recursion results for repeated subproblems.
