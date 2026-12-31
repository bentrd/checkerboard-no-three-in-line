# More 42-point placements at side 28

All coordinates are zero-based on the even color. Each line of boards.txt uses point indices 14x + floor(y/2) for the corresponding coordinate list in boards.json.

Run `python3 -B check.py` here with Python 3 and assertions enabled. It tests all 11,480 determinants on every board, verifies that no outside point can be added directly, and checks distinctness under symmetries of the square. For even-color sets on an even board only identity, half-turn and the two diagonal reflections need to be tested. The other four symmetries exchange colors. If ../boards/28even.json is available the verifier also checks inequivalence to that example.

## Discovery

The search maintains a legal set and counts its secants through each outside candidate. For each candidate p these secants are disjoint pairs of current points. Otherwise a shared endpoint would make three old points collinear. To insert p it suffices to remove one endpoint of each pair. The search samples candidates with up to four secants and enumerates possible endpoint choices. It uses bit sets to score how many other new points could be added, penalizes recent repeats and refills greedily. Some runs use a subregion bounded by diagonals. None impose a symmetry. A follow-up search explores exchanges of up to seven points between 42-sets.

The witnesses are directly verifiable. The search method and its random choices are not part of their validity. These examples do not decide whether 43 is possible. No claim is made about prior discovery.

## A count independent of coordinates

The nine examples here have distinct multisets of pairwise squared distances. Combining them with 28even.json and the 252 boards in halfturn28/sets.txt yields 292 distinct even-color placements after closing the ten asymmetric examples under color-preserving square motions. Flipping one coordinate gives 292 on the other color. The even-color list has 136 distinct multisets of squared distances, so at least 136 of these configurations are pairwise noncongruent under arbitrary Euclidean isometries. These counts are lower bounds. The script checks the combined count when the two companion files are present.


## Local exclusion

A legal 43-set can share at most 33 sites with any of the nine 42-sets here. To share at least 34 it would have to arise from one of them by deleting at most eight points and adding one more point than was deleted. Direct addition is excluded by the maximality check. For each seed the companion trade search in ../halfturn28/trade.cpp exhausted all 151,229,280 nonempty deletion sets up to size eight and all compatible additions, finding no extension to 43. The same applies to the images under square symmetries.

Run `python3 -B replay.py` from this folder to redo the search and compare the counters with trades.txt. The command needs GCC, x86-64 AVX-512 support including vector population count, and the companion source. Each line in trades.txt gives the seed number and the numbers of deletion sets of sizes one through eight admitting enough individually possible new points to require a joint compatibility test. Replaying all trees establishes the reported exclusion. Checking counters alone is insufficient.
