# Four strips in a near-optimal checkerboard placement

Write $\alpha=1.57682339687\ldots$ for the middle root of $401x^3-1744x^2+2240x-768$. Select sites on one color of $\{0,\ldots,n-1\}^2$. The full rule forbids three on any straight line. The four principal directions are horizontal, vertical and the two diagonals of slope $\pm1$.

Suppose a placement has at least $\lfloor\alpha n\rfloor-1$ sites. The first result below only needs the four principal directions. Four short strips must contain
$$
                  4hn+O(\sqrt n)=0.25401913747\ldots n+O(\sqrt n)
$$
sites, divided equally up to $O(\sqrt n)$. The strips use nearly every slot on four bands of diagonals. Their average squared transverse displacement is prescribed to leading order. A sharper estimate for this moment uses the slightly wider sectors of the two-price argument.

**Partial construction.** There is an elementary formula filling an integer version of these strips for every odd width in the four principal directions. Under the full rule, a finite library fills the strips on both colors for every $20\le n\le629$. The sites in the rest of the board are still needed. At $n=28$ the particular eight sites given here cannot extend to 43 even if all other sites are chosen freely.

## The necessary strips

Set $A=\alpha/2$, $B=((n-1)/2,(n-1)/2)$ and $(U,V)=2(P-B)/n$ for a board point $P$. Let $t$ be the root of $t^3+12t^2+24t-18=0$ in $(0.57609,0.57610)$. Put
$$
 p=1-A,\qquad h=(342-438t-40t^2)/1203,\qquad
 c=(1+p)/2-h,\qquad d=c+2h .
$$
Here $h=0.06350478436\ldots$. The east strip has
$$
                 |U-A|\le h/2,\qquad |U-A|+|V|\le2h .
$$
Rotate it about the board center by multiples of $90^\circ$ to get all four. Its **longitudinal band** is the interval of columns defined by the first inequality alone. The narrow coordinate is called longitudinal since its axis runs from the board center through the strip center.

**Claim 1.** Each strip contains $hn+O(\sqrt n)$ sites. The four longitudinal bands together have at most 11 unfilled slots for $n\ge100$, counting two slots per line. Only $O(\sqrt n)$ slots in the bands are filled from outside their respective strips.

Consider both signed diagonal labels $P_1+P_2+1-n$ and $P_1-P_2$. For each label take the two bands whose absolute label divided by $n$ lies in $[A/2-h,A/2+h]$. The four strips together fill all but $O(\sqrt n)$ slots in these four diagonal bands.

## Proof by line prices

We use [Prellberg's prices](https://arxiv.org/abs/2605.09215) in the parametrization of [Alswek123's two-sector argument](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/main/followup/checkerboard/wide/signed.md). The latter already gives the count in the wider sectors used below. Our aim here is to locate sites inside these sectors and identify the line populations a construction should reproduce.

Order $|U|,|V|$ as $a\ge b$ and put
$$
 r=1-a,\qquad s=1-b,\qquad z=1-(a+b)/2,\qquad w=1-(a-b)/2 .
$$
Use the axial prices $Q(r),Q(s)$, the diagonal prices $P(z),P(w)$ and the fee $T$ of [Dyadic obstructions](../geometry/dyadic.pdf), Sections 4–6. In price formulas $P$ denotes the price function. Put $E=P(z)+P(w)+Q(r)+Q(s)-T$. Each $E$ is nonnegative. By the [midpoint bound](../layers28/annulus.md#price-input), for $n\ge100$ the sum of all site excesses and the prices of all unused line slots is less than $1.607$.

Write $\ell,k,j$ for the parameters in those formulas. We have
$$
\begin{gathered}
 .21158<p<.21159,\quad .06350<h<.06351,\quad
 .79554<\ell<.79555,\\
 .070<k<.071,\qquad .077<j=1-2h-\ell<.078 .
\end{gathered}
$$
Call a site **central in the two-price partition** if $z\ge c-.05$ and $w\le d+.05$. Denote this class by $C$. Its members lie in four sectors around the axes, well away from the board center. Indeed $a\ge A-2h-.10$ and $b\le2h+.10$. Every strip lies inside $C$.

### Longitudinal slots

Write $V_0(u)=((u-\ell)^2-k^2)/2$. For $|u-p|\le h/2$ the axial price $Q(u)$ equals the affine function
$$
 W(u)=V_0(u)+h^2/8-(u-p)^2/2>0.14 .
$$
In the longitudinal bands, 12 vacancies would cost more than $1.607$. At a point outside $C$ with an axial argument $u$ in this interval we have
$$
 E\ \ge\ Q(u)-V_0(u)\ \ge\ (h/4)(h/2-|u-p|).
$$
For the first inequality, the proof of (5) in Section 5 of the dyadic argument works with $V_0(u)$ left unchanged. Only the other argument can exceed $\ell+k$, and the gains used there already pay its possible loss. The second inequality follows by factoring the difference of squares.

### Diagonal slots

At a point of $C$, the identity for the affine prices in the same proof gives
$$
 E\ge .027\big((c-z)_++(w-d)_+\big)+(Q(r)-W(r)).
$$
Indeed the correction for each negative argument $y$ among $z-c,d-w$ is $-y(y+j)\ge .027|y|$, since $y\ge-.05$. The other corrections are nonnegative. Here $v_+=\max(v,0)$.

In the east longitudinal band, any member of $C$ has $a=U$ because $b\le2h+.10<A-h/2$. Such a site belongs to the east strip precisely when $z\ge c$ and $w\le d$. Those outside the strip pay at least .027 times one of the positive diagonal violations above.

For either charge, violations of depth at least $1/\sqrt n$ occur at most $O(\sqrt n)$ times by the total price bound. Smaller depths lie on $O(\sqrt n)$ levels by the spacing $2/n$ on the chosen color, with at most two sites per level. This argument also counts boundary ties. There are $hn/2+O(1)$ columns in the east longitudinal band. Applying the same proof in every orientation gives the axial assertions of Claim 1.

Each strip site consumes two diagonal slots in the specified bands, since $c\le z\le w\le d$. Each of the four diagonal bands contains $hn+O(1)$ levels with two slots each. The strips therefore consume $8hn+O(\sqrt n)$ out of $8hn+O(1)$ available slots. This proves Claim 1.

## A more precise transverse moment

For a site of $C$, rotate its nearest axis to the east and let $(X,Y)$ be the offset in lattice units from the nominal center $B+(An/2,0)$ in this orientation. Thus $X=(a-A)n/2$ and $|Y|=bn/2$. Put $q_0=hn/2$.

**Claim 2.** Averaging over the selected sites of $C$ gives
$$
 \overline{X^2}=q_0^2/12+O(n),\qquad
 \overline{Y^2}=5q_0^2/4+O(n).
$$
Averaging over the four smaller strips in Claim 1 gives the same main terms with errors $O(n^{3/2})$. No rotation symmetry of the placement is assumed.

### Keeping the boundary errors small

By equation (6) of the [two-sector argument](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/main/followup/checkerboard/wide/signed.md), the number in $C$ is $4hn+O(1)$. Indeed the number outside is $2(1-p-2h)n+O(1)$. Compare the two lists of entries
$$
 \{X\},\qquad \{X+Y,X-Y\}
$$
over $C$ with their respective full bands. For the second list take the absolute values of the original diagonal labels and subtract $An/2$. Rotation can exchange the two entries. The full bands become $[-q_0/2,q_0/2]$ and $[-2q_0,2q_0]$, respectively. We claim the **sum of distances to the nearer band endpoint** over missing and extra entries, with multiplicity, is $O(n)$ in each list.

For longitudinal entries outside their band, $r\le p+2h+.10<\ell$. Hence
$$
 Q(r)-W(r)\ge ((r-p)^2-h^2/4)/2
             \ge (h/2)(|r-p|-h/2).
$$
For missing entries either the slot is empty, with price above .14, or a site outside $C$ occupies it and the earlier depth bound applies. A member of $C$ can occupy a longitudinal slot only on its own long axis. Summing the charges and converting to lattice units proves the longitudinal estimate.

For diagonal entries outside their band the earlier diagonal inequality applies. An unused slot in a diagonal band has price bounded below by a positive constant, by (6) of the dyadic proof since $c>p+.025$. Consider a slot filled by a point outside $C$. Its argument belongs to $[c,d]$, while the other violates the expanded interval. Write $v$ for the larger of $z-c,d-w$. Then $0\le v\le2h$, and the smaller argument is below $-.05$. The distance inside the band to the nearer endpoint is at most $nv$.

By the quadratic identity in Section 5 of the dyadic proof the gain before the axial corrections is $v(v+j)$. The smaller axial argument $r\le z\le d$ costs no loss. If $s>\ell+k$ then $s-\ell\le v+j-.05$. Even after allowing the loss $V_0(s)$ the remaining gain is at least
$$
 v(v+j)-\big((v+j-.05)^2-k^2\big)/2
 =v^2/2+.05v+\big(k^2-(j-.05)^2\big)/2\ge .05v .
$$
For $s\le\ell+k$ there is no loss. This proves the total-distance assertion for the diagonals as well. A site charged twice only changes the absolute constant.

### Summing the squares

For either band $[-b_0,b_0]$, sum the function $u^2-b_0^2$. The total error from missing and extra entries is $O(n^2)$, because the absolute value of this function is at most $O(n)$ times the distance from the nearer endpoint. The counts agree up to $O(1)$ by the sector count and level spacing. Restoring the constant term thus still gives error $O(n^2)$.

The full levels have mean square $b_0^2/3+O(n)$ by summing on arithmetic progressions of step one or two. Divide by the corresponding number of entries, of order $n$. The longitudinal list gives the first estimate in Claim 2. The diagonal list has mean square $4q_0^2/3+O(n)$ and
$$
             ((X+Y)^2+(X-Y)^2)/2=X^2+Y^2.
$$
Subtracting proves the second estimate. Restriction to the strips discards $O(\sqrt n)$ sites by Claim 1, each contributing at most $O(n^2)$.

## An integer construction in four directions

Choose an odd integer $q\ge1$, write $m=(q-1)/2$ and take $L\ge6q$ integral. Use a new integer origin and the east arm
$$
               (L+x,y),\quad |x|\le m,\quad
               |x|+|y|\le2q-1,\quad x+y\text{ odd}.
$$
Include three rotated copies. A full arm uses $2q$ sites, two at every $x$. We shall fill the two slots on each of the $2q$ odd offsets from $-(2q-1)$ through $2q-1$ around both $+L$ and $-L$ in each diagonal projection.

**Formula.** For $i=0,\ldots,q-1$ set
$$
 j=(-2i-1)\bmod q,\qquad x=i+j-q+1,\qquad y=j-i\pm q .
$$
Use both signs. The index $j$ permutes the residues since $q$ is odd. For $i\le m$ we have $x=-i$, and for $i>m$ we have $x=q-i$. Each column thus receives two sites. The values of $x+y$ are $2j+1,2j-2q+1$ and the values of $x-y$ are $2i+1,2i-2q+1$. Each list runs through every odd offset once. This also proves the arm inequalities and parity condition.

On rotation the two lists combine, giving exactly two sites per designated level in both diagonal projections. The longitudinal levels of opposite arms are disjoint and avoid the transverse levels, since $L-m>2q-1$. To check the remaining axial capacities it is enough that each magnitude $|y|$ occurs at most twice in the east arm, since zero does not occur.

Write $\delta_i=j-i$. The two magnitudes are $q\pm\delta_i$. When $3\nmid q$ the residues $\delta_i\equiv-3i-1\pmod q$ are distinct. Each sign therefore gives no repetition. When $3\mid q$, every $\delta_i$ is $-1$ modulo three. No two are negatives, and each occurs at most twice because $\delta_i$ is strictly decreasing on each of the two index intervals. This proves the four-direction assertion.

The exact mean squares of $x,y$ in this construction are $(q^2-1)/12$ and $(5q^2-1)/4$. They follow from averaging the squared columns and squared odd offsets as in Claim 2. Long oblique lines can occur. A [digit construction](digits/digits.md) limits their size while retaining the four principal constraints. For every sufficiently large side it gives $4hn-O(\sqrt n)$ sites in the strips and at most $O(n^{0.538})$ on any line. Along a sequence of sides the error in the count falls to $O(1)$ and the line bound becomes $O(n^{0.076})$.

### Rounding on the board

Use the origin $(C_0,C_0)$ with $C_0=\lfloor(n-1)/2\rfloor$. Choose the nearest odd $q$ to $hn/2$ and the nearest integer $L$ to $An/2$ with $L+1$ of the desired parity. At even $n$ we use color zero first, then reflect the entire board for color one. These choices give $q=q_0+O(1)$, $L=An/2+O(1)$.

For $n\ge20$ we have $L\ge6q$ and $L+m\le C_0$. Indeed $L\ge An/2-1$ and $6q\le3hn+6$ suffice for $n\ge35$, and below that $q=1$. Also $L+m\le (A/2+h/4)n+1<n/2$. Rounding moves each boundary by $O(1)$ lattice units. Thus a placement as in Claim 1 has all but $O(\sqrt n)$ of the rounded longitudinal and diagonal slots filled by sites in the rounded arms. Only $O(1)$ levels changed at any boundary. This concerns the line counts only. There is no reason to assume that the site choices coincide with the formula.

## Filling the arms in all directions

**Claim 3.** For every odd $1\le q\le19$ and every integer $L\ge12q$, the arms admit a full quarter-turn invariant placement with no three collinear in any direction. The same holds for all parameters from the rounding rule on both colors for $20\le n\le629$, including some smaller ratios $L/q$.

For example, take $q=3$. The east arm, written as offsets $(x,y)$, is
$$
 (-1,-4),\ (-1,-2),\ (0,-5),\ (0,-1),\ (1,-4),\ (1,-2).
$$
This single pattern works for every $L\ge18$. The [other patterns](seeds.txt) are also given as local integer offsets, one row per pattern starting with its width. They were found by searching for two sites per column with prescribed diagonal counts and eliminating triples. Their verification is independent of the search.

### Checking infinitely many separations

For $L\ge6q$ no straight line can meet three distinct arms. Normalize its normal to $(a,b)$ with $\max(|a|,|b|)=1$. On an arm its linear functional differs from the value at the nominal arm center by at most $2q-1$. Any three center values among $\pm aL,\pm bL$ have range at least $L$, greater than $2(2q-1)$.

Check each east arm for triples directly by comparing unoriented primitive directions at each pivot. Any remaining triple can be rotated so that exactly two sites are east. Subtract the east center. The pair is now fixed and the third point is an affine function of $L$, so the determinant of their differences is affine in $L$. The verifier rules out identically zero determinants and records each integral root at least $6q$. The intersection of the forbidden lists at each width gives the separations missed by the library.

For $q=1,3,\ldots,19$ respectively, the first separations from which every larger integer is covered are
$$
 6,\ 18,\ 30,\ 60,\ 88,\ 85,\ 133,\ 140,\ 180,\ 218
$$
within the range $L\ge6q$. These numbers concern the given library. Other patterns might work at smaller separations. The [reflection search](reflection.md) proves that for odd $3\le q\le19$ the arms cannot be filled under the additional symmetry $(X,Y)\mapsto(X,-Y)$ about the chosen origin.

### An obstruction on side 28

The rounding rule at 28 uses $q=1,L=11$ on the even color. The eight offsets about $(13,13)$ are $(\pm1,\pm11)$ and $(\pm11,\pm1)$, with independent signs. They form a legal set. Exclude these sites and every other site on a line they determine. This leaves 199 candidates for the rest of the placement.

The [certificate](prices.json) gives a unit price $D=32216$ followed by 98 triples $(i,j,w)$. The indices, starting at zero, identify a line by two sites in the lexicographically ordered list of even sites. Pay its nonnegative price $w$ times its remaining capacity, two less the number of prescribed sites on it. At each candidate pay any remaining shortfall from $D$ after adding all incident prices. Each additional selected site is covered to value at least $D$, and all the payments together cost $1119506=34.75D$. Thus at most 34 further sites can be added. Reflecting gives the corresponding obstruction on the odd color.

This certificate excludes only extensions containing the specified eight sites. It leaves the unrestricted question on side 28 open.

### Reproducing the checks

Use Python 3.10 or later with assertions enabled in this directory. The second command prints a sample. The other commands verify the library, the side-28 bound, the reflection obstruction and the digit tables.

~~~sh
python3 -B check.py
python3 -B check.py 501 0 --points
python3 -B price28.py
python3 -B reflection.py
python3 -B digits/verify.py
~~~

For the analytic input see the references in the price proof above. The construction and the finite checks use no numerical optimization in the verification step.

**Additional finite result.** The [independent rounding search](blocks.md) rules out extending any of 16 eight-point placements at side 28, moving the four pairs separately. The printed note above gives the shorter certificate for a single placement.
