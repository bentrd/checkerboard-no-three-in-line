# A fractional threshold for rectangles

[Research draft](sharp.pdf) · [LaTeX source](sharp.tex) · [Exact results through width 188](finite/README.md) · [Comparison with point sets through width 14](../full/README.md)

Use either prescribed color of the checkerboard. Each site has a real weight between zero and one. Each Euclidean line has weight at most two. Let F be the least length N for which all M columns can have weight two. Set

$$
\rho=(3+\sqrt{33})/6,\quad n=\lceil\rho M\rceil,\quad T=3n(n-M)-2M^2.
$$

Our proposed theorem for all sufficiently large widths is

$$
 F=n+\mathbf{1}\{T\in\{1,3,9\}\text{ or }(T=4\text{ and }M\text{ odd})\}.
$$

The proof does not give a starting width. The [finite certificates](finite/thresholds.tsv) verify this formula separately on both colors for widths 2 through 188, except on the odd color at width 13 where F is 19. At width 1 the two answers are 3 and 4.

For actual point sets, the right side is a **necessary length for all M ≥ 2**. The moment calculation covers all M ≥ 189. The remaining widths use the exact finite checks and the [integer search at width 13](../full/README.md). Sufficiency for actual points is a different question. For example, at width 14 the fractional threshold is 21 and the integer threshold is 24. For widths 94 and 4322, even the fractional problem requires at least 138 and 6300 rows respectively.

Pages 11–12 give a formula up to a uniform additive error of order 1/M for the fractional maximum when N/M lies above or sufficiently close to ρ. Page 13 gives an explicit bound for all M ≥ 136. These results concern divisible weights. See the [companion rounding work](../../quotas/rounds/README.md) for a partial transfer to integer sites that allows triples in some directions.

## Checking the calculations

Use Python 3.10 or later with assertions enabled in this directory.

~~~sh
python3 -B -S formula.py
python3 -B -S formula.py 13 28 94 188 599 4322
python3 -B -S ratio.py
python3 -B -S finite/check.py
python3 -B -S finite/check.py 188 0 >example.tsv
~~~

* The first command checks the 32 moment polynomials by interpolation on the 4 by 4 product of four distinct values of each variable within each residue case. Every term has degree at most three in each variable. It enumerates the 14 starting pairs and checks the signs at the corners of a box in N/M and 1/M containing all required values for M ≥ 189.
* The second evaluates the formula using integer square roots. For widths above 188 the fractional outputs are predictions from the large-width rule. The integer column bound is valid throughout the displayed range.
* The third verifies the twelve-triangle law with exact quadratic arithmetic. It checks all knots for 238 oblique normals. The proof covers larger normals by projection lengths.
* The last two verify the finite cases and export one rational witness. The files are self-contained.

The analytic parts of the proof, particularly the uniform inverse estimate on pages 8–9, still require independent review. The computations alone do not prove them.
