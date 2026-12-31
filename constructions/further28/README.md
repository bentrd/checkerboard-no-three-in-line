# Twenty-eight additional 42-point placements

Run python3 -B further28/verify.py from the project root. The script tests the lists in forty2.json by determinants, checks maximality against every unused site, and compares squared-distance multisets with the 388 earlier inputs collected in [pools](../pools/check.py). The site indices in boards.txt use 14x + floor(y/2) for the even color and zero-based coordinates.

The additions and their color-preserving images give 112 more placements, bringing the totals to at least 500 per color and 188 Euclidean congruence classes. Reflection of one coordinate carries the examples to the other color. The claims about mixing two inputs or moving their points independently concern the earlier 388 inputs only.

Each 43-point candidate in near.json contains exactly one collinear triple. The triples lie respectively on x+y = 24 and x−y = −2. Deleting any one of the three sites gives one of the 500 legal placements. Transposition also forces the restriction on x−y = 2. In combination with the [six earlier lines](../harvest28/README.md), eight individual lines are required in any fixed subfamily of the original line restrictions excluding all 43-point placements on the even color. The candidates themselves violate the no-three rule.
