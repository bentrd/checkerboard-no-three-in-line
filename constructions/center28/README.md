# Central triples on the 28 by 28 board

Let a legal set consist of 43 sites on a single checkerboard colour
with no three collinear. Define the depth of a site to be
$e(x,y)=\min(x,y,27-x,27-y)$. Then the three largest depths have
sum at most **36**. In particular, if both sites of the prescribed
colour in the central 2 by 2 square occur, every other site lies
outside the central 6 by 6 square.

The additional search in outer mode shows that the central 4 by 4
square always contains **at most two sites**. This includes the case
where neither site of the central 2 by 2 square is used.

The argument enumerates its own 18 diagonal profiles. It does not
require the prior large search ledgers. The profile IDs allow
comparison with the other side-28 checks.

## A budget for central sites

Reflect one coordinate if necessary to put all points on the even
colour. Give the 28 sum diagonals the odd labels $S=x+y-27$ and
the 27 difference diagonals the even labels $H=x-y$. Write $d_h$
for the number of selected sites on the corresponding diagonal.
For a coordinate let $a(x)=\min(x,27-x)$, so the two boundary
distances of a site are $a(x),a(y)$. Denote the smaller by $e$
and the larger by $f$. Then

$$
 |S|+|H|=27-2e,\qquad \max(|S|,|H|)=27-e-f .
$$

For an integer width $0\le w\le 13$, charge each unused axial slot on
level $x$ or $y$ the price $(w-a)_+$. There are two slots per
axial level. Their total price before selection is $4w(w+1)$.
Assign each selected point the nonnegative cost

$$
 (e-w)_+ + (w-f)_+ - (w-e-f)_+ .
$$

The last two terms have nonnegative sum. Equivalently, the site cost
is $e-w+(w-a(x))_+ +(w-a(y))_+ -(w-e-f)_+$. The last subtraction
is also the sum of $(w+|h|-27)_+$ on the two incident diagonal
labels, since at most one term is positive. Adding site costs and
vacant slot charges therefore gives exactly

$$
 B_w = 4w(w+1)-43w+
 \frac{1161-\sum_h (|h|+2(w+|h|-27)_+)d_h}{2}.
$$

The identity extends to a square of side $n$ and a set of size $m$
for $0\le w\le\lfloor(n-1)/2\rfloor$. Replace 43 by $m$, 27
by $n-1$, and 1161 by $m(n-1)$. Count labels from the two families
separately even when their numerical values agree.

At side 28, the sum of the three greatest depths is at most
$15+B_5$, and any three sites in the central 4 by 4 square cost
at least 21 in this budget. Hence

* A sum of at least 37 requires $B_5\ge 22$.
* Three sites of depth exactly 12 require $B_5\ge 21$.

Three sites of depth at least 12 with any one deeper than 12 are
already covered by the first condition.

## Independent enumeration

Put $P(h)=|h|+2(|h|-22)_+$. The weaker condition requires
$\sum_h P(h)d_h\le929$. For each family, take its labels in order
of increasing penalty with two slots per label. The cheapest 43 slots
cost 463 for the odd labels and 462 for the even ones. Each family
therefore lies within four of its own minimum. In `center.py`,
`words` tries populations 0, 1 and 2 at every label and prunes
only with the cost of the cheapest remaining slots. Sign reversal
of either family independently preserves depth and colour by
reflection in one of the two main diagonals. Retain the orientation
with nonnegative first moment, and in a tie the lexicographically
smaller word. Combining the two lists gives 13 pairs at budget 21,
four at 22 and one at 23. The program checks equality with
`profiles.txt` as a set, independently of profile IDs.

There is a useful elementary bound for larger central squares.
The same minima of 463 and 462 apply at width 4, since none of
the cheapest slots has a label of magnitude above 22. Hence
$B_4\le26$. A site in the central square of side $28-2j$ costs
at least $j-4$ for $j>4$. For example, the central 14 by 14
square contains at most eight sites. Here are the bounds for
$7\le j\le12$, using the search only in the final column.

| Central side | 14 | 12 | 10 | 8 | 6 | 4 |
|---|---:|---:|---:|---:|---:|---:|
| Upper bound | 8 | 6 | 5 | 4 | 3 | 2 |

## Exhaustive completion

The C++ code uses the [fixed diagonal search](../unsplit28/README.md).
Its first seven price vectors use $2B_w$ for widths 3 through 9.
The other nine are the first nine standard prices of the individual
search. The checker verifies nonnegativity on every site and axial
vacancy, so their source has no effect on validity.

The 18 eligible sites in the central 6 by 6 square are ordered
lexicographically from 0. No site has depth above 13, so every
triple of total depth at least 37 lies in this square. For each of
the five high-budget profiles, top mode tries all 46 such triples.
For all 18 profiles, outer mode tries the 20 triples selected from
the six sites of depth 12. Each triple is placed in increasing order
before the usual exhaustive recursion. At each step reject a site
only if already excluded, or if its price exceeds a remaining
budget. For each choice, remove that site, all other sites on
newly full lines, and all sites collinear with any previous point
and the new one. The recursion needs no further geometric assumption.

Each ledger row gives the profile ID, the three zero-based central
indices and the number of recursive calls. A zero count means one
of the three initial choices failed. Reaching size 43 prints the
site indices and exits with status 42. There is no node limit.
Top mode took 9,037,604 visits. Outer mode took 49,274,410 visits,
for a total of 58,312,014.

## Replay

Run from this directory with Python 3.10 or later, GCC with libstdc++
and a CPU supporting AVX-512BW and AVX-512DQ. Keep assertions enabled.

```
python3 -B center.py
```

The only file read outside this directory is `sieve28/cuts.txt`.
Use `--root /path/to/checkerboard-lower` if needed. For a smaller
test, pass `--mode top`. To inspect or check the other case separately,

```
python3 -B center.py --mode outer --emit > input
g++ -DOUTER -O3 -march=native -std=c++17 center.cpp -o center
./center < input | cmp - outer.txt
```
