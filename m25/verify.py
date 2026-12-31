"""Check 38 <= D_mono(25, p) <= 39 for each checkerboard color.
Uses only Python 3's standard library. Coordinates run from -12 to 12.
"""
from itertools import combinations, product

# Half of each construction. Reflect through the origin for the other half.
half = [
    [(8,0),(5,9),(12,-6),(12,-4),(6,8),(6,12),(11,1),(11,5),(9,7),
     (1,-11),(7,-5),(0,4),(2,-12),(7,-11),(9,9),(2,-8),(10,2),(10,-10),(8,-6)],
    [(8,-11),(11,6),(9,10),(11,4),(6,-11),(6,1),(5,12),(1,10),(7,8),
     (1,12),(10,-5),(5,8),(8,-7),(12,-1),(0,9),(12,-5),(3,6),(10,-9),(4,-7)]
]
# A weights rows and columns. B weights diagonals whose intercept has parity p.
certificates = [
    ([0,0,0,0,0,3,8,15,24,35,48,63,80], [138,136,130,120,106,93,80,66,48,26,0,0,0], 234),
    ([0,0,0,0,0,2,3,6,8,12,15,20,24], [35,34,32,29,25,22,18,13,7,0,0,0], 62)
]

def check(condition):
    if not condition:
        raise ValueError("Invalid certificate")

axis = range(-12, 13)
for p, (A, B, d) in enumerate(certificates):
    allowed = {(x,y) for x,y in product(axis, repeat=2) if (x+y) % 2 == p}
    points = set(half[p]) | {(-x,-y) for x,y in half[p]}
    check(len(points) == 38 and points <= allowed)
    for (a,b), (c,e), (f,g) in combinations(points, 3):
        check((c-a)*(g-b) != (e-b)*(f-a))

    check(d > 0 and min(A+B) >= 0)
    for x,y in allowed:
        check(A[abs(x)] + A[abs(y)] + B[abs(x+y)//2] + B[abs(x-y)//2] >= d)
    # Two families of each kind. Each line contains at most two points.
    bound = 4 * (sum(A[abs(k)] for k in axis)
                 + sum(B[abs(k)//2] for k in range(-24+p, 25, 2)))
    check(bound // d == 39)
    # One unused slot on an outer row or column costs A[12] in lost weight.
    check(0 <= bound - 39*d < A[12])
    print(f"At 39 points each side must contain two, since {bound-39*d} < {A[12]}.")
    print(f"Parity {p} passed. 38 points, 8436 triples, {len(allowed)} sites, upper bound {bound}/{d} < 40.")
# An odd half-turn symmetric set of size >= 3 has the origin and an
# opposite pair, which are collinear. Thus the symmetric optimum is 38.
