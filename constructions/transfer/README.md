# Centered transfers between square boards

Consider a set on a single checkerboard color with no three points on an ordinary Euclidean line. Align the centers of the source and target squares. Match some target points to distinct source points, with the indicated bound on the displacement in **each** coordinate. Any unmatched target points can be chosen anywhere on the same target color.

For the ten specific sources in [sources.json](sources.json), exhaustive search excludes each of the following transfers on either target color.

| Source side | Source sets | Points per source | Target side | Target size | Minimum matches | Free target points | Displacement per coordinate |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 29 | 6 | 44 | 28 | 43 | 36 | 7 | ½ |
| 30 | 3 | 45 | 28 | 43 | 43 | 0 | 1 |
| 31 | 1 | 48 | 30 | 46 | 40 | 6 | ½ |

For example, any legal 43-point placement on side 28 would match at most 35 points of each of the six side-29 sources at the stated tolerance. This leaves the unrestricted problems open. Each exclusion also holds for every square symmetry of its source, since the inverse symmetry preserves the centered displacement rule and both target colors are covered.

## Verification

Run the following commands in this directory. The first uses only Python 3.8 or later and its standard library. The second additionally requires a C++17 compiler available as `c++`, or set `CXX` to its executable name. No solver, external data, or particular processor instruction set is required.

```sh
python3 -B check.py
python3 -B check.py --replay
```

The first command checks source legality by determinants, verifies quarter-turn symmetry where used, generates the domains and checks the transcript format and totals. The second compiles [transfer.cpp](transfer.cpp) in a temporary directory, repeats every search and compares all counts. A successful construction would print its site indices and stop with an error. For a short trial, `python3 -B check.py --case 7` repeats just the eighth case. With GCC or Clang on a supported host, adding `--native` requests `-march=native` for faster local execution.

Each row of [nodes.txt](nodes.txt) records the source side, zero-based source index within that side, target color before reflection (0 for even), recursive calls for matching, and recursive calls for unrestricted insertion. The 14 searches have 111,728,859 matching calls and 400,952 insertion calls. Replaying the searches is necessary to verify the exclusions.

The side-29 inputs are the six side-29 entries from `../compression28/boards.json`. The three side-30 inputs come from `../paths/30.txt`, where each index is 15x + floor(y/2) on the even color. The last source is from `../boards/31_1_48.json`. All coordinates in the local copy are zero-based. The sibling files serve only to identify the inputs.

## Why the enumeration covers each transfer

Let the side lengths be s and n, and let d = s − n. From a source coordinate x to a target coordinate a the centered displacement is a − x + d/2. The domain generator tests |2(a − x) + d| ≤ d in each coordinate and retains only target sites of the required color. It then reflects an odd-color target across its horizontal midline, so the C++ program always uses the even color. For side 29 the source is quarter-turn invariant. A quarter turn interchanges target colors on side 28 while preserving the displacement rule, so only one target color needs testing for these six sources.

A matching of more than the required size can be reduced to the required size by forgetting matches. Choose a pending source point with fewest available target sites. Branch over all those sites, and also over omitting the source point if the omission allowance permits it. The initial allowance equals the number of source points minus the required number of matches. A source point with no remaining option must be omitted. The union of the remaining domains must contain enough distinct sites for the remaining matches.

Choosing a target site removes it and every site collinear with it and a previous choice. The program generates these masks by testing the determinant of every triple on the target color. When enough matches have been made, choose the remaining sites in increasing order from all still available sites. These choices need not belong to any source domain. Site indices are (n/2)x + floor(y/2) for x+y even.

## Price bound

Assign nonnegative integer prices to the rows, columns and diagonals of slopes ±1, as specified in `prepare`. The excess of a site is the sum of its four incident prices minus a floor of 694 for side 28 or 178 for side 30. The program verifies every excess is nonnegative. For target size K, twice the sum of all prices minus K times the floor is 762 on side 28 and 220 on side 30. This equals the sum of the K site excesses plus the price of every unfilled line slot, counting two slots per line. A branch cannot spend more than this budget.

Only in the fully matched side-30 to side-28 transfer, the program uses two additional lower bounds on the remaining expenditure.

* Sum the cheapest available excess for each pending source point. Discard the largest costs for as many omissions as are still permitted, at most two.
* For each line, count its selected sites plus the number of distinct pending source points with any option on that line. A total of zero forces two empty slots, and a total of one forces one. Charge their prices.

These bounds can be added because they apply to separate terms of the budget identity. They remain valid when several source points compete for the same site.
