# Extending a random part of a geometric pattern

This draft builds on [the modular parabola argument](anchors.md). We use its notation and numbered inequalities. Here the hypothesis on the starting pattern involves only integer differences and collinearities. The main change in the proof is a separate treatment for pairs of sites with many common influences.

## Statement

Fix $0<\kappa\le 1$ and an integer $r\ge1$. Let $S$ be any legal set on the chosen color, with $|S|\ge\kappa n$. Suppose each nonzero displacement occurs at most $r$ times as an **ordered** difference of elements of $S$. Take any ordered weights $x$ satisfying the transfer theorem's assumptions, with $C\le100$ and $\sigma=10^{-11}$. Put
$$
 \theta=10^{-400}(\kappa/r)^{10}.
$$
Independently keep each point of $S$ with probability $\theta$, giving $A$. With probability tending to one, uniformly in the data, $A$ has at least $\kappa\theta n/2$ points and can be extended by a set $T$ on the original support outside $S$ with
$$
 |T|\ge\sum_i x_i-\kappa\theta n/10,\qquad A\cup T\ \text{legal}.
$$
In particular, conditional on the same angular enclosure, a legal placement of size at least $1.1481156193151\,n$ can be required to agree with **any** such pattern on a fixed positive fraction of its sites, for all sufficiently large $n$. The choices of extension may differ between patterns. No starting size is effective here. A Sidon set, in the sense of distinct nonzero ordered differences, must still satisfy the no-three-in-line condition to be used as $S$.

## Geometry

Use the constants
$$
 \eta=10^{-13},\quad \delta=10^{-17},\quad \tau=10^{-60},
 \quad H_0=10^{70},\quad \xi=10^{-20},\quad d=3\sqrt\theta .
$$
The three board sums for $B,E,B^2$ in the companion proof hold with right sides multiplied by $2r$, as $|S|\le2n$ and each displacement contributes at most $r$ times. Remove $S$ from the ordinary support, and apply the same two thresholds for $B,E$. The lost mass is at most $2C+2400Cr\theta^{3/2}n<\kappa\theta n/100$ for large $n$. Below we remove another $o(n)$ mass from the ordinary support only.

In (1) the bound for $|U_a|$ with $a\in S$ becomes $O(n^{3/2})$. Indeed $B_a=O(\sqrt n)$ by counting directions through height $\sqrt n$ with at most one partner each, then counting all remaining partners at cost at most $1/\sqrt n$ each. The bounds for the sum of these sizes, the individual sizes for ordinary sites, and the intersections with lines are unchanged. The proof of (2) also works, since $3/2-2/3=5/6$. Consequently the exceptional-pair deletion preceding the random thinning still applies.

We replace the final bound of (1). For $z$ an ordinary site or a template site, and $w$ a distinct ordinary site, consider
$$
 L(z,w)=|(U_z\cap U_w)\setminus L_{zw}|.
$$
The rays from $w$ of height at most $n^{1-4\delta}$ contribute at most $n^{1-2\delta+o(1)}$, by the line intersection estimate and the sum of $n/h$ over the relevant rays. On all remaining rays the common site belongs to
$$
 \mu S+(1-\mu)w
$$
for a nonzero rational $\mu\ne1$ with numerator and denominator at most $n^{4\delta}$ in absolute value. There are $O(n^{8\delta})$ choices.

First fix $z\in S$. For each $\mu$, two distinct translates indexed by $w$ meet in at most $r$ points. At most $O(n^{1/2+10\delta})$ of them meet $U_z$ in at least $m=n^{1-10\delta}$ sites. Indeed if there are $q$ such translates, restrict each intersection to $\lceil m\rceil$ elements. Cauchy–Schwarz gives
$$
 q^2\lceil m\rceil^2\le |U_z|(q\lceil m\rceil+r q^2).
$$
Deleting every such $w$ over all $z\in S$ and $\mu$ costs $o(n)$ mass. This leaves $L(z,w)\le n^{1-\delta}$ for all template-ordinary pairs at large $n$.

For two ordinary sites use the low-height estimate at both ends. The high rays involve intersections of
$$
 \lambda S+(1-\lambda)z,\qquad \mu S+(1-\mu)w .
$$
If $L(z,w)>n^{1-\delta}$, some pair of scales yields at least $n^{1-18\delta}$ common points. Equal scales cannot do this because their translates differ. For each pair of distinct scales, let $N(t)=|\lambda S\cap(\mu S+t)|$. Then $\sum_t N(t)^2=O_r(n^2)$ by counting equal displacements in the two scaled sets, including the zero displacement separately. Thus there are $O_r(n^{36\delta})$ relevant translations. Each gives a homothety
$$
 w=f(z)=\frac{(1-\lambda)z+t}{1-\mu}
$$
of ratio neither zero nor one. With inverses included there are at most $D=n^{60\delta}$ such maps at large $n$. Join all distinct ordinary sites so related by an undirected edge. Call this graph $G$. Its maximum degree is at most $D$, and all ordinary pairs outside $G$ have $L(z,w)\le n^{1-\delta}$.

For each center of these maps remove ordinary sites lying on lines through it with primitive direction height at most $n^{100\delta}$, including the center itself if present. This costs $O(D n^{1+200\delta}/n)=o(n)$ mass. For every remaining ordinary pivot $v$ all lines through $v$ containing the endpoints of an edge of $G$ belong to a list of at most $D$ lines of height greater than $n^{100\delta}$. Indeed each such line passes through the corresponding center. Denote by $F_v$ the ordinary sites on this list. Thus $|F_v|\le2Dn^{1-100\delta}$. Retain the graph and bounds under further restriction.

## Random template points

Use the companion weights $y$ and estimates (3) and (4). In the total-mass estimate the maximum sensitivity becomes $n^{1/2+d+o(1)}$, still sufficient with the same sum of sensitivities. The line estimate and the high-direction risk estimate use only the unchanged line intersection and (2). The binomial estimate gives the stated size of $A$.

In (5) obtain the stronger bound $P_v\le(\tau/10)\log n$. For the heights above $n^\xi$ the geometric input in the sensitivity argument now gives $O(n^{d-\delta}+n^{d-\xi})$, still a power saving after multiplication by the sum of sensitivities. The expectation bound is $4C\theta^{1/4}\log n$. On the smaller heights use the exponential moment at $1000/\tau$ and threshold $(\tau/20)\log n$. This works since $400\cdot1000/\tau<H_0$ and $4C\theta^{1/4}\le10^{-97}$. Fix any successful realization.

## Changes to the sweep

Run the same process with
$$
 b=n^{-\delta/4},\quad e=n^{-\delta/100},\quad\beta=n^{-\eta}.
$$
For each ordinary pivot $v$ stop also if
$$
 A_v^*=\sum_{i<v,\ L_{vi}\ \text{long and anchored}}p_i>\tau\log n .
$$
For a pair in $G$, modify the stopping test for $Q_{vw}$ by omitting trials for which **both** joining lines are long and anchored. All other tests remain in force. Thus through the stopping step the unmodified common sum for any pair in $G$ is at most $b+2\beta+\tau\log n$, since omitted trials are charged to $A_v^*$. The line identities and bounds (6) are unchanged.

For products whose distinct sites form an independent set in $G$, use (7) as stated, for any number of factors. For a fixed number $s$ of distinct sites with no independence assumption we have the weaker estimate
$$
 \mathbb E M\le O_s(1)n^{10s^2\tau}.
$$
Indeed in the proof of (7) each pair costs at most four times the additional common sum in the exponent. The line costs for fixed $s$ are absorbed into the constant. This argument makes no independence assumption on the random variables themselves.

For the line test use $k=\lceil n^{\delta/20}\rceil$. Retain a factor only if its site is distinct from and nonadjacent to all previously retained sites. Each discarded factor costs at most $2\beta$ pointwise. At each subsequent position there are at most $k(1+D)$ index choices for such a factor. Thus the same moment estimate holds with $2k\beta$ replaced by $2k(1+D)\beta$. We have $kb+k(1+D)\beta=o(e)$ and $ke\to\infty$ as required.

## Fixed moments

For the modified common tests, the terminal estimates (8), and the additional terminal estimate
$$
 \sum_{i\in F_v}p_i\le b
$$
use the fixed integer $k=\lceil100/\delta\rceil$. For the common tests use the calculation (9) on the restricted sum over trials still included in that test, replacing the indicator of each $U$ by the actual short-or-anchored indicator. The bound for this sum is $n^{1-\delta+o(1)}$. This follows directly outside $G$. On an edge of $G$, in expanding the product of indicators the term with both joining lines long and anchored is absent. Use the actual indicators of short or anchored lines before applying the $U$ bounds. When both indicators contribute, at least one of the two lines is short. The finitely many short lines each meet the opposite $U$ off $L_{vw}$ in $n^{1/2+o(1)}$ sites. All other terms in the expansion are bounded as before.

Retain first occurrences in the moment expansion without any graph restriction, using the weaker product estimate with $s\le3k$. Hence there is a single overall extra factor at most $n^{90k^2\tau}$, besides constants. As in the companion proof, the successive deterministic charge for each term is at most
$$
 O_k(\beta+n^{-\delta+d+o(1)})\le n^{-3\delta/4}.
$$
For the $F_v$ test use the simpler bound $k\beta+|F_v|n^{-1+d}$, also sufficient. Markov at $b$ bounds the failure probability per test by $O_k(1)n^{90k^2\tau-k\delta/2}=O(n^{-40})$. In addition, except with probability $O(n^{-40})$, every vertex of $G$ has at most $k$ successful neighbors. For any specified $k$ neighbors the probability of joint success is at most $\beta^k$ by sequential conditioning, so a union bound costs at most $n^2(D\beta)^k$.

## Separated products

Apply the companion argument for individual costs with $H=\log^{12}n$ and $J=\log^4n$. The low heights have the same estimates. For $A_v^*$ the heights through $H$ contribute at most $2P_v+o(1)\le(\tau/5)\log n+o(1)$. Higher terms in that test are just the anchored singletons, with deterministic comparison sum at most $(\tau/10)\log n$.

Work off the terminal failures just bounded. In the high part of $I_v$ discard all internal pairs $Y_jp_i$ with $ij$ an edge of $G$. Both endpoints lie in $F_v$, and at most two successful witnesses are possible per trial. This discard costs at most $2b$. In both individual tests take $\ell=\lceil K_1\log n\rceil$ terms successively as before, now also excluding endpoints adjacent in $G$ to a previously used endpoint. After any number of choices the additional cost of excluding such trials is at most $4\ell D\beta$. The additional forbidden **successful** witnesses number at most $2\ell k$, so their total cost is $O(\ell k(1/H+e))$ by (6). Both losses tend to zero. The low-height separation cost still tends to zero by (8).

Every retained tuple has distinct endpoints independent in $G$, so the strong (7) applies with $\ell^2(b+1/J+e)=o(1)$. For the $I_v$ test use the original comparison $(1-47\eta)/(1-18\eta)$. For $A_v^*$ a violation leaves at least $(\tau/2)\log n$ available at each stage of choosing the tuple. The comparison ratio is then at most $1/5$. Choosing $K_1$ sufficiently large and taking the same union bound gives stopping probability $O(n^{-6})$. Finally the frozen-martingale expectation argument gives an extension of size at least $\sum y_i-o(n)$, as claimed. This conclusion holds for every successful outcome of the independent thinning and compensation estimates.
