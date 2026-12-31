# Filling the middle region with sublinear line counts

This note gives an integer construction for the middle part of the near-optimal checkerboard profile. It obeys the four principal direction constraints exactly. Other lines can contain triples, so it leaves the no-three-in-line lower bound open.

## Statement

Let $q=19^kt$ with $k\ge0$, $t\ge1$ and $\gcd(t,6)=1$. Set $P=19^k$, $m=(q-1)/2$. For any integer $L\ge6q$, consider an eastern region

$$
 (L+x,y),\qquad -m\le x\le m,\qquad
 |x|+|y|\le 2q-1,\qquad x+y\equiv1\pmod2,
$$

and its three quarter-turn images about the origin. One can choose a quarter-turn invariant set of $8q$ distinct sites in these regions satisfying the following conditions.

* Every horizontal, vertical or slope $\pm1$ line contains at most two sites. Each integer axial level in $\pm L+[-m,m]$ contains two. In each diagonal projection, every level in $\pm L+\{-(2q-1),-(2q-3),\ldots,2q-1\}$ contains two.
* Every straight line contains $O(tP^{0.076})$ sites. More generally, for every $R=19^\ell$ with $0\le \ell\le k$, any congruence $aX+bY\equiv c\pmod R$ in the actual site coordinates, with at least one of $a,b$ prime to 19, holds at $O(qR^{-0.924})$ sites.

The constants are absolute. For $q=19^k$ the bound on line size is $O(q^{0.076})$. Applied at the end of the note to a board of side $n$, the construction gives $4hn-O(\sqrt n)$ sites in the middle region, with line size $O(n^{0.538})$, for every sufficiently large $n$ on either color. Here $h=0.06350478436\ldots$ is the middle-region parameter. Allowing an $O(n/\log n)$ deficit gives line size $O(n^{0.076})$ even for all large sides.

## From a permutation to four arms

Call a permutation $\sigma$ of $0,\ldots,q-1$ admissible if the following two lists have no repetitions in the indicated spaces.

$$
 i+\sigma(i)-q+1\in[-m,m],\qquad \sigma(i)-i\bmod q\in\mathbb Z/q\mathbb Z .
$$

For each $i$ write $j=\sigma(i)$. Use the following two points in the eastern arm.

$$
 (L+x,y),\qquad x=i+j-q+1,\qquad y=j-i\pm q .
$$

The two values of $x+y$ are $2j+1$ and $2j-2q+1$. The two values of $x-y$ are $2i+1$ and $2i-2q+1$. Each list therefore runs exactly once through the odd integers from $-(2q-1)$ to $2q-1$. This proves the parity and region conditions since $\max(|x+y|,|x-y|)=|x|+|y|$.

The $x$ values fill each allowed column twice. All $2q$ values of $y$ are distinct, by first reducing modulo $q$ and then distinguishing the signs. The four rotations give disjoint arms because $L-m>2q-1$. In the first coordinate, the eastern and western projections are disjoint and avoid the central interval containing the northern and southern projections. Each of the latter two projections has no repetition within its own arm. The second coordinate follows by rotation. In either diagonal projection, each of the two indicated blocks receives one copy from each of two arms, as the quarter turn interchanges the diagonal coordinates up to sign. This proves the principal direction assertions. The whole set lies on color $L+1\bmod2$.

## Building an admissible permutation from digits

Take $p$ equal to 13 or 19 and put $P=p^k$, $q=Pt$. For each of the $k$ base-$p$ digits of $i$, starting with the least significant digit, apply an admissible permutation of size $p$ to obtain the corresponding digit of $j$. The choice may depend arbitrarily on the earlier input digits. At the end map the remaining input $u=\lfloor i/P\rfloor$ to the high part of $j$ by

$$
 \tau(u)=(-2u-1)\bmod t,\qquad 0\le \tau(u)<t.
$$

This high-part map is a permutation because $t$ is odd. Its differences are $-3u-1\bmod t$, distinct by hypothesis. Its centered sums $u+\tau(u)-t+1$ are $-u$ for $u\le (t-1)/2$ and $t-u$ otherwise. Thus it too is admissible, including when $t=1$.

The resulting map is a permutation by successive decoding. For the centered sums, use

$$
 q-1=(p-1)\sum_{r=0}^{k-1}p^r+(t-1)P .
$$

The sum $i+j-q+1$ is therefore the expansion in centered sum digits of the low parts and the high part. Its absolute value is at most $(q-1)/2$. Its residue modulo $p$ recovers the first input digit, then subtracting the first digit contribution and dividing by $p$ recovers the next, and so on. The same decoding works for $j-i\bmod q$ by subtracting each actual signed difference before dividing. This proves admissibility at size $q$.

## A finite distribution at one digit

In each table, a row is an integer weight followed by a permutation in order of its inputs. Choose a row with probability proportional to the weight. The file [verify.py](verify.py) checks admissibility of every row. It counts intersections of the permutation graph with every affine line over the prime field. Vertical lines have one hit. For each slope, the code adds the row weight to the bin indexed by $j-ai\bmod p$ for each pair $(i,j)$, testing all intercepts at once.

| Table | Rows | Total weight | Maximum weighted hits | Mean bound $\mu$ |
|---|---:|---:|---:|---:|
| [base13.txt](base13.txt) | 4 | 4 | 9 | $9/4$ |
| [base19.txt](base19.txt) | 108 | 32,028 | 40,016 | $5/4$ |

The first table gives the original base-13 trial. The base-19 table was found by enumerating admissible permutations, grouping them under transposition and simultaneous reversal of both coordinates, and optimizing a distribution against the finite line constraints. Only the displayed tables and their direct checks are used. In particular $40016/32028=10004/8007<5/4$.

## Simultaneous control of line intersections

Choose the local permutations independently at every node of the rooted $p$-ary tree of input digit prefixes, using one of these two distributions. Fix integers $a,b,c$ with $p\nmid a$ or $p\nmid b$. Write $Z_r$ for the number of input prefixes of length $r$ whose corresponding low parts $(i_r,j_r)$ satisfy

$$
 a i_r+b j_r\equiv c\pmod {p^r}.
$$

In particular $Z_0=1$. At an active prefix, the next pair of digits $(u,v)$ must satisfy

$$
 a u+b v\equiv (c-a i_r-b j_r)/p^r\pmod p.
$$

This is an affine line over the field. Thus, conditional on choices at depths strictly less than $r$, the active nodes produce independent child counts $Y$ in $[0,p]$, each with mean at most $\mu$. For $0\le s\le1/p$, use $e^z\le1+z+z^2$ for $0\le z\le1$ and $Y^2\le pY$. With $\mathcal F_r$ the revealed history,

$$
 \mathbb E[e^{s Z_{r+1}}\mid\mathcal F_r]
 \le \exp\big(\mu s(1+ps)Z_r\big).
$$

Set $\eta=\min(1/(2p),(\mu-1)/(4p))$. For a fixed depth $\ell\ge1$ start with $s_0=\eta\mu^{-\ell}$ and iterate $s_{j+1}=\mu s_j(1+p s_j)$. Inductively $s_j\le 2\eta\mu^{j-\ell}$ for $j\le\ell$. Indeed using that bound for the preceding indices gives

$$
 s_j=\eta\mu^{j-\ell}\prod_{i<j}(1+ps_i)
 \le \eta\mu^{j-\ell}\exp(2p\eta/(\mu-1))
 <2\eta\mu^{j-\ell}.
$$

All parameters are at most $1/p$. Applying the conditional bound backwards gives $\mathbb E\exp(\eta Z_\ell/\mu^\ell)\le e^{2\eta}$. For $R=p^\ell$, Markov's inequality yields

$$
 \Pr\big[Z_\ell>(6/\eta)\mu^\ell\log R\big]\le e^{2\eta}R^{-6}.
$$

There are at most $R^3$ coefficient triples modulo $R$. Taking a union bound even over all depths costs at most $e^{2\eta}/(p^3-1)<1$. Consequently one choice of the infinite tree works for every depth and every admissible coefficient triple simultaneously.

Each active prefix at depth $\ell\le k$ accounts for $q/R$ graph points. The resulting bound is $O((q/R)\mu^\ell\log R)$ for $R>1$. The eight branches of the arm construction are affine images of the graph by integer matrices of determinant 2. All are invertible modulo $p$, so pulling an equation back through a branch preserves the hypothesis on its normal. Summing over the branches costs at most a factor of eight.

For $p=19$, the strict inequality $(5/4)^{250}<19^{19}$ gives $\log_{19}\mu<0.076$, absorbing the logarithm into $O(R^{0.076})$. This gives the stated modular bound, trivially also at $R=1$. Any Euclidean line through at least two lattice sites has a primitive integer normal and integer constant. Reduce its equation modulo $P$ to obtain the asserted ordinary line bound. The same proof for $p=13$ uses $(9/4)^{1000}<13^{317}$ and gives $O(tP^{0.317})$.

### A finite deterministic version

For any given $k$, the permutations can also be chosen deterministically in time polynomial in $P$. For $1\le\ell\le k$ use the rational cutoff $(6/\eta)\mu^\ell\ell\lceil\log_2 p\rceil$, which dominates the preceding cutoff. The expected number of failed modular tests is below one. Fix the node permutations one at a time, always minimizing this conditional expectation over the available rows.

To evaluate a test, recursively form the probability generating polynomial of its number of active leaves. A failing prefix gives $1$ and an active leaf gives $z$. At each active internal node, for each possible local permutation multiply the child polynomials with the resulting digit pairs, then average the products over the available distribution, using only the fixed row at an assigned node. The unresolved subtrees are independent. Sum the coefficients above the cutoff to get the failure probability.

For each test, storing results with both input and output prefixes specified uses at most $\sum_{r\le\ell}p^{2r}$ states. Polynomial degrees are at most $P$. Denominators divide the total weight raised to the number of unresolved nodes in the corresponding subtree, so bit lengths are polynomial as well. The minimum cannot exceed the previous conditional average. In the completed assignment the integer failure count is therefore zero.

## Placing the arms in every large square

For completeness let $z\in(0.57609,0.57610)$ solve $z^3+12z^2+24z-18=0$ and use the standard middle-region parameters

$$
 A=1-\frac{411-252z-34z^2}{1203}=\alpha/2,\qquad
 h=\frac{342-438z-40z^2}{1203}.
$$

Take $P$ to be the largest power of 19 at most $\sqrt n$. Choose $t$ to be the largest positive integer coprime to 6 at most $(hn/2-5)/P$. This exists for large $n$. Consecutive positive integers coprime to 6 differ by at most four, so

$$
 hn/2-5-4P<q=Pt\le hn/2-5,\qquad
 P>\sqrt n/19,\qquad t=O(\sqrt n).
$$

Choose $L$ nearest to $An/2$ with $L+1$ of the desired parity. Translate the origin to $(c,c)$ with $c=\lfloor(n-1)/2\rfloor$. We have $L\ge6q$ since $A/2>3h$. All sites fit because $A/2+h/4<1/2$ and $h<1/2$.

For board coordinates $(r,s)$ write $X=(2r+1-n)/n$, $Y=(2s+1-n)/n$, $U=(X+Y)/2$ and $V=(X-Y)/2$. Each point has

$$
 A/2-h\le |U|,|V|\le A/2+h,
 \qquad |X|\ \text{or}\ |Y|\in[A-h/2,A+h/2].
$$

Indeed $|2c+1-n|\le1$ and $|L-An/2|\le1$. The diagonal magnitudes differ from $A/2$ by at most $(2q-1+2)/n$, and the long axial magnitude differs from $A$ by at most $(q-1+3)/n$. The deliberate five-unit margin suffices even for an even board.

This gives $8q=4hn-O(\sqrt n)$ sites with line size $O(tP^{0.076})=O(n^{0.538})$. Along the sequence $q=19^k$, $n=\lceil 2(q+5)/h\rceil$, the cardinality deficit is $O(1)$ and the line bound becomes $O(n^{0.076})$.

### Varying the cardinality deficit

More generally take $P$ to be the largest power of 19 at most $D$, where $D\to\infty$ and $D=o(n)$. With the same rounding rule this gives

$$
 8q=4hn-O(D),\qquad \text{maximum line size}
 =O\big(nD^{\beta-1}\log D\big),\qquad \beta=\log_{19}(5/4)<0.076 .
$$

Indeed $P>D/19$, $t=O(n/D)$, and the original bound before absorbing the logarithm is $O(tP^\beta\log P)$. Two consequences hold for every sufficiently large side.

* With $D=n^{0.52}$, both the deficit and the maximum line size are $O(n^{0.52})$, since $0.48+0.52(0.076)<0.52$.
* With $D=n/\log n$, the deficit is $O(n/\log n)$ and the maximum line size is $O(n^\beta(\log n)^{2-\beta})=O(n^{0.076})$.

Run `python3 -B verify.py` in this directory to check the two local distributions, the exponent comparisons and several composed examples. The code uses only the Python standard library. The examples test the principal projections. The simultaneous bounds on the other lines follow from the argument above.
