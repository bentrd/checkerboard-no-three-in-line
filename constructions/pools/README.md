# Mixing pairs of 42-point placements

See pools.pdf for the proof, input list, closure result and adjacency graph. Work in the parent directory with Python 3.10+ and assertions enabled.

~~~sh
python3 -B pools/check.py
python3 -B pools/check.py --full
~~~

The short command reads the compressed list of 41-sets, verifies every triple indirectly using masks of primitive steps, and checks all one- and two-site extensions. It also checks the single-replacement graph and the 12 unions containing exactly one collinear triple. The full command also rebuilds the unions from the source placements, compiles search.cpp with GCC and enumerates every legal 41-subset, comparing the entire generated transcript with the stored one. The integer search uses unsigned 128-bit masks and C++17. Allow an 8 MiB stack or more. No optimization library is needed.

The complete search was run in three disjoint batches as the set of example placements grew.

| Batch | Unions | Calls | Leaves |
|---|---:|---:|---:|
| Initial 292 placements | 18,603 | 67,412,589 | 1,610,460 |
| Next 92 placements | 7,770 | 27,797,935 | 710,013 |
| Last four placements | 387 | 1,418,551 | 33,876 |
| All | 26,760 | 96,629,075 | 2,354,349 |

The batches partition the final input. A full replay simply uses one sorted input. The first transcript line consists of the number of unions, total recursive calls, total leaves and number of distinct 41-sets among the leaves. Subsequent lines are the distinct sorted 41-sets in lexicographic order. Their order and the three totals are independent of how one partitions the input. The count 21,680 in the paper restores all square images preserving the even color.

## Integer arithmetic

A price adjustment uses a positive radius R at most 2,400. With residual capacity c and h available sites on the line, increase its price by

    max(−w, trunc((sum_i clamp(floor(R/2)+s_i, 0, R) − c R)/h))

where the sum uses exactly those h sites. The truncation is toward zero. Subtract the same adjustment from their deficits. This rule chooses prices only. Every price vector is tested by the identity on page 2. A line price at least 4096+1200 cannot increase because all its incident deficits are at most −1200. A single increase is at most 2400. Prices thus stay between 0 and 7696. Dropping a priced line restores its contribution to the deficits on the remaining sites.

The search checks fewer than 1,024 lines in each union and fewer than 100 incident lines at a site. In particular an absolute bound of 800,000 holds for deficits. The sums of price contributions, positive deficits and the branch scores all fit in signed 32-bit integers. Counters use 64 bits. Every branch removes at least one of at most 84 sites. The two methods of finding collinear triples are independent, using determinants in C++ and integer steps in Python.
