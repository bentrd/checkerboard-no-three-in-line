# Guided search of the central diagonal cases

At side 28 a hypothetical set of 43 has a pair of population vectors on the diagonal families x+y−27 and x−y. On the even color these have odd and even labels respectively. There are exactly 19 diagonals with absolute label at most 9. Of 54,791 profiles surviving the previous searches, just 11 were missing two of the 38 available places on these lines. The [ledger](profiles.txt) excludes all eleven in 2,130,444,039 visits. Thus at least 18 of the 19 central lines must each contain a pair. The other line must also be occupied. Each row gives the index, exact visit count, maximum depth for the trial score, number of extra first choices to consider and scoring mode.

Run the following here with assertions enabled, Python 3.10 or later and GCC with libstdc++. Full replay requires AVX-512BW, AVX-512DQ and AVX-512VBMI on x86-64.

~~~sh
python3 -B replay.py --inputs-only
python3 -B replay.py --case 73634
python3 -B replay.py
~~~

The first command regenerates the 74,047 profiles and checks the orientation, every price bound and the sign of the charge at each site. It skips the trees. The second runs one uncapped tree. The third compares every completed run with its record. As in the [original flexible search](../unsplit28/README.md), a witness would print the 43 site indices and exit with status 42. A visit count by itself cannot certify an exclusion.

## Prices and search

The data files start with the profile ID followed by its oriented counts. The remaining 16 rows are price vectors of length 111. Some come from the original 207 inequalities and their reflections. Other rows were obtained by linear programming, maximizing sums of clipped charges at available sites and axial vacancies, then rounding and increasing diagonal prices to restore nonnegative charges. The discovery procedure is unnecessary for verification. Both the driver and C++ search validate the final integer inequalities.

All pruning, budget rounding, free-site counts, branching and determinant masks are as in the original flexible search. The difference is which primary line to branch on. If the minimum number of first choices is one or the recorded depth has been exceeded, use the original minimum rule. Otherwise consider lines within the recorded allowance of the minimum. For each contender simulate each possible first choice, removing earlier skipped sites and the newly forbidden sites. Mode 1 also estimates the effect of price exclusions after paying for the choice. Mode 0 omits this extra estimate. All actual children are tested with the full price rules in both modes.

The 55 diagonal levels have free counts f and remaining demands d. The score uses a byte approximation to 29 times the base-two logarithm of binomial(f,d). For each simulated child, let Δ be the sum of absolute changes in these bytes, ignoring levels with zero demand by giving them value zero. An immediate shortage gets score zero. Otherwise the child contributes an integer approximation to 16384 times 2^(−Δ/116), truncated to zero beyond Δ = 1740. Minimize the sum, breaking ties by line index. Only the choice of pivot uses the score. No child is removed by a bad score. The integer tables in exact.cpp specify the exact rounding used.

Settings were selected by sampling a limited number of branches. All recorded outcomes use exhaustive searches with no sampling or cutoff.
