# Lower bounds for one color in the no-three-in-line problem

Research draft for independent review, 29 December 2026. Arguments, computations and code developed with OpenAI Codex. No priority claim.

On the n by n square of integer sites, use coordinates 0 through n−1. All selected points have a common value of (x+y) mod 2. Every straight line has capacity two. Let D(n,e) be the largest size on color e and D(n) the larger value. Put α = 1.57682339687380845…, the middle root of 401x³ − 1744x² + 2240x − 768.

**Open question.** Does D(n) ≥ floor(αn) − 1 hold for every n ≥ 6? This would imply [Prellberg's Conjecture 2](https://arxiv.org/abs/2605.09215) in view of the known upper bound. These files give partial results. The first size for which we have no proof of the proposed lower bound is 28. No unrestricted counterexample is established.

[Interactive board viewer](lifted/viewer.html) · [Full extensions](templates/full.pdf) · [Maximal sets on rectangles](templates/wide.pdf) · [Keeping prescribed sites](templates/secants.pdf) · [Earlier illustrated summary](progress.pdf) · [Rectangular lower bounds](rectangle/stretch/stretch.pdf) · [Four strips](strips/strips.pdf) · [Parity splits](geometry/separation/parity.pdf) · [Perimeter theorem](rectangle/perimeter.pdf) · [First unresolved square](geometry/geometry.md#central-diagonals)

**General lower bound in this draft.** For either color and all sufficiently large $n$, [reordering the last 2,101 groups](postpone/reordered/README.md) gives at least $\lceil1.148121n\rceil$ sites, conditional on Prellberg's ordered-sweep theorem and the original angular enclosure of Alswek. The exact limiting lower bound is $C=1.1481213209187595\ldots$. We computed the new angular enclosures for all 2,101 groups including 338 refinements, and checked two groups independently. The upstream geometric enclosure is used through its published records and arithmetic. No effective threshold follows. See the [earlier signed profile](postpone/signed/README.md) and [illustrated argument](postpone/signed/results.pdf) for the preceding bound.

## Symmetry and counting

[Thinning the early part of the sweep](postpone/reordered/count.md) gives at least $n^{0.402769 n}$ legal placements of **exactly** $n$ sites on either color for sufficiently large $n$. At exactly $\lceil1.148121n\rceil$ sites the count is at least $n^{0.108639n}$. The formula covers every fixed density between zero and $C$. With [reflection in the main diagonal](symmetry/orbits.pdf), take the smallest even size at least the requested real size and halve the exponent. The argument uses the [triple sum calculation](postpone/signed/count.md), the same external geometric record and the [orbit counting lemma](symmetry/count.md).

For sufficiently large $M$ and $N\ge2.15M$, the [rectangular formula](rectangle/quadratic/multiplicity.md) gives at least $M^{0.23523M}$ legal sets of **exactly** $\lfloor\alpha M\rfloor-1$ sites, including at least $M^{0.117615M}$ in mirror pairs with at most one unmatched point. At even widths use reflection on the first $M-1$ columns. The formula includes five more intervals of aspect ratios. The [earlier rectangle argument](symmetry/rectangles.md) gives at least $M^{0.1\sqrt{MN}}$ reflected sets of size at least $1.051\sqrt{MN}$ for $M\le N\le3.44M$. These rectangle counts are independent of the upstream angular input.

With all color-preserving symmetries at once, a [two-level density](symmetry/strips/invariant.md) improves the bound from $(\pi/\sqrt{12}-o(1))n$ to $0.910172n$ for sufficiently large $n$. The [checks](symmetry/README.md) describe the separate inputs.

[Exact enumeration](symmetry/odd/README.md) gives the maximum and counts on both colors with all eight symmetries on odd boards through side 55. At 55 there is a unique maximum of 76 on the even color. On the odd color three placements attain the maximum of 72. These are restricted maxima.

## Generate a placement

From this directory run the following with Python 3.10 or later. A single dimension selects a square. Two dimensions select a rectangle. The optional direct check compares directions at every point and takes quadratic time.

~~~sh
python3 -B construct.py 28 --points --color 0 --direct
python3 -B construct.py 3000 4002
~~~

[Cropping a modular hyperbola](crops/crops.pdf) gives a finite lower bound using an odd prime and two choices of a discarded strip. On a 3,000 by 4,002 rectangle the formula guarantees 3,031 sites, and the code returns 3,060 on either color. For each fixed ratio N/M greater than one the method produces M plus a positive multiple of √M for all sufficiently large widths. These bounds are explicit and weaker asymptotically than the sweep bounds.

The [finite square constructions](lifted/README.md) include 285 transfers from Achim Flammenkamp's catalog and additional witnesses. They reach $\lfloor\alpha n\rfloor-1$ on at least one color for every $6\le n\le27$, and at 29 and 31. Through side 33, the only gaps in this collection are **one point each at 28, 30, 32 and 33**. On both colors and starting at side 6 we verify $\lfloor10n/7\rfloor$ through 79, $\lfloor4n/3\rfloor$ through 117, $\lfloor5n/4\rfloor$ through 138 and $\lfloor9n/8\rfloor$ through 172. [All coordinates can be checked directly](lifted/coverage.py). The source list includes [Grisha Pochuev's side 18](lifted/small/18.json) and [Max Cohen's side 23](lifted/small/23.json).

On squares, the [finite certificates](crops/README.md) give **n + floor(√n) on each color for 6 through 4,096** and at least **n through 32,768**. Another [draft](crops/translations.pdf) gives n + c log₂ n from a single modular hyperbola on a positive lower density of sides for c below 0.75448695649, using Deligne's bounds and a local divisibility argument.

## Keeping prescribed points

[Filling every column](templates/full.pdf) gives a draft threshold for keeping a prescribed set while attaining the full $2M$ on an $M$ by $N$ rectangle. For every fixed $N/M\ge3.43$, the largest seed size guaranteed to extend is $N^{1/2+o(1)}$. Every legal seed of size at most $(1-\varepsilon)\sqrt N$ extends for fixed $\varepsilon>0$ and sufficiently large $N$. Conversely, some legal seed of size $O(\sqrt N\log^2 N)$ blocks an entire empty column. The [checks and examples](templates/full.md) include a count of full extensions and the exact threshold **five** on 5 by 28. Seven sites are necessary and sufficient to block an empty column completely on 28 by 28.

[Short secants and large extensions](templates/secants.pdf) gives a draft lower bound for **every inclusion-maximal set** on any fixed positive density of the sites in a square. Each such set has at least $n^{3/4-o(1)}$ points. This includes the ordinary grid and each checkerboard color. On either color, every legal set of at most $n^{3/4-\varepsilon}$ points, for any fixed $\varepsilon>0$, can be kept in a set of size $n-o(n)$. Both statements are independent of the ordered sweep and numerical certificates.

With the reordered sweep and counting inputs, all these prescribed sets also have at least $n^{0.108639 n}$ extensions of size exactly $\lceil1.148121 n\rceil$ and at least $n^{0.402769 n}$ extensions of size exactly $n$, for sufficiently large $n$. [Projection from a point on a curve](templates/projection.pdf) gives a second proof of the geometric estimate, with the stronger bound $W(S)\le n^{o(1)}|S|^{4/3}$ for all sizes.

[Maximal sets on rectangles](templates/wide.pdf) gives a general formula. For $M\le N$ write

$$
   L=M^{-\varepsilon}\min\{M,M^{3/4}(N/M)^{3/8}\}.
$$

Every inclusion-maximal set on a fixed positive density of the board has at least $L$ sites for sufficiently large $M$. On the whole grid or either color every legal set of at most $L$ sites extends to $(2-o(1))M$ when $N/(M\log M)$ tends to infinity. On either color the quadratic sweep gives at least $M^{0.23523 M}$ extensions to exactly $\lfloor\alpha M\rfloor-1$ sites for $N\ge2.15 M$. On squares, when the prescribed set is sampled uniformly from a legal pattern of linear size, with high probability we can keep $\lfloor M^{5/6-\varepsilon}\rfloor$ points in the large extensions above for $0<\varepsilon<1/2$.

The [earlier extension argument](templates/extend.pdf) and [companion notes](templates/README.md) include a separate finite construction on rectangles.

~~~sh
python3 -B templates/seeded.py 27 28 --seed 0 6 --seed 0 10 --fraction
~~~

This gives 21 guaranteed sites and a verified placement of size 22 including both specified points. The finite formula includes the given sites in the count.

## Rectangular boards

[A perimeter bound for checkerboards](rectangle/perimeter.pdf) gives a uniform upper bound for **all** positive side lengths M ≤ N and either color.

$$
 D_e(M,N) \le \min\left(2M,\left\lfloor\frac{9-\sqrt{33}}4(M+N)\right\rfloor\right).
$$

The proof uses the second moments of the two axes and the two diagonals, with a rounding argument for full columns. An extra cost for odd totals rules out 65 sites on every rectangle with M+N = 80. For a fixed finite set of directions including the four above, the limiting coefficient (9−√33)/4 is sharp when optimizing over rectangles of given side sum, using the existing fractional construction and matching result. The best all-direction coefficient remains open. See [the integer checks](rectangle/README.md#perimeter-bound).

[Full columns on a rectangular checkerboard](rectangle/threshold/sharp.pdf) gives a proposed exact threshold for **fractional** weights for all sufficiently large widths. Set ρ = (3+√33)/6, n = ceil(ρM) and T = 3n(n−M) − 2M². Both colors first allow total weight 2M at length n, increased by one if T is 1, 3 or 9, or if T is 4 and M is odd. The paper also gives the fractional maximum to additive order 1/M for aspect ratios above or sufficiently close to ρ. The proof gives no explicit starting width. The [exact checks](rectangle/threshold/README.md) cover both colors separately through width 188, with one exception to the formula from width 2 onward at width 13 on the odd color.

For **ordinary sets of points** the same length is necessary for every M ≥ 2, using the separate small-width integer results. For example, 94×137 cannot hold 188 points. On 14×21 the fractional construction fills every column while actual points require length 24.

[Stretching a checkerboard sweep](rectangle/stretch/stretch.pdf) gives a draft lower bound for either color, every sufficiently large $M$ and every $N\ge M$. Put $B=\sqrt{MN}$. Then

$$
 D_e(M,N)\ge\min\left(2M,\left\lceil\max\left\{
 1.0708B,\ 1.148121B-0.16176(N-M),\ 1.148121M+0.345(N-M)
 \right\}\right\rceil\right).
$$

For $1\le N/M\le3.43$ there are at least $M^{0.06075 B}$ labeled sets of exactly this size, assuming the counting lemma. The [checks](rectangle/stretch/README.md) cover all slopes and intermediate ratios. For near-square boards the proof uses the same external angular input as the square argument. At $N/M\ge1.61$ the area guarantee uses quadratic strips and the full-column result and is independent of that input.

[Quadratic strip profiles](rectangle/quadratic/quadratic.pdf) gives a separate lower bound for each color and all sufficiently large $M\le N$.

$$
 D_e(M,N)\ge\min\left(2M,\left\lceil1.059\sqrt{MN}\right\rceil\right).
$$

For $N\ge1.16M$ the factor increases to 1.063, for $N\ge1.5M$ to 1.069, for $N\ge2M$ to 1.0744 and for $N\ge3M$ to 1.078. The earlier angular enclosure would also give 1.063 for all ratios. At **$N\ge2.15M$** a separate profile gives at least $\lceil1.577M\rceil$, exceeding $\alpha M$. At $N\ge2.20M$ the guarantee rises to $\lceil1.5955M\rceil$ and at **$N\ge3.43M$** to the maximum of $2M$. The [rational checks](rectangle/quadratic/README.md) cover all intermediate aspect ratios. The proof uses ordered sweeps and the quota theorem for full columns. There is no effective starting width. See also the [earlier area bound](rectangle/area/bound.pdf).

[One color on a rectangular board](rectangle/rectangle.pdf) gives the earlier bounds and finite results. For every M the modular construction gives explicit coordinates at N ≥ 4p − h, where p is any odd prime at least M and h is its longest run of nonsquares. A moment test applies at arbitrary dimensions.

The [finite checks](rectangle/README.md) give exact maxima 12, 13 and 16 on 6×10, 7×11 and 8×12 on both colors. These rule out any concave expression in the two side lengths rounded down, even with a cap at 2M. The [full-column search](rectangle/full/README.md) determines the first length admitting 2M for each M through 14. The maximum at 14×23 is 27.

[An explicit 41-set on 26×28](fourjump/26x28-0.json) gives **41 ≤ D(26,28) ≤ 42** on either color. Reflect one coordinate for the other color. Run `python3 -B construct.py 26 28 --points --direct` to check both.

For 27×28, [the first 44 exclusions](rectangle/README.md) and [the final 20](rectangle/guided/README.md) rule out all 64 possible profiles of a 43-set. Thus **41 ≤ D(27,28) ≤ 42**. Any 43-set on the 28×28 square must touch all four edges. Its existence remains open.

[Placements on 27×28](rectangle/examples/README.md) give 639 labeled 41-point sets per color in at least 316 Euclidean congruence classes. The [four-site replacement search](fourjump/README.md) increases this to 2,945 labeled sets in at least 1,469 congruence classes. Another 62 examples of size 42 each have just one collinear triple. Any fixed family of line constraints excluding 42 must include at least 40 specific lines in eight directions.

The [frame argument](rectangle/switches.md) characterizes signed integer solutions to the four sets of line counts for all M,N ≥ 4. Seven elementary identities suffice. The kernel has an integer basis of eight-site changes. Signed solutions can violate the site bounds and other line constraints.

## Testing the proposed lower bound

[What local tests can certify](moments/local.pdf) ([checks](moments/README.md)) gives an exact table for size 43 at side 28. The same table passes the positive semidefinite test, all products of two line slacks and all 2,529,610 checks of a full line plus one outside site. A short integer calculation proves that this particular table cannot come from a global distribution, since it sometimes leaves a compulsory diagonal empty. Other tables could still work. On the solved side 25, a **weaker** test already accepts 39 even though the maximum is 38.

The draft also gives two bounds for diffuse fractional mass m on arbitrary subsets of the square grid. The order-r linear test permits m − O(r) for r ≤ n^(1−ε) with fixed ε > 0. A separate positive semidefinite pair test permits m − O(1). Both apply to checkerboard squares and rectangles. These results restrict what the tests can rule out.

## Where the points must lie

[Four strips](strips/strips.pdf) locates $0.25401913747\ldots n+O(\sqrt n)$ sites of every placement reaching the proposed square target. It gives the leading transverse second moment and an integer formula filling the required bands for the four principal directions. A [digit construction](strips/digits/digits.md) gives sublinear line counts in the other directions. The [finite construction](strips/README.md) fills the four arms with no collinear triples at all on both colors for $20\le n\le629$. It only constructs the portion in the arms. An integer certificate proves that the specific eight sites it uses at 28 cannot extend to 43. The [four-pair calculation](strips/blocks.md) also excludes all 16 choices obtained by rounding the four pairs independently.

[An annulus bound](layers28/annulus.pdf) gives a necessary condition on every square of side $n\ge100$ meeting the proposed target. All but $O(\sqrt n)$ sites must lie at Euclidean distances between $0.3236\ldots n$ and $0.5772\ldots n$ from the center. Increasing this range by any fixed positive fraction of $n$ on both sides leaves only a bounded number of exceptions. The central disk of radius $n/5$ contains at most 36 sites. The [proof](layers28/annulus.md) uses only rows, columns and both main diagonal directions.

## Changes of perspective

[How many sites survive a change of perspective?](projective/perspective.pdf) gives a draft sharp asymptotic for the largest number $K(M,N)$ of legal sites that one invertible nonaffine projectivity can carry to lattice sites of a prescribed color on another board of the same dimensions. On squares the result is
$$
 \log K(n,n)=(4\log\varphi+o(1))\frac{\log n}{\log\log n},\qquad \varphi=(1+\sqrt5)/2.
$$
The [proof and checks](projective/README.md) give the dependence on the two dimensions when $\log M/\log N$ converges. The matching construction uses two disjoint prime products. A [companion proof](projective/dimensions.md) gives the constant in all fixed dimensions, including a sharper error estimate on squares. These bounds concern points related by one projective transformation. They do not bound how many legal points a board can hold without that condition.

At every side $n\ge6$ the maximum for nonaffine maps is below the proposed target. On side 28 the [example](projective/example.py) and the finite exclusion give $22\le K(28,28)\le28$.

## Construction tests

- [Thinning an optimal profile](projections/templates.md) gives a limit independent of the order used to sample points. For weights at most $n^{-1+o(1)}$ proportional to an optimal four-direction profile, the earlier-pair condition of ordered sweeps forces mass at most $(10/9+o(1))n$. This is below the available construction. The [checks](projections/templates.md#6-reproduction) use 583,898 spatial boxes. The argument bounds one sampling method.

- [Residue pairs near a fixed ratio](concentration/resonance.md) shows that near-optimal sets must use more than $2.5q$ different pairs of coordinate residues modulo every odd $q$ with $|q/n-\alpha/10|\le10^{-6}$, for sufficiently large sides. After displacing each point by $o(n)$ to distinct sites on one color the bound still exceeds $2.35q$.

- [Repeated trials](quotas/rounds/README.md) gives a proposed rounding theorem with a loss of order n^(2/3+ε) from αn under relaxed rules. It excludes all collinear quadruples and all triples on any prescribed collection of lines having at most n^o(1) members through each site. A second version gives a bound of four on the greatest common divisor of the two successive primitive step counts in any remaining collinear triple, with loss of order n^(19/20). Both versions permit triples. An [additional draft](quotas/rounds/divisors.md) gives at least 1.57n with common step divisor at most three, or 1.55n with divisor at most two, on either color for sufficiently large n. In both cases every pair within a maximum-coordinate distance of 10⁻⁹ n excludes a third site on its line.

- [Independent rounding for line counts](profiles/profiles.pdf) gives a draft construction of at least 2^(0.93767n) distinct row and column profiles of legal sets at any integer size within √n of Cn using the [signed profile](profiles/README.md#updated-profile), for all sufficiently large n on each color. The [companion argument](profiles/saturation.pdf) approaches αn with prescribed double occupancies under a relaxation that allows triples in some directions. Both depend on earlier probability and geometry estimates. See [documentation and checks](profiles/README.md).


- [Modular triple determinants](concentration/determinants.pdf) gives a draft necessary condition for **every** placement at the proposed target. For every integer $3\le q\le1.61266n$ there must be at least $\sqrt n/4-1$ vertex-disjoint triangles of positive area divisible by $q$, for sufficiently large $n$. The triangles may vary with $q$. This rules out a construction requiring nonzero determinants modulo $q$ on all triples of distinct checkerboard residue pairs in this range, even with repeated lifts. See the [checks and hypotheses](concentration/determinants.md).
- [Polynomial graphs and missing lines](concentration/graphs.pdf) gives a proposed obstruction for **any fixed degree d ≥ 2**. If the points reduce to one graph y = f(x) of degree d at a prime tending to infinity, their number is at most (α(1−1/(2d))+o(1))n. Invertible affine images still give a strict linear gap. On rectangles the analogous coefficient relative to M+N is at most 12/(9+√(33+72/(d−1))) in the limit. The proof uses the cited classification of exceptional polynomials and the four-direction prices.
- [Why one modular cubic falls short](concentration/curves.pdf) bounds the number of sites reducing to one absolutely irreducible plane cubic by (9/8+o(1))n for any growing prime. A generic cubic gives the stronger coefficient 11053/12288, below 0.9. Both bounds have rectangular versions. The [union argument](concentration/graphs.pdf) gives a strict linear gap even for a fixed number of generic cubics together. Theorem 5 also covers every choice of shifts of any one absolutely irreducible cubic, or of y = xᵈ with d ≥ 2 fixed, when the number of copies is bounded. The proof allows many lifts per residue and imposes no modular arc condition. See [checks and dependencies](concentration/README.md).
- [Small moduli on almost every board](concentration/small.pdf) gives a draft obstruction to lifting sparse sets of residue pairs. For any fixed positive η below 1/3 and some c > 0, at most O(X/H) side lengths up to X can attain the target with at most (4/3 − η)q distinct pairs for any odd q between H and cn. With the larger-modulus bounds this rules out a single bounded-degree irreducible curve modulo a growing prime on a density-one set of sides, even allowing a bounded number of exceptional sites.
- [Concentration on the checkerboard](concentration/concentration.pdf) shows that a bounded list of bounded-degree curves over primes at least n needs 63 or more nonlinear components to cover all but o(n) sites at the target scale. There is no modular arc assumption. Independently, 25 disjoint pairs must share a common nonzero displacement of maximum coordinate at most 6√n for all sufficiently large n. At side 28 every legal 40-set has at least three disjoint pairs with a common nonzero displacement of Euclidean length at most √80.
- [Residue pairs on a near-optimal checkerboard](concentration/residues.pdf) requires more than 1.0015n distinct residue pairs modulo every odd q ≥ 17n/40 for all sufficiently large n. This holds even after moving the points by o(n) each to distinct sites of one color on the board. See [checks and dependencies](concentration/README.md).

## Results independent of board size

- [Counting points on concentric diamonds](geometry/rings.pdf) gives a draft necessary condition for **every n ≥ 100** at the proposed target. Across all diagonals of either family with absolute centered label at most 0.24n, at most three slots can be vacant in total. For Manhattan radii between n/2 and 3n/5, the total shortfall from four points per ring on even boards or eight per accessible ring on odd boards is at most eight. The constants are checked in [check_prices.py](geometry/check_prices.py).

- [Moments of a near-optimal placement](geometry/moments.pdf) bounds the sum of squared distances to the board center in terms of the deficit from αn. For any sequence attaining the target, the centroid eventually lies within 0.868√n of the center and the absolute correlation of the coordinates is eventually below 3.64/n. The proof uses only the four basic directions.
- [Can we build the two halves independently?](geometry/separation/parity.pdf) tests all three ways to split a color by affine parity. If no pair in either part may have a lattice site of the opposite part on its open segment, the target fails for **every side from seven onward**. The [proof and checks](geometry/separation/README.md) give exact maxima 26, 26 and 28 at side 28. A hypothetical 43-set has at least 15 disjoint pairs with midpoints on the other column parity. At the proposed asymptotic density this rises to over $0.7249n$ disjoint pairs.
- [Dyadic obstructions on the checkerboard](geometry/dyadic.pdf) treats a natural way to keep two parts of a construction separate. Split one color by the parity of (x+y−e)/2, where e is the color. Requiring every segment within a part to avoid the other part's lattice sites bounds the combined size by 1.575n + O(1). Every placement at the proposed scale must instead have more than n/28 disjoint pairs whose segments contain sites of the other part, for all sufficiently large n. The note includes the derivation of the prices used in both results.

- [Two sites on every prescribed row](quotas/rows.pdf) gives a draft proof that for all sufficiently large sides **any** family of up to floor(n/10) rows can be filled with exactly two sites per row on either chosen color. The inclusion probabilities are uniform within each row. This is a separate placement for each family, with no points on other rows. The proof uses a moving boundary and an arithmetic estimate on common divisors of row spacings.
- [Prescribed line counts in an ordered sweep](quotas/quotas.pdf) ([checks](quotas/README.md)) is the probability argument for the row result. Separate applications give at least ceil(1.0403n) sites with prescribed row counts, or exactly two per prescribed line in a cross of floor(n/20) consecutive rows and as many consecutive columns.
- [Affine maps of checkerboard sets](affine/affine.pdf) ([census and checks](affine/README.md)) proves that a non-isometric invertible affine map can never carry a target-sized set to a single color on another board of the same size, for n ≥ 6. At side 28 the exact maximum for such matches is 35. A matched 35 cannot be extended on either side.

- [Averaging prefixes of an ordered sweep](prefix/prefix.pdf) ([verification instructions](prefix/README.md)) gives a proposed limit on an approach to the problem. Assuming the cited analytic results of Alswek, a sweep with site weights at most C/n and the stated risk and capacity bounds must have asymptotic mass per n below 1.359673 − 0.0512/C on one color. This also applies to our batches. The same method gives 1.86671 − 0.0797/C on the ordinary grid. For [balanced total mass](prefix/shells.md) on one color we obtain an additional bound strictly below 1.35, independent of C. These are limits on that sufficient condition only.
- [A sharp bound for tilted reflections](tilted.pdf) proves that a motion taking an axis to a direction other than horizontal or vertical can match at most 2 ceil((n−1)/3) sites of any such one-color set to integer sites in another board of the same size, for n ≥ 2. At 28 the bound is 18 and an explicit set attains it. The [small verifier](tilted.py) checks all 816 triples and the reflection, plus examples spanning 18 side lengths. Equality at $n=3m$ implies an ordinary no-three-in-line configuration of $2m$ points on an $m$ by $m$ board. The proof does not depend on the 43-point searches.

- [Postponing small squares](postpone/sweep.pdf) ([verification instructions](postpone/README.md)) gives a proposed asymptotic coefficient of 1.1481156193151… on **each** color, improving the [input coefficient of 1.148101801](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/angle160). It relies on Prellberg's ordered-sweep theorem and the input project's angular cover. The new geometric calculations were run in full. The upstream geometric cover was checked through its records. There is no explicit threshold for n.
- [Exact marginals at linear mass](linear.pdf) ([source](linear.tex)) gives a new draft proof for assignments with at most C/n mass per site, at most two on each line and at most c(C)n overall. There is a random legal set with those exact inclusion probabilities, even when some lines must always receive two sites. In particular one can select two points per line from arbitrary lists of at least ρn sites on up to κ(ρ)n prescribed lines. The constants may be very small. With the [fractional construction](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/main/followup/checkerboard/wide/finite-rate.md) this rules out proving a large counterexample solely by adding valid inequalities whose positive coefficients cover at most δn² sites each. Separate distributions suffice for those checks. Constructing one distribution for the full fractional solution remains out of reach, and would contradict known integer upper bounds on some sizes.
- [Sparse marginals](sparse.pdf) ([source](sparse.tex)) is the earlier, simpler argument for total mass c(C)n/(1+log n). The linear version removes the logarithmic loss.
- [When half-turn symmetry must fail](rotations.pdf) applies the two-residue inequality to rotation orbits. On a set of side lengths of density 0.23850127…%, a placement of the target size has at least three unmatched sites under the half-turn. The arithmetic for this result is in check_rotation.py.
- [A limitation of continuous residue inequalities](residue_barrier.md) concerns one specific family of arguments with fixed line prices. The separate arithmetic check uses Python and SymPy. This exploratory note is independent of every other proof.

## Finite calculations

| Side | Target | What the included evidence establishes |
|---|---:|---|
| 27 | 41 | Verified 41 on both colors from the cited public data |
| 28 | 43 | Verified 42. At most 38 sites of a hypothetical 43 can match under any nonidentity projectivity |
| 29 | 44 | Verified 44 on each color. Exactly 2 and 10 labeled quarter-turn examples respectively |
| 30 | 46 | [Verified 45 on both colors](board30/odd/README.md). Maximum 44 among configurations with any nonidentity square symmetry |
| 31 | 47 | [Verified 48 on the odd color](boards/31_1_48.json), from [Seth Christopher](https://doi.org/10.6084/m9.figshare.35477224.v1) |
| 39 | 60 | Maximum 56 with quarter-turn symmetry on either color |
| 41 | 63 | Maximum 60 with quarter-turn symmetry on either color |

On even boards reflecting one coordinate exchanges colors. The restrictions at 28 and 30 allow asymmetric sets to be larger. A construction achieving the target for every side must sometimes break every nonidentity symmetry of the square.

**At side 30** four mutually noncongruent examples per color have 15, 20, 20 and 21 opposite pairs about the center. For sets of 45 or more, 21 is the most possible by the half-turn bound. A 46-point solution would have to replace at least nine sites in any of these 45-point sets. See the [board diagram](board30/odd/points.pdf) and [coordinates and checks](board30/odd/README.md). The [bounded path search](paths/README.md) reaches 272,974 states from the sixteen images on one color. Every state has at least two triples under the stated move rules.

**At side 28** the [overlap argument](isometries.md) applies to all Euclidean isometries of the plane. If a legal 43-set exists, deleting up to four of its points always leaves a set with trivial symmetry. The [affine proof](affine/affine.pdf) extends this to all invertible affine maps. The [projective proof](projective/perspective.pdf) extends this to all projectivities. No two different 39-point subsets of the original set can be projectively equivalent.

[Nonattacking queens](queen28/README.md) on one color, with no three collinear in any direction, have maximum 21. Exactly 73 principal lines are needed to force a doubled line in every legal 22-set. There are 19 minimum families. For one explicit family, any 43-set must contain an odd cycle of length at most 33 among pairs sharing a marked line.

The [two-pair calculation](odd28/README.md) shows that in any legal 43-set, every 22 sites contain at least two pairs sharing a row, column or diagonal of slope ±1. The [cycle proof](odd28/girth.md) and [three-block exclusion](girth28/README.md) first force an odd cycle of length at most 23 among these pairs. The [301 distinguished-site searches](deletion28/README.md) reduce this bound to 21. The [odd subdivision proof](spine21/README.md), [two-cycle lemma](double21/README.md) and [five-block search](map21/README.md) give the strongest bound of **19**. After deleting any one edge or any one vertex, an odd cycle of length at most 27 remains.

The [diagonal deletion tests](pair28/README.md) force an odd cycle even after removing any two diagonal edges. If diagonals of magnitude above 21 are all dropped, every 22 sites still contain at least two principal edges. Every independent set of 21 must meet at least 42 of the 43 lines formed by the central 35 diagonals and the outermost two rows and columns on each side.

A [weighted certificate](pack28/README.md) shows that any fixed subfamily of the original line restrictions excluding 43 sites, even given every row, column and diagonal, needs at least **433 additional lines in 21 or more additional directions from at least six slope classes**. This strengthens the [earlier certificate](families28/README.md), which separately classifies the 17-direction covers for its own list. These results concern one particular kind of exclusion proof.

[Nine examples](legal42/README.md) and [24 further 42-point placements](harvest28/README.md) bring the verified total to at least **388 placements per color in 160 Euclidean congruence classes**. A legal 43-set can overlap each of the 33 examples or its board images in at most 33 sites. Three verified 43-point sets with one collinear triple each force six specific diagonal constraints on the even color. If a legal 43-set exists, it gives at least 43 further congruence classes of size 42 by deleting a point. These deletions are inequivalent by the affine argument. A tilted isometry matches at most 18 sites. Every listed set spans the full board in both coordinates, so any other isometry fitting it on the board is a square symmetry. It therefore preserves maximality, ruling out congruence with an extendible deletion.

[Another 28 examples](further28/README.md) increase the verified total to **500 placements per color in 188 Euclidean congruence classes**. They also add the two necessary lines x−y = ±2 on the even color. The next two searches use the earlier collection of 388, without these additions.

[Eight single-triple examples and 88 more maximal sets](extras28/README.md) bring the verified totals to **852 placements per color in at least 276 congruence classes**. Together with the previous examples they force 26 specific lines in any fixed subfamily excluding 43 sites. Combined with the weighted certificate, this requires at least 455 lines in 25 directions from eight slope classes. [A further 80 examples](principal28/README.md) raise this to **500 lines**, including at least 67 principal lines. The [deletion test](extras28/one.md) shows that in any legal 43-set at least **eleven** sites have two points on each of their four principal lines. This gives at least 35 ways to delete two points and at least 27 ways to delete three without losing their respective partners. A [centered compression search](compression28/README.md) rules out the stated displacement ranges on six inputs from side 29 and one from side 30.

[Paths with few collinear triples](paths/README.md) add 116 legal 42-point placements per color for a total of **968 placements in 305 congruence classes**. Starting from any of them, inserting one site and repeatedly replacing up to three while keeping at most three collinear triples can never reach a legal 43. The [legal replacement graph](paths/README.md#legal-replacements) is also closed under arbitrary sequences of moves replacing up to eight sites at a time. A hypothetical 43-set shares at most 33 sites with each of the 968.

[Keeping 39 sites in common](level40/README.md) raises the verified total to **2,164 labeled 42-sets in 604 Euclidean congruence classes per color**. No sequence of legal sets of size at least 40, starting from these and retaining at least 39 sites per move, reaches 43. The computation covers 539,496,278 labeled 40-sets and 2,322,392 labeled 41-sets. Any legal 43-set would imply at least 647 classes at size 42. A separate [four-site replacement search](fourjump/README.md) shows that a legal 43-set could share at most **35 sites** with any of the 2,164 placements or any of the 201,384 square 41-sets reached in that search.

[Two disjoint oblique triples](district28/README.md) gives 25 more near-solutions, each sharing at most 33 sites with any possible legal 43-set. The [updated principal line calculation](forced51/README.md) gives 51 individually necessary principal lines and 55 individually necessary lines overall. The total lower bound of 500 lines still applies.

[Mixing corners](corners28/README.md) rules out matching any three complete corner patterns from that list. Each pattern includes the empty sites in its triangle. The three may come from different placements. The fourth corner and all 182 central sites are free.

[Moving points independently](orbits28/README.md) allows a different color-preserving square symmetry at every site. At most 37 of the 42 sites in any of the 388 inputs can match distinct points of a legal 43-set, even with this flexibility.

[Mixing two 42-point placements](pools/pools.pdf) ([replay](pools/README.md)) exhausts all 26,760 unions up to symmetry. Every legal 42-set with at least 41 points in one of these unions is one of the original 388. This stays true through repeated mixing. Every legal 43-set must use at least three points outside each such union. The graph of single replacements among the inputs consists of 12 disjoint triangles and 352 isolated vertices.

[Repeated displacements](structure28/README.md) shows that a legal 43-set must contain **at least 164 parallelograms**, including 54 with a side of length at most $\sqrt{80}$. At least two independent displacements within this length occur on three disjoint pairs each. The four projections $3x\pm y,x\pm3y$ must all have collisions modulo 43.

[Central triples](center28/README.md) gives an independent test using only 18 diagonal profiles. A hypothetical 43-set has **at most two points in the central 4 by 4**. Its three largest distances to the nearest board edge sum to at most 36. If both available central 2 by 2 sites occur, no other site in the central 6 by 6 can occur.

[The boundary calculation](layers28/README.md) proves that whenever an outer row or column has fewer than two sites, at least 42 of the 48 line slots across the six outside layers are occupied. When the four edges have two vacant slots combined, **at least 44 of 48 slots** are occupied and the next four lines immediately inside the edges are all double. With [the empty-edge exclusion](rectangle/guided/README.md), the vacant slots lie on two different edges. The [third-line check](layers28/README.md#when-exactly-two-edges-have-one-point-each) shows that each of the four lines two steps inside the boundary must also have two points. A point on a row and column in the layers counts toward both.

[Affine and periodic transfers](fold/README.md) test 431,049 ordinary-grid records in Flammenkamp's catalog. On side 28 a legal 42-set has overlap at most 34 with any affine image of any single record. For a legal 41-set the corresponding maximum is 40.

[Centered transfers](transfer/README.md) rule out matching 36 sites from any one of the six specified side-29 inputs to a legal 43 on side 28, moving at most half a unit per coordinate, with seven further sites chosen freely. For one 48-point input on side 31 the same test rules out 40 matches in a legal 46 on side 30.

[A displaced reflection](mirror28/README.md) provides 59 symmetric 40-point sets, with three extending to 41 on 27 by 28. Neither a 43 on the square nor a 42 on the rectangle can retain twelve intact pairs from any of the specified starts. This excludes one construction strategy.

[Centroid and covariance conditions](geometry/geometry.md) at 28 give absolute coordinate correlation below 1/16 and centroid distances of at least √61/43 from every integer site and √202/86 from every unit-square center. A separate small calculation proves that the coordinate sum cannot vanish modulo 43, ruling out polynomial parametrizations of degree at most 41 over the field of order 43. Independently, [quadratic congruences](geometry/conic.md) can cover at most 25 of the points, a bound attained by an explicit example. [Testing extensions](geometry/extension.md) shows that in an actual 43-set at most 17 sites could lie on one such conic. At least nine sites would lie off any two conics.

[Moving diamonds](windows28/README.md) gives a separate tally after 7 further full-square exclusions, leaving **54,762** candidate profiles. At least 16 of the 43 sites must lie in some 15×15 square in diagonal coordinates, at least 36 in a 21×21 square and at least 42 in a 25×25 square.

[Additional full-square searches](centroid28/README.md) exclude 31 further profiles and leave **54,731**. The centroid must be at least √250/86 units from the board center and the absolute population covariance at most 37632/86². The absolute correlation is below 0.061903. Opposite diagonal labels of each magnitude 1 through 16 contain at least two sites in total, and each magnitude 0 through 18 is occupied.

The [shared and individual searches](alternative28/README.md), [flexible axial search](unsplit28/README.md) and [guided search](guided28/README.md) left 54,769 of the original 74,047 diagonal profiles at 28 before the moving-diamond calculation. Any legal 43-set must meet [all 19 central diagonals](geometry/geometry.md#central-diagonals) and place between 9 and 11 points at Manhattan distance at most 13 from the center. The diamonds of radii 14 and 17 must contain 13 to 15 and 24 to 27 points respectively. At most two of the six sites at distance 26 or 27 can be used. At least 18 of the innermost 19 diagonals have two sites each. Among the ten shortest diagonals at most two can have two sites each. The two opposite corner sites of the chosen color cannot both be used. A hypothetical 43-set has sum of squared distances to the center at most 7,081.5, or mean squared distance strictly below 165. It has at most 17 pairs opposite about the board center, and at most 18 about any other center. No reflection in any line exchanges more than 18 pairs.

## Running the checks

Use Python 3.10+ with assertions enabled. Except for the separate residue calculation and the indicated numerical inputs for the sweep and prefix proofs, the supplied verifiers use the Python standard library and local data. C++ searches require GCC with C++17 and libstdc++. Full vectorized searches were run on an x86-64 CPU with AVX-512, including BW, DQ and VPOPCNTDQ. For the sweep follow the separate C++20 instructions in its folder.

~~~sh
python3 -B construct.py
python3 -B crops/crop.py
python3 -B crops/windows.py
python3 -B rectangle/frame.py
python3 -B rectangle/threshold/formula.py
python3 -B rectangle/threshold/ratio.py
python3 -B rectangle/threshold/finite/check.py
python3 -B quotas/rounds/arithmetic.py
python3 -B quotas/rounds/tiles/check.py
python3 -B moments/replay.py
python3 -B rectangle/perimeter.py
python3 -B concentration/check_generic.py
python3 -B paths/check.py --root .
python3 -B paths/neighbors.py
python3 -B corners28/check.py
python3 -B board30/odd/check.py
python3 -B board30/odd/replay.py
python3 -B cluster28/replay.py --smoke
python3 check.py
python3 tilted.py
python3 -B concentration/audit.py
python3 -B concentration/finitecheck.py
python3 -B concentration/residue_check.py
python3 -B extras28/check.py
python3 -B extras28/holes_replay.py --fast
python3 -B extras28/one.py
python3 -B principal28/check.py
python3 -B compression28/check.py --replay
python3 -B geometry/check_prices.py
python3 -B geometry/modular.py prices.py
g++ -std=c++17 -O3 geometry/conic.cpp -o /tmp/check-conic && /tmp/check-conic
python3 -B sieve28/check.py --emit >/tmp/diagonals28
python3 -B sieve28/moments.py --all-prices --records-only --emit >/tmp/remaining28
python3 -B geometry/geometry.py /tmp/diagonals28 /tmp/remaining28
python3 -B pools/check.py --full
python3 -B quotas/profile.py
python3 -B quotas/spacings.py
python3 -B affine/check.py --full
python3 -B families28/classify.py
python3 -B pack28/check.py
python3 -B harvest28/check.py
python3 -B harvest28/replay.py
python3 -B further28/verify.py
python3 -B orbits28/replay.py --fast
python3 -B legal42/check.py
python3 -B legal42/replay.py
python3 check.py --quarter
python3 check.py --half fast
python3 check.py --trades
python3 check.py --diagonal --vertical
python3 -B unsplit28/replay.py --case 33128
python3 -B guided28/replay.py --inputs-only
python3 -B paths/check.py --root . --full
python3 -B paths/neighbors.py --full
python3 board30/replay.py --full
python3 sieve28/check.py
python3 sieve28/twelve.py --fast --workers 3
python3 sieve28/moments.py --all-prices --fast
python3 offset19/replay.py
python3 shifted19/replay.py
python3 main19/replay.py --fast
python3 other19/replay.py --fast
python3 turn39/replay.py
(cd edges28 && g++ -O3 -march=native -std=c++17 search.cpp -o /tmp/five28 && /tmp/five28 <prices.txt | diff -u results.txt -)
(cd edges28 && g++ -O3 -march=native -std=c++17 seven.cpp -o /tmp/seven28 && /tmp/seven28 <prices.txt | diff -u results7.txt -)
python3 check_rotation.py
~~~

The first command checks point counts, colors, distinctness, boundaries and every triple by its integer determinant. It regenerates the half-turn profiles, checks the recorded solutions and their intersections, and checks the 30-board records. Reading the records cannot certify exhaustive coverage. The remaining commands replay computations. The longest searches can take many minutes. For example, use `python3 check.py --half fast --start 1108 --end 1110` for one inclusive interval. Use `--half scalar` for the slower implementation without AVX-512. We ran selected scalar checks. The complete census used the vectorized implementation.

## The finite price identity

A site receives one price from each of its row, column, sum diagonal and difference diagonal. If the four prices sum to at least a fee F, define the site's cost as the excess over F. For a line of price t, capacity c and population k the vacancy charge is c max(t,0) − k t. Both costs are nonnegative, even with signed diagonal prices. Summing over the four families gives

    selected site costs + vacancy charges = Σ c max(t,0) − F × number selected.

The right side is a budget. A profile is a vector of counts on specified levels. The generator in prices.py visits all integer counts from zero through capacity which have the prescribed total and fit the budget. It discards a prefix only if its charges already exceed budget or the remaining total is outside the available capacities.

On side 28 use color zero. The four price arrays are AXIS[x], AXIS[y], SUM[(x+y)/2], DIF[13+(x−y)/2] and the fee is 694. Direct integer verification gives budgets 762 for 43 and 68 for 44.

## Unrestricted diagonal counts at 28

For 43 points the two diagonal profiles must each sum to 43. Transposition reverses only the difference profile. Reflection across the other diagonal reverses only the sum profile. Keeping a vector when it is lexicographically no greater than its reversal therefore loses no cases. There are 336,736 profile pairs within budget.

Each row of sieve28/cuts.txt gives 111 integer prices for the sum diagonals, difference diagonals, columns and rows, in that order. The first 55 prices may have either sign. Every site's four prices sum to at least zero. Consequently the scalar product with the two prescribed profiles, followed by 56 entries of 2 for the axes, must be nonnegative. The 207 rows exclude 262,689 pairs. The remaining 74,047 constitute necessary cases only. The command `python3 sieve28/check.py --emit` writes their remaining budgets and the two profiles to standard output. The certificate checks are exact and do not require a linear optimizer.

[Further unrestricted search](sieve28/README.md) excludes every profile pair with twelve or more singly occupied diagonals. The number of such diagonals is even, so at most ten can occur in any 43-point solution. The [exact moment method](sieve28/moment.md) independently excludes 10,677 different pairs, leaving 63,366. [Profile-specific prices](sieve28/extra.md) exclude another 1,123. The two extreme sum levels have one site each, excluding 16 more. The [test of complete line populations](alternative28/README.md) excludes a further 57, another 188 at high squared radii, 3,735 more in a batch ranked by budget, a fourth batch of 1,647 and a fifth batch of 1,200. This leaves 55,400 pairs at that stage. One further individual search, [19 shared searches](cluster28/README.md) and batches of [5](alternative28/bands.txt) and [6](alternative28/rings.txt) reduce this to 54,822 pairs. A [further search](unsplit28/README.md) allowing the axial counts to vary excludes 31 more. [Eight individual exclusions](unsplit28/outer.txt), [three grouped together](unsplit28/batch.md) and [11 guided searches](guided28/README.md) leave 54,769. Each index counts one pair of population vectors, with potentially many placements. This fraction of profiles is not an estimate of the fraction of computing time remaining. Use `python3 sieve28/moments.py --all-prices --records-only --emit` to print the remaining zero-based indices without repeating the exhaustive searches.

## Half-turn census at 28

An opposite pair is represented by (x,y) with x < 14 and x+y even. Index it by i = 14x + floor(y/2) in 0 through 195. Its second point is (27−x,27−y). The two folded diagonal levels are

    U = min(x+y,54−x−y)/2
    V = 13−|x−y|/2.

The other levels are x and min(y,27−y). Each pair uses one slot per level, with prices P, Q, HALF and HALF in prices.py. The capacity for pairs is two per level except V = 13, where both points lie on the same line and the capacity is one pair. Divide the budget for 42 by two to obtain 728. Prescribing both diagonal count lists gives 5,264 cases, each asking for 21 pairs.

For centered vectors p,q two pairs cannot coexist if the vectors are parallel. For three distinct pairs with vectors p,q,r, test det(p,q) ± det(q,r) ± det(r,p) = 0 for each of the four sign patterns. These exhaust the choices of points up to simultaneous negation. The tests use doubled integer coordinates.

Each recursive step removes sites that form a forbidden triple or use a filled level. If a level has remaining capacity d and only f free sites, a prescribed count d > f is impossible. An axial level of price w must waste at least max(0,d−f) slots. Charge the corresponding costs provisionally and call the remaining budget b. If w > 0 the level requires at least max(0,min(f,d)−floor(b/w)) more sites. For a required count r > 0 the first selected site in that level's ordering must lie in its first f−r+1 free sites. Branch on the first selection and bar all earlier ones in the same level. This partitions the solutions. The vectorized implementation chooses the smallest score 2(f−r)+2−r. All counts fit in bytes. Axial prices are at most 240 and two adjacent vacancy charges total at most 960.

The fast search made 3,650,611,270 calls, finding exactly 252 labeled 42-point sets on color zero. The ledger records one-based profile number, residual budget and calls. Each solution row records the profile followed by 21 pair indices.

### Why 43 points cannot include 20 opposite pairs

If a symmetric core admits a new site p, adjoining p and its opposite is legal. A forbidden triple using only the opposite and two old sites would reflect to one using p. A triple using both new sites and a core point would put p on the line through an old opposite pair.

Among the 20-pair subsets of the census, 5,280 occur once and six occur twice. None has three extensions. A 43-set with exactly 20 opposite pairs has three other sites in three different orbits, so the lemma would give three extensions. With 21 pairs plus one site it would give a symmetric 22-pair set. Each of its 231 subsets of 20 pairs would have two extensions, again impossible. Thus at least five sites lack an opposite partner.

The [five-single](edges28/README.md) and [seven-single](edges28/seven.md) proofs use the overlap calculation below to exclude 19 and 18 complete pairs about the board center. At least nine sites lack opposite partners there. A separate [displaced-center computation](offset19/README.md) excludes 19 pairs about every other midpoint.

### Replacing a small number of points

For each of 126 half-turn seeds up to transposition, and the cited additional 42-set, we tested all 33,199,095 nonempty deletion sets of size at most seven. No resulting set can be extended to 43 even after replacing all deleted sites with new ones and adding one more. Zero deletions is checked at initialization.

For each outside site p the pairs in the seed that block p form a matching, since two sharing an endpoint would give three collinear seed sites. A deletion reduces the count by one exactly when the deleted vertex belongs to such a pair and its partner is still present. Four bit planes track these counts across sites. The initial value 15 represents all counts above the deletion limit, seed points and padding. It cannot reach zero. After k deletions every possible new site has count zero. If there are at least k+1 such sites an exhaustive search checks all mutually compatible additions. The file trades.txt records the seed number and the number of deletion subsets requiring this latter search for each k.

### Other axes

See [diagonal28](diagonal28/README.md) for the limit of 19 complete pairs exchanged by reflection in either long diagonal, and [vertical28](vertical28/README.md) for the limit of 18 across x=13, x=14, y=13 or y=14. The [diagonal of the selected color](main19/README.md), the [opposite diagonal](other19/README.md) and [all shifted mirrors](shifted19/README.md) now have the stronger limit of 18. The last four lines run through sites. They are distinct from the axes halfway between rows or columns that interchange colors. A smaller supplementary reflection calculation is available via `python3 replay.py`; the stronger diagonal bound uses its own independent calculation.

## Quarter turns at 29, 39 and 41

Use centered coordinates with h=(n−1)/2. A nontrivial orbit has four points. Its opposite pair forbids the center. Representatives are exactly 1 ≤ x ≤ h and 0 ≤ y ≤ h of the specified parity. A representative contributes the two absolute axial labels x,y and the two absolute diagonal labels x+y, |x−y|, the last two indexed by integer division by two. Each occurrence of a positive label contributes one point per associated line across the two line families. A repeated label uses two slots. A zero label contributes two points on each central line, so its capacity is one. The fixed parity determines whether diagonal label zero exists.

Each row of quarter/weights.txt gives side, color, target number of orbits, fee, h+1 axial prices and h+1−color diagonal prices. The verifier checks the price inequality at every orbit and enumerates all possible diagonal count lists. The recursion removes repeated labels when fewer than two slots remain and tests all triples spanning two or three orbits. A single orbit is a square. Rotating a witness triple can put its first point at the representative, so the other points alone need to traverse their orbits. When testing a level with two slots and just one candidate, a double occurrence of the label can still fill both. The search branches on a required level and iterates through all possible first choices in order.

| Side | Color | Profiles | Recursive calls | Sets at target |
|---|---:|---:|---:|---:|
| 29 | 0 | 21 | 41,177 | 2 |
| 29 | 1 | 20 | 84,115 | 10 |
| 39 | 0 | 29 | 2,531,389 | 0 |
| 39 | 1 | 28 | 5,767,953 | 0 |
| 41 | 0 | 5 | 543,363 | 0 |
| 41 | 1 | 5 | 1,769,484 | 0 |

At 39 a larger invariant set would contain 15 complete orbits. At 41 an invariant set meeting the target would have at least 16 complete orbits. The examples of 56 and 60 respectively therefore prove optimality with this symmetry. The counts at 41 refer to the search for 64. At 29 the verifier also checks every additional site of the required parity in the coordinate range −6 through 34 in both axes. At least one pair of the seed blocks each, and at least two pairs block each in the smaller range −4 through 32. The pairs are disjoint by the matching observation above. Thus no translation of any of the twelve seeds can be extended on a board of side at most 35. Even one deletion cannot open a new position at side at most 33.

## Sources

The [27 and 28 examples](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/main/followup/checkerboard/boards) are from Alswek123. An existing [exclusion of 44 at 28](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/main/followup/checkerboard/boards/solver) is external. The four-direction prices build on [Thomas Prellberg](https://arxiv.org/abs/2605.09215), [Max Cohen](https://github.com/cohenmax95/checkerboard-no-three-in-line-n24), [Robin Löbbecke](https://github.com/robin1409/checkerboard-lp) and [Alswek123](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/main/followup/checkerboard/results.md). The first 29-board example came from running [Seth Christopher's symmetric search](https://doi.org/10.6084/m9.figshare.35477224.v1). The quarter-turn enumeration recovered it independently. See [board30](board30/README.md) for its proof and credits.

## Reading and rebuilding the notes

Build progress.tex with XeLaTeX twice. The [finite overview](finite.pdf) shows the boards and explains the role of symmetry. Build finite.tex, tilted.tex, linear.tex, sparse.tex and rotations.tex with two runs of pdflatex in this directory. Build postpone/sweep.tex, geometry/dyadic.tex, geometry/moments.tex and pools/pools.tex in their respective directories. All chart PDFs are included. The optional scripts diagrams.py, plot_tilted.py and postpone/plot.py regenerate the diagrams from the point sets and the sweep inputs using NumPy and Matplotlib.

The earlier sharp correction in the four-direction LP is due to [Robin Löbbecke](https://github.com/robin1409/checkerboard-lp). [Alswek123](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/main/followup/checkerboard/results.md) gives stronger upper results for integer sets. The lower-bound question concerns integer sets with every direction enforced.
