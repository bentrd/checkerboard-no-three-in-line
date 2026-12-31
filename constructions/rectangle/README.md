# One color on an M by N board

[Research note](rectangle.pdf) · [LaTeX source](rectangle.tex) · [Full-column thresholds](full/README.md)

Assume M ≤ N and integer sites from zero. A color specifies the parity of x+y. A placement must contain no three points on any straight line. The paper separates the finite arguments, the ordered-sweep lower bounds and the 27 by 28 computation. The large-board estimates have no explicit starting size.

For a single command combining rectangular and square constructions see [the placement generator](../crops/README.md). The [frame argument](switches.md) and its [integer checks](frame.py) give the conditions on signed integer margins and the eight-site kernel basis.

The [fractional threshold paper](threshold/README.md) studies real weights with the same line capacities. It gives a stronger necessary length for actual sets of 2M sites. The bounds program uses this additional restriction, including the full-column search at width 13. The exact small-width thresholds in the original integer problem are in the [full-column table](full/table.txt).

## Perimeter bound

[A perimeter bound for checkerboards](perimeter.pdf) gives the upper bound min(2M, floor(λ(M+N))) with λ = (9−√33)/4. A family approaching λ(M+N) to within a bounded number of points must have N = ((3+√33)/6)M + O(1). The asymptotic construction in Section 4 enforces a fixed finite list of directions. The elementary upper bound and the nearly square estimate used in [the cubic argument](../concentration/curves.pdf) are independent of that construction.

~~~sh
python3 -B perimeter.py
python3 -B perimeter.py 80
python3 -B perimeter.py 40 40
~~~

With no arguments the program checks the small exceptions, a direct count on 5 by 5 and the integer envelope through side sum 500. One argument gives a bound for all rectangles with this side sum, with the odd-size adjustment. Two give a bound for the specified board. The examples return 64 and 63 respectively. These are upper bounds. The specialized square and exact discrete moment methods may be stronger.

## Finite formulas and constructions

From this directory use Python 3.10 or later with assertions enabled.

~~~sh
python3 -B construction.py
python3 -B construction.py 28 --color 1
python3 -B bounds.py
python3 -B bounds.py 28 113
python3 -B midpoint.py
python3 -B small.py
python3 -B full/check.py
python3 -B full/check.py --replay
~~~

The first program checks 300 modular constructions and the axial formula. Supplying M prints two points in each column, using the least odd prime at least M or an optional --prime. The height is 4p minus the longest run of nonsquares modulo p. For M = 28 the board has height 113. Any greater height also works. This construction only uses the usual modular parabola and arithmetic on the two parity classes.

The bounds program without arguments checks its arithmetic. Given two dimensions, it reports finite bounds on both colors from the modular construction, averaging, site counts and the second moment inequality. They can be quite loose. In particular it uses no data from the square search.

The standalone file midpoint.py proves the concavity obstruction by checking triples directly. The separate search in small.py independently checks the three examples on page 5 and the maximum of 19 on 10 by 16. The 14 by 23 lower bound is checked there as well. The full-column verifier checks the transcripts and witnesses for all widths through 14. Use --replay for the exhaustive exclusions, including the 14 by 23 upper bound. See the [algorithm and requirements](full/README.md).

## Ordered sweeps

[Lower bounds for rectangles](area/bound.pdf) improves the area formula, the ratio for αM and the full-column threshold. See [the new verification instructions](area/README.md). The following procedure checks the earlier constants in rectangle.pdf.

~~~sh
python3 -B constants.py
~~~

Each line of weights.txt begins with an aspect ratio and lists the 32 successive heights of a density times 10,000. They were found by constrained numerical optimization and rounding downward. The verifier uses rational arithmetic throughout the inequalities, printing decimal summaries only at the end of each calculation. It bounds all intermediate pivot times by the endpoint argument on page 8. It verifies both interpolation constants on every interval as described on page 9.

These checks verify the specific weights and the interpolation arithmetic. The probability proof is a separate mathematical input. Below two points per column, the argument uses [Prellberg's ordinary ordered-sweep theorem](https://arxiv.org/abs/2612.12629). At exactly two it uses Sections 1–13 of [the quota draft](../quotas/quotas.pdf). Section 15 of that draft gives the square input of 1.0403 used for the factor 1.011. The factor 1.033 uses the stronger square input from [Alswek123](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/angle160), documented in [the angular sweep note](../postpone/sweep.pdf). Neither specific threshold at 2.2 or 3.47 uses a square input.

## The 27 by 28 calculation

~~~sh
python3 -B replay.py --records-only
python3 -B replay.py --fast
~~~

The first command generates all profiles and checks the geometry using the ledger. The second repeats the entire computation, including the exact searches. It uses GCC and AVX-512BW and AVX-512DQ. Omit --fast for the scalar version. The --smoke option checks only three small cases. The --emit option writes the 64 profiles in canonical order.

The reflected diagonal pricing inequalities are checked directly at every site and for nonnegative axial entries. In a valid 43-set with column 27 empty, every diagonal count is fixed by the profile. For any axial vacancy besides the two in column 27, subtract its line price from the budget. A negative result at even one inequality forbids that vacancy. This verifies the listed forced rows and columns in each remaining profile.

The exhaustive stage uses the same [complete-margin search](../alternative28/README.md) as the square case. The NARROW switch requires exactly two vacancies in the last column. It also accounts for their known cost in the ranking of the first sixteen inequalities. The actual budget charges the vacancies once during enumeration. The ledger has the same five fields as the square version, with local identifiers 0 through 63. Its 44 exclusions and 20 unresolved cases refer to the rectangle only.

## Typesetting

Compile rectangle.tex and perimeter.tex twice with XeLaTeX. The supplied PDF uses Public Sans and Source Serif 4, with installed Latin Modern as a fallback when the optional local static fonts are absent.

## Further 27 by 28 exclusions

The [guided searches](guided/README.md) exclude all 20 cases left by the complete-margin calculation. This proves an upper bound of **42** on either color and forces every 43-set on the 28 by 28 square to meet every edge. Their verifier starts from the same 64 local profile IDs. Only the rectangle is restricted by this extra ledger.
