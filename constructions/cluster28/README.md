# Sharing a search across diagonal profiles

A candidate 43-set on one color of the 28 by 28 board has two diagonal profiles and two axial profiles. Each profile is a vector of line occupancies in {0,1,2}. This method groups different diagonal-profile pairs before generating the compatible axial profiles. It places no symmetry assumption on the points.

## Replay

Run the following command from this directory using Python 3, GCC, libstdc++ and AVX-512BW and AVX-512DQ. If using a separate copy of the checker, pass the directory containing `sieve28` and `alternative28` with `--root`.

~~~sh
python3 -B replay.py
~~~

The script regenerates the 74,047 pairs from the initial sieve, checks that the specified groups are disjoint and have the common moments below, decompresses the integer price bank, then compiles and runs the uncapped checker. It compares all seven output fields against the recorded counts. The optional `--smoke` replays just the group with the fewest recursive visits. Use `--group ID` to select the group containing a particular profile. The optional `--individual` instead solves every surviving assignment separately and compares all fields except the visit count. This can take considerably longer. A branch reaching 43 selections stops the search with exit code 42 and prints the site indices for direct verification.

Each line of `groups.txt` gives the number of profiles in one group and then their zero-based IDs from `sieve28/check.py --emit`. Each corresponding line of `records.txt` gives seven integers.

1. Number of diagonal-profile pairs.
2. First profile ID in this group.
3. Number of axial pairs passing the common sixteen preliminary price bounds.
4. Number of four-margin assignments passing the full price bank.
5. Number of assignments still requiring search after initial masks and residue checks.
6. Number of axial pairs with at least one such assignment.
7. Total recursive visits, including the shared search and any calls after a single profile remains.

## Normalization and common enumeration

Use the color with x+y even, and let U=(x+y)/2 and V=13+(x−y)/2. Write a and b for the sums over the selected points of 2U−27 and 2V−26, respectively. Reflecting across x+y=27 reverses the U profile and keeps the V profile. Interchanging x and y reverses V and keeps U. Both operations preserve this color. Use these reflections independently to make a and b nonnegative.

The centered first moments of the column and row vacancies are then −a−b and b−a. Their combined second moment Z is also determined by the two diagonal profiles, as in the [moment argument](../sieve28/moment.md). Group profiles sharing (a,b,Z). Each group uses at most 63 bits of a 64-bit word. Groups may be split further without affecting validity.

The dynamic program in [the complete-margin method](../alternative28/README.md) lists axial vacancy assignments at these moments, with the same parity constraint. For each of the preliminary price vectors, take the largest available vacancy budget across the group. Every valid assignment for every member obeys those relaxed bounds. Any sixteen of the bounds suffice for preliminary pruning. A shared split by first and second moments now generates each compatible axial pair once.

With the axial pair fixed, restore each member's exact diagonal contribution to every budget in the full price bank. Apply the original integer tests for site affordability, exact counts modulo 3 and 4, and sufficient available sites per class. This gives a separate initial site mask and exact populations for each surviving member. Rank the sixteen search prices on the union of masks using the componentwise maximum budgets. The ranking affects efficiency only.

## Why one tree covers every survivor

A node stores the selected prefix, a common set of available sites and a bit mask of possible members. Every actual extension of the prefix for a member still under consideration must lie within the available set. The following updates preserve that invariant.

* Drop members whose selected counts already exceed any required count, whose selected plus available counts fall short, or whose selected prices exceed their budget. Exact residue counts are included in these tests.
* Restrict available sites to the union of the surviving initial masks. For each price, use the largest remaining budget of any surviving member. A site exceeding even this allowance is impossible. The lookup tables can round allowances upwards. Remove sites from classes that are full for every survivor.
* If these removals invalidate a member's quota, recompute the aggregate at the same depth. Such a repetition drops at least one member. If only one member remains, the ordinary exact search suffices.
* Choose a row, column or diagonal with the same positive remaining demand r for every surviving member. The exact column counts are common to all, so such a line exists at every depth below 43. If f candidates remain on this line, the earliest chosen candidate in site order must be among the first f−r+1. Make one branch for each such choice and discard all preceding candidates in that branch.
* A choice can represent only members whose initial masks contain that site. Intersect the member mask accordingly. Block each remaining site collinear with the new site and any earlier selection. Charge all prices and update the counts.

Every feasible extension follows one of the branches. Retaining extra members or extra sites can weaken a test without excluding a feasible extension. The checker always reports reaching depth 43 as a possible witness. Exhausting the tree thus excludes every assignment it represents.

The integer counters use bytes for populations and 32-bit signed lanes for the sixteen prices. The largest initial class has at most 50 sites and each population is bounded by 43. Each input price coefficient has absolute value at most 2,000,000. A site costs at most 8,000,000 and all prices on sites are checked to be nonnegative. Forty-three site charges, the costs of 112 axial slots, and the difference of two diagonal contributions all fit in signed 32-bit arithmetic. Priority comparisons use 64-bit products.

## Recorded exclusions

The ledger covers 566 distinct diagonal-profile pairs in 19 groups. The preliminary common price tests passed 389,471 axial pairs. Of 962,511 four-margin assignments passing the full price bank, 961,644 reached search. They required 37,119 nonempty shared trees with 409,559,349 recursive visits in total. The ledger contains only completed groups.

## A full comparison

The group containing ID 12013 has 50 diagonal-profile pairs. Both methods enumerated 26,048 axial pairs after preliminary pruning, found 108,957 assignments passing the full price bank, and searched 108,950 four-margin assignments. Running the searches separately took 200,483,014 recursive visits. Sharing the search over 2,179 axial pairs took 3,815,738 visits. This factor of 52.54 refers to visits for this group. The gains vary by group, and a shared visit can require more work.

~~~sh
python3 -B replay.py --group 12013
python3 -B replay.py --group 12013 --individual
~~~
