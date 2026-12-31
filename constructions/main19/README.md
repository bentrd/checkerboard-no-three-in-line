# Nineteen pairs on the long diagonal of the selected color

On the 28 by 28 board a hypothetical legal 43-point set can have at most 18 complete reflection pairs across the long diagonal **of its own color**. A complete pair is two distinct selected sites interchanged by reflection. The calculation does not address the other long diagonal.

Use coordinates from 0 to 27 and take the color with even coordinate sum. Its diagonal is x=y. Reflecting the board vertically carries the other color and its own diagonal into this case. On the even color, transposition reverses the difference profile and reflection across x+y=27 reverses the sum profile. Both preserve the mirror x=y. Thus it suffices to check each of the 74,047 [canonical profiles](../sieve28/README.md) once. The middle difference count is the number of fixed sites.

## Replay

Run `python3 -B replay.py --fast` from this directory, using Python 3.10+ and GCC with C++17 and AVX-512BW and AVX-512DQ. Omit `--fast` for the slower scalar code. The program regenerates the canonical profiles with the sieve, then compares the search transcript with `records.txt`. A 43-site witness would print its coordinates and exit with status 42. Each row gives the fixed-site count, number of profiles, maximum initial pair budget, profiles with remainder lists, pairs of lists passing the matching bounds, five-site cases, and recursive calls.

## Five remaining sites

Reserve any 19 pairs and regard all other sites as the five remaining sites. Their diagonal lists include the fixed sites and may also contain further pairs. The sum and difference indices are U=(x+y)/2 and V=13+(x-y)/2. A pair uses two copies of the same U and one copy each of j and 26−j in V, with j<13.

In each family first make the maximum possible matches of indices. If this leaves more than five indices unmatched then no 19 pairs are possible. Otherwise release enough matches to leave five indices, trying all possibilities including repeated releases from the same orbit. Each family has 43 incidences, so this needs at most two releases. Match the two remaining lists together in all distinct ways, obtaining sites (U+V−13,U−V+13). Reject off-board sites, duplicate sites and collinear triples. Permuting copies of the same index is redundant, so sort by the other index when the first is repeated.

Use the [signed price identity](../README.md) with the remaining budget supplied by the sieve. Both diagonal vacancy charges have already been deducted. Each site has nonnegative cost, the sum of its four prices minus 694. The sums of row minima and of column minima of the five-by-five cost matrix are separate lower bounds on matching cost. An invalid entry costs 100000, more than the maximum budget of 762.

For the remaining sites write f and g for the counts on x=i and y=i. Both must be at most two. Each reserved pair using coordinate i adds one mark on both lines. Its label therefore has capacity 2−max(f,g). Deduct the forced |f−g| vacancies at the axial price for i. A further unused slot costs twice that price.

## Exhausting the pairs

Use the [pair search](../shifted19/README.md) specialized to the main diagonal. There are 182 possible pairs, represented by x<y of equal parity. Each uses four distinct labels, two axial labels x and y, a sum label U, and a difference label min(V,26−V). Residual diagonal counts give exact requirements, dividing by two on a sum label. The cost of the pair is the sum of its two site costs.

With r slots and f free pairs on a label, reject f<r on a diagonal. For each axial price w per slot deduct w max(0,r−f) from a temporary budget. If the balance b is negative reject. Forced vacancies persist, since filling a slot consumes a free pair. Thus any subsequent pair must cost at most b minus the current choice's cost. Deduct only the chosen cost permanently.

A diagonal still requires m=r. An axial label with w>0 requires at least m=max(0,min(r,f)−floor(b/w)). Choose a label with positive m minimizing 2(f−m)+2−m, breaking ties by label index. The first chosen member lies among the first f−m+1 free members. Branch on each of them, dropping earlier choices. The vector version updates counts from the pairs removed in each child. Counts are at most 26, active scores at most 51, inactive scores 127. Since each positive m is one or two, floor(score/2)+1 gives the exact number of branches.

Integer determinants test every possible triple. Two endpoints from the same pair give a constant-sum line. Test both endpoints against two remaining sites, and test all four endpoint choices from two pairs against one remaining site. For three distinct pairs, fixing the first endpoint and testing both choices on each of the other pairs suffices by reflection. Choosing a pair also excludes other choices on labels it has filled.
