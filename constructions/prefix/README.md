# Averaging prefixes of an ordered sweep

[Draft](prefix.pdf) · [TeX](prefix.tex) · [Verifier](check.py) · [Transcript](verified.txt)

This is a limit on the earlier-pair sufficient condition for a sweep. With site masses bounded by C/n, fixed C ≥ 1 and the other hypotheses in the draft, the asymptotic ratio of total mass to n must be below

* 1.359673 − 0.0512/C on either checkerboard color, with the four basic line capacities
* 1.86671 − 0.0797/C on the full grid, with row and column capacities.

The argument also applies to the [quota construction](../quotas/README.md), since breaking ties within a last batch adds at most a constant to the risk. There is no corresponding claim for the maximum size of a legal set.

The [shell argument](shells.md) gives a further proposed upper bound strictly below **1.35** on one color, independent of C, assuming the total spatial density is balanced among residues for every fixed modulus. The order and intermediate prefixes need not be balanced. The [arithmetic check](shells.py) uses the same dm5 input. Its [transcript](shells.txt) records the positive margin. The analytic reduction and dual inequality require separate review.

## Dependencies

[Alswek's proof for a single prefix](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/sweeps/proof.md) gives the ordinary bound 1.86671 − 0.078/C. We use its quadratic estimate and ordinary dual, including the [periodic reduction](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/sweeps/periodic.md). For one color the [average bound in Theorem 4](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/tree/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/barrier) gives 1.3597. We use its dm5 estimates with the stronger pointwise hypothesis and apply the prefix calculation in a rotated grid. The key change in this draft is to mix several prefixes with a density chosen to match the cubic inequality. No priority claim.

## Replay

Run the following from this folder using Python 3.10+ and curl. With a checkout of the pinned upstream revision, the command with check.py can use its followup/mono/barrier/geometry/dm5.dat directly.

~~~sh
base=https://raw.githubusercontent.com/Alswek123/no-three-in-line-ordered-sweeps/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup
curl -fsSL "$base/mono/barrier/geometry/dm5.dat" -o dm5.dat
python3 -B check.py dm5.dat
python3 -B shells.py dm5.dat
~~~

This checks the hash and normalization of the input, the stated integrals and height bound for this table, the two moments of the mixing law, and the final rational inequalities. Floats are used only for display. It uses the pointwise threshold and the ordinary dual as inputs.

To reproduce the upstream numerical checks as well, use the same base and dm5.dat. These commands require a C++20 compiler supporting signed 128-bit arithmetic. As with any downloaded code, inspect the files before running them.

~~~sh
for f in ceiling.py tight.py u32.dat verify_prefix.py
do
    curl -fsSL "$base/sweeps/$f" -o "$f"
done
python3 -B -S verify_prefix.py
for f in diamond chords
do
    curl -fsSL "$base/mono/barrier/geometry/$f.cpp" -o "$f.cpp"
    g++ -O3 -std=c++20 -pthread -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$f.cpp" -o "$f"
    "./$f" dm5.dat 2841300 2
done
~~~

The supplied draft records the successful numerical checks. The analytic input theorems remain subject to mathematical review. To rebuild the note run pdflatex prefix.tex twice.
