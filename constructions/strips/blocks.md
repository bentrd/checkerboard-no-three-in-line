# Four pairs on side 28

Consider the following way to round the four arms on side 28. Take the even color in $\{0,\ldots,27\}^2$. Choose
$$
      x_1,y_1\in\{2,3\},\qquad x_2,y_2\in\{24,25\}.
$$
Include both sites on each column $x_1,x_2$ with ordinate between 12 and 15, and both sites on each row $y_1,y_2$ with abscissa between 12 and 15. All other sites are free. The narrow coordinate of each arm can thus be chosen independently, including choices that destroy all symmetries.

**Claim.** None of the 16 sets of eight prescribed points can be part of a legal placement of size 43. The same holds on the other color by reflection in $x=13.5$. The [short price certificate](price28.py) for $(2,24,2,24)$ remains a separate proof for one of these choices.

## Reproduction

The [verifier](blocks.cpp) requires GCC and a CPU with AVX-512F and AVX-512VPOPCNTDQ. Keep assertions enabled.

~~~sh
g++ -std=c++20 -O3 -march=native blocks.cpp -o blocks
./blocks > replay.txt && diff -u counts.txt replay.txt
~~~

Each line lists $x_1,x_2,y_1,y_2$, then visits, forced steps and binary branches. A success independently checks all triples, prints the selected indices and exits with status 42. A completed run with exit status zero exhausts all cases.

Swapping the two coordinates exchanges the two ordered pairs. A half turn simultaneously sends each $(a,b)$ to $(27-b,27-a)$. In the order $(2,24),(2,25),(3,24),(3,25)$ the latter operation exchanges the first and fourth and fixes the other two. Keeping the lexicographically first image leaves seven cases.

## Search proof

Index the 392 even sites by $14x+\lfloor y/2\rfloor$. Use exact determinants to form every distinct line of three or more sites. Store the sites of the line as a bit mask, accessible by any pair on that line. For pairs whose line has only two sites the mask is empty. When adding a site remove it from availability and remove all sites on its lines with previously chosen sites. First insert the eight prescribed sites, checking availability at each step. This enforces the full no-three-in-line rule, including directions other than the ones used for pricing.

For an upper bound start with the rows, columns and both principal diagonal families. Add the lines containing exactly one of the eight sites and at least two available sites. Drop a constraint whenever its remaining capacity covers every available site on the line. All remaining capacities $c_l$ are 1 or 2. At each node let $R$ be the number of additional sites needed and set $F=65536$. For nonnegative integer prices $w_l$ define
$$
 d_i=F-\sum_{l\ni i}w_l,\qquad
 B=\sum_l c_lw_l+\sum_{i\text{ available}}\max(0,d_i)-FR .
$$
For any completion with exactly $R$ new sites, $B$ equals the sum of unused capacity times price, positive deficits $d_i$ on omitted sites and $-d_i$ on included sites of negative deficit. This gives three tests.

* If $B<0$, the node is impossible.
* If $d_i>B$, include $i$.
* If $d_i<-B$, omit $i$.

All omissions of the third kind and one forced inclusion can be performed together. The price update and choice of branch site are heuristics. Where nothing is forced, visit both children. Each step fixes at least one decision. The search has no visit or time cutoff.

Every price is clipped to $[0,4F]$. Each site has at most 127 incident lines by direct check. There are at most $111+8\cdot127=1127$ priced lines. The sum of absolute contributions to $B$ is at most $(8\cdot1127+392+43)F$, since positive deficits cannot exceed $F$. Absolute deficits are bounded by $508F$, and branch scores by $3\cdot508F+127(4F+11000)$. The update sums at most 28 terms of size at most 20000 before subtracting at most 40000. All fit signed 32-bit integers. Visits and branch counts use 64-bit counters.
