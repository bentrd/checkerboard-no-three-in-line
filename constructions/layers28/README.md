# A joint bound on the boundary rows and columns at side 28

Suppose 43 points of one colour have no three collinear. Each row or
column has two slots and its vacancies are the unused slots. Let
Vj count vacancies among the first and last j rows and the first and
last j columns combined. Then

    104 V1 + 96 V2 + 88 V3 + 80 V4 + 72 V5 + 289 V6 ≤ 2431.

In particular V6 ≤ 8. If V6 = 8, then V4 = 0 and V5 ≤ 1.
Thus **every one of the sixteen outermost four rows and columns
is double** in this case, and at least three of the four lines
x = 5, x = 22, y = 5, y = 22 are empty. If V6 ≥ 7, all four edges
are double and V5 ≤ 5. Conversely, if any edge has fewer than two
points then at least 42 of the 48 axial slots in the six outermost
layers are filled. All these statements count line incidences, so a
selected corner contributes to both of its lines.

## Reduction to one diagonal profile

Use zero-based indices, reflecting one coordinate for even colour.
Give row or column i the coordinate u = 2i−27. The score on the left
above equals E, the sum of u² over the vacancies in the outer six
layers. This follows by differencing consecutive squares from 27²
down to 17². There are 26 vacancies in all. Their full squared sum is

    Z = 29232 − 2 sum_h h² d_h,

where d counts diagonal populations for h = x+y−27 (odd) and x−y
(even). This follows by expanding the two squares, as in the
[exact moment check](../sieve28/moment.md). Each family contributes
43 slots, at most two on each level. Filling the cheapest slots
minimizes each squared sum and gives Z ≤ 2658. Apart from signs,
the unique minimizing populations have 40 sites on |h|≤19 of the
odd family plus three on |h|=21, and 42 sites on |h|≤20 of the even
family plus one on |h|=22. Any change other than the two imbalances
at the tied last levels increases the total squared sum by at least
80. The two imbalances reverse independently by diagonal reflection,
which preserves E. Thus either Z = 2658 with that single profile up
to signs or Z ≤ 2498.

There are at most eight vacancies in the outer six layers. Nine
would cost at least 9 × 17², with at least 105 more from the other
17 vacancies, since each absolute odd coordinate has eight slots.
Hence at least 18 vacancies remain inside. Their minimum contribution
is 130. If E ≥ 2432 then Z ≥ 2562, forcing Z = 2658. Orient the
imbalances positively. The signed sums of the vacancies on the two
axes must then be −43 and 1 by the first moment identities.

## Enumeration and search

The single profile spends 68 of the price allowance 762 in
[prices.py](../prices.py), leaving at most 694 for axial vacancies.
The verifier enumerates the depth multiset of the outer vacancies,
using the price and squared moments just proved. For each depth it
tries every allocation to its four axial lines with at most two
vacancies per line. A small dynamic program computes the minimum
squared sum for a fixed number and signed sum of slots, by taking
or skipping each of the two available slots at every coordinate.
Using all levels here only weakens the lower bound. Keep an
allocation if this lower bound on both axes plus E is at most 2658.

For each of 227 surviving allocations enumerate all ways of placing
the remaining vacancies on levels 6 through 21, using the exact
signed sums and splitting the remaining squared sum between axes.
The squared sum of 13 odd integers is 5 modulo 8. The two counts
of odd-index vacancies agree because x and y have equal parity.
Two-bit digits encode the number of vacancies on successive levels.

For each complete assignment the C++ driver uses the published
[full-margin checker](../alternative28/README.md) directly. The
five columns of records.txt are allocation index, complete margin
count, survivors after the price bank, trees searched and recursive
visits. The totals are 192, 54, 54 and 104,475,183. This proof uses
no earlier exclusion ledger. The unrestricted minimum-cost diagonal
profile itself remains open.

Run `python3 -B verify.py` here with Python 3.10+, GCC and AVX-512BW
and AVX-512DQ. Alternatively use `--scalar`. Use `--root` to specify
the repository if the directory is moved. Assertions must stay on.

## A second inequality from vacancy costs

There is a simultaneous bound on the same six vacancy counts.

    42 V1 + 38 V2 + 34 V3 + 30 V4 + 26 V5 + 70 V6 ≤ 666.

In particular the four extreme lines have at most two vacancies combined. If they have two, then the next four lines must all be double, V5 is at most three, and V6 is at most four. If V6 is four in that case, V4 must still be two. Thus if one edge is empty, the other three edges and every line one step inside an edge are full. Also, if V1 ≥ 1, V2 ≥ 2 and V3 ≥ 3 then V6 = 3. These conclusions follow by substituting the smallest compatible vacancy counts in the inequality.

The left side is the total cost of vacancies in the outer six layers under [the integer prices](../prices.py), since the individual slots have prices 240, 198, 160, 126, 96 and 70 in order from the edge. For every set of size 43, adding all axial vacancy costs to the diagonal costs and the excess price paid at each chosen site gives exactly 762. All terms are nonnegative. Failure of the bound would therefore cost at least 668 and leave at most 94 for the diagonal counts. The verifier enumerates each diagonal family separately with that budget, then pairs them. Only the same profile as above survives up to independent reversals, with cost 68. Thus the axial allowance is 694.

The first inequality above already covers outer squared sums of at least 2432. For the other cases, enumerate multisets of up to eight outer vacancy depths. Keep only the ones costing 668 through 694 and having enough squared sum left to complete all 26 vacancies even at the cheapest remaining squared values. For each allocation of those depths to lines, use the same inner completion routine as the first proof. Each axis uses 13 vacancies. For the remaining m on that axis the squared sum is congruent to m modulo 8, since every label is odd. The squared sum times m must also be at least the square of the remaining signed sum. These two tests skip impossible splits. The two axes must have the same number of vacancies on odd-indexed lines, and the total vacancy cost must fit the allowance.

The [additional ledger](priced.txt) has one entry for each depth multiset in the order generated by [priced.py](priced.py). The first 26 use costs at least 674, the last nine use 668 through 672. The fields are the multiset index and the same four counts as before. In total the calculation tests 34,874 full margin pairs, with 7,020 passing the price bank and 6,982 reaching trees that visit 568,645,599 nodes. The most expensive case has one vacancy at each of depths 0, 1, 2 and 5, counting from zero. The computation has no visit cap and rules out only the specified joint conditions.

For a full replay run both commands from this directory. They use the same software as the first proof and both support `--scalar`.

~~~sh
python3 -B verify.py
python3 -B priced.py
~~~

## When exactly two edges have one point each

If two edges have one point each, **the two lines immediately inside each of those two edges are double**. In particular every singly occupied edge is backed by four points on its next two parallel lines. This result uses the [exclusion of an empty edge](../rectangle/guided/README.md) to identify two singly occupied edges from two vacant edge slots.

To see the extra restriction, suppose a third line from any side has a vacancy. The combined cost of two missing edge slots and this vacancy is $2(240)+160=640$. No further vacancy in the first six layers is possible since $640+70>666$. The only vacancy depths are therefore $0,0,2$ through those six layers. The diagonal price allowance is $762-640=122$. The [enumeration](third.py) checks directly that only the four copies of the cheapest profile above are possible. Reflect one coordinate for even color, then reflect across diagonals as needed to make both diagonal imbalances positive. The centroid is then $(14,13.5-1/86)$.

Group the complete row and column populations by the labels of the two singly occupied edges, in increasing order, followed by the third line with a vacancy. Label $x=i$ by $i$ and $y=i$ by $28+i$. Generate the complete margins as in the preceding price calculation with these fixed depths, retaining only distinct edges. This gives 30,970 assignments in 16 nonempty groups, indexed from zero in lexicographic order. The [ledger](third.txt) checks 30,970 assignments in 16 groups, with 8,912,533,564 recursive visits. It uses the same five fields as the earlier ledger.

All 16 groups are excluded, so **every third line is double** under the two-edge hypothesis, including on the other two sides.

~~~sh
python3 -B third.py --inputs-only
python3 -B third.py
~~~

The first command verifies the diagonal prices and assignments. The second runs the complete-margin search on the groups in the ledger. Add the option `--case 1` for one such group, or `--scalar` for machines without the SIMD instructions. Use the earlier price check and the separate empty-edge calculation for the inputs to this implication.

## Larger boards

The [illustrated annulus bound](annulus.pdf) uses continuous prices for all sides at least 100. The [argument](annulus.md) and [TeX source](annulus.tex) accompany the separate arithmetic check. Run `python3 -B annulus.py` for its rational margins and `python3 -B ../geometry/check_prices.py` for the upstream price identities. Compile the note twice with XeLaTeX, with the same font setup as the [crop paper](../crops/README.md).
