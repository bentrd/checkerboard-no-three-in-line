# Five singles and nineteen opposite pairs on side 28

**Result for review.** A legal 43-point placement on one color cannot consist of 19 opposite pairs with five further points lacking their opposites. This argument uses the companion half-turn census and the companion exclusion of retaining at least 35 sites of a symmetric 42-set in a legal 43-set. In combination with the exclusion of 20 or more opposite pairs, the bound is 18 at this stage. The [seven-single search](seven.md) also excludes exactly 18 pairs and reduces the bound to 17.

Run in this directory with GCC and assertions enabled. Omit -march=native to use the scalar fifth-point filter.

```sh
g++ -O3 -march=native -std=c++17 search.cpp -o search
./search < prices.txt > replay.txt
diff -u results.txt replay.txt
```

A survivor would print its board indices and stop with exit code 42. A zero exit and matching results.txt verify this part of the proof. Other parts establish the cited overlap exclusion independently.

## The necessary lines

Use the even color, since flipping a coordinate exchanges colors and commutes with the half-turn. Write −p for the opposite of p about the center. Let A be the 38-point core of complete pairs. Choose any two of the five singles p and q. If they are on different diameters, **the line through p and −q must meet A**.

Indeed, attempt to complete A with ±p and ±q. Any triple involving two core points and one new site would already occur in the given set or its half-turn. A triple involving p and q simultaneously is similarly excluded, as is one involving both their opposites. A triple using both members of one new pair must lie along its diameter. That diameter cannot contain a core point because then its opposite is also in A. It cannot contain a member of the other new pair by the assumption on diameters. Thus the only possible obstruction, up to a half-turn, is a core point on the stated line. Without one we obtain a legal symmetric 42-set retaining 40 sites of the original 43, contrary to the overlap exclusion.

## Enumerating singles

A board index 14x + floor(y/2) encodes the even-color point (x,y). In the internal order, indices 2t and 2t+1 encode board indices t and 391−t respectively. Enumerate increasing tuples of five internal indices from distinct pairs. A simultaneous half-turn allows the first index to be even. A pair of indices can occur together only on the same diameter or with a potential witness core point on the required line, excluding their own pairs. The graph arc stores this condition. The code checks all five singles for collinearity and removes every pair that would form a triple with singles, including pairs on their diameters.

## The price test

The weights in prices.txt are the axial, sum and difference lists of the companion calculation. Negative entries are replaced by zero. The program checks that opposite lines have equal prices and every point has total price at least 694. A folded level combines a line with its opposite. Each core pair uses one slot of each of four levels. A level has two slots except for the central difference diagonal x=y, where a pair uses the entire line so there is one slot. If a level has a and b singles on opposite lines, it loses max(a,b) slots. The central line loses one slot when nonempty.

The original capacity price minus 19 times 694 equals 2116. The loss of capacity from singles cannot exceed this. In the fast filter, charge every single its four prices and subtract one level price for every two singles on opposite lines of that level. This underestimates the loss since a+b−ab ≤ max(a,b). On the central line the loss estimate for m singles is m−m(m−1)/2 in units of the level price, valid for m at most two. The fifth-point test performs this comparison in blocks of 16 indices. The code then computes the exact capacity loss of each surviving tuple.

## Completing the core

The residual budget equals the sum of chosen pair costs, each the four prices minus 694, plus the total cost of unused slots. With c slots and f available pairs on any level, deduct the inevitable cost of max(0,c−f) unused slots provisionally to get the spare budget. A negative result excludes the node. Any new pair cost must fit the spare budget. On a level of positive price w, at least min(c,f)−floor(spare/w) further pairs are required. On an unmet witness line at least one pair is required.

For a required count r>0 the first selected pair on that level must be among its first f−r+1 available pairs. Branch on these choices in order, discarding earlier alternatives before descent. If no requirement exists, the code branches on a priced level with an extra branch omitting the whole level. If no such level exists, the entire free list is used with the total number of missing pairs. Never continue with fewer free pairs than missing ones.

Precomputed masks exclude triples. After the singles check these concern a diameter, a single and one member from each of two pairs, or one member from each of three pairs. The masks check both signs of each pair, using simultaneous half-turn invariance for triples with no singles.

This is a computer-assisted research draft developed with OpenAI Codex. Independent review remains open.
