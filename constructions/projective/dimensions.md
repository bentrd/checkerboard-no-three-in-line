# Integer matches under a nonaffine projectivity

Research draft for independent review. The constructions and upper bounds below are independent of the checkerboard sweep arguments.

## 1. Statement

Fix an integer $d\ge2$ and let $G_n=\{0,\ldots,n-1\}^d$. An invertible real projectivity is induced by a nonsingular real $(d+1)\times(d+1)$ matrix in homogeneous coordinates. It is nonaffine if it does not preserve the hyperplane at infinity. Let $K_d(n)$ be the largest size of a subset of $G_n$ that an invertible nonaffine projectivity maps into $G_n$, subject to the condition that no $d+1$ selected points lie on an affine hyperplane. The image is automatically in the same general position because the map is invertible. We use natural logarithms.

**Theorem.** Let $\lambda_d>1$ be the unique root of $\lambda^{-1}+\lambda^{-d}=1$. Then
$$
 \log K_d(n)=2d\log(\lambda_d)\frac{\log n}{\log\log n}
         +O_d\left(\frac{\log n}{(\log\log n)^2}\right).
$$
The same estimate holds if the parity of the sum of the coordinates is prescribed separately in the two boxes.

In particular, for no-three-in-line sets on squares, the leading constant is $4\log\varphi$ with $\varphi=(1+\sqrt5)/2$. The conclusion applies to matched subsets because the restriction of any legal set to a subset is still legal. It does not impose a symmetry on either full set.

The proof encodes matched points by prime valuations of their affine denominators. Each binary decision costs one of two complementary integers. To attain the resulting bound we use two coprime products of primes and a lattice with a long integer normal. Section 5 gives the plane construction in elementary coordinates.

## 2. A determinant bound for every threshold

We may assume at least $d+2$ matched points. Their first $d+2$ homogeneous vectors form a projective frame, as do the images. These frames determine a rational projectivity. In each frame the first $d+1$ vectors form a basis, and the last has nonzero rational coefficients in it. Rescale each basis vector by its corresponding coefficient so that the last vector is their sum. The linear map between the rescaled bases induces the given projectivity, since any other choice mapping the same frame has to multiply all rescaled images by one common scalar.

Take a primitive integer matrix $A$ for the projectivity, with positive Smith invariants $1=s_1\mid s_2\mid\cdots\mid s_{d+1}=h$. Then $B=h A^{-1}$ is integral by Smith normal form. Represent each matched point and image by integer columns $X_i,Y_i$ with last coordinate one. Thus
$$
       AX_i=q_iY_i,\qquad BY_i=r_iX_i,\qquad q_i r_i=h
$$
for nonzero signed integers. Fix a prime $p\mid h$ and write $e_j=v_p(s_j)$.

For any $d+1$ matches put the valuations $a_i=v_p(|q_i|)$ in nondecreasing order and form matrices $X$ and $Y$ from the corresponding columns. We claim
$$
 v_p(|\det X\det Y|)\ \ge\
 \sum_{i=1}^{d+1}|a_i-e_i|
       =\sum_{t=1}^{v_p(h)}|k_t-j_t|,                              \tag{1}
$$
where $k_t=\#\{i:a_i\ge t\}$ and $j_t=\#\{i:e_i\ge t\}$.

Write $A=U\operatorname{diag}(s_i)V$ with $U$ and $V$ unimodular. Entry $(j,i)$ of $VX$ is divisible by $p^{(a_i-e_j)_+}$ by applying $U^{-1}$ to the image equations. In the determinant expansion the smallest sum of these exponents is achieved by the sorted matching. For $a\le a'$ and $e\le e'$ this follows from
$$
 (a-e)_+ + (a'-e')_+\le (a-e')_+ + (a'-e)_+,
$$
by removing inversions. Hence $v_p(|\det X|)\ge\sum_i(a_i-e_i)_+$. The determinant relation gives
$$
 v_p(|\det Y|)=v_p(|\det X|)+\sum_i(e_i-a_i).
$$
This proves the inequality in (1). For each $t$ the sorted threshold indicators of the two sequences have $|k_t-j_t|$ mismatches, proving the equality.

Both determinants have magnitude $O_d(n^d)$ by expansion along the final row of ones, and neither vanishes. It follows that
$$
            \sum_{p\mid h}\sum_{t=1}^{v_p(h)}
                       |k_t-j_t|\log p\le2d\log n+O_d(1) .          \tag{2}
$$
Here and below threshold counts depend on $p$. For one fixed list of $d+2$ matches sum (2) over all its sublists of size $d+1$. Every threshold contributes at least once. Indeed, if the indicators differ, two different counts occur. If all agree the count is zero or $d+1$, whereas $1\le j_t\le d$. We conclude that
$$
                         \log h\le2d(d+2)\log n+O_d(1).            \tag{3}
$$

## 3. Counting decisions

Set $T=\log n$, $H=\log T$, $L=T/H$ and $\lambda=\lambda_d$, taking $n$ sufficiently large. Build a binary tree starting with all matches. At a node with more than $2d$ points there is a prime at which the valuations of their denominators differ. Otherwise the denominators have constant absolute value. The two possible signed values define at most two affine hyperplanes because the affine denominator of a nonaffine projectivity is nonconstant.

Choose any such prime $p$. If the minimum and maximum valuations are $a_-$ and $a_+$, split at $t=\lceil(a_-+a_+)/2\rceil$. Each child retains at most $\lceil(a_+-a_-+1)/2\rceil$ possible integer valuations. Both branches are nonempty. Give the branch $a_i<t$ cost $j_t$ and the branch $a_i\ge t$ cost $d+1-j_t$. A threshold at a given prime cannot be used twice on one path. The number of uses of a prime $p$ on a path is at most
$$
                        \ell_p=\left\lceil\log_2(1+v_p(h))\right\rceil .
$$

Write $u_p=\min(1,\log p/H)$. For any path to an internal node the sum of $u_p$ times the branch costs $c$ is at most $2dL+O_d(1/H)$. Take any $d+1$ matches in that node and apply (2) to all decisions on the path. Each visited threshold is unanimous on our matches, so its contribution to (2) is the corresponding cost times the logarithm of its prime. For a path ending in a leaf, add at most $d$ for the last branch.

Send unit probability down the tree by splitting at each node in proportion to $\lambda^{-u_p c}$ for the two costs $c$. At $u_p=1$ the normalizing sum is at most one since
$$
       \lambda^{-j}+\lambda^{-(d+1-j)}
       \le\lambda^{-1}+\lambda^{-d}=1\qquad (1\le j\le d)
$$
by convexity. For general $u_p$ the sum is at most $\lambda^{d(1-u_p)}$. Consequently the negative logarithm of each leaf probability is at most
$$
        \log\lambda\left(2dL+O_d(1)+
           \frac dH\sum_{p<T}\ell_p\log(T/p)\right),               \tag{4}
$$
taking $\ell_p=0$ if $p$ does not divide $h$.

The sum in (4) is $O_d(L)$. For $p\le\sqrt T$ each term is $O_d(H^2)$ by (3), giving $O_d(\sqrt T H^2)=o(L)$. On $\sqrt T<p<T$,
$$
        \sum\ell_p^2\ll\sum v_p(h)\ll_d T/H,
        \qquad
        \sum\log^2(T/p)\ll T/H.
$$
The first estimate uses (3) and $\lceil\log_2(1+m)\rceil^2\ll m$. For the second, group primes into $(T/2^{j+1},T/2^j]$. By the standard estimate $\pi(x)\ll x/\log x$, a group meeting the range has $O(2^{-j}T/H)$ primes, each term $O((j+1)^2)$. Cauchy–Schwarz proves the sum bound.

Every leaf thus has probability at least $\exp(-2dL\log\lambda-O_d(L/H))$. The probabilities sum to one, and each leaf contains at most $2d$ matches. This proves the upper bound.

## 4. A simultaneous lattice construction

Here is a finite construction valid before taking limits. Choose coprime positive integers $U$ and $V$, nonempty lists of distinct positive divisors $a\mid U$ and $b\mid V$, and an integer $N\ge2$. Use every pair $(a,b)$ in the product of those lists. Write $K$ for their number and put
$$
                    M=1+\sum_{j=1}^d\binom{K-1}{j}.
$$
Every ratio $a/b$ is distinct since each fraction is reduced.

Use the $d$ by $(d-1)$ matrix $P$ with columns $\mathbf e_i-N\mathbf e_{i+1}$ for $1\le i<d$. Its primitive left normal is $w=(N^{d-1},N^{d-2},\ldots,1)$. Choose integer columns $R_V,R_U$ with $wR_V=V,wR_U=U$ by writing each integer in base $N$, allowing the first digit to be unrestricted. Thus
$$
     \|R_V\|_\infty\le\max(N,V/N^{d-1}),\qquad
     \|R_U\|_\infty\le\max(N,U/N^{d-1}).
$$
From common projective parameters $(a:b:t_1:\dots:t_{d-1})$ form the two affine images
$$
          X=\frac{Pt+R_V a}{b},\qquad Y=\frac{Pt+R_U b}{a}.           \tag{5}
$$
Here $X$ and $Y$ denote affine vectors. Both maps from parameter space are invertible projectivities. The columns of $P$ span the kernel of $w$ and each appended vector is transverse to that kernel. The projective map from $X$ to $Y$ is nonaffine since the inverse images of infinity in parameter space are the different hyperplanes $b=0$ and $a=0$.

For integrality solve
$$
          Pt\equiv-R_Va\pmod b,\qquad Pt\equiv-R_Ub\pmod a .
$$
Each congruence determines a unique residue vector. The first $d-1$ rows of $P$ are unimodular and the last equation follows by the normal $w$, whose last entry is one, using $b\mid V$ and $a\mid U$. Combine the two solutions coordinatewise by the Chinese remainder theorem. Choose each coordinate of $t$ independently in its residue class modulo $ab$ and in $[0,Mab)$. This gives exactly $M^{d-1}$ choices for each pair.

Visit the pairs in any order. When choosing $X$ avoid the affine spans of every nonempty subset of at most $d$ previously selected points. These spans are proper subspaces. None contains the candidate hyperplane $wX=Va/b$, because all earlier points lie off it. Therefore each span excludes at most $M^{d-2}$ parameter choices, by a nontrivial affine equation and fixing all but one coordinate of $t$. There are at most $M-1$ spans, so at most $(M-1)M^{d-2}<M^{d-1}$ choices are excluded. This ensures general position by induction and the images $Y$ inherit it.

For each pair the coordinates satisfy
$$
 \|X\|_\infty\le(N+1)Ma+\max(N,V/N^{d-1})a/b,\quad
 \|Y\|_\infty\le(N+1)Mb+\max(N,U/N^{d-1})b/a .                    \tag{6}
$$
If both bounds are at most $(n-3)/4$ for every pair, double the coordinates and then translate separately in each box. The coordinate spans after doubling are at most $n-3$, so the available integer translations allow either parity of the translation sum in each box. These affine changes preserve nonaffinity of the map between the two sets.

## 5. Plane coordinates

For $d=2$ one may dispense with the vector notation and the congruence solver. Put $A_0=\lfloor V/N\rfloor$, $B_0=\lfloor U/N\rfloor$. For each pair choose an integer $z$ with
$$
                   0\le z-A_0/b-B_0/a<M .
$$
A reflection of the first coordinate in each copy of (5) gives the formulas
$$
 \begin{aligned}
 x&=B_0-a z,& y&=N x+V a/b,\\
 x'&=A_0-b z,& y'&=N x'+U b/a .
 \end{aligned}
$$
Indeed $t=abz-A_0a-B_0b$ is the scalar parameter in (5). The common projectivity is
$$
 x'=A_0+\frac{V(x-B_0)}{y-Nx},\qquad
 y'=\frac{UV}{y-Nx}+Nx'.
$$
The $M$ choices on the parallel line $y-Nx=Va/b$ let us avoid every earlier secant. The shear terms in the two constructions cancel the large parts of $Va/b$ and $Ub/a$, keeping all coordinates within (6).

## 6. Choosing the parameters

Let $\rho=\lambda^{-d}$ and put
$$
       \mu=\frac d{1+(d-1)\rho},\qquad
       \nu=\frac{1-\rho}{1+(d-1)\rho}.
$$
The key identities are
$$
                     \nu+\rho\mu=\mu-(d-1)\nu=1.
$$
With $T,H,L$ as in Section 3, let $s=1-C/H$ for a sufficiently large constant $C$ depending only on $d$. Take
$$
          m=\lfloor s\mu L\rfloor,\quad k=\lfloor\rho m\rfloor,
          \quad N=\lfloor n^{s\nu}\rfloor .
$$
Choose $2m$ distinct primes in $[T,(4d+2)T]$, possible by the prime number theorem. Form $U$ and $V$ as products of disjoint blocks of $m$ primes. Use all divisors with exactly $k$ factors in each block. Then $K=\binom{m}{k}^2$, and uniformly
$$
 \begin{aligned}
      \log U,\log V &=s\mu T+O_d(L),\\
      \log a,\log b &=s\rho\mu T+O_d(L),\\
      \log M &=O_d(L).
 \end{aligned}
$$
Each chosen prime has logarithm $H+O_d(1)$ and the rounding errors cost $O_d(H)=o(L)$. Also $M=O_d(K^d)$ and $K\le4^m$. The implicit constants can be chosen independently of $C$ for $1/2\le s\le1$. By the two key identities, both bounds in (6) are at most
$$
                  \exp(sT+O_d(L))=\exp(T-CL+O_d(L)).
$$
Choosing $C$ sufficiently large makes this $o(n)$. This verifies the box and parity requirements.

Finally Stirling's formula gives, with $\mathcal H(u)=-u\log u-(1-u)\log(1-u)$,
$$
 \log K=2\mu\mathcal H(\rho)L+O_d(L/H)
       =2d\log\lambda\,L+O_d(L/H).
$$
The last equality uses $1-\rho=\lambda^{-1}$ and $\mathcal H(\rho)=(1+(d-1)\rho)\log\lambda$. This proves the lower bound with the same error scale as the upper bound.
