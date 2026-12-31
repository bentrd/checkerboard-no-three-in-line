# Modular triple determinants

[Research draft](determinants.pdf) · [TeX](determinants.tex) · [Arithmetic checks](determinants_check.py)

Suppose a construction on one color uses residues of $u=(x+y-e)/2$ and $v=(x-y-e)/2$ modulo $q\ge3$. It requires that every triple of **distinct residue pairs** have nonzero determinant modulo $q$. Multiple lifts of each pair are permitted. With capacity two along the four principal directions, any such construction of at least $\alpha n-3\sqrt n/4$ points must satisfy
$$
q\ \ge\ 45m/44-10\sqrt q/11
$$
for all sufficiently large $n$, where $m$ is the number of points. This requires $q\ge(1.61266029\ldots-o(1))n$. For a test in the original coordinates modulo $Q\ge3$, use $q=Q/\gcd(Q,2)$.

Section 15 gives a necessary condition on **every** no-three-in-line placement at the proposed target. For every integer $3\le q\le 1.61266n$, there are at least $\sqrt n/4-1$ vertex-disjoint triangles of positive area divisible by $q$, for sufficiently large $n$. The triangles may differ with $q$. For $q>0.53n$ in that range a positive multiple of $n$ such triangles is required.

Theorem 1 bounds the size of a set of residue pairs satisfying the determinant condition for all large composite moduli. Theorem 3 excludes simultaneous surjectivity of the four maps $u,v,u+v,u-v$ at **every** modulus from three onward, with an elementary proof.

## Reproduction and limits

Run XeLaTeX twice and run the following command using Python 3 with assertions enabled.

~~~sh
python3 -B determinants_check.py
~~~

The script uses the standard library only. It checks polynomial identities and rational margins for the prices, direction multiplicities through modulus 24, samples of the carry identity in prime squares and the four projection condition exhaustively through modulus 6. The price checks adapt the companion script in geometry/check_prices.py. These checks cover arithmetic and examples. The proof still requires the mathematical arguments in the paper, Voloch's conic theorem and the usual character sum estimates. Section 11 identifies the case of one fixed modulus, for which the finite obstruction itself requires neither of those external theorems.

This result does not rule out constructions that permit some determinants to vanish modulo the chosen modulus. The unrestricted checkerboard conjecture remains open.
