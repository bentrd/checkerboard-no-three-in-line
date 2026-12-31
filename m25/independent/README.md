# Independent partial cross-check for 39 points

The search excluded 65 of the 85 diagonal profile pairs returned by
`../profiles.py`. The two programs share that profile enumeration. This
C++17 implementation uses its own integer prices and search procedure.

| Parity | Excluded | DFS calls in excluded cases | Incomplete profile IDs |
| --- | ---: | ---: | --- |
| 0 | 35 / 42 | 6,898,500 | 0, 2, 3, 4, 7, 10, 36 |
| 1 | 30 / 43 | 3,250,040 | 0, 1, 3, 4, 5, 8, 9, 12, 16, 25, 27, 28, 41 |

From this directory, use Python 3 and GNU C++17 with assertions enabled.

```sh
PYTHONPATH=.. python3 inputs.py
g++ -O3 -march=native -std=c++17 independent.cpp -o check
(./check 0 -1 3000000 && ./check 1 -1 3000000) | cut -d' ' -f1-4 > replay.txt
diff -u results.txt replay.txt
```

Arguments are parity, zero-based profile ID (`-1` for all), and optional
DFS limit (default unlimited). Results give parity, ID, status and DFS calls.
Zero calls means the initial filters sufficed. `TIMEOUT` counts the first call
over the node limit and makes no claim about that profile. A quick example
is `./check 0 18`. The saved results combine a 300,000-call run with a fresh
3,000,000-call run for each unfinished case.

## Checks and pruning

* Each axis has 11 vacancies relative to a capacity of two at every coordinate.
  Their sums and joint sum of squares follow from the fixed diagonal profiles
  by adding and subtracting the coordinates and using
  `(x+y)^2 + (x-y)^2 = 2(x^2+y^2)`. The numbers of vacant odd slots agree
  on the even board and sum to nine on the odd board. The search enumerates
  compatible vacancy patterns using these identities and the common profile
  budget. They give lower and upper occupancy bounds for each row and column.
* `inputs.py` checks the stored signed weights exactly. Each site on occupied
  diagonals costs the sum of its four line prices, which is nonnegative.
  The sum of chosen costs plus row and column vacancy charges must equal the
  profile's fixed cap. The optional generator `dual.py` uses SciPy to propose
  weights. Reproduction uses the supplied integer weights directly.
* DFS chooses a line that still needs a point and branches on the first
  available point selected there. Siblings exclude earlier choices. A point
  closes every saturated line and rules out all sites collinear with itself
  and a previously chosen point. The search charges inevitable vacancies
  before excluding unaffordable candidates. These vacancies cannot disappear
  as the search descends.
