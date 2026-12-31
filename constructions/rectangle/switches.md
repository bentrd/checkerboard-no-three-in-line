# Exactly when four margins have a signed integer lift

This note specializes the switching-polynomial method from discrete tomography to one color of a square grid. See e.g. L. Hajdu and R. Tijdeman, *Algebraic aspects of discrete tomography*, J. Reine Angew. Math. 534 (2001), 119–128. The proof here is self-contained.

Take an integer side n ≥ 4, coordinates 0 to n−1, and color q given by x+y ≡ q (mod 2), with q either 0 or 1. Put u=(x+y−q)/2 and v=(x−y−q)/2, so x=u+v+q and y=u−v. Write X,Y,U,V for the integer margins, indexed only by lines that meet this color. Write X[k] for the kth moment, i.e. the sum of x^k X_x, and so forth.

**Claim.** An integer array of signed site weights with these four margins exists exactly when the following conditions hold.

* All four totals agree, say K.
* X[1]=U[1]+V[1]+qK and Y[1]=U[1]−V[1].
* X[2]+Y[2]=2(U[2]+V[2])+2q(U[1]+V[1])+q²K.
* The alternating sums of X and Y differ by the factor (−1)^q.

In fact there is exactly one such signed array supported in the frame x≤3 or y≤2 or y=n−1. For n=28, either color has 392 sites, 111 margin entries, rank 104, and a 288-dimensional integer kernel. Thus a test of additional congruences using only the unrestricted signed margin map cannot discard a profile satisfying the listed identities. Any gain must exploit a restriction such as zero sites, bounds, or noncollinearity.

## Proof

The key observation is that every nonempty subset of the frame has a singleton among the four families of lines. Suppose otherwise.

1. Any frame point with x+y ≥ n+2 lies on y=n−1. Its sum line is a singleton. Thus all selected sites on y=n−1 have x≤2.
2. If the largest occupied x-coordinate is m≥4, its only available positions have y≤2. Since x+y has fixed parity, at least two positions in that column force y=0 and y=2. But (m,0) uniquely maximizes x−y.
3. All occupied positions therefore have x≤3. The row with the largest occupied y-coordinate must occupy either x=0,2 or x=1,3. In the first case its x=0 site uniquely minimizes x−y. In the second case its x=3 site uniquely maximizes x+y.

This proves the observation. Successively delete singleton sites and record the corresponding lines. The margin matrix restricted to the frame has a triangular square minor with unit diagonal. For prescribed margins the signed weights can be recovered in this order, giving each site the remaining mass of the recorded line and subtracting that amount on all four incident lines.

Write e=(n mod 2)(1−2q). There are (n²+e)/2 sites. The rectangle omitted from the frame contains ((n−4)²−e)/2 sites, since it is an (n−4)-square whose bottom left corner (4,3) has odd parity. Hence the frame size is 4n−8+e. The total number of margin entries is 4n−1+e. The seven identities in the claim are necessary and independent over the rationals. For independence use the four independent functions 1,x,x²,(−1)^x on the X entries first, then the Y entries and the remaining constant rows. The permitted rational right hand sides thus have dimension exactly the frame size. As the triangular minor already attains this rank, the seven conditions suffice for a rational lift on the frame. The recovery algorithm uses only integer subtraction, proving the signed integer claim.

## Rectangles and a uniqueness consequence

The same argument works on 0≤x<M and 0≤y<N with 4≤M≤N. Use the same frame with top row y=N−1. The first step still works because x≤M−1 and y≤2 imply x+y≤N+1. Put e=(M mod 2)(N mod 2)(1−2q). The board contains (MN+e)/2 sites, the omitted rectangle contains ((M−4)(N−4)−e)/2 sites, and the four margin vectors have 2(M+N)−1+e entries in total. Thus the rank is 2(M+N)−8+e and exactly the same seven identities suffice.

Every array with prescribed margins is determined by its values off the frame. Two distinct arrays with the same margins must differ on at least eight sites. Indeed, the nonempty support of their difference cannot be collinear because some projection would then be injective. Every extremal line in each of the four directions must meet that support in at least two points, producing eight distinct edges of its convex hull. In particular two distinct 43-sets with the same four margins share at most 39 sites.

## A local basis of switches

The frame proof needs no polynomial algebra. For a useful kernel description, encode site weights by Laurent monomials z^u w^v. The polynomial

    g=(1−z)(1−w)(z−w)(1−zw)

gives a switch with zero margins, as seen by substituting (z,1), (1,w), (t,t) and (t,t^{-1}). Its nonzero coefficients are eight units. For every omitted site (x,y) of the board shift g so that its lexicographically leading monomial −z³w² falls on that site. The relative coordinate ranges of the eight terms measured from the leading site are [−4,0] in x and [−3,1] in y. Thus every such switch stays on the board. The leading sites are distinct. Eliminating omitted sites in descending lexicographic order (u,v) by subtracting integer multiples of the corresponding switches takes every integer array to the unique frame array with the same margins. This proves that the switches form an integer basis of the kernel. The unit pivots on the frame and the switches also work modulo every integer greater than one.

## When sites are forbidden

Let T be the integer matrix of switch columns. If D is the set of forbidden sites, choose any signed lift L of the prescribed margins, for example the unique frame lift. A signed lift avoiding D exists exactly when the small system

    T[D,:] h = −L[D]

has an integer solution. Over a field the same statement applies to any right hand side having an unrestricted lift in that field. In particular a deleted row incident to only one remaining switch variable can be removed with that variable by substitution, since its nonzero coefficient is a unit. The remaining system tests the additional linear conditions due to the actual holes. A signed solution still need not yield an array with entries 0 and 1, or one avoiding collinear triples.
