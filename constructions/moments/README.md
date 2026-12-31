# What local tests can certify

[Research draft](local.pdf) and [XeLaTeX source](local.tex). This folder studies necessary conditions on inclusion probabilities for sites and pairs of sites. All finite data below are rational. No feasible 43-point placement on side 28 is asserted.

## Verification

Run the following command from the project root using Python 3.10+ and GCC with C++17.

~~~sh
python3 -B moments/replay.py
~~~

For just the two matrix calculations run `python3 -B moments/verify.py`. This uses the standard library. Keep assertions enabled. The full command also compiles joint.cpp in a temporary directory, generates the exact side-28 instances with joint.py and runs every integer flow test.

| Side | Parity | Size | Sites | Lines with at least three sites | Tests beyond matrix positivity, cardinality, site bounds and products of site and line slacks |
|---:|---|---:|---:|---:|---|
| 25 | Odd | 39 | 312 | 4,086 | A probability law on every line |
| 28 | Even | 43 | 392 | 6,517 | All products of two line slacks, laws on sets of four sites and on any line with one additional site |

The side-25 table fails a product of two line slacks, also checked exactly. The true maximum of 38 follows from the [separate exhaustive proof](../boards/M25-proof.zip). This gives a concrete case in which passing all the weaker tests with the same table is insufficient. On side 28 the verifier checks 465,103 nontrivial products of distinct line slacks and all 2,529,610 choices of a line with at least three sites and a site outside it. A reflection transfers the side-28 conclusions to odd parity.

The same table passes all the indicated tests while giving positive probability to the event that the diagonal x+y=26 is empty. Page 14 shows by a direct integer calculation that the diagonal is compulsory for every legal 43-point placement on the even color. This proves that the table itself has no global realization. It does not show that every feasible table fails to extend.

The files pair.xz and side25.xz are compressed text. The first line contains side, size and denominator. Each later line gives one entry of the symmetric integer matrix before the exact row correction described in the paper. We found the starting values by numerical optimization, alternating projections onto linear constraints, and correcting small eigenvalues. The proof uses the supplied integers alone. For the flow computation twice the common denominator is below 2×10^15, each nonnegative capacity is at most that value and the total demand is at most twice that value. The search uses signed 64-bit arithmetic. Matrix operations and the positivity proof use Python integers.

## Asymptotic results

The two theorems use different tables. The linear hierarchy on page 5 permits tests of growing order. The semidefinite result on page 9 concerns moments of degree at most two. The proofs work for diffuse fractional mass on any subset of a square grid, including a rectangle padded with zeros. The specific applications use the fractional [square construction](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/checkerboard/wide/finite-rate.md) and [rectangular construction](../rectangle/threshold/sharp.pdf). Their hypotheses and the role of each input are in the draft.

All bounds in this folder are statements about relaxations. The strongest finite test proved here only requires consistency of the local laws on first and second moments. A global legal placement would have to satisfy much more.
