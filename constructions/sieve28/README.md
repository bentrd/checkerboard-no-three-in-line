# Unrestricted diagonal profiles on the 28 by 28 board

Use the even color. The two diagonal indices are (x+y)/2 and 13+(x−y)/2. These have 28 and 27 levels respectively. The other coordinates index the columns and rows in that order. Every count is at most two. The root README gives the initial signed prices, the symmetry reduction by independent profile reversals and the 207 additional price inequalities. The verifier regenerates the 336,736 cases fitting the first budget and checks that 74,047 survive all the inequalities. Every statement concerns hypothetical sets of 43. The point sets themselves have no assumed symmetry.

## Twelve singly occupied diagonals

A diagonal counts here if it contains exactly one point. Each family has an odd number of these lines because its populations sum to 43. Hence the combined count is even. Reversing a family leaves this count unchanged.

Among the survivors exactly four pairs have at least twelve singly occupied diagonals. The program twelve.py identifies them directly, using zero-based indices in the output of check.py --emit. The four accompanying gzip files contain integer line prices only. No optimality claim about these prices is needed.

From this directory, run the following with Python 3.10+ and GCC 14 or a compatible compiler with libstdc++.

~~~sh
python3 check.py
python3 twelve.py --fast --smoke
python3 twelve.py --fast --workers 3
~~~

The smoke test checks two of the four cases. For the scalar traversal omit --fast. It is much slower. The vectorized version requires AVX-512BW and AVX-512DQ. The worker count is optional. Every worker regenerates the common initial part of each tree, then searches its own class of subtrees by index modulo the number of workers. The combined total includes the common prefix once. Each output row gives profile index, price rows consumed, number of subtrees, shared prefix nodes and total nodes. A witness at depth 43 prints the point indices and terminates with nonzero status.

## Results

The complete vectorized search made 1,708,220,414 calls after counting common prefixes only once. All four searches excluded 43. The scalar solver also replayed the smaller three cases. The largest profile used three parallel branches. Their individual counts were 535,862,751, 571,741,241 and 580,561,916, with 2,508 common nodes. The merged count is 1,688,160,892. The results are recorded in records.txt.

It follows that any legal 43 on this board has at most ten singly occupied diagonals in total across the two families. In particular at least 38 of the 55 diagonal levels have two points, since there are 86 incidences.

## Price changes at the top of a tree

For site index i in 0 through 391 use x = floor(i/14) and y = 2(i mod 14)+(x mod 2). A node knows its free sites and remaining diagonal requirements and axial capacities. A negative requirement is forbidden. If a diagonal has fewer free sites than required, return immediately. At each other node through depth three, or depth five for profile 25290, consume one line of prices in preorder. The checker verifies nonnegativity on the axial levels and checks that each still available site has nonnegative cost, defined as the sum of its four prices.

At any such node the scalar product of the new prices and the remaining levels is the new budget. For every completion it equals the sum of future site costs plus unused axial slots charged at their prices. This follows by summing incidences, since the prescribed diagonals have no vacancies in their remaining requirements. Thus a negative budget prevents completion. Discard any site costing more than the entire budget. No restriction is needed on the prices of sites that have already been excluded. The earlier filtering remains valid when prices change.

Before the last repricing, branch on a diagonal with positive requirement minimizing the number of free sites minus its requirement. At the final repricing keep those prices throughout the subtree. For each axial line with d remaining slots and f free sites, subtract w max(0,d−f) from a temporary copy of the budget, where w is its price. Reject if this leaves a negative total. Call the remainder b. A positively priced axial line must take at least

    r = max(0, min(d,f) − floor(b/w))

more sites. For prescribed diagonals r=d. Select a line with positive r minimizing 2(f−r)+2−r. A required diagonal always exists until all 43 sites are chosen. Use the first line in case of a tie.

## Exhaustiveness

In either branching rule, among f free sites with at least r required, the first chosen index is among the first f−r+1 sites. For each possibility remove that site and earlier sites of the same line from the free pool. Charge only the chosen site against the lasting budget. Remove sites on levels just filled, on any line determined by the new site and a previous choice, and after the last repricing sites with cost above b minus the new site's cost. The temporary forced vacancies cannot disappear in a descendant because free sets only shrink and filling a slot also consumes a free site. The collinearity masks use exact coordinate cross products and cover every slope.

The fast implementation updates the numbers of free sites and capacities in byte lanes. Each count starts at most 28 and only declines. A score is at most 55 and inactive entries are 127. Price calculations use signed 64-bit arithmetic with input prices bounded by 10¹⁰ in magnitude. The scalar implementation recomputes counts by intersecting the current site set with each line.

## How we found the prices

For the initial 207 inequalities we minimized the scalar product of the profile and line prices with axial prices between 0 and 1, diagonal prices between −1 and 1 and every site cost nonnegative. One negative optimum can separate many profiles. For the price rows within the four trees we instead bounded the remaining budget by 0.85 and maximized the sum of the available site costs clipped at 1 plus 1.35 times the similarly clipped axial prices. After scaling and rounding, a diagonal price can be corrected by subtracting the minimum cost on it to restore nonnegativity. The LPs are a way of discovering the certificates. All verification uses integers.

## Completing rows and columns

[The moment calculation](moment.md) excludes 10,677 additional profiles by fixing the row and column counts before searching. This reduces the remaining list to 63,366. Each profile is a necessary case. A surviving case need not be feasible. The script `moments.py` combines the two disjoint lists and checks the bound on squared distances.

[Profile-specific prices and a corner test](extra.md) exclude a further 1,123 and 16 disjoint cases, respectively. At that stage 62,227 remain. Use `python3 -B moments.py --combined --records-only --emit` for the index list including these results.

[Pricing complete line populations](../alternative28/README.md) excludes six more batches of 57, 188, 3,735, 1,647, 1,200 and one pair. The last of these excludes ID 3133, the only case after the fifth batch missing one of the 17 central diagonals. The [shared search](../cluster28/README.md) excludes 566 further pairs. Two additional batches exclude 5 and 6 more pairs. [Allowing the axial counts to vary](../unsplit28/README.md) removes 31 more. [Eight individual cases](../unsplit28/outer.txt), [three cases in one search](../unsplit28/batch.md) and [the guided search](../guided28/README.md) remove 22 further cases. This leaves **54,769** pairs, including 392 with ten singly occupied diagonals. The minimum original residual budget is 54.

Every remaining pair meets all [19 central diagonals](../geometry/geometry.md#central-diagonals), with at most one singly occupied central diagonal across both families. Run `python3 -B moments.py --all-prices --records-only --emit` to check the counts, the central-diagonal conditions and disjointness of all ledgers, then emit the remaining indices. At most two of the ten shortest diagonals contain pairs. Full verification requires the search replays. With `--all-prices --fast` and without `--records-only`, the script includes the uncapped shared and flexible axial searches, which require AVX-512BW, AVX-512DQ and, for the guided search, AVX-512VBMI. The four exclusions from twelve.py require their own replay as above.
