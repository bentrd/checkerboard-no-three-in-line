# Repeated trials on the checkerboard

Research drafts for independent review. There is no unrestricted improvement here. Every construction allows some collinear triples but forbids four collinear everywhere.

* [The probability argument](rounds.md) gives exact inclusion probabilities for weights of order $1/n$ even when the four basic line capacities have slack as small as $n^{-d}$ for fixed $d<1/3$. Thus the size loss from $\alpha n$ on the square is $O(n^{2/3+\epsilon})$ when testing any family of lines with at most $n^{o(1)}$ of them through each site.
* [Rectangles and ordered blocks](extensions.md) gives the analogous loss from $2M$ on the rectangles covered by the [threshold paper](../../rectangle/threshold/sharp.pdf), with $M\le N\le 2M$. For the square, combining the ordered form with an existing angular estimate yields polynomial error even for the height range through $n^{1/5}$.
* [Testing individual triples](triples.md) gives a bound of **four** on every common step divisor at size $\alpha n-O(n^{19/20})$. It excludes collinear triples entirely within every residue pair modulo every integer $\ge5$ on the same board. In all three notes the assertions concern sufficiently large sides, either prescribed color, and ordinary planar collinearity.
* [Tightening the common divisor](divisors.md) gives four further constructions including $1.55n$ with ordinary common divisor at most two and $1.57n$ with divisor at most three. It also excludes all triples containing a sufficiently close pair. The two larger cases have new integer angular checks in [tiles](tiles/). See the [complete commands](divisors.md#reproducing-the-checks).
* The [rational check](arithmetic.py) reproduces the [constants](arithmetic.txt) with Python 3 and the standard library. Run the command below. It does not check the analytic proof or replay the geometric inputs.

~~~sh
python3 -B arithmetic.py
~~~

## Verification order

In the probability argument, the key points are the deterministic pre-slot induction for the line factors, the correction for pairs on nearly saturated lines, the two arithmetic estimates for simultaneous effects, and the predictable-variation bound obtained from a counter in the proof of (9). Both branches of the Bernoulli trial use the same pre-slot budgets. At line saturation the omitted multipliers are updated before their statistics freeze. The block extension uses component budgets for each block, including future ones. In the individual triple extension a site killed by one long line may still have a positive multiplier omitting that line. Its bound must use the product estimate on the other lines directly.

Numerical inputs [3] and [5] are specified at the end of rounds.md. The first is needed even for the square result with only a subpolynomial number of tested directions, while the finer angular enclosure is used only for the ordered height results and the common step divisor application. The earlier finite-direction matching result of [5] already has a better exponent for **four fixed directions alone**. The estimates here include growing families and the global no-four constraint.
