# A restriction on a hypothetical 43-point placement

On a 28 by 28 board with coordinates 0 through 27, any 43 distinct marks on one checkerboard color with no three collinear have **at most 19 complete pairs reflected across either long diagonal**. A complete pair consists of two distinct selected sites interchanged by the reflection. The calculation does not exclude arbitrary 43-point sets.

This is a computer-assisted research draft for independent review. The calculation uses integer prices and an exhaustive search. OpenAI Codex developed the argument and code. No priority claim is intended.

## Reproduce

Run these commands from this directory on a machine with GCC and assertions enabled.

```sh
g++ -std=c++17 -O3 search.cpp -o search
(./search 0 && ./search 1) > replay.txt
diff -u results.txt replay.txt
```

The two lines of prices.txt are in order of color. Each starts with a positive scale followed by 70 nonnegative integers. The verifier checks the bounds on every input and the covering inequality on every two-point orbit. The prices came from a four-direction linear program for reflection pairs. Their validity is independent of the optimization procedure. No external solver or data is needed.

## Why this covers both diagonals

Reflection of the whole board by replacing y with 27 − y interchanges its long diagonals and swaps colors. It preserves collinearity. It therefore suffices to study reflection across x = y, for each color separately.

If 43 selected points include at least 20 reflection pairs, there are only two possibilities.

* With 21 pairs, one unpaired mark remains. The program allows that mark to lie anywhere on the chosen color, including off the diagonal.
* With 20 pairs, three marks remain, no two interchanged by the reflection.

The code enumerates one mark or all unordered triples without a reflected pair. It rejects collinear triples. The remaining search variables correspond to whole pairs, represented by (u,v) with 0 ≤ u < v ≤ 27 and u+v congruent to the selected color modulo 2. Selecting that variable places both (u,v) and (v,u).

## Capacity accounting

Each variable occupies one position on each of four labels. Write X[a] and Y[a] for the numbers of leftover marks on x=a and y=a.

* Axis labels 0 through 27. The variable uses labels u and v. Label a has capacity 2 − max(X[a],Y[a]) because every variable using the label occupies one position on each of its two lines.
* Sum labels 28 through 55. The variable uses 28 + floor((u+v)/2). Its two marks have equal sum, so the capacity is one if the corresponding sum does not occur among the leftover marks and zero otherwise. On one color, floor(sum/2) is injective on the possible sums.
* Difference labels 56 through 69. The variable uses 56 + floor((v−u−1)/2). For each positive difference magnitude r of the given parity the capacity is two minus the larger of the two leftover counts for signed differences r and −r. Difference zero contains only fixed points. Its capacity is enforced by the triple check. On the even color the last difference label is unused and has price zero.

The price of a variable is the total of its four label prices minus the common scale. This is nonnegative. Let K be the desired number of variables. Initially the budget is the sum of each label capacity times its price, minus K times the scale. In any complete solution this budget equals the sum of selected variable prices plus the total cost of unused positions on all labels. This follows by regrouping the four contributions for each selected variable.

## Exhaustion

The code tracks the remaining budget after the chosen variable costs. On each label with c remaining positions and f free variables, at least max(0,c−f) positions will remain unused. Subtract their cost on all labels to obtain the spare budget. A negative result excludes the node. Any selected variable must itself cost at most the spare budget. On a label of price w > 0, at least min(c,f) − floor(spare/w) further variables must be selected.

If a label requires r > 0 new variables, the search enumerates the first selected member of that label in the prescribed order, among its first f−r+1 free members. Earlier members are removed before descending. If the chosen label has no required member the additional branch omitting that whole label is included. If no priced label has free members, the search uses all free variables and the number of unfilled selections. Counts and line labels are updated on descent and restored on return.

All triples are covered by the following checks.

* Three leftover marks are checked at the start.
* A triple using both members of a pair lies on a constant-sum line. The capacity of the sum label rules this out.
* A triple using at most one member of each pair is checked by precomputed masks. For two already determined sites, the mask forbids any pair with either member on their line. Unions over both orientations of each chosen pair handle one or two chosen pairs, including combinations with leftover marks.

An entry reaching K variables triggers a separate determinant test for every triple, prints the candidate and exits with status 1. Completing the search with no entry reaching K excludes the entire class under consideration. The expected output files report patterns before testing the leftovers for collinearity, trees after the initial budget check, and recursive visits including failed leaves.
