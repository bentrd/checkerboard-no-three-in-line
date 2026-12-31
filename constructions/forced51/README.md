# A fixed excluding family needs 67 principal lines on side 28

The four principal directions are horizontal, vertical and the two diagonals. If a fixed subfamily of ordinary Euclidean line constraints excludes every 43-site placement on the even checkerboard color, it must contain **at least 67 lines** in these four directions. Reflection across a horizontal midline gives the same conclusion for the odd color.

Run `python3 -B check.py` from this folder. This is a self-contained verification with no solver or external data. Each row of boards.txt gives 43 distinct even-color sites encoded by 14x + floor(y/2) for zero-based coordinates from 0 to 27. The script groups pairs by primitive line equation. Three or more pairs on a line are equivalent to at least three points there.

All 73 placements violate only principal lines. In 51 cases there is a single violated line. In 16 there are two, and in six there are three. A line with four or more selected sites counts as a single violated constraint, regardless of how many collinear triples it contains. The verifier checks that the 73 sets of violated lines are distinct.

Every excluding family must hit each of those 73 sets. The verifier forces each singleton, discards sets already hit and prunes if too many pairwise disjoint unhit sets remain. Otherwise it branches on including or excluding one line, chosen by a frequency heuristic. An empty set of options is infeasible. If there are as many available choices as nonempty sets remaining, one per set suffices. This proves that 66 lines fail and that 67 hit this particular list.

Combined with the separate 433-line lower bound for the other directions in pack28, the result requires **at least 500 individual lines** in total. The 51 named principal lines and the four oblique lines from extras28 give **55 individually necessary lines**. Those oblique lines already count towards the 433.

The eight additional singleton constraints come from adding one point to new 42-sets found by walking among legal 40-sets. The earlier search used one- and two-site changes to minimize collinear triples, periodic targets for diagonal occupancies and reduced penalties for selected central rows, columns and short diagonals. It also tried adding two or three sites to legal partial placements while maintaining all nonprincipal constraints. Only the displayed placements enter the proof. These constraints do not decide whether a legal 43-site placement exists.
