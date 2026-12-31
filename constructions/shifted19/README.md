# Shifted mirrors on the 28 by 28 board

Suppose 43 distinct sites on a single checkerboard color have no three collinear. Then **at most 18 disjoint pairs are exchanged by reflection in any one line other than the two long diagonals of the board**. The deductions below include a reference to the separate [central-row and central-column computation](../vertical28/README.md). Neither long diagonal is tested here.

The new finite part checks the six mirror classes in the table. Use `python3 -B replay.py` from this directory, with Python 3.10+ and GCC supporting C++17. It rebuilds all 74,047 [surviving diagonal profiles](../sieve28/README.md), runs the integer search and compares all rows with `records.txt`. A witness would print its coordinates and exit with status 42. A successful replay records no witness.

| Mode | Mirror | Five-site cases | Recursive calls |
|---:|:---|---:|---:|
| 1 | $y=x+1$ | 2,001 | 99,294 |
| −1 | $x+y=28$ | 269 | 21,277 |
| 0 | $x=12$ | 0 | 0 |
| 2 | $y=x+2$ | 0 | 0 |
| −2 | $x+y=29$ | 0 | 0 |
| 11 | $x=11$ | 0 | 0 |
| **Total** | | **2,270** | **120,571** |

## Why this covers the other mirrors

Assume 19 pairs can be reserved. Call the other five sites the remainder. They may include additional pairs or sites on the mirror. Reflect one coordinate if necessary to put all points on color zero, with coordinates 0 through 27.

**Directions.** A mirror exchanging a pair has a primitive integer normal $(a,b)$ parallel to the difference of the two sites. A paired site $p$ has partner $p+t(a,b)$ for some integer $t$. If $M=a^2+b^2$ and the mirror has equation $ax+by=c$, then $2(a,b)\cdot p+tM=2c$.

If the entries of the normal have opposite parity, every $t$ is even. If both are odd, $(a,b)\cdot p$ is even and $M\equiv 2\pmod4$, so all $t$ have the same parity. Either way, the projections $(a,b)\cdot p$ of all paired sites lie in one residue class modulo $M$. Except for axis and diagonal directions, $M\ge5(|a|+|b|)/3$. This is equality for magnitudes 1 and 2, and follows from $a^2+b^2\ge(|a|+|b|)^2/2$ for a sum of magnitudes at least 4. Thus there are at most $1+\lfloor 27\cdot3/5\rfloor=17$ projected levels. Their total capacity of 34 is too small.

**Axes.** Transposition and the board's half-turn reduce the axis case to $x=h$ with $h\le13$. The color rule forces $h$ to be an integer. For $h\le10$ the last seven columns contain only remainder sites. From the [price identity](../README.md), the vacancy charge in these columns alone is at least

$$
2(240+198+160+126+96+70+48)-(2\cdot240+2\cdot198+160)=840>762.
$$

Here each column can recover at most two occupied slots and there are five remainder sites in all. The cases $h=11,12$ are in the table. For $h=13$ use the central-column result cited above.

**Diagonals.** An exchanged pair of grid sites forces the intercept to be integral. Using the board's half-turn and setting aside the two long diagonals leaves $y=x+s$ or $x+y=27+s$ with $s\ge1$. Suppose $s\ge3$. In the first case no pair uses a site with $x\ge25$ or $y\le2$. In the second no pair uses a site with $x\le2$ or $y\le2$. These six axial levels have a total empty-line charge of $4(240+198+160)=2392$.

For this paragraph only, replace negative diagonal prices by zero. The price identity retains the same budget of 762 and all site costs remain nonnegative. Starting from the six empty lines, each remainder site saves its prices on those lines less its site cost. A site touching at most one saves at most 240. A site touching two saves at most 694 minus its two diagonal prices. In the first case $(x+y)/2$ is 13 or 14 and the sum price is 408. In the second case $13+(x-y)/2$ is 12, 13 or 14 and the difference price is at least 370. Thus the savings per site are at most 324. This leaves $2392-5\cdot324=772>762$. The four cases for $s=1,2$ appear in the table.

## The finite search

Write $X_i,Y_j$ for the axial levels, $U_i$ for $(x+y)/2=i$ and $V_j$ for $13+(x-y)/2=j$. For all computations use the original signed prices. The sieve's remaining budget already accounts for both diagonal vacancy charges.

The input profiles are canonical under reversing either diagonal count list. Restore all four orientations for the vertical mirrors. For $y=x+s$ reflection in $x+y=27$ preserves the mirror and reverses only the $U$ list, so only $V$ needs both orientations. For $x+y=27+s$ transposition preserves the mirror and reverses only $V$, so only $U$ needs both orientations.

The correspondence between levels under reflection is as follows.

| Mirror | Axial levels | Diagonal levels |
|:---|:---|:---|
| $y=x+s$ | $X_i\leftrightarrow Y_{i+s}$ | $U_i$ invariant, $V_i\leftrightarrow V_{26-s-i}$ |
| $x+y=27+s$ | $X_i\leftrightarrow Y_{27+s-i}$ | $V_i$ invariant, $U_i\leftrightarrow U_{27+s-i}$ |
| $x=h$ | $Y_i$ invariant, $X_i\leftrightarrow X_{2h-i}$ | $U_i\leftrightarrow V_{h+13-i}$ |

A level with no reflected level on the board, or the mirror itself, cannot contribute to a pair. An invariant perpendicular level uses two sites per pair. A pair of distinct corresponding levels uses one site on each.

### Enumerating the five remainder sites

On two corresponding diagonal levels match their counts up to the smaller count. On an invariant perpendicular level match twice the integer part of half its count. Every legal choice of 19 pairs results from releasing some of these matches. For diagonal mirrors use this procedure separately within each family, leaving exactly five unmatched indices in each. At most two matches per family need to be released, including both from a twice-used orbit when applicable. For vertical mirrors the families are exchanged, so release matching $U,V$ indices together until both lists have length five.

Match the two lists of five unmatched indices in every distinct way. A match $i,j$ gives $(x,y)=(i+j-13,i-j+13)$. Sort repeats of one index by increasing value of the other to avoid duplication. Reject repeated sites, sites outside the board and collinear triples.

Initially charge both vacant positions on every axial level unavailable to the paired sites. Subtract the price of such a level from each remainder site's cost there. Although adjusted costs may be negative, the row minima and the column minima of the matching cost matrix each sum to a lower bound. The recursive assignment also uses row minima for unfinished rows. Invalid matches cost 100000, more than the entire budget plus any negative adjustments.

On distinct corresponding axial levels with remainder counts $f,g$, the capacity for reserved pairs is $2-\max(f,g)$. If $f>g$, charge $f-g$ vacancies at the second level's price and conversely. On an invariant perpendicular axial level use capacity $\lfloor(2-f)/2\rfloor$ and charge one vacancy if $f=1$. The table counts the cases left at this point, with any redundancies from the profile orientations.

### Pair search

Represent an allowed pair by its lexicographically smaller endpoint. Fold each level orbit into one label. Every pair uses four distinct labels, two axial and two diagonal. The residual diagonal counts prescribe the number of slots exactly, dividing by two on an invariant perpendicular level. For any axial orbit the cost per further unused slot is the sum of the two prices, twice the price on a perpendicular level. Charge the sum of the two site costs when selecting a pair.

At a node with $r$ slots and $f$ free choices on a label, reject $f<r$ for a prescribed diagonal. For each axial price $w$ temporarily charge $w\max(0,r-f)$, rejecting a negative remaining budget $b$. On a positively priced axial label the minimum required count is at least $\max(0,\min(r,f)-\lfloor b/w\rfloor)$. When a label requires $m>0$ choices, its first selected member must be among its first $f-m+1$ candidates. Branch on that first member and exclude all earlier choices in the label. Each forced vacancy persists as the candidate set shrinks, since filling a slot also consumes a candidate. This justifies filtering subsequent candidates by $b$ less the current pair cost. Only the current pair cost is permanently subtracted.

The masks use integer determinants. Reject a pair coinciding with or creating a triple with remainder sites. A triple using both endpoints of a pair lies on a line perpendicular to the mirror. A triple using one endpoint of each of two pairs and a remainder site is tested in all four orientations. For three pairs it suffices to fix one endpoint and test both choices of the other two endpoints, since reflecting all three preserves collinearity.

Each transcript row gives the mode, maximum pair budget after placing the remainder (zero for no cases), the count of oriented profiles admitting remainder lists, the count of list pairs passing both matching minima, the number of five-site cases, six counts partitioning those cases by how many of their sites are on axial levels forbidden to pairs, and the number of recursive calls.
