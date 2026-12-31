# The 30 × 30 checkerboard with a symmetry

**Result for review.** On either color of the 30 × 30 board, among all sets invariant under at least one nonidentity symmetry of the square and with no collinear triple of any slope, the maximum size is 44.

The conjectured unrestricted lower bound at this size is 46. Any set of 45 or more must have trivial square stabilizer. [Four examples of size 45](odd/README.md) break every square symmetry. Whether a 46-set exists remains open in this computation.

[44-point witness](witness.json) · [Verification program](replay.py) · [Search sources](raw/) · [Recorded searches](records/)

## Reproduction

Run in this directory with Python 3.10 or later, assertions enabled. Only standard Python modules are needed. The searches require g++ with C++17 and an x86-64 CPU with AVX-512BW and AVX-512DQ. Set CXX to choose another compatible compiler.

```sh
python3 replay.py
python3 replay.py --smoke
python3 replay.py --full
```

The first command verifies the witness, all 13,244 triple determinants, both colors' price inequalities, generation of the profile lists and consistency of the search records. The smoke test also compiles each program and replays its last profile. To check the exclusion, the third command reruns every tree and compares all recursive-call counts to the records. The call counts allow reproducibility checks. Reading a record alone does not establish an exhaustive result.

To reproduce only one family use, for example, `python3 replay.py --case odd --full`. To inspect solver inputs use `python3 replay.py --write input`. Each solver reads its text input from standard input. Two optional arguments restrict it to an inclusive range of one-based profile indices. It prints a witness to standard output and exits immediately on success. Its standard error reports profile index, residual budget, calls on this profile, cumulative calls, solution count and CPU seconds. Timing is informational. A timeout has no bearing on the proof.

| Case | Symmetry | Target | Profiles | Recursive calls | Witnesses at target |
|---|---|---:|---:|---:|---:|
| half | Half-turn, even color | 46 | 422 | 774,736,352 | 0 |
| odd | Main diagonal, odd color | 46 | 78 | 10,164,485 | 0 |
| even | Main diagonal, even color | 46 | 2,453 | 85,009,851 | 0 |
| fixed | Main diagonal, even color | 45 | 1,221 | 87,310,986 | 0 |
| Total | | | 4,174 | 957,221,674 | 0 |

## Reduction by symmetry

Use coordinates from 0 to 29. A point has color (x+y) mod 2. A quarter-turn or a horizontal or vertical reflection exchanges colors, so cannot preserve a nonempty one-color set. The nontrivial symmetries left are the half-turn and the two diagonal reflections. Vertical reflection conjugates one diagonal reflection to the other, exchanges the colors, and commutes with the half-turn. We therefore need only the even color for a half-turn, and both colors for reflection in x=y.

For the half-turn or reflection in x=y on the odd color, all orbits have size two. An invariant set of size at least 45 would contain 23 whole pairs. For reflection on the even color the main diagonal can contain at most two singletons. An invariant set of size 45 must have exactly one. Any larger such set either contains 23 pairs, or contains 22 pairs and two singletons. The reflection cases consider all these possibilities.

The supplied 44-point witness was found using a half-turn search and checked directly. Vertical reflection transfers it to the other color.

## Signed line prices

Use the arrays A, P, Q in replay.py, indexed from zero. The price of a row or column with index i is A[min(i,29−i)]. For a point with even x+y, the sum diagonal price is P[min(x+y,58−x−y)/2] and the difference diagonal price is Q[14−|x−y|/2]. For odd x+y, exchange P and Q and use integer floor division by two.

Every point's sum of prices is at least 178. Define its site cost to be this sum minus 178. Each line of price w and population c has vacancy cost 2 max(w,0)−cw, nonnegative for c in {0,1,2}. Counting the price of each occupied site in its four lines shows that the total of all site and vacancy costs for a target of m points is

    8 sum(A) + 4 sum(max(w,0) over P,Q) − 2 Q[14] − 178 m.

The missing copy of Q[14] represents the unique central diagonal in that family. The displayed budget is 220 for m=46 and 398 for m=45.

## Half-turn profiles

There are 225 pairs of opposite squares. Take the representative (x,y) with x < 15 and write

    U = min(x+y,58−x−y)/2
    V = 14−|x−y|/2
    X = x
    Y = min(y,29−y).

A chosen pair occupies one slot in each folded family. Each level has capacity two except V=14, the line x=y through the board center, which has capacity one pair. Divide the entire budget by two. A folded level of capacity h and pair count c costs h max(w,0)−cw. The script enumerates both diagonal count vectors summing to 23, discarding partial vectors whose vacancy costs exceed the budget 110. Exactly 422 ordered pairs of vectors survive. Their residual budgets must cover both chosen site costs and all axial vacancies.

## Reflection profiles

A nontrivial pair is (x,y), (y,x) with x<y. In coordinates u=x+y and v=y−x it becomes (u,±v). In the even-color programs these two coordinates are both divided by two. A pair takes one slot in each of the two axial levels x and y, one entire sum diagonal u, and one slot in each of the two opposite difference diagonals. After dividing by two, the axial labels have capacity two and a sum label has capacity one. Replace a negative sum price by zero, adding the corresponding cost of using that sum line directly to the chosen pair's site cost. In other words, the pair costs

    A[x folded] + A[y folded] + max(sum price,0) + difference price − 178.

Only the counts of pairs on each absolute difference level are prescribed in advance. Their vacancy costs are deducted from the remaining budget. On the odd color the matching prices in descending order of absolute difference are P, giving 78 profiles at budget 110.

On the even color the noncentral absolute differences use Q without its last entry. Suppose f singles occur at (i,i). Fix their positions before choosing the pairs. A single uses one of the two axial slots of label i and prevents every pair from taking its sum diagonal. Its site cost together with the wasted slot on that diagonal is

    c(i) = 2 A[min(i,29−i)] + 2 max(P[min(i,29−i)],0) + Q[14] − 178.

The unused slots on the central difference diagonal cost (2−f) Q[14]. Subtract these charges together with all c(i) from the original budget and divide by two. The remaining pairs number (m−f)/2. A half-turn takes single i to 29−i without changing absolute differences. Thus for f=1 it suffices to take i≤14 and for f=2 to take i+j≤29. This gives 2,453 profiles at m=46 with zero or two fixed points and 1,221 at m=45 with one.

## Tree traversal and exclusions

In the half-turn case, two opposite points together with a third form a triple exactly when the two centered vectors are proportional. For three distinct pairs with centered vectors p,q,r, some choice of signs is collinear if and only if

    det(p,q) ± det(q,r) ± det(r,p) = 0

for one of the four sign patterns. Under reflection there is the analogous test with the three terms v1(u2−u3), v2(u3−u1), v3(u1−u2). An orbit meeting an occupied sum diagonal is disallowed. With a fixed point at (s,0) in the transformed even-color coordinates the two further orbits (u,±v), (w,±z) are incompatible when |(u−s)z| = |(w−s)v|. Two fixed points can never form a triple with an off-axis point.

Selecting a pair removes every forbidden addition and all pairs on exhausted levels. For each level let f be the number of free pairs and d its remaining quota or capacity. A prescribed level with f<d is impossible. Every other level must waste max(0,d−f) slots. Deduct those vacancy charges provisionally at the current node. On an unprescribed level priced w>0, at most floor(remaining budget/w) of its remaining min(f,d) slots may now be omitted. For a required count t>0, the first chosen pair in that level's current order must be among its first f−t+1 candidates. The solver picks the level minimizing 2(f−t)+2−t. A positive prescribed requirement always remains before all pairs are placed.

The updates of f and d use 64 individual byte lanes. Unprescribed labels of zero price may be omitted from this vector, but are still barred when full. All counts fit in bytes. Prices in the vacancy calculation are nonnegative and at most 108. The multiply-add of two adjacent byte positions fits in signed 16-bit integers. All other totals use wider integers.

Transposition preserves each folded diagonal label of the half-turn case. For odd-color reflection the analogous symmetry is the half-turn, preserving all absolute differences. If the root branches on a prescribed diagonal in either search, orient a solution so that its first index in that diagonal is no larger than the first transformed index in the same diagonal. The solver skips a root choice i if its image is smaller, and bars each later choice in the same diagonal whose image is smaller than i. There is no such test on other levels.

## Sources and scope

The search programs adapt the companion side-28 and side-25 implementations. The signed price argument builds on work by [Thomas Prellberg](https://arxiv.org/abs/2605.09215), [Max Cohen](https://github.com/cohenmax95/checkerboard-no-three-in-line-n24) and [Robin Löbbecke](https://doi.org/10.5281/zenodo.25693897). The 44-point witness was found via a separate local search inspired by [Seth Christopher](https://doi.org/10.6084/m9.figshare.35477224.v1).

This is a computer-assisted research draft prepared with OpenAI Codex. Independent review and a priority check remain open. No unrestricted upper bound of 44 follows from these searches.
