# Prescribed line counts in an ordered sweep

[Paper](quotas.pdf) · [TeX source](quotas.tex) · [Exact calculation](profile.py) · [Output](profile.txt)

The [arbitrary-row supplement](rows.pdf) ([source](rows.tex)) improves the third application below to **any family of at most floor(n/10) prescribed rows**, still with uniform inclusion probabilities. It uses only Sections 1–13 of the main probability argument. The supplement has a separate arithmetic [verifier](spacings.py) and [output](spacings.txt). The check covers the finite rational inequalities on the last two pages. It does not check the analytic estimates or the sweep theorem.

The paper gives a sufficient criterion for a random no-three-in-line set to realize exact inclusion probabilities. A specified line may be filled to an integer quota of one or two. The line needs a final group of sites with a positive amount of mass. Different specified lines can intersect, provided the ordering and final-group hypotheses hold. Lines without a quota must have a fixed margin below capacity two. The proof uses the earlier-pair bound of Prellberg's [ordered sweep](https://arxiv.org/abs/2612.12629v1) and the separation argument in [Exact marginals at linear mass](../linear.pdf).

The applications are separate constructions, each valid for all sufficiently large boards and for either prescribed checkerboard color.

1. Choose at least $\lceil1.0403n\rceil$ sites, with two per row in the first fifth, one or two per row in the next fifth and at most one per remaining row. The cumulative row boundaries are rounded down.
2. Fill each of $\lfloor n/20\rfloor$ consecutive rows and $\lfloor n/20\rfloor$ consecutive columns with exactly two sites. The row and column intervals can be placed anywhere.
3. For any fixed $\kappa<1/512$, fill each of any chosen family of at most $\kappa n$ rows with exactly two sites. The distribution gives every site of the prescribed color in each chosen row equal probability within that row.

These results address prescribed lines. The larger total from the unconstrained sweep and the proposed $\lfloor\alpha n\rfloor-1$ lower bound are different questions. No effective threshold on the board size is derived.

Run the rational checks with Python 3.10 or later.

~~~sh
python3 -B profile.py
python3 -B spacings.py
~~~

The profile script verifies the numerical inequalities in Sections 15–17. The probability proof, angular transfer, and incidence argument require mathematical review. To rebuild the paper run `pdflatex quotas.tex` twice. The mathematical dependencies are listed at the end of the paper. No upstream numerical records are used here.
