# Seven singles and eighteen opposite pairs

**Result for review.** On side 28 a legal 43-set with exactly 18 opposite pairs is impossible. Together with the five-single search and the exclusion of 20 or more opposite pairs, this shows that at most 17 pairs about the board center are possible. At least nine sites lack opposite partners.

The search checked all 105 initial indices up to transpose and half-turn. It reached 16,652,586 seven-single choices, of which 14,111,659 had no collinear triple. The geometric witness test retained 6,114,327. The core search visited 449,427,919 nodes in 4,716,229 trees and found no placement.

This calculation uses the [same encoding, prices and 42-point overlap exclusion](README.md) as the five-single calculation. It tests a distinct case and does not rely on the five-single search.

## The necessary condition on triples

Suppose a legal 43-set consists of a 36-point half-turn invariant core A and seven singles. Take three of the singles p, q and r. Attempt to add ±p, ±q and ±r to A. Skip this test if two lie on a common diameter or if some choice of signs for the three singles gives a collinear triple.

Otherwise the six new points contain no triple. A triple involving two core points and one new point is impossible by half-turn invariance of A. A triple involving both members of a new pair and one core point is also impossible since the opposite core point would then give a triple in the original set. A triple involving two original singles and one core point is excluded, as is its half-turn image. Thus if none of the three lines

    (p,−q), (p,−r), (q,−r)

contains a core point, the extension is legal. The resulting symmetric 42-set retains 39 of the original 43 sites, contradicting the overlap exclusion. Each triple tested therefore gives a single requirement that the selected core pairs meet the union of those three lines. The program stores up to 35 such requirements in a 64-bit mask. One core pair can satisfy many of them.

## Enumerating seven singles

The capacity price before placing any singles minus 18 times 694 equals 2810. Write A(S) for the capacity price lost by installing the current singles S. As in the five-single calculation, opposite lines of price w with a and b current singles lose max(a,b)w. The central difference line loses its one slot if occupied. A necessary condition for the final seven singles S' is A(S') ≤ 2810.

For a noncentral level define its imbalance cost as w|a−b|. For the central line take w when there is one single on it and zero otherwise. Then

    2 A(S) = sum of all site prices of S + sum of all imbalance costs,

where a site price is the sum of its four line prices, at least 694. All terms are exact for at most two singles on any line.

Suppose k more singles are needed and the remaining budget is B = 2810 − A(S). A completion requires a reduction in total imbalance cost of at least 694k − 2B. To bound the possible reduction from above, form a list for each of the four line families. Each current single on the more populated side of an unbalanced level contributes its price w if a free site remains on the less populated side. A single on the central line contributes similarly if it is the only one there and a second could still be placed. Each unit reduction of an existing imbalance needs a new single in the indicated position. The lists may overcount the available reductions, for example when a=2 and b=1. Summing the k largest entries of each list, or all if shorter, gives an upper bound G on the total reduction.

If k=1 a stronger test applies. Installing the last single costs its four prices except on levels where the opposite side has strictly more singles or where it becomes the second on the central line. These discounts total at most G. Thus G ≥ 694 − B is also necessary.

Choose the initial single by minimizing the pair index over all singles and their transposes. Transposition and half-turn preserve the color and the problem. Hence the first site can be the even internal index 2t, and no remaining single or its transpose can have pair index below t. The program tries every t satisfying this rule. Ties can lead to repetition but cannot omit a set.

At each subsequent step choose an eligible line from the lists, branching on its first new site in index order and also on leaving the line unused by further singles. If there is no such line, use the whole remaining site list and require its first new site. Remove each new site and its opposite from future choices, as well as sites on lines already full. The capacity loss is nondecreasing. After seven selections the program checks that the singles have no triple and forms the requirements above.

For interior starts t ≥ 14 the implementation uses an additional filter when four or more singles have been placed. Any proposed next site whose own capacity loss on even one level exceeds B cannot belong to any completion, by monotonicity of the total loss. The filter keeps every position on levels of price at most B and every position with zero incremental cost on the level. It intersects these allowed sets over the four families. It can omit the imbalance test and use the whole list for branching when few choices remain. These changes affect search order and runtime only.

## Completing the core

Use the [five-single core search](README.md) with 18 pairs in place of 19. Each unmet union of witness lines requires at least one pair. If an unmet union has only one or two candidates, it can be used immediately without the additional vacancy-price pruning. The same collinearity masks and branching proof apply.

## Reproduction

Run in this directory with GCC and assertions enabled.

```sh
g++ -O3 -march=native -std=c++17 seven.cpp -o seven
./seven < prices.txt > replay7.txt
diff -u results7.txt replay7.txt
```

The recorded counts combine searches on the ranges [0,4), [4,14) and [14,196). The release source consolidates the two search orders into one program. The full command above replays all three ranges.

The optional arguments are lower and upper pair indices for t, with the upper limit excluded. Each row of results7.txt contains t, the number of seven-single choices reaching the full check, the number without a collinear triple, the number with every witness requirement individually possible after the geometric exclusions, the number reaching the core tree and its recursive visits. Ties can produce repeated choices. Any candidate survivor prints its 43 board indices and ends the run with status 42.
