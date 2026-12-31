# A quadratic congruence can cover at most 25 of the points

**Proposition.** On a 28 by 28 board take a legal set of sites on either checkerboard color. For any nonzero polynomial in two variables over the field of order 43, of total degree at most two, at most **25** of the sites satisfy its equation modulo 43. The bound is attained. In particular at least 18 sites of a hypothetical 43-set would have to lie off any prescribed conic.

The program is independent of the diagonal sieves and the other no-three searches. We can work with the even color, since reflecting one coordinate preserves degree and nonvanishing over the field.

## A modular line

Here is a general observation. Let $p$ be an odd prime, $h=\lfloor\sqrt p\rfloor$ and let $n$ be the board side. On one checkerboard color use $u=(x+y-e)/2$ and $v=(x-y-e)/2$, where $e$ is the color. This is an invertible affine change of coordinates over the field. Consider a modular affine line with direction $(s,t)$ in these coordinates.

Evaluate $as+bt\bmod p$ for $0\le a,b\le h$. There are more than $p$ pairs. Subtract two giving the same residue to obtain a nonzero normal $(a,b)$ of the line with $|a|,|b|\le h$. Thus $au+bv$ takes just one residue on the line. Its range as an ordinary integer is at most $h(n-1)$ because $|\Delta u|+|\Delta v|=\max(|\Delta x|,|\Delta y|)$. Each value holds at most two sites, so the bound is
$$
             2(1+\lfloor h(n-1)/p\rfloor).
$$
At $p=43$ and $n=28$ this is eight. A singular homogeneous quadratic in three variables over this field has rank at most two. Diagonalizing by completing squares, its zero locus is contained in two lines or consists of a single projective point. Indeed a rank-two binary form either splits or vanishes only at the zero vector in those two coordinates. This proves an upper bound of 16 for a singular equation. Linear and constant equations are covered as well.

## Nonsingular equations

Use coordinates from zero to 27 and write the equation as
$$
        a y^2+bxy+cx^2+dy+ex+f=0 .
$$
If either square coefficient is nonzero, interchange $x,y$ if necessary and divide to take $a=1$. The board and chosen color are preserved by that interchange. Otherwise $a=c=0$ and take $b=1$. This gives $43^5+43^3=147\,087\,950$ templates, including singular ones. Four times the determinant of the homogeneous form is
$$
             (4ac-b^2)f+bde-cd^2-ae^2 .
$$
The checker obtains the number of zeros for every constant term at once by making a histogram of the first five terms evaluated at the 392 even sites. It adds two residues between 0 and 42, so bins $j$ and $j+43$ together count all occurrences of residue $j$. For constant term $f$ it uses $j=-f\bmod 43$. All intermediate products fit in signed 32-bit integers. Run from this directory with GCC and assertions enabled.

~~~sh
g++ -std=c++17 -O3 conic.cpp -o /tmp/check-conic
/tmp/check-conic
~~~

Of 143,667,300 nonsingular templates, 12 reach the maximum of 25. For example, take all the even sites satisfying
$$
 y^2+xy+3x^2+9y+3x+30=0\pmod{43}.
$$
Every triple is checked by its integer determinant. Alternatively a nonsingular conic has no line component, so intersects a line in at most two points. Distinct board sites remain distinct modulo 43, and real collinearity of three such sites would imply collinearity over the field.

The reported maximum for singular templates in the program counts all sites of the indicated color before the no-three restriction. The bound of 16 on selected sites uses the separate line argument above.
