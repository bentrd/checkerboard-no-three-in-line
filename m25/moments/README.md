# Independent moment checks

From the checkerboard directory, run `python -m moments.moment`. Run
`PYTHONPATH=. python moments/shifted.py` after generating `input0.txt` and
`input1.txt`. Both checks require only the Python standard library.

For 39 points, write D and E for the diagonal intercept multisets x+y and
x−y. Each axis has 50 slots, of which 11 are vacant. The sums of the
vacant x and y slots are −(ΣD+ΣE)/2 and −(ΣD−ΣE)/2. Their combined sum of
squares is 5200−(ΣD²+ΣE²)/2.

Each axis has 24 odd slots. On color zero the odd vacancy counts agree.
On color one they sum to 48−39 = 9. Also y is odd exactly when D and E
belong to different residue classes modulo 4. If h and H count entries
in the first residue class for each multiset, the number of mismatches
lies between |h−H| and min(h+H, 78−h−H), with parity h+H.

The dynamic program tracks slot counts, sums, sums of squares and odd
counts separately on each axis, retaining the minimum vacancy weight.
Then it pairs compatible states using these identities. This is a
necessary condition for a configuration, so passing cannot prove existence.

On the initial 85 profiles, 24 even and 28 odd profiles pass. All 33
profiles surviving the stronger shifted certificates also pass. This
check is independent of the exhaustive geometric search and is optional.
