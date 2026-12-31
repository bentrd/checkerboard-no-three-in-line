# Squares in diagonal coordinates

Every hypothetical legal 43-set on side 28 has at least the following number of sites inside some square of $k$ consecutive levels in each diagonal family. Each value of $k$ permits a separate choice of position.

| $k$ | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| At least | 8 | 12 | 16 | 19 | 23 | 27 | 30 | 33 | 36 | 38 | 40 | 41 | 42 | 42 | 43 |

Use the even color after reflecting one coordinate if needed. The coordinates $u=(x+y)/2$ and $v=(x-y)/2$ are integer and preserve collinearity in both directions. Each entry thus describes a subset of a no-three-in-line placement on an ordinary $k$ by $k$ integer square. Back on the original board these are diamonds whose centers may move. The table gives lower bounds conditional on a 43-set. It does not assert attainability.

For a list $a$ of level counts let $W_k(a)$ be the largest sum on any $k$ consecutive levels. For the two diagonal lists $a,b$ choose maximizing intervals independently. At least
$$
                      W_k(a)+W_k(b)-43
$$
sites are in their product by inclusion and exclusion. Each sum ignores the reversal chosen for storing the list. Minimize this bound over the surviving pairs of lists.

## A general comparison

For a placement of size $m$ on one color of any square, write $W_k$ for the greatest mass of $k$ consecutive levels in a diagonal family, extending its counts by zeros. Put $e_k=2k-W_k$. Taking the best two intervals gives a $k$ by $k$ square containing at least
$$
                     4k-m-e_k^{(1)}-e_k^{(2)}
$$
of the sites, where superscripts refer to the two families. In each family $e_k$ is nondecreasing. Thus one computation at $k$ gives a bound for every smaller window size as well.

For $m\ge\lfloor\alpha n\rfloor-1$, put $K=\lfloor\alpha n/2\rfloor$. The [concentration estimate](../geometry/dyadic.pdf), Section 6, implies $e_K^{(1)}+e_K^{(2)}=O(\sqrt n)$. The central intervals there differ in length from $K$ by at most a constant number of levels. The same diagonal price bound shows $m\le\alpha n+O(1)$. Now for every $K/2\le k\le K$, some $k$ by $k$ square contains at least $4k-\alpha n-O(\sqrt n)$ sites. The error is uniform across sizes.

In fact the square at $K$ can be chosen once so that **every** $k$ by $k$ subsquare inside it obeys the preceding lower bound. Each subinterval inherits at most the total vacancies of the containing interval. This is a geometric requirement on candidates. It gives no way to extend an arbitrary dense placement in a smaller square.

## Checking the counts

Use [the principal ledger](../sieve28/moment.md) together with its underlying replays to verify the starting list of 54,769 IDs. The only ID in that list giving less than 16 at $k=15$ is 41274. Exactly six IDs give less than 42 at $k=25$, namely 40538, 40539, 42801, 42802, 42925 and 42926.

The [additional ledger](cases.txt) has 7 exclusions totaling 300,178,174 visits. The remaining count for the full square is 54,762. This tally is separate from the [27 by 28 cases](../rectangle/guided/README.md). Each row uses exactly the [guided search](../guided28/README.md) with the same five fields, the same price and orientation checks and no restrictions on empty edges. The adjacent input files carry the chosen profiles and price vectors. The record is a claim of exhaustive search, verified by the full replay.

Run from this directory with assertions enabled and the requirements of the guided search.

~~~sh
python3 -B check.py --inputs-only
python3 -B check.py
~~~

Both commands rebuild the earlier lists in records-only mode, check the population and price inputs, and compute the table. The second also compiles and repeats the additional exhaustive searches. For separately generated input files from the same release one may use the following sequence.

~~~sh
python3 -B ../sieve28/check.py --emit >profiles
python3 -B ../sieve28/moments.py --all-prices --records-only --emit >living
python3 -B check.py --profiles profiles --living living --inputs-only
~~~
