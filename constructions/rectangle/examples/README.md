# Search on 27 by 28

All sites have x from 0 to 26, y from 0 to 27 and x+y even. Index a site by 14x + floor(y/2). The largest sets found in these trials on the rectangle have 41 sites. The trials do not give upper bounds.

## Check the data

Run `python3 -B verify.py` here with Python 3 and the standard library. The four files needed are verify.py, distinct, unique41 and near42. There are at least 639 labeled 41-point placements per color in at least 316 Euclidean congruence classes. The 62 near-placements force 40 individual lines in eight directions.

Each row of distinct is one legal set of size 41. The rows have different multisets of pairwise squared distances. Each row of near42 is a size-42 set with just one forbidden triple. A fixed subfamily of ordinary Euclidean line constraints excluding all size-42 placements on the rectangle must contain the line of each such triple. The code counts distinct required lines. Reflection in x=13 preserves the color and rectangle. Reflection in y=13.5 gives the corresponding data for the odd color.

The file unique41 contains one representative of each sampled legal set of size 41 modulo reflection in x=13. The first entry in each row is the size. The file distinct keeps one row for each different distance multiset.
