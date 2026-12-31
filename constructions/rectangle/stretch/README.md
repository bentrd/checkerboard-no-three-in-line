# Stretching a checkerboard sweep

[Proof and graph](stretch.pdf) · [LaTeX source](stretch.tex) · [Recorded checks](audit.txt)

For either color, all sufficiently large $M$ and every $N\ge M$, let $B=\sqrt{MN}$. The draft gives

$$
D_e(M,N)\ge\min\left(2M,\left\lceil\max\left\{
1.0708B,\ 1.148121B-0.16176(N-M),\ 1.148121M+0.345(N-M)
\right\}\right\rceil\right).
$$

This bound uses the [reordered square sweep](../../postpone/reordered/README.md), including the external angular enclosure and the ordered sweep theorem, and the [quadratic strip argument](../quadratic/README.md) with its full-column result. The first coefficient holds independently of the angular enclosure for $N/M\ge1.61$. The full statement gives no explicit starting width. At $M=N$ the proposed $\lfloor\alpha M\rfloor-1$ bound remains open.

The angle integral of squared chord lengths transforms by the absolute determinant under a linear change of coordinates. The normalization of the weights cancels this factor. The proof reduces overloaded columns first and calculates the remaining loss on the two diagonal families. It bounds every other direction using 929 slopes, and treats both diagonal losses using 1,008 intervals with interpolation errors. A new profile of 48 horizontal strips covers $1.61\le N/M\le2$.

Assuming also the [counting lemma](../../symmetry/count.md), for $1\le N/M\le3.43$ there are at least $M^{0.06075B}$ sets of exactly the guaranteed size, or of exactly $\lceil1.0708B\rceil$ sites, on either color. Pages 6 and 7 give a bound for the decrease in cubic chord energy under any pointwise weight reduction on this field.

## Verification

Run the following here with Python 3.10+ and a C++17 compiler supporting signed 128-bit arithmetic. The first command is needed only if the pinned data are missing. Use the same input directory as in the reordered square argument.

~~~sh
python3 -B ../../postpone/inputs.py ../../postpone/upstream
python3 -B check.py
python3 -B check.py --replay
~~~

Both checks accept an alternative angle160 directory with the option --upstream PATH. They use the saved [slope data](clip.txt), check all intervals and compare the formulas using rational arithmetic. The replay also compiles [clip.cpp](clip.cpp) with signed overflow traps, recomputes the slope records and compares the output byte for byte. It does not recompute the original or postponed angular scores. For those checks see the square instructions. See the [earlier rectangle checks](../quadratic/README.md) for the ranges starting at 2 and 3, and [the counting calculation](../quadratic/multiplicity.md) for their costs.

In [middle.txt](middle.txt) the first three numbers are the endpoints of the aspect ratio interval and the area coefficient. The following 48 integers give $q$ and the final 48 give $p$, in units of $10^{-8}$ as in the quadratic argument. The checker uses its interval and cost routines unchanged.

The first line of the slope data gives the integer mass, total absolute mixed difference in integer height units and count of nonzero corner differences. The second gives all 3,840 column totals. A base row gives the numerator of $u$ over 16,384 and both upper bounds on chord maxima in millionths. A clip row gives the two endpoint numerators, the total absolute mixed difference of the rounded field in integer height units and four excess bounds in millionths. These are the positive slope at the two endpoints followed by the negative slope at the two endpoints. See page 8 for rounding details.

Compile the paper twice with XeLaTeX. The source falls back to Latin Modern if the local project fonts are absent.
