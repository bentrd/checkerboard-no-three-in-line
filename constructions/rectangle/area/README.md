# Lower bounds for rectangles

[Research draft](bound.pdf) · [Source](bound.tex) · [Numerical records](audit)

Let M ≤ N and fix either color. For all sufficiently large M the proposed area bound is the smaller of 2M and the ceiling of 1.051√(MN). The coefficient increases to 1.056 when N/M ≥ 1.18, and 1.058 when N/M ≥ 1.30. At N/M ≥ 2.16 the short-side target is met with at least ⌈1.5769M⌉. At N/M ≥ 3.44 all columns can be filled twice.

Use Python 3.10 or later, standard library only, with assertions enabled in this folder.

~~~sh
python3 -B verify.py
python3 -B area_check.py
~~~

Both programs use integers and fractions for every test. Decimal printing at the end of each calculation is for display. Each row of windows.txt gives a rational side ratio and the strip heights of q multiplied by 100,000,000. The last row is verified before reducing the mass to two. The risk test bounds the interior of every strip, with adaptive dyadic subdivision where convexity alone cannot be used. The piece count includes each undivided strip once.

Each row of area.txt gives the starting ratio, the desired coefficient, the parameter B, and the strip heights of f multiplied by 100,000,000. Each row covers all ratios through 3.44. The program verifies the raw profile once, then checks the adjusted diagonal loads and retained mass by recursive interval bounds. The final field is a lower bound for the mass factor before the last arbitrarily small reduction for strict slack. The comparison with the desired coefficient uses exact fractions.

The heights were found by numerical optimization and rounding. The verification is independent of the optimizer. The asymptotic argument is separate from the certificate arithmetic. The inputs are [Prellberg's ordinary sweep](https://arxiv.org/abs/2612.12629), [the quota theorem](../../quotas/quotas.pdf) for full columns, and the calculation of [earlier pairs](../rectangle.pdf). The extension of 1.056 to ratios below 1.18 uses the additional [angular construction](../../postpone/README.md). In particular the 1.051 result does not require that angular input.

Compile bound.tex twice with XeLaTeX. The PDF uses Source Serif 4 and Public Sans with [these font filenames](../../crops/README.md), falling back to Latin Modern.
