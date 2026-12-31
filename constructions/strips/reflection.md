# Reflection obstruction for four filled strips

Let $q$ be odd, $m=(q-1)/2$ and $L\ge6q$ an integer. Form the east arm $E$ from lattice sites
$$
 (L+x,y),\qquad |x|\le m,\quad |x|+|y|\le2q-1,\quad x+y\text{ odd}.
$$
Include its images under the three nonidentity quarter-turn multiples about the origin. A full arm has $2q$ sites, giving $8q$ in total.

**Claim.** For $q=3,5,7,9,11,13,15,17,19$ no such full placement is both invariant under $(X,Y)\mapsto(X,-Y)$ and free of collinear triples. The check is independent of $L$. It uses reflection in addition to the rotations.

## Reduction to one arm

The four arms are disjoint since $L-m>2q-1$. Reflection therefore preserves $E$. Each of its $q$ columns contains at most two sites, so each contains exactly two. They have heights $y,-y$ for a unique $y>0$. These positive heights are distinct across columns. A repeated height would give two east sites and their two western mirrors on one horizontal line.

The pair in column $x$ uses the two local labels $x-y,x+y$. Each label $t$ gives an east site on the line $X+Y=L+t$ and a north site on the same line, by rotating the other member of the pair counterclockwise. Thus a repeated label would violate the line capacity. All $2q$ labels are odd and have absolute value at most $2q-1$, so every odd integer from $-(2q-1)$ through $2q-1$ occurs exactly once.

## Exhaustion

Run `python3 -B reflection.py` with Python 3.10 or later. Each candidate $(x,y)$ represents both signs of the height. It covers its column and two labels. The verifier chooses an uncovered requirement with the fewest available candidates and tries every candidate covering it. A branch fails if a requirement has no candidate. Choosing a candidate removes all others sharing a requirement or its positive height.

The verifier also removes candidates making a collinear triple within $E$ with the new pair and a previously chosen pair. A triple would need three distinct columns, since the two sites of one column determine a vertical line. By reflecting the triple, its site in the new column may be taken at positive height. From that site group both signs in all other columns by the reduced rational slope with positive denominator. Two candidates in one group give exactly the forbidden triple. Each candidate appears at most once in a given slope group.

These tests preserve every possible full placement. A complete cover raises an error and prints the pairs. The search has no visit cap and found none. The columns below give the width, number of candidates and number of recursive calls, including the root.

~~~text
3  7    4
5  21   10
7  41   35
9  69   132
11 103  537
13 145  2799
15 193  17500
17 249  115461
19 311  880828
~~~

After the row and diagonal observations, only triples in the east arm were checked. Additional triples involving other arms could only remove candidates.
