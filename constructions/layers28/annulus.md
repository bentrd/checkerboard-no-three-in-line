# An annulus and a joint bound on missing boundary sites

Let $S$ be a placement of $m\ge\lfloor\alpha n\rfloor-1$ sites on one color of a square of side $n\ge100$, with at most two sites on each row, column and diagonal of slope $\pm1$. Here $\alpha=1.57682339687\ldots$ is the middle root of $401x^3-1744x^2+2240x-768$. In particular these conclusions apply under the full no-three-in-line rule.

Write $B$ for the square center and $R=\|x-B\|_2/n$ for the normalized Euclidean radius of a site $x$. With the price parameters defined below, put
$$
 R_-=\frac{1-c}{\sqrt2}=0.3236\ldots,\qquad
 R_+=\frac{\sqrt{1+(\alpha-1)^2}}2=0.5772\ldots .
$$

**Claim.** All but $O(\sqrt n)$ sites lie in the open annulus $R_-<R<R_+$. For any fixed $\eta>0$, all but $O_\eta(1)$ sites have $R_- - \eta<R<R_++\eta$. In particular the disk $R\le1/5$ contains at most 36 sites. The constants are independent of $n$.

There is also a joint estimate. Write $I,O$ for the numbers with $R\le R_-$ and $R\ge R_+$, respectively. Let $V$ count unused slots of rows and columns whose distance from the center is at least $0.45n$, counting two slots per line. Put $D=\alpha n-m$ and $H(k)=\max(0,k(k-8))$. Then
$$
 0.239 V+\frac{0.065 H(I)+1.1679 H(O)}{8n}
 \le TD+\frac4{3n}<1.607 .
$$
In particular $V\le6$, $I\le4+\sqrt{16+198n}$ and $O\le4+\sqrt{16+11.01n}$. An isolated vacancy or an exceptional point need not be possible just because it passes this bound.

## Price input

We use the four-direction prices of Prellberg and Alswek123 in the notation of [Dyadic obstructions](../geometry/dyadic.pdf), Sections 4–6. The midpoint estimate is proved on page 2 of [Moments of a near-optimal placement](../geometry/moments.pdf). We recall the ingredients needed here. Let $p=1-\alpha/2$, $c=(1+p)/2-h$, $d=c+2h$, $j=1-2h-\ell$, $k=\ell-g$. The parameter intervals are
$$
\begin{gathered}
 0.21158<p<0.21159,\quad 0.06350<h<0.06351,\qquad 0.077<j<0.078,\\
 0.72490<g<0.72492,\quad 0.79554<\ell<0.79555,\qquad 0.070<k<0.071.
\end{gathered}
$$
In the price notation $T$ is the fee, with $0<T<0.79646$. Order the absolute coordinates of $2(x-B)/n$ as $a\ge b\ge0$. Use arguments
$$
 z=1-(a+b)/2,\quad w=1-(a-b)/2,\quad r=1-a,\quad s=1-b .
$$
The diagonal labels are $x_1+x_2+1-n$ and $x_1-x_2$. Their prices are $P(z),P(w)$ where each argument is one minus the absolute label divided by $n$. The axial prices are $Q(r),Q(s)$.

Every site has nonnegative excess $E=P(z)+P(w)+Q(r)+Q(s)-T$. Adding the excess over selected sites and the prices of all unused line slots costs at most $TD+4/(3n)$. This is less than $1.607$ since $D<2$. The quadratic $V_0(u)=((u-\ell)^2-k^2)/2$ satisfies $Q(u)\ge V_0(u)$ for $u\le\ell+k$ and $Q(u)\ge0$ everywhere. In particular $Q(u)>0.239$ on $[0,0.1]$, proving the axial charge.

## The inner disk

Introduce the function
$$
 G(y)=\begin{cases}
 0 & y\le0,\\
 y(y+j) &0\le y\le2h,\\
 2h(2h+j)+(4h+2j)(y-2h)& y\ge2h .
 \end{cases}
$$
By the identity in Section 5 of the dyadic proof, before clipping the diagonal prices and with $V_0$ in place of $Q$, the site excess equals $G(z-c)+G(d-w)$. Clipping only adds to the excess. We prove that throughout the inner disk
$$
 E\ \ge\ 0.065(z-c)\ \ge\ 0.065\sqrt2\,(R_--R).
$$
Indeed $R=\sqrt{a^2+b^2}/2$, so $y=z-c\ge 1-c-\sqrt2 R\ge0$. The function $G(y)-0.065y$ is nonnegative and increasing on $y\ge0$. If $s\le\ell+k$ this suffices.

Suppose $r\le\ell+k<s$. Then $0\le b<0.135$ and
$$
 y\ge 1-c-R_- - b/2 > 0.1335-b/2=:y_0.
$$
The possible loss $V_0(s)$ is at most $((0.20446-b)^2-0.070^2)/2$. Since $0<y_0\le0.1335$, the difference $y_0(y_0+j)-G(y_0)$ is at most $0.0007$. For $y_0>2h$ it equals $(y_0-2h)(y_0-2h+j)$. Thus it suffices to check
$$
 y_0(y_0+0.012)-0.0007-((0.20446-b)^2-0.070^2)/2>0.
$$
This quadratic is concave in $b$. The values at 0 and 0.135 both exceed 0.00027.

If $r>\ell+k$ then $a,b<0.135$ and $y>0.322$. The loss is at most $(1-\ell)^2<0.042$ for both axial prices combined. At $0.322$ we have $G(0.322)-0.065\cdot0.322>0.042$ by the linear formula. This proves the inner bound.

For $R\le1/5$ we have $w\ge z\ge1-\sqrt2/5>d$. On this part of the price curve $P(u)=P(1)-(1-u)^2$ with $P(1)>0.46$, as in [Counting points on concentric diamonds](../geometry/rings.pdf). Consequently
$$
 E\ge 2P(1)-2R^2-T>0.04354.
$$
Thirty-seven such sites would cost more than $1.607$.

## The outer region and the slot count

For $R\ge R_+$ the constraint $a\le1$ implies
$$
 a+b\ \ge\ 1+\sqrt{4R^2-1}\ \ge\ \alpha.
$$
Indeed for a given sum at least one, concentrating the sum as far as possible in one coordinate maximizes the sum of squares. A sum below one cannot reach this radius. Thus $z\le p$ and the signed diagonal price on $z$ is $(z-p)(2(\ell-p)-(z-p))$. Its negative part contributes to the site excess. We obtain
$$
 E\ge1.1679(p-z)\ge1.1679(R-R_+)
$$
by the derivative of $\sqrt{4R^2-1}/2$ for $R>1/2$. This and the inner inequality give the assertion for fixed $\eta>0$.

For the closed inner disk use the distances $z-c\ge0$ and for the closed outer region use $p-z\ge0$. In either case assign each site to a diagonal attaining its larger absolute label, breaking ties arbitrarily. In each half-open interval of distances of length $2/n$ there are at most eight such sites. In fact there are two diagonal families and two signs, with labels spaced by two on the chosen color, and at most two sites per label. Assign a zero label to one sign only. Thus the sum of the distances of $q$ sites is at least
$$
 \frac2n\sum_{i=0}^{q-1}\lfloor i/8\rfloor\ \ge\ \frac{H(q)}{8n}.
$$
Adding these two site charges and the separate prices of the unused axial slots proves the estimate.

The two radii are the extreme radii of zero excess for these continuous prices. At the inner contact take $a=b=1-c$. At the outer contact take $a=1$, $b=\alpha-1$. In both cases $G(z-c)=G(d-w)=0$ and there is no clipping loss or gain. In the first case $r=s=c$, in the second $r=0$, $s=2p$. These arguments are below $g$ and at least $h/2$ away from $p$, so $Q=V_0$. This last assertion concerns the prices only. It does not imply the existence of integer placements near either contact.
