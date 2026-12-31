# More searches on 27 by 28

Use the [original rectangular calculation](../README.md#the-27-by-28-calculation) to verify the first 44 exclusions. The additional [records](cases.txt) use the local IDs 0 through 63. These have a separate numbering from the square profiles. The other fields are the number of visits, the last probe depth, the allowance of extra first choices and the price mode. Each input supplies the required diagonal populations and 16 integer price vectors.

~~~sh
python3 -B check.py --inputs-only
python3 -B check.py
~~~

Both commands regenerate the 64 profiles, check disjointness with the first 44 and verify every line price and site charge. Only the second repeats the additional exhaustive searches. Use the same software and CPU as for the [guided square method](../../guided28/README.md).

The sole change to that method is compiling with NARROW. From the outset no site in column 27 is free. The budgets initially pay for capacity two there, then the search charges the two unavoidable vacancies on every visit in the same way as other compulsory vacancies. Neither diagonal family may be independently reversed on the padded rectangle. The driver requires the exact orientation in the original rectangle list.

## The last case

All **64 possible diagonal profiles** for 43 sites are now excluded. Combining the original 44 exclusions with these 20 gives
$$
          41\le D_e(27,28)\le42
$$
on either color. The lower bound comes from the [explicit placements](../examples/README.md). The upper bound uses heredity since any larger legal set also contains a legal 43-subset. The calculation does not settle whether 42 can fit.

In particular, on the full square of side 28 **any 43-set must meet all four edges**. Otherwise remove the empty edge and, if necessary, translate or rotate to obtain a 27 by 28 placement on one color. This also implies that every one of its translates fitting the board is identical to it. The square search with every edge occupied is a separate problem.

### Geometry before the final exclusion

After the first 44 exclusions and 19 further ones, only local case 63 remained. This description uses only the first 63 exclusions. A profile counts how many sites lie on each diagonal of both directions. It explains the geometry of the final excluded case.

Use the even color with $x=0,\ldots,26$ and $y=0,\ldots,27$. Put
$$
       u=(x+y)/2-13,\qquad v=(y-x)/2 .
$$
These are integer coordinates. The transformation preserves collinearity in both directions. The original boundary conditions are
$$
       |u-v|\le13,\qquad -13\le u+v\le14 .
$$

Write $B$ for the list of 43 entries consisting of each integer from $-10$ to $10$ twice, followed by one copy of 11. Both the $u$ coordinates and the $v$ coordinates must equal $B$ as multisets. The checker uses indices $u+13,v+13$ and compares both arrays directly, reading the stored difference list backwards. No choice of orientation is needed because reflection in $x=13$ just exchanges the two arrays.

Since $x=13+u-v$, $y=13+u+v$ and each list sums to 11, the centroid is exactly
$$
          G=(13,\ 13.5+1/86).
$$
The mixed centered moment $\sum (x-13)(y-13)=\sum(u^2-v^2)$ is zero. The odd color has the reflected centroid $(13,13.5-1/86)$ and the same zero covariance. Thus in a 28 by 28 square with an empty edge the centroid must miss the square center by exactly half a unit in the perpendicular direction and $1/86$ in the parallel direction.

## The two exterior sites

The inequality $|u|+|v|\le14$ prevents any site from lying outside $[-10,10]$ in both coordinates. Exactly two sites lie outside the 21 by 21 square, one at $(11,a)$ and one at $(b,11)$ with $-2\le a,b\le3$. Reflection exchanges $a,b$. This leaves at most $\binom{6+1}2=21$ unordered choices. The other **41 sites** form a no-three-in-line set on the ordinary 21 by 21 integer grid. They fill every row and column twice except for one single row and one single column. Their remaining restrictions include the boundary inequalities and all oblique lines through the exterior sites.

For $r=8,9,10,11$, let $N_r$ be the number of sites with $|x-13|+|y-13|=2r$. Then
$$
         (N_8,N_9,N_{10},N_{11})=(8,8,8,2).
$$
Indeed $|x-13|+|y-13|=2\max(|u|,|v|)$, and both absolute coordinates cannot reach eight at one site. The closed diamonds of radii 14, 16 and 18 contain exactly **17, 25 and 33 sites** respectively. The other 26 outside the first diamond split equally between $|u|\ge8$ and $|v|\ge8$.

At absolute level seven both lists have four entries. Among the four intersections with $|u|=|v|=7$ only $(7,7)$ satisfies the boundary inequalities. This is the site $(x,y)=(13,27)$. Consequently the closed diamond of radius 12 contains exactly nine sites, plus one if and only if $(13,27)$ is selected. Reflect in the long coordinate for the other color.
