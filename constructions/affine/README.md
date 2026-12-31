# How many sites can a non-isometric affine map preserve?

[Proof](affine.pdf) · [TeX source](affine.tex) · [Example](example.txt) · [Census](census.txt)

For a no-three-in-line set of one checkerboard color, consider the number of sites that an invertible affine map which changes distances can take to one color of another board of the same size. This number is at most 4m−1, 4m or 4m+2 for sides 3m, 3m+1 or 3m+2 respectively, for all sides at least six. It is always below the proposed target. The argument for general side lengths uses only lattice widths.

At side 28 the maximum is 35. Every source and image attaining it is maximal on its color. The two sets are incongruent. In particular every legal set with at least 36 points admits at most 34 such matches. The calculation uses an auxiliary square with a residue condition modulo three. Residues 0 and 1 have zero and two labeled solutions of size 35 respectively. Rotating the board by 180 degrees exchanges residues 1 and −1.

Run these commands from this directory with assertions enabled.

~~~sh
python3 -B check.py
python3 -B check.py --full
~~~

The first command checks the two recorded auxiliary sets, all triple determinants, the example map, the distance sums, and all 26 lifts and allowed vertical translations for maximality. It does not check completeness of the census.

The second also compiles search.cpp under GCC with libstdc++ and replays all 374,089,995 recursive calls, comparing the entire output to census.txt before checking the lifts. The search has no time or node limit. The only other dependency for these checks is Python 3.10+.

The image file example.pdf is included. To redraw it run python3 plot.py with Matplotlib installed. To rebuild the note run pdflatex affine.tex twice. See also the [Euclidean overlap bounds](../isometries.md).
