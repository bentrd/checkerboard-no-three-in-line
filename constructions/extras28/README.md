# Additional side-28 placements and individually necessary lines

All coordinates are zero-based and lie on the even checkerboard color. Run `python3 -B check.py` for direct determinant checks. If this folder sits beside the existing pools, harvest28 and further28 directories, the script checks the combined counts too. Otherwise use `python3 -B check.py --root PATH` with the parent of those directories.

## Single-triple witnesses

Each entry of single.json contains 43 distinct points with exactly one collinear triple. Such a set violates exactly the line restriction for that triple. If a fixed subfamily of ordinary Euclidean line restrictions excludes all 43-point sets, it must include this particular restriction. The verifier checks all determinants and repeats the line computation for each color-preserving square image.

In particular, one set has the sole triple (1,21), (3,11), (5,1) on 5x+y=26. Its four images establish the necessity of the four lines with 5x+y or x+5y equal to 26 or 136. These are outside the horizontal, vertical and both diagonal directions. Replacing (1,21) with (6,16) gives another listed set, with sole triple (6,16), (9,19), (10,20).

Taken with the eight previously recorded diagonal lines, these witnesses require at least 26 individual lines on the even color. The following lines are all necessary.

- x or y equal to 1, 2, 25 or 26
- x+y equal to 20, 22, 24, 30, 32 or 34
- x−y equal to ±2, ±4, ±10 or ±12
- 5x+y or x+5y equal to 26 or 136

Substitute 27−y for y to obtain the corresponding result on the other color. This is a necessary condition on fixed collections of the original line restrictions. It does not settle whether 43 legal sites exist.

## Additional 42-point placements

The 88 lists in forty2.json are also given as indices 14x+floor(y/2) in boards.txt. The verifier checks coordinates, color, distinctness, absence of any collinear triple, and failure of every possible single addition. Each placement has four distinct images preserving the board and color. The multisets of pairwise squared distances are different, certifying distinct Euclidean congruence classes.

Taken with the earlier 500 placements, the combined count reaches 852 placements per color and 276 distinct multisets of squared distances. These are lower bounds.

The search used weighted counts of collinear triples and replacements of one or two points at a time. Starting sets included centered perturbations of 44-point placements on larger boards and rotations of pairs about their midpoints. The direct verification of the placements does not depend on these search choices.

## A combined bound for fixed subfamilies

Of the 26 named constraints, 22 are on rows, columns or diagonals of slope ±1. The [weighted covering calculation](../pack28/README.md) shows that even after including **every** line in those four directions, exclusion requires at least 433 other lines, covering at least 21 other directions and six other slope classes. Adding the missing lines in the four directions to any hypothetical excluding family preserves exclusion. Its original lines outside those directions must therefore already meet the covering bounds. Thus any such family needs at least **455 lines, 25 directions and eight slope classes** in total. The four named oblique constraints count toward the 433.

## An unrestricted search criterion

Call an unoccupied site a candidate hole if exactly one point lies on each of its row, column and two diagonals. Among the 852 placements per color the verifier finds 832 with no candidate hole and 20 with exactly one. A hole can still be blocked in another direction.

The [moment calculation](holes.md) and [restricted searches](one.md) show that any legal 43-set would yield at least **eleven** distinct 42-subsets with a candidate hole. There would also be at least 35 ways to delete two points and at least 27 ways to delete three points, with all removed points becoming simultaneous candidate holes on distinct lines in every principal direction. The 852 placements here do not exhaust the possible subsets.

A [new list of 80 examples](../principal28/README.md) raises the combined bound on the number of required lines from 455 to 500.
