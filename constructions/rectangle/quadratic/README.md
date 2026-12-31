# Quadratic strip profiles

[Research draft](quadratic.pdf) · [LaTeX source](quadratic.tex)

The [counting argument](multiplicity.md) and [accompanying calculations](multiplicity.py) extend these profiles to lower bounds on the number of placements at exact sizes. See also the [illustrated note](../../postpone/signed/results.pdf), pages 8 and 9.

Let M be the width and N the height, with N ≥ M. For either checkerboard color and all sufficiently large widths, a legal set has size at least the smaller of 2M and the ceiling of C√(MN). Here C can be taken from any applicable row.

| Minimum N/M | C |
|---:|---:|
| 1 | 1.059 |
| 1.16 | 1.063 |
| 1.50 | 1.069 |
| 2 | 1.0744 |
| 3 | 1.078 |

The draft also gives at least ⌈1.577M⌉ for N ≥ 2.15M, at least ⌈1.5955M⌉ for N ≥ 2.20M and exactly 2M for N ≥ 3.43M. The width threshold is ineffective. The square conjecture remains open.

The proof uses [Prellberg’s ordered sweep theorem](https://arxiv.org/abs/2612.12629), with the prescribed line counts theorem for full columns. The optional improvement to C = 1.063 for all ratios uses the earlier angular enclosure for a square.

## Reproducing the numerical estimates

Use a standard Python 3 interpreter with assertions enabled in this directory.

```sh
python3 -B check.py
python3 -B ranges.py
```

All certification uses integer and rational arithmetic. Decimal columns are for display. See [the recorded output](output.txt). Each line in `data.txt` begins with the ratio and the target coefficient per unit width. Each line in `ranges.txt` begins with the two ratio endpoints and the target coefficient per square root of area. The remaining entries on either type of line split into two equal arrays for q and p, in order from the first strip to the last. Divide the integers by 100,000,000.

The first script reports the ratio, number of strips, mass coefficient, row bound, column bound, diagonal bound, relative earlier-pair bound and number of pivot intervals. At 3.43 the reported column mass exceeds two before the final normalization. The second script imports the risk enclosure from the first. It reports the ratio endpoints, number of strips, area coefficient, number of diagonal boxes, relative earlier-pair bound and number of pivot intervals.

The checks cover the continuum of pivot times and diagonal offsets, including every intermediate aspect ratio in the second script. They certify the deterministic estimates. The passage to integer sets uses the cited mathematical results.

Compile the source with XeLaTeX twice. It uses the project fonts when available in a local `fonts` directory and otherwise falls back to Latin Modern.
