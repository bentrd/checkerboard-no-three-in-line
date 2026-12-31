# Postponing small squares in a monochromatic ordered sweep

The [first refinement](refine/README.md) raises the coefficient to 1.148117007… and the [signed profile](signed/README.md) to 1.14811928469… with the same external inputs. This page gives the baseline construction it uses.

For a fixed color $e\in\{0,1\}$ let $D(n,e)$ be the largest size of a set of grid points in $\{0,\ldots,n-1\}^2$ with $x+y\equiv e\pmod 2$ and no three collinear. This note gives a computer-assisted lower bound, conditional on two inputs listed below. For **each** color,

$$
\liminf_{n\to\infty}\frac{D(n,e)}n
\ge \frac{1374400022148920151847}{1197091999296000000000}
=1.1481156193151\ldots.
$$

In particular, $D(n,e)\ge\lceil1.148115n\rceil$ for all sufficiently large $n$. No explicit threshold is derived. This replaces our earlier coefficient $1.1481100497702$ from a smaller adjustment. The gain over the input coefficient $1.148101801$ is about $13.818\times10^{-6}$. This leaves the proposed coefficient $1.576823\ldots$ open.

The idea is to move a small collection of squares to the end of an existing sweep and increase their densities. Every site left in its old place sees a subset of its original predecessors with unchanged masses. Only the postponed sites need fresh angular estimates. When checking each group we can omit all later groups entirely.

## Dependencies and verification status

1. We use [Prellberg's ordered-sweep theorem, Theorem 2](https://arxiv.org/pdf/2612.12629v1#page=2). In the form used here, give the positive sites masses $m_p=O(1/n)$ and a total order. For an absolute $0<\varepsilon<1/4$, require every line load $\sum_{p\in L}m_p\le 2-\varepsilon$ and every earlier-pair load
   $R_p=\sum_{u\prec v\prec p,\ u,v,p\text{ collinear}}m_um_v\le(1-2\varepsilon)\log n$.
   This gives a no-three-in-line subset of the support of size at least $\sum m_p-o(n)$.
2. We use the density, clock and *original angular enclosure* from [Alswek's angle160 construction](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/angle160), specifically [Sweep.tex](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/angle160/Sweep.tex), pages 2–9. We assume its geometric cover and scores are correct. We checked the hashes and arithmetic of all 32 records, covering 13,151,928 triangle tests. We did **not** rerun that upstream geometric computation. Its bound for the squared angular integral defined below is $26950559920549541/(8192\cdot10^{12})$.

All new geometric scores were computed here in integer arithmetic with signed overflow checks. All line capacities and both mass and risk inequalities were recomputed. Four groups were also evaluated by a separate implementation in Python. These are research computations for review.

## Reproduction

Run in this directory with Python 3.10+ and GCC 14 or a compatible C++20 compiler supporting signed 128-bit integers. The first command downloads 33 public data files at the pinned revision and checks their SHA-256 hashes. To use an existing checkout, point the commands at its `followup/mono/angle160` directory in place of `upstream`. The two Python verification commands take `--upstream PATH`.

```sh
python3 -B inputs.py
python3 -B audit.py
g++ -std=c++20 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all verify.cpp -o verify
./verify upstream/m160.dat proof.dat > replay.txt 2> counts.txt
cmp scores.txt replay.txt
cmp bins.txt counts.txt
python3 -B audit.py --scores replay.txt
python3 -B spot.py
```

The first audit relies on stored scores. The C++ replay computes all 2,101 new scores. The Python spot check recomputes groups 1, 129, 591 and 2101, including a subdivision and the largest accepted score. Group numbers are one-based. Supply other numbers as positional arguments. The outputs in `audit.txt`, `bins.txt` and `spot.txt` are included for comparison. The upstream repository gives its own full replay instructions.

To build the [illustrated note](sweep.pdf), run `pdflatex sweep.tex` twice. The included plot can be regenerated with plot.py using NumPy and Matplotlib.

## Construction

Set $K=160$, $D=24$, $M=KD=3840$, $S=10^5$ and $\gamma=73478515264/51957118025$. Map grid points to centers $p=((x+1/2)/n,(y+1/2)/n)$. Use only the chosen color. The upstream density $\rho$ on each open $1/K$ square is the height $h_{ij}$ in `m160.dat` divided by $S$. The upstream clock is affine on the two triangles of each such square split along its rising diagonal, with nodal times in the same file. Sites are originally visited in increasing clock order with fixed tie breaking and mass $\gamma\rho(p)/n$.

Discard all sites on the finer $1/M$ mesh lines. Their total mass is $O_M(1)$. A row `i j b` of `proof.dat` specifies the open tile with lower left corner
$((150D+i)/M,(150D+j)/M)$ and side $1/M$, together with its transpose if $i\ne j$. The leading integer counts the rows. The groups are disjoint. Move every site in the listed tiles to the end, processing groups in file order with arbitrary order inside each group. Add $b/S$ to the density in these tiles, allowing previously zero sites to enter the support. Use mass $\gamma$ times the resulting density divided by $n$.

There are 4,134 listed tiles and the added heights, counting transposes, sum to $28815902$. Each open tile contains $n^2/(2M^2)+O_M(n)$ centers of either color. The mass coefficient is therefore
$$
C=\frac{\gamma(D^2\cdot4156569442+28815902)}{2M^2 S}.
$$

### How the certificate was found

We ranked candidates in reverse order. At each step we removed the group with the smallest estimated squared angular integral. The forecast for each remaining tile was adjusted by integrating the first variation of its chord integral along rays through the removed tile. We then recomputed approximate vertex loads on the resulting order. After keeping a suffix, a linear program assigned extra density to 45 consecutive batches of groups, with constraints on variation between consecutive batches. We rounded the densities down. All these estimates are heuristic. Only the resulting `proof.dat` and the pinned upstream inputs enter the rigorous verification.

## Full lines

For a primitive ordinary grid vector $(b,a)$ with $|a|\le b$ the major length $H$ of its shortest same-color step is $b$ if both entries are odd, and $2b$ otherwise. Symmetry covers exchanged coordinates. In the continuum take chord length in the major coordinate. The load along a discrete line is at most $\gamma$ times its density integral divided by $H$, plus $O_M(1/n)$. This follows by counting samples on each of finitely many intervals.

The largest old integral divided by $H$ is at most $5653451/4000000$. On lines hitting the box $[148,153]^2$ in $K$-cell units an upper bound is $1013989/800000$. To see how `audit.py` checks both bounds, for $1\le b\le 7$ use $by=ax+c$. For $a\ne0$ the chord varies piecewise affinely with $c$, changing formula at integer corner intercepts. The interval of intercepts hitting the box also has integer endpoints. For integer $c$ the chord pieces break on the $1/|a|$ mesh, so midpoint summation is exact. For $a=0$ take open-strip sums. For $b\ge8$ use $\max\rho/8$. The boosts are at most 1 and supported inside the box. Their added integral is at most $5/K$. Hence the limiting line bound is
$$
\gamma\max\left(\frac{5653451}{4000000},\frac{1013989}{800000}+\frac{5}{K}\right)
=\frac{6490737274965251}{3247319876562500}<1.9988.
$$

## Angular criterion

For a pivot $p$ in postponed group $g$, let $w$ equal the new density through group $g$, zero on later groups, and the original density elsewhere. This includes the whole current group. The resulting field dominates all earlier masses after the common factor $\gamma/n$ is removed. Put
$$
F_p(v)=\int_{-1}^1 w(p+rv)\,dr,\qquad
J(p)=\int_0^1\sum_{v\in\{(1,t),(1,-t),(t,1),(-t,1)\}} F_p(v)^2\,dt,
$$
extending by zero off the square. For original pivots left in place use the upstream earlier-site integral instead. The same parity transfer as in the upstream note gives
$$
R_p\le\frac{3\gamma^2}{2\pi^2}J(p)\log n+O_M(1).
$$

For completeness, in the first chart the primitive same-color steps are $(b+a,b-a)$ with $0<a<b$ coprime. A line with step height $H=b+a$ contributes at most half the square of $\gamma F_p/H+O_M(1/n)$. For fixed $r$, varying $t$ traces a segment crossing a bounded number of tiles, so the squared chord functions have uniformly bounded variation. Summing a bounded-variation function $g(a/b)/b^2$ over these coprime pairs with $b\le n$ gives $(6/\pi^2)\log n\int_0^1g+O_M(1)$ by Möbius inversion of the ordinary mesh sum. The substitution $g(s)=F_p((1,(1-s)/(1+s)))^2/(1+s)^2$ gives half the angular integral by the Jacobian. The other charts follow by symmetry of directions. Axes, diagonals and summed interval-counting errors contribute $O_M(1)$.

## Enclosing every postponed pivot

`verify.cpp` uses the full-rectangle and angular-bin method of the upstream note. Each group has transposition symmetry. Check one tile for the group and cover it by a square, subdividing into four children whenever the score exceeds $26950500000000000$. The refinement factors $f=1,2,4,8$ gave respectively 2,101, 5,556, 388 and 4 square tests. Any unresolved score fails the audit.

For each chart reflect or exchange coordinates to use slope $s/N$ with $N=8192$. Write coordinates in units of $1/(Mf)$. For a pivot $(X,Y)$ and a rectangle corner $(x,y)$ put
$$
L=s(x-X)+N(Y-y).
$$
Intersecting the horizontal and vertical parameter intervals of a rectangle shows that $sMfS F_p$ is a signed sum of $(L)_+=\max(0,L)$. The integer height has positive sign at bottom right and top left, negative at the other two corners. Add contributions at common corners. The program treats the original field and the corrections separately, allowing signed corrections. The resulting total chord is nonnegative. For each tile in a later group the correction subtracts the full old height. All identities hold for $s>0$ because intersections with horizontal and vertical boundaries have zero length.

For $s=j+z$, $1\le j<N$, $0\le z\le 1$, use the four pivot vertices and both bin endpoints. The argument $L$ interpolates exactly in the pivot and slope. For a positive coefficient use the eight endpoint positive parts and convexity. For a negative coefficient $c$, both $0$ and $cL$ are upper bounds for $c(L)_+$. Use the latter on the whole square and bin when $L$ is positive at their centers and zero otherwise. The active endpoints or bins for each term form a single integer interval. Difference arrays in `active` and `integrate` implement the sums of affine functions on these intervals.

At one pivot vertex divide the two endpoint bounds by their respective $sMfS$ and round up in units of $10^{-6}$ to obtain $a,b$. In those units the vertex bound at $z$ is
$$
u(z)=\frac{(1-z)ja+z(j+1)b}{j+z}
=(1-z)a+zb+\frac{(b-a)z(1-z)}{j+z}.
$$
The integral of its square is at most
$$
\frac{a^2+ab+b^2}{3}+\frac{(b-a)_+ b}{3j}.
$$
Indeed, for $b>a$ the difference of the squares from linear interpolation is bounded by $2b(b-a)z(1-z)/j$. For $b\le a$ the correction is nonpositive. Round both terms upward. For the bin $0\le s\le1$ bound each original column by the largest height in any strip within vertical distance $1/N$ of the pivot square in unit coordinates. Add $120\max b_{\rm boost}/(MS)$ for all possible boosts along that chord and round up before squaring.

Convexity of the square bounds each interior integral by the same weighted average of vertex bounds. Vertex labels are restored after each coordinate transformation. Sum over bins and charts at each vertex and take the largest value. The maximum over all accepted squares is $26950499892207848$, attained in group 591, giving
$$
J(p)\le\frac{26950499892207848}{8192\cdot10^{12}}.
$$

With $\varepsilon=10^{-11}$ both this and the old angular bound give $3\gamma^2J/(2\pi^2)\le1-3\varepsilon$, as checked by exact rational arithmetic with a Machin-series lower bound on $\pi$. The fixed margins absorb the discrete errors for sufficiently large $n$. The ordered-sweep theorem now gives $D(n,e)\ge Cn-o(n)$, as claimed.
