# Necessary conditions for near-optimal checkerboard placements

The papers concern the proposed lower bound floor(αn) − 1. They give restrictions on a hypothetical solution. They leave its existence open.

- [Modular triple determinants](determinants.pdf) treats prime and composite moduli, with repeated lifts allowed. Its [checks and scope](determinants.md) include a consequence about triangles with prescribed area divisibility in any placement at the proposed size.

- [Polynomial graphs and missing lines](graphs.pdf) gives a strict linear loss for a single polynomial graph of any fixed degree at least two, even after an invertible affine map. The rectangular coefficient relative to M+N is at most 12/(9+√(33+72/(d−1))) in the limit for degree d. The curve and prime may depend on the board, with the prime tending to infinity. Pages 9–11 also treat unions that have disjoint finite branch values in a shared projection. In particular any fixed number r of generic cubics has square coefficient at most α(1−3⁻ʳ). Pages 12–13 treat a fixed number of **arbitrary translates of a single curve**, including any absolutely irreducible cubic and any monomial graph of fixed degree at least two. The proof uses a projection estimate for general curves, [four-direction prices](../geometry/dyadic.pdf) and the classification of exceptional polynomials cited in the draft.
- [Why one modular cubic falls short](curves.pdf) proves a proposed bound of (9/8+o(1))n for one absolutely irreducible cubic over any growing prime field. It includes a bound of (11053/12288+o(1))n under the additional generic conditions, with an explicit example. Both have rectangle versions and depend on [the perimeter estimate](../rectangle/perimeter.pdf), exponential sums on curves and a cited incidence result for large primes. The scripts check the arithmetic, including the sixteen resultants and the collision probabilities in Theorem 4.
- [Concentration on the checkerboard](concentration.pdf) derives the 63-component obstruction for bounded-degree modular curves at primes at least n. It also proves two short-displacement bounds with a direct calculation for side 28. Only the displacement results and the numerical estimate of the full contact area use certificates.
- [Small moduli on almost every board](small.pdf) gives a counting argument for all odd moduli between a growing cutoff and a sufficiently small fixed multiple of n. Outside a density-zero set of sides, a construction by one bounded-degree irreducible equation over a growing prime field cannot attain the target even with a bounded number of extra points. Its corollary uses the first paper and the cited one-percent result. The estimate for small moduli uses the two price perturbations and the component method credited in the paper.
- [Residue pairs on a near-optimal checkerboard](residues.pdf) uses a geometric matching and a rounding inequality for all odd moduli at least 17n/40. It is independent of the first two papers.

The four-direction prices at zero tilt are proved in [Sections 4–6 of the companion paper](../geometry/dyadic.pdf). The algebraic bounds on curves depend on the external results cited in the texts. The manuscripts are research drafts. The arithmetic checks verify specific inputs, leaving the mathematical arguments to independent review.

## Verification

Run the following with Python 3.10 or later, standard library only. Keep assertions enabled.

~~~sh
python3 -B audit.py
python3 -B finitecheck.py
python3 -B residue_check.py
python3 -B check_generic.py
python3 -B ../rectangle/perimeter.py
~~~

The first checker verifies the rounded parameters and polygon integrals using integers and rational numbers. The 100-grid weights were found numerically by maximizing twice the marginal lower bound minus the integral of the squared positive part, then rounding the coefficients. The second checker uses finite weights suggested by a linear relaxation of the translated pair count on 28 by 28, linearizing the convex integer function k(k−1) with its consecutive secants. Neither optimization is used in verification. The third checks the endpoint inequalities in the rounding proof.

Compile each TeX file twice using XeLaTeX. The supplied PDFs use Public Sans and Source Serif 4. Without local font files the sources use Latin Modern.
