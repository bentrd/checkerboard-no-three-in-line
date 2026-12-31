# The 25 × 25 checkerboard

**On either color the exact maximum is 38 points with no three collinear.** This is a computer-assisted proof draft. The problem concerns square centers of one checkerboard color, with every Euclidean slope forbidden for triples.

[Four-page proof](output/pdf/M25.pdf) · [Interactive boards](checkerboard.html) · [Search transcript](results.txt)

## Reproduce the result

Use Python 3.10+ and a C17 compiler on a 64-bit system. Run the following in the extracted directory, with Python and C assertions enabled. The proof checks need only the standard library and the compiler. Set the CC environment variable to choose a compiler.

```sh
python3 replay.py
python3 replay.py --full --jobs 4
```

The first command audits the two witnesses, every integer price inequality, both orientations of every diagonal, case coverage, the depth-six job boundaries and the results ledger. It runs two positive controls per program and three short search trees. It does **not** by itself prove the exclusion.

The second command regenerates and checks the search inputs, then replays all 159 recorded rows and requires the complete output to match. It may take tens of minutes depending on the machine. The default is one worker. The optional flag `--audit` recounts the remaining line capacities and independently checks the branching decision at every internal node. It is substantially slower. A killed or timed-out run has no mathematical meaning.

### Simpler unsplit replay

The two largest cases were also exhausted without splitting or the extra cost filter. For an alternative full proof with only one small C program, run `python3 replay.py --full --unsplit --jobs 4`. The 33 rows of `unsplit.txt` total 3,102,010,159 calls. The two records share the same 31 nonzero-ID runs, so their visit counts should not be added.

After checking `python3 audit_inputs.py`, the unsplit computation can also be replayed directly with a C compiler and a POSIX shell.

```sh
cc -std=c17 -O3 search.c -o search
./search 0 < input0.txt > even.txt && ./search 1 < input1.txt > odd.txt &&
  cat even.txt odd.txt | diff -u unsplit.txt -
```

## Why the reduction works

Each candidate set determines two lists of counts, one for each diagonal direction. Integer line weights restrict their possible values. The code counts all orientations before identifying the orbits under the eight board symmetries. The two lists specify the required occupancies of the diagonals. The selected points themselves can have any symmetry or none at all.

| Square color | Eligible sites | Ordered pairs | Up to symmetry | Eliminated by shifts | Exhaustive trees | Hits at 39 |
|---|---:|---:|---:|---:|---:|---:|
| Even | 313 | 316 | 42 | 27 | 15 | 0 |
| Odd | 312 | 324 | 43 | 25 | 18 | 0 |

For every survivor the search picks a required line and tries every possible first point on it in the current free-cell order. At each step, the chosen pair masks remove any third point on a Euclidean line. The programs check these masks for every triple of sites before searching. See pages 2 and 3 of the proof for the complete weight identity, soundness of the pruning rules and coverage of the branches.

## Files and conventions

* `verify.py` lists both 38-point constructions and checks 8,436 determinants for each. Coordinates range from −12 to 12, centered on the board. The bit 0 or 1 represents the parity of x + y. This file alone also proves the upper bound 39.
* `profiles.py` and `prepare.py` generate the symmetry representatives and translated prices. `audit_inputs.py` reconstructs the representatives from all signed orientations and checks each recorded exclusion and price substitution. `frontier.py` independently traverses the first six steps of the split cases with Python integers.
* `input0.txt` and `input1.txt` are ordered by zero-based case ID. Each row gives the ID, target, remaining budget, the x + y and x − y count strings in increasing signed order, 25 column prices, 25 row prices, then cell costs in increasing y and then x. A cost of −1 omits a cell. ID numbers refer to the symmetry classes before the translation test, so there are gaps.
* `control0.txt` and `control1.txt` contain feasible 38-point profiles. For a fast test the Python driver retains the construction and a deterministic set of extra candidate sites. It checks every triple of the configuration actually returned by each C program. None of these test restrictions are applied to a 39-point search.
* `search.c` handles the 31 cases with nonzero IDs. `fast.c` handles ID 0 of each color with an extra early cell-cost check. Both programs use the same branching logic. The original batched runs used AVX-512 for line scoring. The replay compiles the scalar branch to remove that machine dependency. GCC 14.2.0 on Linux x86-64 was used in the original computation.
* `results.txt` contains color, ID, target, budget, hit flag, and recursive visits. A split row also specifies its job, depth and number of arrivals. ID 0 on each color is split at depth six by visit index modulo 64. Every job starts from an empty board. The 3,012,722,255 recorded visits include repeated prefixes. Counts are for comparison during replay. The exhaustion relies on running the code.
* The supplementary folders `moments/`, `heuristic/` and `independent/` are separate checks. The independent C++ run excluded 65 of 85 cases on its own with a node cap. Its incomplete rows are not used in the main proof.
* `paper/` contains the typesetting source. To rebuild the PDF, run `python3 paper/build.py` with pdfLaTeX, ReportLab and pypdf installed. The board drawings are generated directly from the checked coordinates.

## Attribution and scope

The search adapts Robin Löbbecke's [24 × 24 proof](https://doi.org/10.5281/zenodo.25693897) and [C source](https://github.com/robin1409/checkerboard-no-three-in-line-24/blob/085a70c626767ec9fe864a7569e832097ec42f8b/search.c), under the [MIT license](M24-LICENSE). It builds on the line-cover approach of [Thomas Prellberg](https://arxiv.org/abs/2605.09215) and [Max Cohen](https://github.com/cohenmax95/checkerboard-no-three-in-line-n24). See also [Aujla, Prellberg and Sandhu](https://arxiv.org/abs/2609.12340).

OpenAI Codex developed the adaptation, ran the computation and prepared this document at the user's request. This is a research draft for review. No priority claim or peer review is implied.
