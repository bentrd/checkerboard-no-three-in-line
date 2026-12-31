# A shell bound for ordered sweeps on one color

Research draft for checking, 29 December 2026. This is a restriction on a sufficient condition for constructing sets. It gives no upper bound for arbitrary no-three-in-line sets.

## Result

Use the one-color hypotheses on page 1 of [Averaging prefixes](prefix.pdf). Thus the masses are between zero and $C/n$ for fixed $C\ge 1$, every row, column and diagonal of slope $\pm1$ has mass at most $2+o(1)$ and at each positive site the sum of mass products over unordered pairs of earlier sites collinear with the site is at most $(1+o(1))\log n$, uniformly. Write $M_n=n^{-1}\sum m_i$.

Rotate the checkerboard into an integer grid using $((i+j)/2,(i-j)/2)$ with a translation making both minima zero. Let $k$ be these integer coordinates and $p_k$ the corresponding centered, rotated position in the unit square after scaling by $1/n$. Translations by $O(1/n)$ in the scaled positions have no effect. Say that total mass is balanced if for every fixed modulus $d$, every nonzero frequency $\ell\in(\mathbb Z/d)^2$ and every continuous function $\psi$ on the square,
$$
  n^{-1}\sum_k m_k \psi(p_k)\exp(2\pi i\,\ell\cdot k/d)\ \longrightarrow\ 0.
$$

**Claim.** Under balance,
$$
                         \limsup M_n<1.35.
$$
This bound is independent of $C$. There is no balance requirement on the order or the mass of any proper prefix. In particular it applies when the masses are sampled from a bounded piecewise continuous spatial density on the prescribed color, even with arbitrary microscopic ordering.

A quantitative version follows from the same argument. Set $L=\lceil 10^7 C^3\rceil$. If $\limsup M_n\ge1.35$, there are some fixed $2\le d\le L^8$, nonzero frequency and continuous complex $\psi$ of supremum norm at most one for which the absolute value in the balance test has limsup greater than $L^{-32}$.

Two existing analytic inputs are used. The projection certificate is the same one as in Section 4 of [Averaging prefixes](prefix.pdf), including its spatial inequality. For arbitrary arrays the second input is the periodic reduction through (6) in Section 4 of [Alswek's note](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/sweeps/periodic.md). That note already reduces balanced sweeps to an effectively single-residue problem in its Section 6. We include the quantitative modification below. The new continuous estimate uses contractions of the board about each pivot and an exact cubic identity for multiple cuts.

## 1. The continuous test

Write $(x,y)$ for original centered coordinates and $p=((x+y)/2,(x-y)/2)$ for rotated coordinates. The board $D$ in $p$ has area $1/2$ and diameter one. Work with a bounded nonnegative density $\rho$ on $D$ of mass $M=1.35$, with marginals of $x,y,p_1,p_2$ each bounded by two. All masses and arclengths below are in the rotated plane.

For a density $f$ let $Rf(\theta,u)$ be its arclength integral at unit normal $e_\theta=(\cos\theta,\sin\theta)$ and signed offset $u$. Put
$$
 K[f](p)=\frac3{\pi^2}\int_0^\pi Rf(\theta,e_\theta\cdot p)^2\,d\theta.
$$
Suppose each location has a time, distributed without atoms under $\rho$. Write $\rho_{\le p}$ for the density through the time at $p$. We will contradict
$$
                  \int_D \rho(p)(K[\rho_{\le p}](p)-1)_+\,dp
                   \le 10^{-5}.                                      \tag{1}
$$
In the application only finitely many layers are needed. A location can be assigned a layer and layers can be ordered internally by first coordinate, which yields an atomless time and only decreases the through-layer costs. For the cubic identities one may always use such an ordering. On almost every line, pairs of points tied in the resulting order have measure zero. More generally the same holds for any atomless time by the identity $\int Rf Rg=\iint f(p)g(q)/|p-q|\,dp\,dq$, also valid with a bounded measurable factor in $(p,q)$ by polar coordinates.

### A bound from shells

For an interior pivot $p$ and each unoriented line through it let $r$ be the greater of the two distances from $p$ to the boundary of $D$ on that line. Define $J(p)=\int_0^\pi r^2\,d\theta$. The integral of the sum of squares of the two distances is $2|D|=1$. The integral of the smaller square equals the area of $D\cap(2p-D)$ by the same polar area formula. Thus
$$
         J(p)=1-\tfrac12(1-2|x|)(1-2|y|)\le1.                       \tag{2}
$$

For any $0\le f\le\rho$ of mass $a$,
$$
    \int_0^\pi r Rf(\theta,e_\theta\cdot p)\,d\theta
       \ \ge\ h(a),\qquad h(a)=-4\log(1-a/4).
$$
Indeed, the left side equals $\int r f(z)/|z-p|\,dz$. Write $\tau(z)$ for the least $t$ with $z\in p+t(D-p)$. The ratio in this integral is at least $1/\tau(z)$. The mass with $\tau>t$ is at most $4(1-t)$ for $0<t<1$, since the removed strips have total coordinate width $1-t$ in each original axis and both marginals are bounded by two. The smallest possible integral of $1/\tau$ is therefore bounded below by $4\int_{1-a/4}^1 dt/t$, by comparison of the upper tails. This method uses the same $r$ for every density. In particular, if $0\le f_j\le\rho$ have masses $a_j$ and $t_j\ge0$, Cauchy's inequality gives
$$
  \int_0^\pi\left(\sum_j t_j Rf_j(\theta,e_\theta\cdot p)\right)^2d\theta
              \ge \frac{(\sum_j t_j h(a_j))^2}{J(p)}.              \tag{3}
$$

### The projection input

Write $V=V_A+V_B$ with $V_A=A(x+y)+A(x-y)$ and $V_B=B(2x)+B(2y)$ using the even piecewise linear functions from dm5.dat. They are nonnegative. Put
$$
 Z=2.841300,\quad F_A=4\int_0^1 A,\quad F_B=4\int_0^1 B,\quad
 F=F_A+F_B=3625461/15500000,\quad G=2.669247 .
$$
By the marginal bounds $\int V_A\rho\le F_A$ and $\int V_B\rho\le F_B$. For any nonnegative bounded $g$ on $D$ and $\lambda>0$, the dm5 spatial and projection estimates give
$$
 \int (Rg)^3\,du\,d\theta
     \ge 24\lambda^2\int_D (Z-V)g\,dp-32\lambda^3G.                \tag{4}
$$
To see the normalization directly, use $v=2\lambda^2(1+t^2)q_s(W)$ with the four offset charts and $s=(1-t)/2$ on pages 14–15 of the [projection paper](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/mono/barrier/Barrier.pdf). Then $d\theta=|dt|/(1+t^2)$ and $du=dW/\sqrt{2(1+t^2)}$ at fixed angle. Hence $\int v Rg\ge8\lambda^2\int (Z-V)g$ by the pointwise test $P+V\ge Z$, and $\int v^{3/2}\le16\lambda^3G$. Use $z^3\ge3vz-2v^{3/2}$.

The data also give
$$
       V_A(p)\le A_*+\gamma(1/J(p)-1),
           \qquad A_*=0.180581,\quad \gamma=0.21 .                 \tag{5}
$$
Indeed $A\le A_*$. For $m=\max(|x+y|,|x-y|)=|x|+|y|$, one term is $A(m)$. It vanishes when $m\ge1/2$ and otherwise is at most $\gamma(1/2-m)/(1/2+m)$, checked interval by interval. Now $J\le1/2+m$ by (2).

### Three cuts and four weights

Cut the time order into four consecutive pieces with suffix masses $b_i$ at the three cuts and give the pieces increasing weights $r_j$:
$$
    b=(0.918,0.436,0.291),\qquad r=(1,1.066,1.157,1.273).
$$
Use indices beginning at one. Write $g$ for the weighted density, $a_i=M-b_i$, $s_i=r_i$, $t_i=r_{i+1}$, $\Delta_i=t_i-s_i$ and
$$
  M_k=M+\sum_i (t_i^k-s_i^k)b_i .
$$
Thus $\int g=M_1$. Denote the unweighted prefix density by $u_i$, the unweighted suffix by $v_i$ and the weighted suffix by $w_i$. In particular
$$
  w_i=t_i v_i+\sum_{j>i}\Delta_j v_j,\quad
  U_i=t_i b_i+\sum_{j>i}\Delta_j b_j,\quad
  H_i=t_i h(b_i)+\sum_{j>i}\Delta_j h(b_j).
$$

Integrating (1) with weights equal to the cube of the latest point's weight yields
$$
 \pi^2(M_3+r_4^3\,10^{-5})\ \ge\
 \int (Rg)^3+
 3\sum_i \left[(t_i^2-s_i^2)\int (Ru_i)^2 Rw_i
         +\Delta_i\int Ru_i (Rw_i)^2\right].                      \tag{6}
$$
Every integral on the right uses $du\,d\theta$. On almost every line, in the product of three copies of its mass distribution, each of the three slots is equally likely to be the latest. This cancels the factor three in $K$. For three weights $\alpha\le\beta\le\chi$, the difference between $\chi^3$ and $\alpha\beta\chi$ is
$$
      (\chi^2-\beta^2)\chi + (\beta-\alpha)\beta\chi.
$$
Telescope the first term over cuts having exactly one point later and the second over cuts having two points later. There are three choices of the singleton in either case. This gives (6) exactly before using the excess bound.

By Fubini and (3), the first mixed integral is at least
$$
    h(a_i)^2\left[U_i+
                  t_i\int_D (1/J-1)v_i\,dp\right].
$$
The second is at least $a_i H_i^2$. Apply (4) with $\lambda=0.7356$ and use $g=\rho+\sum_i\Delta_i v_i$. For cut one use $\int V v_1\le F$. For cuts two and three use
$$
 \int V v_i\le F_B+A_* b_i +\gamma\int(1/J-1)v_i.
$$
The last term can be paid from the first mixed integral because
$$
          (s_i+t_i)t_i h(a_i)^2\ge 8\lambda^2\gamma
                            \quad (i=2,3).
$$
Consequently with $P_1=F$, $P_i=F_B+A_*b_i$ for $i=2,3$, the right side of (6) is at least
$$
 24\lambda^2(ZM_1-F-\sum_i \Delta_i P_i)-32\lambda^3G
 +3\sum_i\left[(t_i^2-s_i^2)h(a_i)^2U_i+\Delta_i a_i H_i^2\right].
$$
This exceeds $17.0063+1.1719$. The left side is below $18.1679$. The rational check [shells.py](shells.py) uses the first 13 positive terms of the logarithm series for every $h$, and $\pi<355/113$. Run it with the same dm5.dat path as [check.py](check.py). This proves the continuous obstruction.

~~~sh
python3 -B shells.py dm5.dat
~~~

The [companion README](README.md) gives the path to the exact input and commands for checking the projection estimates. This new script checks the additional arithmetic, including (5), using that same input.

## 2. Passing from arbitrary orders to a finite test for imbalance

Suppose along a subsequence $M_n\to M'\ge1.35$. If necessary scale all masses down by $1.35/M'$, so the limiting mass equals $M=1.35$. Suppose every oscillatory test in the quantitative statement has limsup in absolute value at most $L^{-32}$. This hypothesis is preserved by the scaling. We derive (1), a contradiction.

### Periodic profiles used here

Use equation (6) of the cited [periodic reduction](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/cd104994c78e1ee00438546f65556e89fe9f1cdb/followup/sweeps/periodic.md) on the rotated integer grid, filling unused sites with zero. Here is the precise input needed. For any $\eta>0$ we obtain, after taking subsequences, a modulus $q$ and finitely many ordered layers $f_j(p,r)\ge0$, with residue $r$ uniform in $(\mathbb Z/q)^2$. Write $f=\sum_j f_j\le C$ and $s_j=\sum_{i\le j}f_i$. The total $f(\cdot,r)$ is the limiting conditional spatial profile in that residue, normalized so that $\rho=\mathbb E_r f$ is the limiting unconditional mass density. In particular it vanishes outside $D$, and the marginal assumptions for $\rho$ follow by testing the four basic line capacities on intervals. Rounding the rotated positions by $O(1/n)$ to align them with the square grid has no effect on any of these limits.

For a primitive normal $w$ modulo $q$ (the two entries together with $q$ have gcd one) and offset $z$ modulo $q$, let $P_{w,z}$ denote averaging over the $q$ residues with $w\cdot r=z$. Put
$$
 A_b(\theta,u,w,z)=R(P_{w,z}b)(\theta,u),
 \qquad
 K_q[b](p,r)=\frac3{\pi^2}\mathbb E_w\int_0^\pi
        A_b(\theta,e_\theta\cdot p,w,w\cdot r)^2\,d\theta.
$$
The expectation over $w$ is uniform on the primitive normals. The through-layer assertion of the reduction is
$$
     \sum_j\mathbb E_r\int f_j(K_q[s_j]-1)_+\,dp\le\eta.          \tag{7}
$$
This part of the reduction precedes any smoothing or trimming. It uses only bounded heights and the earlier-pair hypothesis. The translated image of the color fits in an $n$ by $n$ integer square, preserving all the collinearities. For every nontrivial residue character of order $d\le L^8$, its normalized Fourier coefficient $\widehat f_\xi(p)$ as a function of $p$ satisfies
$$
                       \|\widehat f_\xi\|_1\le L^{-32}.             \tag{8}
$$
Indeed such a character factors through modulus $d$, so this is just the quantitative test hypothesis on the weak limits, by duality against continuous functions of supremum norm at most one.

All norms of projected quantities below use the measure $du\,d\theta$ times independent uniform probabilities in $w,z$. Its mass on lines meeting $D$ is at most $\pi$.

### A last fraction at each location

Set $\delta=L^{-4}$. At any positive-density location choose $j(p)$ as the first layer reaching $(1-\delta)\rho(p)$ when averaged over $r$. Include a common fraction of that layer to reach equality. Let $a_l(p,r)$ be the omitted fraction and all later layers, so $a=\sum_l a_l$ has mean $\delta\rho$ at every location and $a_l\le f_l$. At zero-density locations choose $j=1$. Define
$$
  T_j=\{p:j(p)\le j\},\qquad G_j=\rho\,{\bf1}_{T_j},
        \qquad E_j=(f-\rho){\bf1}_{T_j}.
$$
At a tail pivot with $a_l(p,r)>0$, we have $l\ge j(p)$. Thus $s_l\ge G_{j(p)}+E_{j(p)}-a$ as density functions on the full product space. Indeed the entire non-tail portion at every location of $T_{j(p)}$ has arrived.

All the nonnegative projections of densities bounded by $C$ on $D$ are bounded by $C$, since $D$ has diameter one. Comparing the squares in $K$ and $K_q$, the positive difference between the single-residue cost through layer $j(p)$ and the old cost through $l$ is at most $6C/\pi^2$ times the angular integral averaged over $w$ of
$$
                 A_a+\max_j |A_{E_j}|
$$
on the lines through the pivot in its corresponding residue. Multiply by $a_l$, sum and integrate. By (7), Fubini, and $6/\pi^2<1$, this gives
$$
 \delta\int\rho(p)(K[G_{j(p)}](p)-1)_+\,dp
 \le\eta+C\|A_a\|_2^2+C\|A_a\|_2\left\|\max_j|A_{E_j}|\right\|_2.    \tag{9}
$$
The factor $A_a$ in each integrated error arises from projecting the tail mass of the pivots themselves.

### Two uniform estimates

For fixed $\theta,u$ and a residue profile $B(r)$, Parseval and averaging over the primitive $w$ give
$$
    \mathbb E_{w,z}|P_{w,z}B|^2
       =\sum_\xi \frac{|\widehat B_\xi|^2}{d_\xi\prod_{p\mid d_\xi}(1+1/p)}
$$
where $d_\xi$ is the order of the character and the product is over prime divisors. Indeed a character survives exactly when it is a multiple of $w$. Reduction of $w$ modulo $d_\xi$ is uniform on primitive normals there, by the prime-power factorization. The surviving fraction is $\varphi(d_\xi)/(d_\xi^2\prod_{p\mid d_\xi}(1-p^{-2}))$. There are at most $H^3$ characters of order at most an integer $H$, by counting at most $d^2$ for each $d$.

Apply this to $B=Ra(\theta,u,\cdot)$. Its values lie in $[0,C]$ with mean at most $C\delta$. The characters of order at most $L$ contribute at most $L^3 C^2\delta^2$. The remaining terms contribute at most $C^2\delta/L$ by Parseval. Thus
$$
                     \|A_a\|_2\le3C\delta^{5/8}.                   \tag{10}
$$

For the second estimate, for **any** disjoint spatial blocks $U_i$ let $b_i=(f-\rho){\bf1}_{U_i}$. Then
$$
                \sum_i\|A_{b_i}\|_2^2\le 2\pi C^2 L^{-8}.           \tag{11}
$$
In fact the constant coefficient vanishes. For each nontrivial frequency of order at most $L^8$, the absolute values of its spatial projections over the disjoint masks sum to at most $R|\widehat f_\xi|\le C$, whose integral over lines is at most $\pi L^{-32}$ by (8). Thus the sum of their squared norms costs at most $\pi C L^{-32}$ per character. There are at most $L^{24}$ such characters. At higher orders the Parseval sum has the extra factor at most $L^{-8}$. For each residue the sum of the absolute projections over the disjoint masks is at most $C$. This proves (11).

Order $D$ by $j(p)$, breaking ties by first coordinate, and split it by area into $m=2^k$ equal pieces with $k=\lceil 32\log_2 L\rceil$. Use the $k+1$ dyadic levels of consecutive blocks of these pieces. At each level the $L^2$ norm of the maximum absolute projected block is bounded by the square root of (11). Any $T_j$ is a union of at most one such block at each level, with possibly part of one terminal piece left over. The latter error is bounded on every line by $C\max_i R{\bf1}_{U_i}$ for the terminal pieces. The pair formula gives
$$
 \int (R{\bf1}_{U_i})^2=\iint_{U_i^2}\frac{dp\,dp'}{|p-p'|}
                         \le 2\sqrt\pi\,|U_i|^{3/2},
$$
since a disk centered at the fixed point maximizes the inner integral. Summing over the terminal pieces and using the triangle inequality yields
$$
 \left\|\max_j |A_{E_j}|\right\|_2
 \le 3(k+1)C L^{-4}+2C m^{-1/4}
 \le L^{-3}.
$$
The last inequality uses $L\ge10^7 C^3$, $C\ge1$.

Finally take $\eta\le10^{-6}\delta$. Divide (9) by $\delta$. Its right side is at most
$$
                10^{-6}+9C^3/L+3C^2L^{-3/2}<10^{-5}.
$$
Assign each point of the single-residue density $\rho$ to its layer $j(p)$ and break ties by first coordinate. Its earlier costs can only decrease from the through-layer costs. This gives (1) and the contradiction. The proof uses balance only in (8), which concerns the total mass.
