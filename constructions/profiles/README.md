# Independent rounding and prescribed lines

These research drafts apply to all sufficiently large sides and either fixed checkerboard color. Both depend on the probability criterion in the [quota paper](../quotas/quotas.pdf). The analytic arguments and their inputs need independent review. Neither paper settles the all-direction target.

## Fully legal placements

[Independent rounding for line counts](profiles.pdf) · [TeX](profiles.tex) · [Exact calculation](profiles.py) · [Output](profiles.txt)

Use the angular masses of [Postponing small squares](../postpone/sweep.pdf), with coefficient c = 1.1481156193151… as specified exactly in the draft. For each integer m within √n of cn, there are legal placements of size m realizing at least **2^(0.9376n) distinct row and column count profiles**. Each counted profile occupies at least 0.92025n rows and 0.92025n columns.

For each line, independently round its total assigned mass up or down with probabilities giving that mean. All rows and all but o(n) suitably chosen lines of each additional fixed direction can simultaneously receive their requested counts with probability tending to one. The proof gives a distribution of legal placements with the original site probabilities exactly and an explicit total variation estimate for these count laws. The arithmetic check assumes the original angular table is available, as in the [angular replay instructions](../postpone/README.md).

From this directory run the following command using Python 3.10 or later.

~~~sh
python3 -B profiles.py ../postpone/upstream/m160.dat ../postpone/proof.dat
~~~

If necessary, first run `python3 -B inputs.py` from the postpone directory to download the public inputs. The checker uses rational arithmetic for the profile statistics and entropy estimate. It does not repeat either angular computation.

## Updated profile

With the [signed tile adjustments](../postpone/signed/README.md), take $C=1374404409943717381229/1197091999296000000000$. For each integer $m$ within $\sqrt n$ of $Cn$ we get at least $2^{0.93767n}$ different row and column profiles of legal sets at exactly that size. The occupation bounds above still hold.

The assumptions in Sections 6 and 7 of the paper are unchanged. The new heights are nonnegative, tilewise constant and symmetric. Earlier-pair bounds with fixed slack hold for the same clock, including the whole current postponed group. In Section 8, the [updated numerical check](signed.txt) gives the same gaps from integers and an occupation fraction above $0.92025809$. Its entropy lower bound per row is $0.4688383$, so the limiting joint entropy per side exceeds $0.9376766$. In the concentration and binomial argument take $0.937676$ for the lower bound on eventual entropy per side and $0.937673$ for the lower tail cutoff. Then $\Omega(n^{-1/2})2^{0.937673n}\ge 2^{0.93767n}$ for all sufficiently large $n$. As before the argument depends on the quota criterion and the upstream angular calculation.

~~~sh
python3 -B profiles.py ../postpone/upstream/m160.dat ../postpone/signed/profile.dat signed
~~~

## Sets allowing some triples

[Saturating prescribed lines near the optimum](saturation.pdf) · [TeX](saturation.tex)

The second paper applies to the relaxation allowing three points on lines above primitive height n^(1/5), while forbidding four everywhere. Under the cited density and angular estimates it attains **(α − o(1))n sites with prescribed double occupancies**. Among the basic lines with fractional loads at least 2 − n^(−1/2), leave out a predetermined o(n) exceptions. Independently designate each remaining heavy line with any probability bounded away from one. With probability tending to one there is a placement meeting every designated line exactly twice. The construction permits designation probabilities approaching one sufficiently slowly.

The proof extends the quota criterion to a mixture of capacities two and three. The [bounded density](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/checkerboard/wide/solid.md) and [full-angle bound](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/local/heights.md) are mathematical inputs. No new replay of those calculations was performed. For any prescribed subpolynomial height cutoff the exceptions are unnecessary, and the density and quota criterion suffice.

To rebuild either paper run `xelatex` twice on its source. Both papers default to Latin Modern when no local fonts are supplied. For the typography of the PDFs, place Source Serif 4 (`Serif400.ttf`, `Serif700.ttf`, `Italic400.ttf`) and Public Sans (`PS400.ttf`, `PS700.ttf`) in a local `fonts/` directory.
