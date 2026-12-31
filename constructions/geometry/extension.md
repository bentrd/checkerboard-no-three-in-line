# Extending a conic modulo 43 at side 28

Suppose 43 sites of a single color on the 28 by 28 board have no three collinear in the ordinary plane. Then

* at most seven lie on any affine line over the field of 43 elements and
* at most 17 lie on the zero set of any nonzero polynomial of total degree at most two over that field.

Thus at least nine must lie off the union of any two conics. Even adding a line leaves at least two uncovered. In particular a nonzero polynomial of total degree at most five vanishing on all 43 sites would need an irreducible factor of degree at least three. Otherwise pair the linear factors to obtain at most two quadratic factors and possibly a linear factor.

This is conditional on a set of size 43. The tests allow arbitrary further sites outside a prescribed subset. They do not use any list of surviving profiles.

## Replay

From this directory use GCC with libstdc++ for the bitset iterators. Keep assertions enabled.

```sh
g++ -O3 -march=native -std=c++17 extension.cpp -o extension
./extension
```

The computation ends normally with

```
Sevens 8
Rich templates 249176 representatives 63633
Conic subsets 15639513 extension visits 78571286
```

## Exhaustive reductions

Use coordinates from 0 to 27 and even coordinate sum. Reflection in one axis exchanges the colors and preserves degrees over the field. All 392 sites remain distinct modulo 43. Throughout, deleting an ordinary secant means deleting all board sites on it, including its endpoints. This is tested by integer cross products.

1. The 44 modular line directions are the fibers of y or of x + a y for a in the field. In each fiber, `modular` enumerates increasing legal sevens, deleting the secants of each new point with earlier choices. There are eight sevens in total. At each seventh choice no later compatible site remains, which also excludes eights.
2. Homogenize the quadratic
   $$
   a y^2+bxy+cx^2+dy+ex+f.
   $$
   A nonzero singular form in three variables has its projective zeros contained in two lines or a single point. Indeed diagonalization in odd characteristic reduces rank one to a square and rank two to a binary quadratic, which either splits or vanishes only at the origin of its two coordinates. This gives at most 14 selected sites in the affine chart. For nonsingular forms, no line is a component, so every line meets the conic in at most two sites. Ordinary collinearity implies collinearity modulo 43, hence every subset of its board zeros is legal.
3. Swap x and y if necessary and scale to a = 1 whenever a square coefficient is nonzero. Otherwise normalize to a = c = 0 and b = 1. Four times the determinant of the symmetric matrix is
   $$
   (4ac-b^2)f+bde-cd^2-ae^2.
   $$
   For each choice of the first five coefficients the code histograms the sum of the residues of the terms containing y and the remaining nonconstant terms. The sum is from 0 through 84, so the two bins at the least residue of −f and 43 more count all zeros. Retain all nonsingular templates with at least 18 board zeros. Deduplicate their site sets under transposition and the half-turn, using a sorted list in each image. These transformations preserve the board, ordinary incidence and the entire family of modular lines.
4. For each representative, `tests` considers every 18-subset for arbitrary extension to size 43. The computation covers 15,639,513 such choices before any pruning by cost. No extension reaches the target.

## Why the extension search is exhaustive

Use the 111 ordinary rows, columns and occupied-color diagonals in the two principal directions. For line h let its weight be the nonnegative integer $w_h$ defined in `init`. For site i set $c_i=\sum_{h\ni i}w_h-694$. The program checks all costs are nonnegative. Every legal 43-set S satisfies the identity
$$
\sum_{i\in S} c_i+\sum_h (2-|S\cap h|)w_h
=2\sum_h w_h-43\cdot694=762.
$$

The extension routine starts with every board site outside secants of the seed. It tracks the remaining capacity of each line and the budget 762 minus the sum of costs already chosen. For each line h let $m_h$ be the smaller of its remaining capacity and its number of available sites. Each directional family must have the sum of its $m_h$ at least the number of sites still needed. The unfillable slots on each line cost at least $(\mathrm{capacity}_h-m_h)w_h$. Subtract these forced costs from the budget to get temporary slack. Negative slack is impossible. Delete sites whose cost exceeds slack and repeat until stable.

Pick any active line. In turn, try each available site as the first future site on this line, excluding earlier alternatives. Delete its ordinary secants with all chosen sites, update capacities and subtract only the new site cost from the budget. The remaining branch skips the whole line. This requires another $m_h w_h$ of slack beyond the vacancies already charged. These branches exhaust every completion. A successful extension prints a witness and exits with status 42.
