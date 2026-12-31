# Additional 42-point placements and six necessary lines at side 28

The 24 sets in boards.json lie on the even color in zero-based coordinates and have no three collinear points. Their multisets of pairwise squared Euclidean distances are distinct. These multisets also differ from those of all the examples in the companion files boards/28even.json, legal42/boards.json and halfturn28/sets.txt. Together the files give at least **160 Euclidean congruence classes**. Closing the asymmetric examples under the four color-preserving motions of the square yields at least **388 placements per color** in total. Reflecting across a horizontal midline transfers the results between colors.

Run `python3 -B check.py` with assertions enabled to check the placements and necessary lines. If the three companion files are in the parent directory, it also checks the combined counts. To use a different parent directory, pass its path as the first argument. The script tests distinctness, the coordinate range and parity, all three-point determinants, and maximality under single additions. The rows of boards.txt give the same data in point indices 14x + floor(y/2).

## Individual necessary lines

Each of the three 43-point sets in near.json has exactly one collinear triple. The verifier computes those triples directly and checks the recorded values. Each triple requires its own line restriction in any fixed subfamily of the original line restrictions proving that 43 points are impossible. Omitting that restriction would leave its 43-point set feasible. Transposition and half-turn symmetry give the six necessary lines on the even color

- x + y equal to 20, 24, 30 or 34
- x − y equal to 12 or −12.

Substitute 27 − y for y to obtain the corresponding lines on the opposite color. Deleting any one member of a recorded triple gives a legal 42-point placement. The verifier also checks these deletions against the combined sets when the companion files are present.

## Local search

The search began from placements on boards of sides 27, 29 and 30, translated and cropped to side 28, as well as previous 42-point examples and nearly feasible 43-point sets. A tabu search moved one to three points at a time, adjusting line weights when triples persisted. The validity of the explicit witnesses is independent of these search choices. The examples do not decide whether a legal 43-point placement exists.

An exhaustive exchange search from each of the 24 placements finds no legal 43-point placement sharing 34 or more sites with any of them. The same holds for all their images under board symmetries. Each possible overlap of that size preserves 42 minus k of the sites for some k from zero through eight. The zero case is excluded by maximality. For each deletion set of size k from one through eight, the search counts unblocked outside sites and tests all possible joint insertions of k + 1 such sites if enough remain.

Run `python3 -B replay.py` to reproduce this last search using the companion halfturn28/trade.cpp program. The replay needs GCC and an x86-64 CPU with AVX-512 vector population counts. Each row of trades.txt gives the seed number and the number of deletion sets requiring a joint insertion test at each depth. The replay reruns the search and compares these counters.
