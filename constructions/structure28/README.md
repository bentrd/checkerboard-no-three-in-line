# Displacements in a hypothetical 43-set

Let $S$ consist of 43 sites of one color on the 28 by 28 board with no three collinear. All counts below use ordinary Euclidean geometry. Opposite displacements are identified. The following conclusions do not rely on the profile exclusion ledgers.

* At most 624 distinct displacements occur among the 903 pairs.
* At least 164 different parallelograms have all four vertices in $S$. At least 54 of these have a side of length at most $\sqrt{80}$.
* **Two linearly independent displacements** of length at most $\sqrt{80}$ each occur on at least three disjoint pairs. There are at least 36 choices of a displacement and three pairs realizing it within the length bound.

The disjointness in the third statement applies within each direction. The two triples of pairs may use some of the same sites. No existence of $S$ is assumed in the calculation.

## Counting displacements

Write $c_v$ for the number of unordered pairs realizing $\pm v$, using the sign for which the first nonzero coordinate is positive. Write $V$ for all such nonzero vectors of even coordinate sum in $[-27,27]^2$. Along any fixed direction, all pairs are disjoint, since two sharing a site would give three collinear sites. In particular their total is at most 21.

At most $4(28-k)$ pairs have horizontal separation $k$ for $k=1,\ldots,27$, by the capacity of two per column. Including the same bound vertically gives at most 120 pairs with maximum coordinate separation greater than 22. At most 42 pairs are diagonal. The remaining possible vectors have maximum norm at most 22 and are nondiagonal. There are $(23^2+22^2-1)/2-44=462$ choices. This proves the bound $120+42+462=624$.

More generally, on side $n$ with $m$ sites the number of distinct displacements up to sign is at most
$$
 t(t-1)+4(n-1-t)(n-t)+2\lfloor m/2\rfloor,\qquad 0\le t<n,
$$
for integer $t$, by the same count. For $t=\lfloor4n/5\rfloor$ this is $4n^2/5+O(n)$. Every pair of distinct pairs with the same displacement gives a nondegenerate parallelogram, by translating one pair onto the other. Conversely each parallelogram is counted twice, once in each side direction. Its diagonals cannot be parallel. Thus the number of parallelograms is
$$
 P=\tfrac12\sum_{v\in V}\binom{c_v}2.
$$
Since $\binom j2\ge j-1$ for positive $j$, the asymptotic lower bound at $m=\alpha n+o(n)$ is $(\alpha^2/4-2/5)n^2+o(n^2)$, with coefficient above 0.2215.

## Short displacement counts

Use the [finite translation inequality](../concentration/concentration.pdf), Section 6, with the supplied [integer weights](../concentration/weights43.txt). Reflect one coordinate if necessary to the even color. Let $T$ be the 37 even shifts of squared length at most 20. Write $R_v$ for the number of ordered pairs in $T$ whose difference equals $v$. The cited bound counts both signs. Dividing by two and rounding up gives
$$
 \sum_{v\in V} R_v c_v\ \ge\ \lceil 3811.04486/2\rceil=1906 .
$$
Here $\sum_{v\in V}R_v=666$, $\max R_v=30$, and $R_v>0$ only if $\|v\|^2\le80$. In particular
$$
 \sum_{v\in V} R_v(c_v-2)_+\ge1906-2\cdot666=574.
$$
A single direction can account for at most $30(21-2)=570$ of this, proving the independent directions assertion.

For $V'=\{v\in V:R_v>0\}$ and positive integer $t$ let
$$
 B=\sum_{v\in V'}\max_{0\le j\le21}\{R_v j-tf(j)\}
$$
where $j$ is an integer. It follows directly that $\sum_{v\in V'}f(c_v)\ge\lceil(1906-B)/t\rceil$. The verifier gives the following values.

| $f(j)$ | $t$ | $B$ | Lower bound |
|---|---:|---:|---:|
| $(j-2)_+$ | 30 | 1332 | 20 |
| $j[j\ge2]$ | 27 | 732 | 44 |
| $j[j\ge3]$ | 27 | 1338 | 22 |
| $\binom j2$ | 7 | 1162 | 107 |
| $\binom j3$ | 10 | 1554 | 36 |

The fourth row counts each parallelogram with a short side at most twice. This gives at least 54 such parallelograms. The fifth counts triples of disjoint pairs as stated.

## Combining the two counts

Set $a_v=[\|v\|_\infty\le22]-[|v_1|=|v_2|]$. The first counting argument gives $\sum a_v c_v\ge 903-120-42=741$. The finite sum
$$
 \sum_{v\in V}\max_{0\le j\le21}
 \left((R_v+10a_v)j-10\binom j2\right)=6046
$$
is checked using only the two coordinates of each vector. Consequently
$$
 20P\ge1906+10\cdot741-6046=3270.
$$
Rounding gives $P\ge164$.

## Four projections modulo 43

One more consequence concerns a different kind of displacement, a vector orthogonal to a given form modulo 43. **Each of $3x-y,3x+y,x-3y,x+3y$ has a collision modulo 43.** If the form takes exactly 42 distinct residues, its unique colliding pair lies far from the center. For the centered value $t$ of the form each site in the pair satisfies $34\le |t|\le52$. The missing residue corresponds to $|t|\le25$ at every board site of that color in the missing class.

A reflection in one coordinate interchanges the colors and permutes these centered forms up to sign. On even color put $S=x+y-27$, $H=x-y$. Take $r=(S+pH)\bmod43$ with $p=2,21$ respectively. The centered forms are then $t=S+2H=3x-y-27$ and $t=2S-H=x+3y-54$. Thus $t\equiv r$ or $t\equiv-2r$, respectively. Interchanging $x,y$ covers the remaining forms.

Each row of [projections.txt](projections.txt) gives 154 nonnegative integer weights $w$, using indices from zero. The first 111 are line prices and the last 43 are residue prices $q_r=w_{111+r}$. Each even site pays the sum of its weights at
$$
 (x+y)/2,\quad 41+(x-y)/2,\quad 55+x,\quad83+y,\quad111+r.
$$
The minimum payment is at least $h=142,150$ respectively. For 43 sites, paying for two slots on each line and one per residue leaves a shortfall
$$
 43h -2\sum_{i<111}w_i-\sum_r q_r=51,53
$$
respectively. This excludes 43 distinct residues. With exactly 42 distinct residues the price of the repeated residue minus the price of the missing one must cover this shortfall. In particular the repeated price must be at least the shortfall and the missing price at most the maximum price minus the shortfall. The verifier checks the stated ranges on $t$ for these two conditions. Only the four principal direction capacities are needed for this projection argument.

## Reproduction

Run `python3 -B check.py` from this folder. Use `--root` to point to a separate copy of the repository if needed. The script rechecks the translation weights via [finitecheck.py](../concentration/finitecheck.py) and computes every numerical bound above using integers. It requires no optimization software.
