# Prescribed points on one color

[Keeping prescribed points](extend.pdf) · [LaTeX source](extend.tex) · [Finite construction](finite.md) · [Improvement from degree pairs](second.md)

## New estimates for prescribed sites

* [Filling every column](full.pdf) proves extension to the exact maximum at aspect ratios at least 3.43 from any legal seed of size at most $(1-\varepsilon)\sqrt N$ on a sufficiently large board of height $N$. A blocking construction gives the matching exponent at fixed ratios. The [proof guide and finite examples](full.md) describe the checks.

* [Short secants and large extensions](secants.pdf) gives the determinant and residue argument for the 3/4 exponent. Its last two pages give a conic extension and a counting theorem with the external sweep inputs.
* [Short directions on a curve](projection.pdf) proves the stronger bound $W(S)\le n^{o(1)}|S|^{4/3}$ for every size, using projection from a smooth point.
* [Maximal sets on rectangles](wide.pdf) gives the exponent as a function of both side lengths, a near-full extension theorem on long rectangles and a 5/6 exponent for random samples on squares. It uses the arguments of the first note. Its main bound is independent of the projection lemma.

* [Quantifying the error](rate.pdf) bounds the subpower loss by an exponential of a constant times log n divided by log log n, using the preceding notes.

The statements for maximal sets are about sets that accept no further site. The proposed lower bound at α concerns the largest legal set and remains open for squares. These drafts make no priority claim. Build each matching TeX file with two XeLaTeX runs as below.

## Earlier bounds and finite formulas

The extension problem asks for a large legal set containing a specified legal set A. The six-page note covers three regimes.

* On sufficiently large squares either color admits an extension of **every** legal set of at most n^(2/3)/25 sites to at least 1.008n sites. The proof uses the pair estimate in [the sweep argument](anchors.md) with the anchor set there empty, together with the five-strip input in [Sections 14–16](../quotas/quotas.pdf). This version does not use the angular enclosure.
* For every legal pattern of size at least κn, choosing sites independently with probability n^(−1/4)/100 gives, with high probability, a subset extendible to 1.039n. With the stronger [angular input](../postpone/README.md) the corresponding size is 1.143n.
* On arbitrary finite rectangles the formula on page 4 uses a translated conic and the degrees of the graph of conflicts with the prescribed points. Page 5 improves this using second moments. Only these finite formulas have a direct construction and a check for each specified size.

For a **fixed positive fraction** of a prescribed pattern we have two further draft arguments. The fractions are extremely small. The starting size of the square is ineffective in every sweep result.

1. [Modular parabolas](anchors.md) treats any prescribed parabola over any prime between n and 2n. It includes a proof of the sweep estimates used by the other notes.
2. [Bounded difference multiplicity](templates.md) allows an arbitrary legal pattern of at least κn sites when each nonzero displacement occurs at most r times, for fixed κ > 0 and r. This draft uses the first argument with a separate estimate for highly correlated pairs. The sample can be extended to at least 1.1481156193151n under the same angular assumption as before.

These results concern existence of extensions. They neither prove the proposed lower bound for all sides nor explain how to attain it by adding to an arbitrary smaller set.

## Reproduce the checks

Use Python 3.10 or later with assertions enabled in this folder.

~~~sh
python3 -B ../quotas/profile.py
python3 -B test_seeded.py
python3 -B test_second.py
python3 -B seeded.py 27 28 --seed 0 6 --seed 0 10 --fraction
python3 -B second.py
~~~

For the example on page 6 the main program gives 21 guaranteed sites and a checked placement of size 22. It returns the first successful greedy search. See [the finite instructions](finite.md) for all parameters. The prime and both dimensions in the example are fixed to make the arithmetic easy to reproduce.

Compile extend.tex twice with XeLaTeX. The distributed PDF uses Source Serif 4 and Public Sans with the same filenames as the [crop note](../crops/README.md). The source falls back to Latin Modern.

## Updated angular input

In the small-prescribed-set theorem of [Keeping prescribed points](extend.pdf) one can replace the angular coefficient with [the signed profile](../postpone/signed/README.md). It satisfies the same site bound $18/n$, limiting line bound below $1.9988$ and earlier-pair bound with relative slack $2\cdot10^{-11}$ for large sides. The same proof thus extends any prescribed legal set of $o(n^{2/3})$ sites on a fixed color to at least $\lceil1.148119n\rceil$ sites, conditional on the upstream angular enclosure. The positive margin from the exact coefficient absorbs the $o(n)$ loss.
