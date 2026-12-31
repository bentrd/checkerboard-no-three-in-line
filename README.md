# No three in line on a checkerboard

**On a 25 × 25 board, the maximum is 38 points on either color.** This repository contains a [four-page computer-assisted proof draft](m25/output/pdf/M25.pdf), the [search records](m25/results.txt) and [code to reproduce the result](m25/README.md).

Choose square centers of one checkerboard color. Every straight line, at any slope, may contain at most two chosen points. In coordinates from 0 to $n-1$, the color is the parity of $x+y$.

![Two 25 by 25 boards with 38 points each, on even and odd sites respectively](boards.svg)

The [coordinate check](m25/verify.py) tests all 8,436 triples on each board. To rule out 39, integer weights on rows, columns and diagonals restrict how many points can lie on each diagonal. After symmetry and additional inequalities, 15 cases remain on the even color and 18 on the odd color. Exhaustive search finds no placement in any of them.

## Reproduce the result

Use Python 3.10 or later and a C17 compiler on a 64-bit system. Run these commands from the repository root with assertions enabled.

```sh
(cd m25 && python3 -B replay.py)
(cd m25 && python3 -B replay.py --full --jobs 4)
```

The first command audits the inputs, case coverage and recorded results, then replays three small search trees. **The second command is the full replay** of all 159 recorded jobs. The [simpler alternative](m25/README.md#simpler-unsplit-replay) runs all 33 cases without splitting the two largest ones.

## How close can we get on every square?

Let $D(n)$ be the larger of the two color maxima. Let $\alpha = 1.57682339687380845\ldots$ be the middle root of $401x^3-1744x^2+2240x-768$.

**Open question.** Does $D(n) \geq \lfloor\alpha n\rfloor-1$ hold for every $n\geq 6$?

The [collection of placements](constructions/lifted/README.md) reaches this target on at least one color for every side from 6 through 27. The last row below gives achieved sizes. Where the maximum is unknown, a larger placement could exist.

| Side | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Target | 38 | 39 | 41 | 43 | 44 | 46 | 47 | 49 | 51 |
| Achieved | 38 | 40 | 41 | 42 | 44 | 45 | 48 | 48 | 50 |

**Can 43 points fit on a 28 × 28 board?** A [42-point placement](constructions/boards/28even.json) exists. The following restrictions narrow the remaining search.

- The [27 × 28 exclusion](constructions/rectangle/guided/README.md) forces every 43-point placement to touch all four edges.
- If exactly two edges each contain a single point, the [boundary calculation](constructions/layers28/README.md) forces the next two parallel lines inside each of the four edges to contain two points apiece.
- Of 74,047 candidate pairs of diagonal count lists, 54,731 remain after the [moving diamond tests](constructions/windows28/README.md) and [31 additional exclusions](constructions/centroid28/README.md). A surviving pair need not correspond to a placement.

## Explore the boards and rectangles

[Download the repository](https://github.com/bentrd/checkerboard-no-three-in-line/archive/refs/heads/main.zip), extract it and open `constructions/lifted/viewer.html` in a browser. The offline viewer checks 334 placements across both colors for sides 6 through 172 and exports coordinates as CSV.

To print a 28 × 28 example, generate a rectangular placement and check the finite square bounds, run

```sh
python3 -B constructions/construct.py 28 --color 0 --points --direct
python3 -B constructions/construct.py 27 28 --direct
python3 -B constructions/lifted/coverage.py
(cd bounds && python3 -B check.py)
```

For sufficiently large $M\times N$ boards with $N\geq 3.43M$, [Filling every column](constructions/templates/full.pdf) gives the exact maximum $2M$ on either color. For any fixed $0<\varepsilon<1$, the construction can keep any legal starting set of at most $(1-\varepsilon)\sqrt{N}$ points.

The [research guide](constructions/README.md) covers further square and rectangular bounds, prescribed points, symmetry and computational checks. The [earlier bounds draft](bounds/README.md) details how those estimates relate to prior work.

## Sources and status

These are research drafts developed with OpenAI Codex for independent review. No priority claim is made. The 25 × 25 search adapts [Robin Löbbecke’s 24 × 24 proof](https://doi.org/10.5281/zenodo.25693897) and draws on [Thomas Prellberg’s line-cover method](https://arxiv.org/abs/2605.09215). See the [proof credits and license](m25/README.md#attribution-and-scope), [coordinate sources](constructions/lifted/README.md) and [research bibliography](constructions/README.md#sources) for attribution and dependencies.
