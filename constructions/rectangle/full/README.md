# Full columns on a rectangular checkerboard

For a width M consider integer points (x,y) with 0 ≤ x < M and 0 ≤ y < N. All chosen points must have the same parity c of x+y and no three may be collinear. We ask for the first N ≥ M where **either** color admits 2M points. Such a set necessarily has two points in each column. The cases tested and their exact search counts are in cases.txt. The explicit configurations in witnesses.json use zero-based coordinates.

Run `python3 -B check.py` for direct determinant checks, dimension coverage and a table of thresholds and counts. Run `python3 -B check.py --replay` to repeat the exhaustive searches with thin2.cpp and compare every line of the transcript. The replay uses a C++17 compiler and AVX-512, by default g++ with -O3 -march=native on the current system. Counts alone do not prove an exclusion. The C++ replay is needed to verify the negative decisions.

## Starting length

Set X=2x−(M−1), Y=2y−(N−1), U=X+Y and V=X−Y. The sum of X² over the 2M points equals 2M(M²−1)/3. Distinct U values have spacing at least four on one color. Each occurs at most twice. In sorted order both the odd-indexed and even-indexed subsequences therefore have length M with gaps at least four. A list of M numbers with gaps at least four has sum of squares at least 4M(M²−1)/3. Indeed, centering the list only reduces the sum of squares, and the centered sum is the sum of pairwise squared gaps divided by M. Replacing all consecutive gaps by four gives the bound.

The same applies to V. Adding the U and V inequalities and using U²+V²=2X²+2Y² yields ∑Y² ≥ 2M(M²−1). Each row can contain at most two points. Taking the M rows with largest Y² and counting each twice yields the upper bound

    ∑Y² ≤ 2M(M²−1)/3 + 2(MN−(M mod 2))(N−M).

To evaluate the sum, put r=floor(M/2). The bound is four times the sum of (N−1−2i)² for 0 ≤ i < r, plus 2(N−M)² if M is odd. Together these inequalities require 3(MN−(M mod 2))(N−M) ≥ 2M(M²−1).

## Search and pruning

Try lengths in increasing order beyond that necessary test. If either dimension is even, reflecting the even coordinate exchanges colors. Otherwise both colors are tested until one succeeds. When N is odd, reversing the rows preserves a color, so the first selected pair may be assumed to have row sum at most N−1.

At each step branch on the unassigned column with fewest available points. Test every pair of its unblocked sites. Each chosen point forbids all further sites on every line it determines with a previously chosen point. The vertical line needs no separate test because only those two sites are used in the column. The line masks use the primitive integer direction doubled exactly when a primitive step would change color. The two endpoints are omitted. An assigned column retains exactly its two selected bits. A branch with fewer than two available sites in an unassigned column fails.

For an additional necessary bound write d=2M, h=N−M and z₊=max(0,z). Charge a point

    (U²−d²)₊ + (V²−d²)₊ + 2(h²−Y²)₊.

Give each U or V line with value t the price (d²−t²)₊. A row has price 2(Y²−h²)₊. Use only lines meeting the board color. The sum of the point charges plus each line price times its unused capacity is constant in any completion. With capacity two this constant is

    2∑X² + 4Mh² − 4Md² + twice the sum of all line prices.

This follows by subtracting the line prices through each point from its charge and using U²+V²=2X²+2Y². The program first reduces the capacities to the smaller of two and the original number of available sites on that line for the initial test. It then restores the corresponding constant via forced(base). At each node, lower-bound the remaining charge by the sum of the two cheapest available point costs in each unassigned column. Add all unavoidable unused capacity costs from lines with fewer than two sites still available, counting retained assigned sites as available. An excess over the residual budget rules out the node. In forced(), the two masks per projection encode lines covered at least once and at least twice.

Each row in cases.txt contains M, N, c, success (0 or 1), number of recursive calls, the initial budget, and on success a list of integers encoding 100x+y. The initial budget is unused for a column with fewer than two sites. A successful search stops at its first witness.

## Recorded thresholds

| M | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|----|----|----|----|----|
| First N | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 12 | 15 | 17 | 18 | 20 | 21 | 24 |

The complete replay covers all decision rows, including a positive search at 14 by 24. The cumulative node counts in table.txt include successful searches. The records are local calculations.

The neighboring cases 7 by 11, 10 by 16 and 14 by 23 all fit one fewer point than full capacity. Their additional JSON files supply explicit witnesses. The 7 by 11 file has one list per color. Run the independent Python script in the parent directory with python3 -B ../small.py to verify these placements and independently check the smaller upper bounds.
