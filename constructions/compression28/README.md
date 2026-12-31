# Centered compression to side 28

Take the 44 points of one of the six side-29 configurations listed in boards.json. Delete one point. Align the centers of the old and new squares. Allow each remaining point to move independently by at most 5/2 horizontally and 1/2 vertically. Require 43 distinct sites on a single color of the 28 by 28 target. An exhaustive search found no such placement with no three collinear. The same holds with the two coordinate allowances interchanged.

For the listed 44-point side-30 configuration the analogous search excludes moving each retained point by up to one unit in **both** coordinates, after alignment. These exclusions concern the specified sources and displacement bounds only.

Both target colors are tested. The six side-29 inputs are quarter-turn invariant. Their square images comprise 12 different placements, all covered by the same results, since the two axis orders and both target colors are included.

## Reproduction

Run `python3 -B check.py` to validate the input sets and price inequalities. Run `python3 -B check.py --replay` to regenerate the domains and repeat all 26 searches. This needs a C++17 compiler with the GCC or Clang population count and trailing zero built-ins. The transcript in nodes.txt records the zero-based case number, source index, twice each allowed displacement, target color, result and recursive call count. All results are zero, with 82,243,753 recursive calls altogether. The replay compares all counts.

## Completeness

The center of an n by n board in zero-based coordinates has both entries (n−1)/2. The centered horizontal displacement between an old x and a new x+i is therefore i+(n−28)/2, and likewise for y. These inequalities determine the domains in check.py. An odd-color target is reflected once after generating the domains to put it on the even color.

An unprocessed source must either be omitted using the unique omission or be sent to a still available site of its domain. Branch on a source with the smallest remaining domain. On selecting a site, remove that site and every site collinear with it and any previously selected site. The masks use the primitive integer direction, doubled when its coordinate sum is odd to stay on the color. An empty domain forces omission. More empty domains than remaining omissions rule out a branch. A branch also fails when the selected sites together with all remaining candidates have fewer than 43 distinct sites.

## Price bound

In the target use the 28 columns, 28 rows, 28 sum diagonals indexed by (x+y)/2 and 27 difference diagonals indexed by 13+(x−y)/2. The first 28 prices in prices.txt are used for each of the first two families. The next 28 and last 27 prices apply to the sum and difference families respectively, replacing every negative price by zero. The verifier checks that the price sum through any site is at least 694. Define the site cost to be the excess over 694.

In a legal 43-point completion the sum of site costs plus the sum of each line price times its unused capacity out of two is exactly twice the sum of the line prices minus 43 times 694, equal to 762. All terms are nonnegative. Subtract the costs of the selected sites from 762. If the rest cannot cover the mandatory unused capacity, prune. The remaining candidates together with the selected sites upper-bound the eventual number of sites on each line. The function bound computes lines with capacity for zero or one site from their masks, charging the corresponding unavoidable deficits.
