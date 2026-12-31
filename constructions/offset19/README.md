# Displaced half-turns on the 28 by 28 board

**Claim.** If a monochromatic legal set of 43 sites exists, it has at most 18 disjoint pairs with any one prescribed midpoint different from the board center. This leaves at least seven sites outside the pairs at that midpoint. The claim also applies to a larger set, since 19 pairs could be retained on passing to a 43-subset. No symmetry assumption is made on the five other points tested by the search.

Run `python3 -B replay.py` here with Python 3.10+ and GCC supporting C++17. The script regenerates the 74,047 diagonal profiles with [the unrestricted sieve](../sieve28/README.md), compiles `search.cpp`, runs it, and compares all rows with `records.txt`. A witness would print its coordinates and exit with status 42. A successful replay records no witness.

## Centers

Reflect one axis if necessary to put all points on color zero. A center admitting an opposite pair acts by
$(x,y)\mapsto(A-x,B-y)$ with integer $A,B$ of the same parity. Write $d=27-A$ and $e=27-B$. Transposing coordinates and taking the board's own half-turn let us assume $d\ge |e|$ and $d\ge1$. A reflection or transpose can reverse one or both diagonal profiles. For every input profile the program restores all four orientations, even if some coincide.

Reserve 19 pairs and call the other five sites the remainder. They may include more pairs. The center itself cannot occur, since it is collinear with any pair. If $d\ge7$, the seven rightmost columns contain only remainder sites. Their total vacancy charge is at least

$$
2(240+198+160+126+96+70+48)-(2\cdot240+2\cdot198+160)=840.
$$

This exceeds the available 762 from [the price identity](../README.md). Hence $1\le d\le6$, and the 27 possibilities for $(d,e)$ in the transcript exhaust displaced centers.

## Enumerating the remainder

Let $U=(x+y)/2$, $V=13+(x-y)/2$. The half-turn sends a level $i$ to $c-i$, with $c=(A+B)/2$ for $U$ and $c=26+(A-B)/2$ for $V$. Treat each profile separately. On a two-level orbit the maximum number of pairs is the smaller count, taking absent levels as zero. On a fixed level it is half the count rounded down. Matching maximally leaves an odd number of indices. If this exceeds five the profile is impossible. Otherwise release zero, one or two of the matched pairs in all possible ways until five indices remain. A twice-occupied pair of distinct levels can be released twice.

Match the two lists of five indices in every distinct way. An index pair $(i,j)$ gives $(x,y)=(i+j-13,i-j+13)$. Repetitions within either index list can be sorted without changing the set of sites. Reject sites outside the board, the center, repeated sites and collinear triples.

The input budget already subtracts both diagonal vacancy charges. Axial levels with no reflected partner can contain only remainder sites. Charge two vacancies for each such level at the outset and subtract that level's price from the cost of each remainder site there. These adjusted costs can be negative. For a matching, the sum of the row minima and the sum of the column minima are each lower bounds on its cost. The recursive test also uses the row minima of all unfinished rows. A forbidden assignment has cost 100000, far exceeding the budget even after all possible negative adjustments.

On a pair of distinct axial levels with remainder counts $f,g$, the capacity for reserved pairs is $2-\max(f,g)$. If $f>g$, charge $f-g$ vacancies at the price of the second level and conversely. On a fixed axial level take capacity $\lfloor(2-f)/2\rfloor$ and charge one vacancy if $f=1$. The search now has a budget for pair site costs and any further axial vacancies.

## Searching for 19 pairs

Represent every in-bounds pair by its lexicographically smaller endpoint. Fold each level orbit into one label. A pair uses one slot of each of four labels. The remaining diagonal counts prescribe the number of slots exactly, dividing by two on fixed levels. Both sums of prescribed slots must be 19. The cost of a pair is the sum of its two site costs. A further unused axial slot costs the sum of the two prices, twice the price on a fixed level.

Integer determinants check all choices of endpoints. Initially reject each pair incompatible with the five sites. On choosing a pair, remove any other pair on the same line through the center, any pair creating a triple with this pair and a remainder site, and any pair creating a triple with this pair and a previously chosen pair. For triples drawn from three pairs we can fix the sign of one endpoint by reflecting the three together. Remove every candidate on a filled level.

With $s$ slots and $f$ free candidates on a diagonal label, reject $f<s$. For each axial label priced $w$, temporarily charge $w\max(0,s-f)$ and reject if the residual budget $b$ is negative. The number of required choices on this label is at least $\max(0,\min(s,f)-\lfloor b/w\rfloor)$ for $w>0$. When a label requires $r>0$ choices, its first selected candidate is among the first $f-r+1$. Branching on this first candidate and dropping earlier ones covers every completion. Each forced vacancy persists as the candidate set shrinks, since filling a slot also uses up a candidate. This justifies filtering future pair costs against $b$ less the current pair cost. Only the current pair cost is subtracted permanently.

## Record format and results

Each line gives $d,e$, the largest remaining pair budget (zero if there are no cases), the count of oriented profiles admitting both remainder lists, the count of list pairs passing the matching minimum tests, the count of five-site cases, six counts partitioning those cases by how many of the five sites lie outside the rectangle admitting pairs, and the number of recursive calls. Counts include redundancies from the four profile orientations.

| $d$ | $e$ | Five-site cases | Recursive calls |
|---:|---:|---:|---:|
| 1 | −1 | 5,374 | 4,197,229 |
| 1 | 1 | 7,352 | 4,742,298 |
| 2 | 0 | 7,928 | 6,450,772 |
| Other 24 center classes | | 0 | 0 |
| Total | | 20,654 | 15,390,299 |
