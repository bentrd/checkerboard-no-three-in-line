# Mixing three corners of the 28 by 28 board

On the even color, use coordinates from 0 to 27. The four corners
are the following disjoint triangles. A pattern means the exact
intersection of a placement with the triangle, including every vacancy.

| Corner | Condition | Patterns among the 968 starts |
| --- | --- | ---: |
| 0 | $x+y\le 12$ | 843 |
| 1 | $x+y\ge 42$ | 843 |
| 2 | $x-y\ge 14$ | 868 |
| 3 | $x-y\le -14$ | 868 |

For any legal 43-site placement, at least **two of the four corner
patterns** would have to be absent from these lists. The lists are
formed from the [968 legal 42-site starts](../paths/README.md).
The three proposed patterns can be taken from three different starts.
The fourth corner and all 182 sites in the center are free. Reflect
one coordinate to obtain the corresponding result on the other color.

## Verification

Run `python3 -B check.py` from this folder. This requires Python,
GCC with C++17 and AVX-512, including vector population count.
The script checks the starting sets by determinants, forms the
pattern lists and compiles [corners.cpp](corners.cpp). The program
enumerates the compatible choices below and tries every completion.
A witness would print the 43 site indices and stop with exit code 42.
Indices are $14x+\lfloor y/2\rfloor$.

The two rows of [trace.txt](trace.txt) each start with the smaller
label of the prescribed opposite pair, followed by its number of
admissible pattern pairs. The remaining fields are cumulative counts
of admissible triples of patterns, triples entering the recursive
search, visits, forced decisions and binary branches. The full search
covers 27,918 triples of patterns and uses 71,671 recursive visits.

## Why these cases suffice

Any three corners contain an opposite pair. Outside corners 0 and 1
there are just fourteen possible even values of $x+y$, from 14 to 40.
Thus at least $43-28=15$ points are in corners 0 and 1 together.
Likewise at least $43-26=17$ are in corners 2 and 3 together since
$x-y$ has only thirteen possible levels outside those two.

For the first pair, transposition lets us prescribe corner 2 as
the third pattern. Reflection in the other diagonal exchanges 0
and 1 while leaving 2 and 3 invariant as regions. Compare the pattern
in 0 with the reflected pattern in 1. Unless they coincide, keep
the orientation whose first differing site lies in the pattern
in 0. For the other pair the two reflections exchange roles.
The pattern lists are closed under these operations.

For each pattern, record its member mask and the lines through all
its pairs. A second pattern must avoid these lines and have all its
own pair lines avoid the first pattern. Before adding a third pattern
also record every line through a point of each of the first two.
These tests detect all triples in the proposed union.

## Trying completions

Start with all sites in the two free regions. Every selection removes
that site and every site collinear with it and a previous selection.
This uses all Euclidean directions. For additional bounds use the four
families of rows, columns and diagonals of slope $\pm1$. A line with
fewer than three board sites can be omitted from these bounds.

If the remaining sites are covered by lines of a single family,
the sum of the residual capacities of its active lines must be at
least the required number $m$ of extra sites. Equality forces all
these capacities to be met. The program can retain any one such
family for the duration of a completion search. Whenever an exact
line has as many sites left as it needs, all are forced. Fewer means
failure. An upper-bound line with enough capacity for all its remaining
sites can be dropped.

Give each tracked line a nonnegative integer price $w_l$, allowing
signed prices for exact lines. Write $c_l$ for residual capacity,
$F=65536$ and $s_i=F-\sum_{l\ni i}w_l$ for each remaining site.
A completion needs

$$
B=\sum_l c_l w_l+\sum_i \max(0,s_i)-Fm\ge0.
$$

Indeed $B$ equals the sum of unused capacity times price, positive
deficits on omitted sites and absolute negative deficits on taken
sites. Hence $s_i>B$ forces inclusion and $s_i<-B$ forces omission.
A heuristic adjusts prices before applying this integer test. They
are clipped to $[-2F,4F]$ and stay nonnegative off the exact family.
There are at most 111 priced lines and each site belongs to at most
four. Thus even the sum of the absolute terms of $B$ is bounded by
$(111\cdot8+392\cdot17+43)F$, below the signed 32-bit limit.
The price updates sum at most 28 terms clipped to [0,20000] before
subtracting at most 40000. If no decision is forced, branch on both
choices for a remaining site. There is no depth or time cutoff.
