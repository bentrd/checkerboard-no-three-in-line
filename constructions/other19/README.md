# Nineteen pairs on the opposite long diagonal

On a 28 by 28 board a legal 43-point set on one checkerboard color has **at most 18 complete reflection pairs across the long diagonal of the other color**. A complete pair consists of two distinct selected sites interchanged by reflection. The [companion computation](../main19/README.md) treats the long diagonal of the selected color.

## How to verify

Run `python3 -B replay.py --fast` from this directory, using Python 3.10+ and GCC with C++17 and AVX-512BW and AVX-512DQ. Omit `--fast` for the slower scalar computation. The script regenerates the canonical profiles with the [sieve](../sieve28/README.md), searches for 19 pairs and compares the resulting transcript with `records.txt`. A 43-site witness would print its coordinates and exit with status 42. The transcript gives the fixed-site count, number of profiles, maximum initial pair budget, profiles with remainder lists, pairs of lists passing the matching bounds, five-site cases, and recursive calls.

## Why this case is covered

Take the color with even coordinate sum, using coordinates 0 to 27. Reflecting the board vertically carries the other color and its opposite long diagonal into this case. Here the mirror is x+y=27 and has no fixed site of the selected color. Its action is (x,y) ↦ (27−y,27−x). Write U=(x+y)/2 and V=13+(x−y)/2. This reflection reverses U alone. Transposition reverses V alone and preserves the mirror. Thus all 74,047 canonical profiles need only be tested once.

Apply the [main diagonal argument](../main19/README.md), with these changes.

* Reserve any 19 pairs, leaving five sites. Each pair uses one copy of i and one copy of 27−i in U, with i<14, and two copies of a common V. Make as many such matches as possible in each list separately. If at most five entries remain unmatched, release zero, one or two matches in every possible way to reach five. Repeated releases from an orbit are allowed whenever it contains two matches. Match the lists of five in every distinct way and use the same site prices and collinearity tests.
* For each i, the axial labels x=i and y=27−i correspond. If the five sites have counts f and g on these two levels, deduct |f−g| times their common price for forced vacancies. The remaining capacity is 2−max(f,g), and an unused slot costs twice the price.
* The 196 candidate pairs are represented by their endpoint with x+y<27. Each pair uses two distinct axial labels x and 27−y, one sum label min(U,27−U) and one difference label V. The sum requirement is the residual count on either corresponding level. The difference requirement is half its residual count. A triple using both endpoints of a pair lies on a constant-difference line. Test all other triples by the same determinant masks as in the main diagonal calculation.

The budget and first-member branching rules are unchanged. During vector updates, at most 27 candidates can use a label. Active scores are at most 53 and inactive scores 127. The full search contains 3,157,074 five-site cases and 258,872,961 recursive calls.
