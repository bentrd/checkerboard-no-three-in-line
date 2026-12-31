# Removing points from a hypothetical 43-set

Use one checkerboard color at side 28. Call a selected point full if each of its four lines in the horizontal, vertical and two diagonal directions has two points. After removing a full point, its site has one remaining partner in each of those directions. A set of sites with that property need not admit an extension, since other directions can be blocked.

The calculation here gives **at least ten full points**. The [stronger calculation](one.md) raises this to **eleven**. A set with exactly ten full points would have to realize one of just 14 assignments of counts to the 111 lines, up to the board symmetries. Each assignment has 34 singly occupied lines. The 14 assignments follow from the initial price sieve and moment identities alone. Excluding exactly nine full points uses a further search described below. No subsequent profile ledger is needed.

## Arithmetic check

From the repository root, with assertions enabled, run

~~~sh
python3 -B sieve28/check.py --emit > /tmp/diagonals28
python3 -B extras28/holes.py < /tmp/diagonals28
~~~

The script prints the zero-based profile ID and the 111 counts, in order of sum diagonals, difference diagonals, columns and rows. The [initial sieve](../sieve28/README.md) provides 74,047 pairs of diagonal profiles. For each profile use the signed first moments and combined second moment of the axial vacancies as in the [moment proof](../sieve28/moment.md). In particular the first moment for columns is minus the sum of both diagonal moments. The first moment for rows is the difference moment minus the sum-diagonal moment.

There are exactly 13 missing slots out of the 56 on each axis. A single line here means a line containing exactly one selected point. The counts k and l of single columns and single rows are both odd and at most 13. Only try k and l that, together with the known diagonal singles, give at least 34. On either axis the recursion tries zero, one or two vacancies at every level. The function cost gives the minimum squared vacancy moment at fixed remaining first moment, number of vacancies and number of singles. An impossible state may return 10,000 or more, safely above the maximum required combined moment of 2,658. The recursion ways lists every assignment within budget, returning the remainder. Reserve the minimum cost of the second axis while enumerating the first. Finally require exact exhaustion of the budget and the same number of vacancies at odd labels in both axes, since every selected point has like-parity coordinates.

Of the output assignments, seven are at profile 24962. The others have IDs 6112, 6150, 24968, 24973, 24990, 34699 and 38465. All have exactly 34 singles. Hence at most 34 points can fail to be full. If nine points are full, each single line must belong to a different point. With ten full points exactly one point accounts for two single lines, and the rest each account for at most one. These assignments are necessary cases only.

## Excluding exactly nine full points

A search at each of the 14 assignments gives a contradiction under the additional requirement that no selected site touches two single lines. This is precisely the nine-full-point case. Run the following from the repository root with GCC and libstdc++.

~~~sh
python3 -B extras28/holes_replay.py --fast
~~~

The optional --smoke checks one case only. The --fast option uses AVX-512BW and AVX-512DQ. Omit it for a scalar build. The program regenerates the profiles, derives the 14 assignments above and runs driver.cpp. This uses the [complete-margin solver](../alternative28/README.md) with its outer enumeration replaced by reading the fixed line counts. The price budget for each row in the price bank is simply its dot product with those 111 counts. Before searching, remove all sites on empty lines and all sites incident to more than one single line. All other tests, including the mod 3 and mod 4 counts and the collinearity masks, are as in the complete-margin solver.

The ledger holes.txt gives the profile index, whether the budgets pass, whether a search tree is needed and the number of recursive visits. It uses the order printed by holes.py including repeated IDs. All 14 trees were exhausted, with **484,738,260 recursive visits**. These exclusions only concern nine full points. They do not remove the corresponding profiles from the unrestricted search.

## Three removals at once

In any ten full points join two when they share one of the four lines. Every direction gives a matching, so the maximum degree is four. Each independent triple can be removed from the original 43-set, leaving a 40-set with three such unoccupied sites on distinct lines in each family.

There are at least seven independent triples. Each vertex has at least five nonneighbors among the other nine. In any five of those nonneighbors there are at most eight edges since a matching contributes at most two. This leaves at least two nonadjacent pairs, each giving an independent triple through the vertex. Counting the ten vertices and dividing by three gives at least ceil(20/3) = 7 triples. The same argument for pairs alone gives at least 25 independent pairs by the maximum degree bound.

## Large boards

There is a related asymptotic statement. Suppose a sequence of legal sets has size αn + o(n). In the notation of [the concentration note](../concentration/concentration.pdf), region B carries mass γ = α − 4h = 1.322804… . In its interior both axial prices and both diagonal prices are positive. All boundary lines have zero mass in any limit. On each compact subset of that interior the prices have a positive minimum, so at most o(n) sites there can be on a singly occupied line. Indeed every such line has a vacant slot and the total price of all vacancies is o(n). Exhausting the interior and applying the argument to every weak limit gives at least (γ − o(1))n full sites.

The graph of shared lines among the full sites has maximum degree four. It has no five-clique by the same four matchings. By Brooks' theorem every connected component is four-colorable, since odd cycles and cliques of size at most four also admit four colors. One independent class therefore allows simultaneous removal of at least (γ/4 − o(1))n sites with all four partners per site still present.
