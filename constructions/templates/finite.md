# Prescribed seeds on one checkerboard colour

Use Python 3.10 or later. The main program is standalone and uses
only the standard library. Coordinates start at zero. Set the colour
by x+y modulo 2. Repeat `--seed X Y` as needed. The default colour
comes from the first seed, or is zero for no seeds. The default odd
prime is the smallest with 2p at least the longer dimension.

```
python3 -B seeded.py 27 28 --seed 0 6 --fraction
python3 -B seeded.py 28 28 --seed 0 6 --seed 0 10 --prime 17 --fraction
python3 -B test_seeded.py
```

The JSON field `bound` includes the seeds. The optional
`extension_mean_lower` gives the exact rational quantity before
rounding and adding the seeds. The returned list begins with the
seeds. The remaining entries lie on the translated conic with
parameters (a,b,k) in `conic`. The program checks bounds, colour,
distinctness and all integer determinants of triples directly.

Examples for colour zero and p=17, taking the indicated prefix of
(0,6), (0,10), (1,5), (1,19) from [the 28-square example](../boards/28even.json).

| Board | Seeds | Eligible | Mean lower bound | Guaranteed total | Found | (a,b,k) |
|---|---:|---:|---:|---:|---:|---|
| 27×28 | 1 | 377 | 45029/2312 | 21 | 22 | (0,0,2) |
| 28×28 | 2 | 378 | 130295/6936 | 21 | 24 | (0,0,2) |
| 28×28 | 4 | 358 | 13672/867 | 20 | 20 | (0,0,1) |

The conic is UV=k modulo p for translated sum and difference
coordinates U,V. Since k is nonzero, every field line meets it in
at most two points. A primitive integer direction stays nonzero
modulo p. If three integer sites on a line lift just two or fewer
field points, two sites have the same residues. On one colour in
a box with each dimension at most 2p, different sites with equal
residues differ by (±p,±p). Their line has constant U or constant V,
forcing the third site to have the same residues too. One residue
class has at most two sites of the given colour. Thus every such
conic yields a legal set before conflicts with the seeds.

Group eligible points by seed and primitive unoriented direction.
No graph edge belongs to two groups because the line through two
seeds has no eligible vertices. At a given vertex of a group, write
u=x+y and v=x−y modulo p. Let L, R and B count group members with
the same u, the same v and both residues equal, including the vertex.
This group's contribution to the conditional expected degree, in
units of 1/(p−1)², is

```
(B−1)(p−1)² + (group size − L − R + B)(p−2).
```

The code sums these integer numerators and applies the piecewise
linear interpolation exactly. For fixed a,b, it builds the conics
for all nonzero k in one scan. Repeatedly choosing a vertex of
minimum degree d and deleting its closed neighbourhood gives at
least the Caro–Wei sum. Indeed the d+1 deleted vertices contribute
at most one in total, and the remaining degrees cannot increase.
The program stops at the first qualifying conic.

The test checks every set of up to two seeds on the 6×6 board for
both colours, enumerating all conics at p=3. It reconstructs edges
from determinants and checks the conditional degree sums, the
Caro–Wei inequality and the rounded promise. It also covers larger
primes, rectangles, invalid inputs and empty eligible sets.

See [second.md](second.md) for an optional second-moment improvement.
