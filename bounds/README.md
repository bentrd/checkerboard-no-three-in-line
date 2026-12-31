# Bounds for the checkerboard no-three-in-line problem

[Research draft](bounds.pdf) · [LaTeX source](bounds.tex)

Let D(n) be the largest number of points of a single checkerboard color in an n by n grid with no three on any straight line. Let α = 1.5768233968738084505… be the middle root of 401x³ − 1744x² + 2240x − 768.

The draft derives D(n) ≤ floor(αn + 5(8 − 5α)/n) for all n, with the coefficient forced by D(5) = 8. The sharper bound D(n) ≤ floor(αn) holds for every even n and for all n ≤ 10^43 except 5. A separate argument gives an asymptotic lower bound of 1.0634088943… times n on each color. Neither result determines the exact maximum in general.

## Prior work found after the first draft

[Robin Löbbecke](https://github.com/robin1409/checkerboard-lp) already proved the sharp coefficient for the four-direction LP. [Alswek123](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/main/followup/checkerboard/results.md) reports the stronger integer upper bound for every size except 5 and a [lower coefficient of 1.148101801](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/main/followup/mono/angle160). Read the PDF as alternative arguments for review. The previous draft missed these sources.

## Verification

Run the following command with Python 3 and assertions enabled. Keep both Python files in the same folder. No third-party modules or network access are required.

```sh
python3 check.py
```

- The main script checks the numerical inequalities, small boards, continued fractions, and arithmetic of the lower bound. It uses fractions and closed rational intervals. The last comparison checks the observed gap against an input table of reported results.
- The script imports extra.py to check six rational covers on whole triangles and to sum their weights on the corresponding boards. It prints each n and the floor of 1000 n (2s − W′). The expected margins are 171, 222, 87, 235, 343 and 74.
- The PDF supplies the mathematical arguments. The program does not reprove the source theorems, establish the exact board data, or validate the analytic steps of the proof.
- To rebuild the note with a TeX installation, run `pdflatex bounds.tex` twice.

## Dependencies and status

The upper argument relies on Theorem 1 of [Prellberg's checkerboard preprint](https://arxiv.org/abs/2605.09215v2). The lower argument relies on Theorem 2 and Lemma 5 of [Prellberg's wavefront preprint](https://arxiv.org/abs/2612.12629v1). See the last page for full references.

This computer-assisted draft was prepared with OpenAI Codex. It awaits independent review. There is no claim of priority. The separate 25 by 25 search is not needed to verify either bound.
