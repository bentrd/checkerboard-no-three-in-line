# A restriction on reflection in a central row or column

Place 43 distinct marks of one color on a 28 by 28 checkerboard, with coordinates 0 through 27. Suppose no three are collinear. Then across any of the lines x=13, x=14, y=13 and y=14 there are **at most 18 complete reflection pairs**. A complete pair consists of two distinct selected sites interchanged by the reflection. The calculation does not exclude arbitrary 43-point sets.

This computer-assisted research draft is for independent review. OpenAI Codex developed the argument and code. No priority claim is intended.

## Reproduce

Run these commands from this directory on a machine with GCC and assertions enabled.

```sh
g++ -std=c++17 -O3 -march=native search.cpp -o search
./search > replay.txt
diff -u results.txt replay.txt
```

The program automatically uses AVX-512F for a small integer filter on compatible processors. To use the portable scalar code on x86-64, omit -march=native. The search uses integer arithmetic. The 15 rows in prices.txt each give a positive scale and 69 nonnegative line prices, derived from linear programs. The program checks the covering inequality on every possible pair for every row of prices. No solver or external data is needed.

## Geometry

It suffices to study x=13 on points with x+y even. Interchanging coordinates and rotating the board a half-turn cover the other three axes. Replacing y with 27−y swaps the two colors without changing the axis x=13.

Each pair consists of (u,v) and (26−u,v) with 0 ≤ u < 13 and u+v even. The other sites are called singles. With K ≥ 19 pairs, there are 43−2K singles, either one, three or five. No two singles form a reflected pair. Singles may lie anywhere, including x=13 or x=27. A mark on the latter column has no mirror image on the board.

The program enumerates the possible singles. It rejects collinear triples among them. For the remaining pairs the capacities are as follows.

* Vertical labels 0 through 12. A pair uses label u once. The capacity at a is two minus the larger single count on x=a and x=26−a. Every pair on this label uses one position on each of the two lines.
* Horizontal labels 13 through 40. The pair uses 13+v. The capacity is one if the row is empty of singles, and zero otherwise. The pair consumes the entire row.
* Diagonal labels 41 through 68. Write D=(x+y)/2 and E=(26−x+y)/2. These indices are integers from 0 to 27 on the selected color. Reflection interchanges D and E. Every pair uses the two distinct labels 41+D and 41+E once each. At 41+t the capacity is two minus the larger of the single counts on D=t and E=t.

## Price tests

For each price row the budget equals the sum of each capacity times its price, minus K times the scale. The pair cost is the sum of the four prices it uses, minus the scale. This cost is nonnegative by direct verification. Every completed placement would account for the entire budget as pair costs plus the price of all unused capacity. A negative budget therefore excludes the current singles. We use the least of the 15 budgets, keeping its corresponding prices and scale for the rest of the tree.

## Avoiding an exhaustive loop over every fifth single

When there are five singles, partition the cases by the number on x=27, either zero, one or two. The first two indices include every such exterior single, and any remaining places among these first two are occupied by the earliest interior singles. The last three interior indices are in increasing order.

Using only price row 0, let L(S) be the total capacity price lost by installing singles S. Let d(p,q) = L({p}) + L({q}) − L({p,q}). Then

    L(S) ≥ sum over p in S of L({p}) − sum over unordered pairs in S of d(p,q).

For a horizontal row containing k singles, its reduction in capacity is one for k positive. The lower bound follows from k−k(k−1)/2 ≤ 1 and equality at k=0 with loss zero. For a vertical or diagonal label, a single contributes to one side, both sides or neither. If there are m contributions to both, a additional contributions only to the first side, and b only to the second, the loss is m+max(a,b). The sum of individual losses is m+a+b. The total discount is ab, which dominates min(a,b). This proves the inequality separately on each label. Multiplication by nonnegative prices and summation preserve it.

The program precomputes the individual losses and discounts. If the bound exceeds the original budget before any singles were placed, the whole five-site choice is impossible. The sieve checks up to sixteen fifth indices at once. All cases passing this test still undergo full price checks.

## Search

Every node tracks free pairs and residual capacities. If a label has c remaining positions and f free pairs, at least max(0,c−f) positions will remain unused. Subtract their cost on all labels to obtain a spare budget. A negative result excludes the node. Any new pair cost must fit in this spare budget. On a label of price w > 0, at least min(c,f) − floor(spare/w) further pairs are required.

If a label requires r > 0 new pairs, the first selected pair on it must be among its first f−r+1 free pairs. The search branches on those choices in order, removing earlier candidates before descending. If the chosen label is optional, a further branch omits the label entirely. When no priced label has free members, the search uses all free pairs and the number of unfilled selections.

Triples consisting only of singles were already checked. A triple using both members of a pair lies on a horizontal row and is excluded by the horizontal label. For every other type of triple, we precompute masks of pairs with either member on a line through two earlier sites. Unions over both orientations of each chosen pair account for two singles, one single and one member of a pair, or members from two distinct pairs. Reaching K pairs triggers a separate determinant test for every triple, prints the placement and exits with status 1.

In results.txt, exterior −1 means that the exterior count is unrestricted. Patterns count cases before the collinearity and full price checks. For five singles these counts are after the pair-discount sieve. Trees are cases reaching the recursive search. Nodes include rejected leaves.
