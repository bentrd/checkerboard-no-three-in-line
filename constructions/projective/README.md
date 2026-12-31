# How many sites survive a change of perspective?

[Illustrated draft](perspective.pdf) · [LaTeX source](perspective.tex) · [Higher dimensions](dimensions.md)

Use an $M$ by $N$ lattice rectangle, with $2\le M\le N$. A legal set uses one value of $e=(x+y)\bmod 2$ and has no three points on a straight line. A projectivity is induced by an invertible real three by three matrix on homogeneous coordinates. It is nonaffine if it moves the line at infinity. We ask how many legal points it can carry to lattice sites of a prescribed color on another board of the same dimensions. The two colors may differ. The image is automatically legal provided it is finite and has the prescribed color.

Let $K(M,N)$ be the largest possible number of matches under a nonaffine projectivity, maximizing also over the colors. Put $\varphi=(1+\sqrt5)/2$ and use natural logarithms.

**Growth theorem.** As $N\to\infty$ suppose $\log M/\log N\to\gamma\in[0,1]$. Write
$$
 \rho=\min(\gamma,\varphi^{-2}),\qquad H(t)=-t\log t-(1-t)\log(1-t)
$$
with $0\log 0=0$. Then
$$
 \lim\frac{\log K(M,N)\log\log(MN)}{\log(MN)}
  =\frac{2H(\rho)}{1+\rho}.
$$
The limit holds for each pair of prescribed colors and also on an uncolored lattice. In particular
$$
 K(n,n)=\exp\left((4\log\varphi+o(1))\frac{\log n}{\log\log n}\right).
$$
This grows faster than every power of $\log n$ and slower than every positive power of $n$. The growth proof is independent of the finite enumeration below.

**Finite theorem.** Put $T(n)=\lfloor\alpha n\rfloor-1$, where $\alpha=1.57682339687\ldots$ is the middle root of $401x^3-1744x^2+2240x-768$. On a single color per board, $K(n,n)<T(n)$ for every $n\ge6$. At side 28 we have the stronger bounds $22\le K(28,28)\le28$. The proof uses finite enumeration for $6\le n\le10$ and for the improved bound at 28.

Together with the [affine theorem](../affine/README.md), this forces any projectivity carrying a legal set of size $T(n)$ between the boards to be a Euclidean isometry. By the separate [isometry bound](../isometries.md), all 39-point subsets of a hypothetical legal 43-set at side 28 have trivial projective stabilizer and are pairwise projectively inequivalent. These are restrictions on how to construct new examples. Existence of a 43-set remains open.

## Twenty-two matches on side 28

Here is a finite example of a genuinely nonaffine map. Use the auxiliary integers $u,v$ in the following table. Take both signs of $u$ independently of the choice of $v$ within its column.
$$
\begin{array}{c|rrrrrr}
 |u|&1&2&3&4&6&12\\ \hline
 v&0&-1,1&-3,3&-6,6&-8,2&-4,-2
\end{array}
$$
In the source use
$$
 (x,y)=(a+b,a-b),\qquad (a,b)=(13+u,3+v).
$$
In the image use
$$
 (x',y')=(c+d,c-d),\qquad (c,d)=(14+12/u,6v/u).
$$
In homogeneous coordinates the central step sends $(1,u,v)$ to $(u,12,6v)$. Its determinant is nonzero and the line $u=0$ goes to infinity. The other changes of coordinates are invertible affine maps. The file `example.py` verifies all $1,540$ triple determinants on each board and prints every correspondence.

For example, the two points with $|u|=1$ are $(15,9)$ and $(17,11)$. They map to $(2,2)$ and $(26,26)$. Conversely the four sites with $|u|=12$ near the corners move toward the center. Each board uses the even color, and a reflection of either board gives the corresponding example on the other color.

The outstanding finite question for these maps is where $K(28,28)$ lies in the interval from 22 through 28. This is separate from finding 43 legal sites on one board.

A separate [higher-dimensional proof](dimensions.md) gives the growth constant in each fixed dimension and a smaller error term for squares.

## Integer matrices and divisors

For asymptotic bounds use the original coordinates and $X=(1,x,y)^{\mathsf T}$ with $0\le x<N$, $0\le y<M$. Write $Y$ for the image vector normalized the same way. All calculations in this section also work after changing to other integral coordinates, as we do for the finite theorem.

With at least four matches the projectivity has a primitive integral matrix $A$. Indeed, take the first three source vectors and their images as two bases. In these bases the matrix is diagonal. The fourth correspondence has nonzero rational coordinates in every position in both bases and specifies the ratios of all three diagonal entries. Clear denominators and divide by the common factor.

The Smith normal form of $A$ is $(1,g,h)$ with positive $g\mid h$. Thus $|\det A|=gh$ and the inverse projectivity has primitive integral matrix $B=h A^{-1}$ with Smith form $(1,h/g,h)$. We have
$$
 AX_i=q_iY_i,\qquad BY_i=r_iX_i,\qquad q_ir_i=h.
$$
Both multipliers are nonzero integers since the first homogeneous coordinate is one. They are values of nonconstant affine forms, as both maps are nonaffine. Each signed value occurs at most twice. In particular the match count $k$ is at most $4\tau(h)$, with $\tau$ counting positive divisors. We may reverse the correspondence to take $g\le\sqrt h$.

## How fast can the number of matches grow?

Fix a prime $p$ with $a=v_p(h)>0$, and put $b=v_p(g)$. For any three matches, sort the valuations of the three $q$'s as $u\le v\le w$. Write $\Delta_X,\Delta_Y$ for the determinants of the corresponding triples of columns. Neither is zero. Then
$$
 v_p(\Delta_X)\ge u+(v-b)_+,\qquad
 v_p(\Delta_Y)\ge a-w+(b-v)_+ .
$$
Here $z_+=\max(z,0)$. In the unimodular input coordinates of the Smith form, a column with valuation $d$ has its first entry divisible by $p^d$ and its second by $p^{(d-b)_+}$. Each term in the determinant expansion takes these two entries from distinct columns. Assigning the smaller valuation to the first row can only lower this cost. Reversing the map gives the second inequality.

For each $t=1,\ldots,a$ label a point by the bit $[p^t\mid q]$. Call 1 the expensive bit if $t>b$, and 0 the expensive bit otherwise. The inequalities above give the following additive contributions in units of $\log p$ to a lower bound for $\log|\Delta_X\Delta_Y|$.

* Three equal cheap bits contribute one. Three equal expensive bits contribute two.
* A split with two expensive bits contributes one. The other split contributes zero.

Each determinant is at most $S=MN$ in absolute value, by the area bound for a triangle in a rectangle (maximize successively at corners). The total budget per triple is $2\log S$. On four fixed matches, every threshold contributes at least once among the four triples. Either three bits agree or two are expensive and two cheap. Consequently $h\le S^8$.

**A second budget for thin boards.** If the three matches all have the expensive bit at $t>b$, all three input columns of the Smith form are divisible in the first two entries by $p^{t-b}$. Thus the original affine coordinates of the three points agree modulo $p^{t-b}$. Indeed all three homogeneous columns are multiples of a common column modulo this modulus, and all have first coordinate one. This forces the multipliers to be equal modulo the modulus. For $t\le b$, three expensive bits mean $v_p(r_i)\ge a-t+1$ for each of the three points. Applying the same argument to the inverse gives agreement on the target modulo $p^{b-t+1}$.

At each prime, the largest relevant exponent on a given board is at least the number of these unanimous expensive thresholds for that board. Multiply the resulting moduli across primes. On the source this product divides all differences of short coordinates. At least one such difference is nonzero since three points cannot be on a horizontal line. Hence the product is at most $M$. The same holds on the target. For every triple, unanimous expensive bits alone therefore have total weight at most $2\log M$, counting $\log p$ per bit.

**Counting paths.** For large $S$ put
$$
 L_0=\frac{\log S}{\log\log S},\qquad Y_0=\frac{\log S}{(\log\log S)^3}.
$$
Group matches by all valuations for $p\le Y_0$. There are at most $(1+8\log S/\log 2)^{Y_0}$ groups. The logarithm of this bound is $o(L_0)$. Within each group, recursively split any class of more than four matches on some nonconstant threshold bit. One exists because a fixed $|q|$ occurs at most four times. Record the branch as cheap or expensive.

At an internal node choose any three of its matches. They agree on all ancestor bits, which are distinct and each have $\log p>\log Y_0$. For a leaf path of length $\ell$ with $c$ expensive steps apply both budgets to its parent, allowing for the last step. We obtain
$$
 \ell+c\le\frac{2\log S}{\log Y_0}+2,\qquad
 c\le\frac{2\log M}{\log Y_0}+1.
$$
This includes the case of a one-node tree. Within a group different leaves have distinct branch strings. For fixed $\ell,c$ there are at most $\binom{\ell}{c}$ strings, and only $O(L_0^2)$ pairs of parameters.

Put $\beta=\gamma/(1+\gamma)$. Any limit point $(u,v)$ of $(\ell,c)/(2L_0)$ satisfies $0\le v\le u$, $u+v\le1$, $v\le\beta$. The binomial estimate bounds the limiting upper value of $\log K/(2L_0)$ by the maximum of $uH(v/u)$ on this region, understood as zero at the origin. Indeed choose a largest binomial term and take a converging subsequence, absorbing the groups, parameter pairs and four matches per leaf in $\exp(o(L_0))$.

For $t=v/u>0$ the expression is bounded by the smaller of $H(t)/(1+t)$ and $\beta H(t)/t$. The first increases up to $t=\varphi^{-2}$ and decreases thereafter, by differentiation. The second is nonincreasing. They switch at $t=\gamma$ when $\gamma>0$. This gives the claimed upper bound, including zero when $\gamma=0$.

## A construction attaining the exponent

Assume $\gamma>0$, since one match suffices when $\gamma=0$. Fix $0<\epsilon<1$ and write $p=\rho$, so $0<p<1$ and $p/(1+p)\le\beta\le1/2$. Let
$$
 m=\left\lfloor\frac{(1-\epsilon)L_0}{1+p}\right\rfloor,\quad
 k_0=\lfloor pm\rfloor,\quad
 C=\left\lfloor S^{(1-\epsilon)(\beta-p/(1+p))}\right\rfloor .
$$
Let $U,V$ be the products of the first $m$ and the next $m$ primes, respectively. Write $A=\lfloor V/C\rfloor$, $B=\lfloor U/C\rfloor$. For each divisor $a$ of $U$ made of exactly $k_0$ factors and each such divisor $b$ of $V$ take one integer $z$ and the pair of points
$$
\begin{aligned}
 x&=B+az, &y&=Cx+Va/b,\\
 x'&=A+bz, &y'&=Cx'+Ub/a .
\end{aligned}
$$
All entries are integral. The same projectivity works for every pair. In sheared coordinates $s=x-B$, $d=y-Cx$, $s'=x'-A$, $d'=y'-Cx'$ it reads
$$
 (s,d)\longmapsto (Vs/d,UV/d).
$$
It is invertible and nonaffine. All the ratios $a/b$ are distinct by coprimality. Each new pair therefore has its own source line parallel to $y=Cx$. The available integers $z$ are those for which
$$
 0\le w=z+A/b+B/a\le S^{\epsilon\beta/2}.
$$
Choose greedily to avoid all secants of earlier points. Each secant rules out at most one $z$ since it joins points on distinct parallel lines. There are fewer than $16^m=S^{o(1)}$ secants, so this succeeds for sufficiently large boards.

**Why the points fit.** The prime number theorem gives $U,V=S^{(1-\epsilon)/(1+p)+o(1)}$. Uniformly for these divisors we have $a,b=S^{(1-\epsilon)p/(1+p)+o(1)}$, by bounding between the product of the first $k_0$ primes and the $k_0$th power of the $2m$th prime. In particular $a/b,b/a=S^{o(1)}$. Rewrite the coordinates as
$$
 x=aw-Aa/b,\qquad y=Caw+(V-CA)a/b.
$$
The corresponding primed identities interchange $a,b$ and $U,V$. Since $0\le V-CA<C$, both short coordinates are at most $S^{(1-\epsilon)\beta+\epsilon\beta/2+o(1)}=o(M)$ in absolute value. Both long coordinates are bounded in absolute value by
$$
 S^{(1-\epsilon)(1-\beta)+\epsilon\beta/2+o(1)}=o(N).
$$
Here $1/(1+p)-(\beta-p/(1+p))=1-\beta$ is the exponent before slack for $V/C$ and $U/C$. These margins allow us to double both coordinates and translate each set into its own board with its prescribed color, composing with affine maps.

Finally $\log\binom m{k_0}^2=2mH(p)+o(m)$. Letting $\epsilon$ decrease to zero proves the lower bound. On squares $H(\varphi^{-2})=(1+\varphi^{-2})\log\varphi$, giving the stated constant.

## A bound for congruence classes

On a board of color $e$ use the integral coordinates
$$
 U=(x+y-e)/2,\qquad V=(x-y-e)/2,\qquad X=(1,U,V)^{\mathsf T}.
$$
Define $Y$ in the same way on the second board. Any two points have $|\Delta U|+|\Delta V|\le L=n-1$.

For the rest of the proof we use these coordinates on two boards of side $n$. For $1\le t\le a$ consider all matches with $p^t\mid q$. Put $s=(t-b)_+$. For every $0\le j\le t-s$ their number is at most
$$
 2\left(1+\left\lfloor
 \frac{L\lfloor\sqrt{p^j}\rfloor}{p^{s+j}}
 \right\rfloor\right). \tag{1}
$$
In the source Smith coordinates the first two entries vanish modulo $p^t$ and $p^s$, respectively. Assume the class is nonempty. The first linear part in $U,V$ is nonzero modulo $p$. If $s>0$ the two linear parts are independent modulo $p$. Indeed a dependence would leave a constant, zero on a point of the class, contradicting invertibility of the Smith coordinate change modulo $p$.

Differences are thus multiples of $p^s$ in both coordinates. After division by $p^s$ they satisfy a primitive linear congruence modulo $m=p^j$, so lie modulo $m$ in the span of one vector (solve for a coordinate with unit coefficient). There is a nonzero integer linear form with coefficients bounded in absolute value by $\lfloor\sqrt m\rfloor$ annihilating this vector modulo $m$. Two pairs from $\{0,\ldots,\lfloor\sqrt m\rfloor\}^2$ have equal dot products modulo $m$, so take their difference. For $m=1$ use either coordinate. On the original class the form's values differ by multiples of $p^s m$ and span at most $L\lfloor\sqrt m\rfloor$. Each value is used at most twice. This proves (1).

The inverse bound uses $a-b$ in place of $b$. We may cover all matches by $p^t\mid q$ on the source and $p^{a+1-t}\mid r$ on the target, since $qr=h$. We may also weaken either divisibility requirement.

**The first power of a prime.** Modulo any $p\mid h$ the rank of $A$ is one or two. Matches whose source lies in its kernel form one class. For all remaining matches the target belongs to its image. The dimensions of these two vector subspaces are one and two in some order. In the affine charts we get at most one residue point on one board and one residue line on the other. The form argument in (1) gives at most $2(1+\lfloor L\lfloor\sqrt p\rfloor/p\rfloor)$ on the residue line.

For odd $p$ the residue point class occupies one color on a square of side $m=\lceil n/p\rceil$ after subtracting the minimum $x,y$ and dividing by $p$. There are at most $2m$ matches here, improved to $2m-2$ for $m\ge2$. Indeed on odd color there are only $m-1$ levels of $x+y$. On even color there are $m$ levels, with just one site at each extreme.

## When the multipliers are primitive

Suppose $k>2\lceil n/2\rceil$. The differences on each board generate the whole integer lattice in $U,V$. Otherwise they span a proper rank-two subgroup and vanish under some nonzero linear form modulo a prime dividing its index. The residue line bound contradicts $k>2\lceil n/2\rceil$, since $\lfloor\sqrt p\rfloor/p\le1/2$. Consequently the homogeneous $X_i$ generate $\mathbb Z^3$, as do the $Y_i$.

The $q_i$ have gcd one because a common factor would divide every entry of $A$. Similarly the $r_i$ have gcd one. Thus $\operatorname{lcm}(|q_i|)=h$. If the gradient of $q$ has gcd $\lambda$, then $\gcd(\lambda,h)=1$. Indeed each prime factor of $h$ divides some $q_i$ and cannot divide all of them. When $h$ is even and $k>2\tau(h)$, some value and its negative occur, so $\lambda$ divides twice a divisor of $h$ and must be one. The same holds for $r$.

Under these conditions write $q=c+A_1 U+A_2 V$ and choose $z=J U+D V$ with $A_1D-A_2J=1$. Choose $z'$ in the same way for $r$. Both changes of homogeneous coordinates are unimodular. The matrix from $(1,q,z)$ to $(1,r,z')$ has the form
$$
 \begin{pmatrix}0&1&0\\h&0&0\\w&v&\sigma g\end{pmatrix},
 \qquad \sigma\in\{-1,1\}.
$$
The first two rows follow from $qr=h$ and spanning. The determinant gives the last entry. Every two by two minor is divisible by $g$ by Smith form, so $g\mid w$. Equivalently for integers $s,t$ we have
$$
 q(z'+t)=\sigma g(z+s). \tag{2}
$$
Two points on one $q$ level have $|\Delta z|\ge |q|/\gcd(q,g)$, and hence
$$
  L\ \ge\ (|A_1|+|A_2|)|q|/\gcd(q,g). \tag{3}
$$

## Excluding target-sized matches on larger boards

Suppose $n\ge11$ and $k\ge T(n)$. We use $T(n)>1.5768n-2$.

* For a prime $p\ge5$ dividing $h$, the first-power bounds give $k\le4+6L/5$ since $(1+\lfloor\sqrt p\rfloor)/p\le3/5$. This suffices at $n\ge13$. For $n=11,12$ the prime 5 gives at most 10 on the line and four at the residue point. Primes at least 7 give $k\le4+6L/7$.
* For $p=3$ we have $k\le4\lceil n/3\rceil-2<T(n)$.
* Thus $h=2^a$. If $a\ge5$, each match has $8\mid q$ or $8\mid r$. Use the single congruence modulo eight, ignoring the second. Its short form has coefficients of size at most two, giving $k\le4(1+\lfloor L/4\rfloor)\le n+3<T(n)$.

For $a\le4$, $k\le4(a+1)\le20$, excluding $n\ge14$. On sides 11, 12 and 13 the targets are 16, 17 and 19. Only $h=8,16$ need consideration. For $h=8$ equality requires $n=11$ and all eight signed values twice.

For $h=16$ orient so $b=v_2(g)\le2$. If $b\le1$, use $4\mid q$ or $8\mid r$. In (1) for the source take $t=2$, $j=2-s$, giving at most $2(1+\lfloor L/4\rfloor)$. The same bound holds on the target by the single congruence modulo eight. This again gives at most $n+3$. If $b=2$, use $16\mid q$ or $2\mid r$. Taking $t=4,s=2,j=2$ on the source gives at most four matches, and the target gives at most $2(1+\lfloor L/2\rfloor)$. Only $n=11$ remains possible and both $16$ and $-16$ must occur twice.

In both outstanding cases $\pm h$ occur twice, $n=11$ and the primitive-gradient argument applies. The range of $q$ is at least $2h>10$, so its largest absolute coefficient is at least two. Primitivity forces $|A_1|+|A_2|\ge3$. But $h/g\ge4$ and (3) gives $10\ge12$, impossible.

## The five smallest boards

Run `python3 -B check.py` here with assertions enabled, Python 3.10+ and a C++17 compiler named `g++` to reproduce both finite checks. The Python search works with bit masks. For each of several parallel families, add the remaining capacities of individual lines, clipped by the available sites. Reject if this sum falls short. On a chosen line branch on its first new selected site in increasing order or on omitting the line. If other lines cannot supply the entire deficit, reserve the requisite number on the current line. After choosing a site remove every site on any secant to an earlier selection. All collinearity tests are integer determinants.

For each small side we enumerate legal sets at the target, reducing even sides to one color by reflection. Larger matches contain target-sized ones. Collapse translations and signed coordinate permutations by taking the smallest normalized list. These changes preserve whether a map is affine. The columns count sets before normalization, representatives and successful ordered signature lookups.

$$
\begin{array}{c|r|r|r|r}
 n&T(n)&\text{sets}&\text{representatives}&\text{lookups}\\\hline
 6&8&155&45&70\\
 7&10&58&11&20\\
 8&11&896&217&220\\
 9&13&932&115&116\\
 10&14&5604&1360&1424
\end{array}
$$

To compare sets fix a source pivot and order the remaining sites by slope from it, putting vertical last. Lines through a pivot form a real projective line, so a projectivity preserves this cyclic order up to reversal. Try every target pivot and every cyclic rotation in either direction.

For an ordered list take the first three homogeneous columns as basis. Let $(r,s,t)$ be the fourth point's coordinates up to scale, obtained by determinants replacing each basis column in turn. None vanishes. For each later point with coordinates $(x,y,z)$ record the primitive integer normalization of $(xst,yrt,zrs)$ with first entry positive. This is its coordinate triple in the basis rescaled to send the fourth point to $(1,1,1)$. Two lists match projectively exactly when all these triples agree. The map is affine exactly when the two fourth-point triples before rescaling are proportional, since this makes the three column multipliers equal. The verifier checks this last condition on every match. No nonaffine map survives.

## Sharpening the bound on side 28

Suppose $k\ge29$. A prime $p\ge7$ dividing $h$ would give $k\le4+6\cdot27/7<29$. For $p=5$ the residue point class fits a six by six board, where the Python search excludes nine sites. We now show that the residue line contributes at most 20. Reflect to the even color. If its normal has a zero entry or entries equal up to sign modulo five, an integer lift of norm one in the maximum norm gives at most 12 sites. For other normals, scale the first entry to one and if necessary interchange $x,y$ to change the sign of $V$. This leaves the five classes
$$
 U+2V=(3x-y)/2\equiv c\pmod5 .
$$
For each class the Python search excludes 21 sites using capacity bounds on $3x-y$ and $x+3y$ and checking all secants.

If $a=v_3(h)\ge2$, reverse the map temporarily so $b=v_3(g)\le a/2$. For $b=0$ take $t=2,s=2,j=0$ in (1). Otherwise take $t=b+1,s=1,j=1$. Both give at most eight, and all other matches have $3\mid r$, giving at most 20. Also $v_2(h)\ge5$ is impossible by the two single congruences modulo eight, giving at most 14 each.

Thus $h\mid48$, and $\tau(h)\ge8$ leaves $24,48$. Return to $g\le\sqrt h$. For $h=48$ and $v_2(g)\le1$, use $4\mid q$ or $8\mid r$ as before to get at most 28. This leaves $g=4$ for $h=48$, and $g=1,2,3,4$ for $h=24$. In all cases both gradients are primitive by the preceding argument.

**The final enumeration.** The accompanying C++ program uses (2) to enumerate possible matches directly. Its source is `project.cpp`. Here are the steps that ensure completeness.

1. For the source, take all signed divisors $q$ of $h$. For each gradient length $\ell=|A_1|+|A_2|$ the total capacity is at most
   $$
   \sum_{q\mid h,\ q\ne0}\left(1+[\ell |q|/\gcd(q,g)\le27]\right)
   $$
   counting both signs. This decreases weakly with $\ell$ and at least one double is necessary. It suffices to try $\ell\le27$. Reflect to even color. Independent sign changes about the center $(U,V)=(27/2,0)$ preserve this board. Try all nonnegative primitive coefficient pairs in decreasing order and include the swapped coordinates explicitly. The additive constants account for translations under the reflections. Any choice of complementary integer form $z$ with determinant one works, since the argument leading to (2) applies afresh in these coordinates.

2. Enumerate all offsets of the form $q$ for which its range meets $[-h,h]$. Write $s=s_0+(h/g)i$ and $t=t_0+gj$ in (2), with least nonnegative residues. For each $s_0$ list on every $q$ the integers $x_0=z+s_0$ satisfying $q\mid g x_0$. Independently perform the same enumeration on the target using $r=h/q$, $h/g$ in place of $g$, and $y_0=z'+t_0$. The inverse divisibility $r\mid (h/g)y_0$ follows from (2). Denote the two lists by $X_q,Y_q$. Group by capacities clipped at two, dropping frames of total capacity below 29.

3. Pair frames with total potential $P=\sum_q\min(2,|X_q|,|Y_q|)\ge29$. For each sign $\sigma$, matching two entries requires
   $$
        y_0-\sigma g x_0/q=rI-T,\qquad I=\sigma i,\quad T=gj.
   $$
   Among any $P-29+2$ levels of positive capacity at least two must be used. Omitting all but one loses at least $P-29+1$ slots. Choose $P-29+2$ levels with the smallest products of list sizes. Try all pairs of distinct levels there and all pairs of entries on each. Their two equations fix $I,T$ uniquely. Check integrality and $g\mid T$.

4. Recompute the matching entries across all levels using these constants. If the clipped capacity still reaches 29, branch over the retained sites in $(q,x_0)$ coordinates, an invertible affine chart on the source. Try at most two sites per level, reject every collinear triple and use the sum of remaining capacities as an upper bound. The map is injective and preserves collinearity, so no additional target check is required.

The verifier compiles the program and compares with `frames.txt`. Each row records $h,g$, the two numbers of capacity patterns, frame pairs tested, integral parameter trials, trials meeting the capacity test, largest capacity in such a trial and recursive visits. Repeated trials are included. For $(24,1)$ and $(24,3)$ no source pattern survives. For the other cases the searches visit 1,377,472, 1,383,737 and 13,568,563 nodes respectively. None reaches 29. This gives an upper bound only. We do not know if 28 is attainable under a nonaffine projectivity.

The general growth argument and the exclusion for $n\ge11$ use no search. The stronger bound at 28 uses the stated finite checks. The accompanying [affine proof](../affine/README.md) is needed only for conclusions that also concern affine maps.

Compile the paper twice with XeLaTeX. The supplied PDF uses Public Sans and Source Serif 4 with the setup of the [crop paper](../crops/README.md) and Latin Modern as the fallback.
