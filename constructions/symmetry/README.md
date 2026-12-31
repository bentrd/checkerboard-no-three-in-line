# Selecting whole symmetry orbits

[Illustrated draft](orbits.pdf) · [LaTeX source](orbits.tex) · [Exact odd-square tables](odd/README.md)

The [proof](sweep.md) studies a probabilistic construction where all images of one point are tried together. The [counting argument](count.md) estimates how many different sets occur. The [rectangular application](rectangles.md) gives many sets of exactly the proposed short-side size at aspect ratios of at least 2.16. The proofs need independent review. There is no effective starting width.

The [two-level construction](strips/invariant.md) improves the full-symmetry all-direction bound to $0.910172n$ on either color for sufficiently large $n$. It replaces the uniform density and uses the same orbit theorem. The extra verification is standalone.

~~~sh
python3 -B symmetry/strips/check.py
~~~

The first page of the paper shows the unique fully symmetric 76-point maximum on the 55 by 55 board. The algorithm for the [finite calculation](odd/README.md) is exhaustive. Its conclusions require all eight symmetries and are independent of the probabilistic estimates.

Run the following checks from the project root, with assertions enabled.

~~~sh
python3 -B symmetry/check.py
python3 -B symmetry/odd/replay.py
~~~

The first uses rational arithmetic. The second requires GCC with libstdc++ and tests the integer search, all witnesses and the tables. The rational checks need the separate [area certificate](../rectangle/area/README.md) for their input inequalities. The 1.148115 square lower bound uses the earlier [angular enclosure](../postpone/README.md). If the upstream file m160.dat is available, pass it to the first command with --tiles to check the clock and density symmetries. This extra check does not repeat the angular integration.

Compile orbits.tex twice with XeLaTeX. The supplied PDF uses Public Sans and Source Serif 4, with fonts as in the [crop paper](../crops/README.md) and Latin Modern as the fallback.
