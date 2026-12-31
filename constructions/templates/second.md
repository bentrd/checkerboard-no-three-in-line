# A quadratic refinement with no conic enumeration

The optional `second.py` imports `seeded.py`. Run
`python3 -B test_second.py` to check the refinement. In the following
calculation all probabilities at a vertex i condition on its occurrence.

Let D be the induced degree of i and let r be the number of seeds.
The conic yields no collinear triple of eligible sites, so each seed
line through i contributes at most one neighbour. Thus D ≤ r. Write
t = E D and b = E binom(D,2). For any integer q≥0 and d in {0,…,r},

```
1/(d+1) = (2q+2−d)/((q+1)(q+2))
        + (d−q)(d−q−1)/((q+1)(q+2)(d+1)).
```

The second term is nonnegative. Replace d+1 in its denominator by r+1
and take expectations to obtain

```
F_q = (2q+2−t)/((q+1)(q+2))
    + (2b−2qt+q(q+1))/((q+1)(q+2)(r+1)).
```

Use the largest F_q for 0≤q<r, using q=0 if r=0. Taking q=floor(t)
(or r−1 at t=r>0) gives at least the first-moment interpolation. This
improves the Caro–Wei guarantee using the same conic and greedy search
as before. As usual multiply the sum by (p−1)/p², round up and add r.

### Sharpness given the two moments

The quadratic lower bound is optimal given only r,t,b and integer
support. For t<r, reweight the probability of d by (r−d)/(r−t).
This is a distribution on 0,…,r−1 of mean

```
s = ((r−1)t−2b)/(r−t).
```

Set q=floor(s). Replace this reweighted distribution by the one
with the same mean supported on q and q+1. If q=r−1 there is only
one reweighted value and the original law already has support in
{r−1,r}. Otherwise undo the reweighting on q and q+1 and place
the residual mass at r. The residual is nonnegative because it is

```
E[(D−q)(D−q−1)] / ((r−q)(r−q−1)).
```

Indeed the resulting signed weights sum to one and preserve both
E(r−D) and E[D(r−D)], hence both given moments. The polynomial in
the numerator vanishes at q and q+1. The constructed distribution
attains equality in F_q since its only other support point is r.
For t=r, D=r surely. This sharpness refers to the abstract moment
problem, which allows more distributions than the geometry might.

## Computing b

Given occurrence of i, write U,V for its translated u,v residues.
They are uniform on the (p−1)² ordered pairs of nonzero residues.
For each graph neighbour, write h,j for its offsets from i in u,v.
Its event is

```
h V + j U + h j = 0.
```

Ignore neighbours with exactly one offset zero. Let z count those
with both zero. The remaining g generic neighbours each occur for
p−2 translations. Two generic events with equal offset pairs
coincide. With unequal pairs they occur together precisely once
if h, j and h/j are all different between the two neighbours,
and never otherwise. Indeed different slopes give a unique affine
intersection. That intersection has a zero coordinate exactly when
one of the offsets is shared. Equal slopes and unequal offset pairs
give parallel distinct lines.

Write C(x)=binom(x,2), E for the count of unordered equal generic
pairs, and H,J,S for counts of pairs agreeing in h, j and h/j,
respectively. Agreement in any two of these implies equality in all
three. Thus C(g)−H−J−S+2E pairs intersect exactly once in the torus.
Consequently

```
(p−1)² b = C(z)(p−1)² + (zg+E)(p−2) + C(g)−H−J−S+2E.
```

All counts use frequency tables. The calculation takes linear time
in the total number of vertex–seed incidences and neighbour incidences,
apart from modular arithmetic.

## Two seeds

The graph on any conic is a union of two matchings, hence consists
of isolated vertices, paths and even cycles. Greedy takes every
isolated vertex, and at least half the vertices in each nontrivial
component. In a path it chooses an endpoint, and the first choice
in an even cycle leaves a path on an odd number of vertices. Thus
each vertex can be credited in expectation with

```
(1 + Pr(D=0))/2 = (2−t+b)/2.
```

The last improvement credits vertices according to a global bound
on the total size of the greedy independent set.

## Strict improvements

For 28×28 on even colour, p=17, the following are guaranteed total
sizes. These cases are checked in `test_second.py`.

| Prescribed seeds | Interpolation | Quadratic | With two-seed rule |
|---|---:|---:|---:|
| (5,23), (16,20) | 20 | 20 | 21 |
| (13,15), (20,6) | 19 | 20 | 20 |
| (2,22), (3,27), (25,7) | 20 | 21 | 21 |
| (6,12), (3,15), (7,25), (18,18) | 18 | 19 | 19 |
