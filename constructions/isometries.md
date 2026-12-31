# Overlap with a congruent copy

Let $S$ be any 43-point no-three-in-line set on one checkerboard color at side 28. Write $h(F)=|S\cap F(S)|$ for a Euclidean isometry $F$ of the whole plane. Neither the board nor the integer lattice has to be preserved.

**Claim for independent review.** Every nonidentity $F$ satisfies $h(F)\le 38$. Consequently two subsets of $S$ of size at least 39 can be congruent only by the identity. In particular every subset obtained by deleting at most four points has trivial symmetry. The proof uses the supplied finite searches for certain mirrors and half-turns. It does not settle the existence of $S$.

## A general bound for maps with a tilted grid

Let $n\ge2$. Suppose $F$ is a Euclidean isometry whose orthogonal part is not a signed permutation matrix. Among any same-color sites on an $n\times n$ board with no three collinear, at most
$$
 2\left\lceil\frac{n-1}{3}\right\rceil
$$
can be carried by $F$ to integer sites of a second axis-aligned $n\times n$ board. The targets need not be selected in the source set. In particular this bounds the overlap with its own image.

**Proof.** With fewer than two matches there is nothing to prove. Two matches imply a rational orthogonal part. An integer difference vector goes to another, and a perpendicular vector of the same length goes to the corresponding perpendicular up to sign. Inverting the integer basis matrix proves rationality.

Write the first row in primitive form $(a,b)/w$, so $a^2+b^2=w^2$. Both entries are nonzero. After interchanging coordinates or changing signs on either board, the parametrization of primitive Pythagorean triples gives
$$
 a=p^2-q^2,\quad b=2pq,\quad w=p^2+q^2
$$
with coprime integers $p>q\ge1$ of opposite parity. These coordinate changes preserve the lengths of both coordinate intervals.

Put the origin at one matched site and write $x,y$ for the source displacement of any other match. Write $x'$ for its first target displacement. Then
$$
 w x'=(p^2-q^2)x+2pqy\equiv 2p(px+qy)\pmod w.
$$
Since $w$ is odd and coprime to $p$, the number $u=(px+qy)/w$ is an integer. Also $v=(-qx+py)/w$ is an integer because $p(-qx+py)=wy-q(px+qy)$. The same-color hypothesis gives $x\equiv y\pmod2$, hence $u\equiv v\pmod2$.

Put $A=(u+v)/2$, $B=(u-v)/2$. These are invertible linear coordinates, integral on the matched sites. Now
$$
 y=(p+q)A-(p-q)B,\qquad x'=(p+q)A+(p-q)B .
$$
Each of $y,x'$ has range at most $n-1$, so $A$ has range at most $t=(n-1)/(p+q)$. For nonintegral $t$ this allows at most $\lceil t\rceil$ integer levels. For integral $t$ the only additional case is $t+1$ levels. Then the extremes of $A$ force simultaneous extremes in both $y$ and $x'$. Each of the two outer levels contains at most one site because those two coordinates determine $A,B$. The remaining levels have at most two sites each by no three in line. Thus at most $2\lceil t\rceil$ matched sites are possible in all cases. Finally $p+q\ge3$.

This gives 18 on side 28. For every $n\ge6$ the bound is strictly below $\lfloor\alpha n\rfloor-1$, since $2\lceil(n-1)/3\rceil\le 2(n+1)/3$ and $\alpha>1.57$. Thus such a motion cannot preserve a target placement on any side in the question.


The [standalone note](tilted.pdf) and [verifier](tilted.py) include a sharp example at 28 with 18 points invariant under reflection in $x-2y+12=0$. This example has 18 points in total. The theorem on a hypothetical 43-set uses the same upper bound without assuming that those 18 can be part of a 43-set.

## Translations, rotations and glide reflections

A nonzero translation has at most 21 matches. Its matched sources and targets are disjoint, since otherwise three sites in arithmetic progression would lie on a line. For any isometry $F$,
$$
 2h(F)-43\le |S\cap F(S)\cap F^2(S)|\le h(F^2).
$$
The first inequality is inclusion-exclusion within $F(S)$. A glide reflection with a nonzero glide therefore has at most 32 matches.

For a half-turn, each pair contributes two matches. A fixed site and any such pair would be collinear. There are at most 18 pairs by the [centered search](edges28/README.md) with its [census and overlap prerequisites](README.md#half-turn-census-at-28), and by the [displaced-center search](offset19/README.md) elsewhere. Hence a half-turn has at most 36 matches and a quarter-turn at most 39. In the equality case of 39 quarter-turn matches, the half-turn must have exactly 36 matches. The orbit counts then force nine full cycles, three adjacent pairs and one singleton. The [quarter-turn calculation](turn39/README.md) excludes this case. Thus all orientation-preserving nonidentity motions have at most 38 matches.

## Remaining mirrors

After the tilted-grid bound, only vertical, horizontal and diagonal mirrors require attention. If there are matches, a vertical mirror has equation $x=c$ with $c$ integral, since matched sites have the same $y$ and the same color. Diagonal mirrors must be integer translates of a long diagonal. We can flip one coordinate to use color zero, and transpose or take the board half-turn to handle both signs of a displacement.

The [shifted-mirror proof](shifted19/README.md) and [central rows and columns](vertical28/README.md) give at most 18 exchanged pairs for every mirror except the two long diagonals. At most two sites can lie on the mirror, so the total overlap is at most 38.

The [diagonal of the selected color](main19/README.md) and [opposite diagonal](other19/README.md) each have at most 18 exchanged pairs as well. Since no site of the selected color lies on the latter, that mirror can have at most 36 matches. This proves the claim.

## Allowing affine maps that change distances

The [affine calculation](affine/affine.pdf) shows that a legal 43-set at 28 has at most 34 points carried to one color of the board by any invertible affine map that changes distances. In particular the overlap bound of 38 proved above for nonidentity Euclidean motions holds for all nonidentity invertible affine maps. Every affine equivalence between subsets of size at least 39 of the same hypothetical 43-set is the identity.
