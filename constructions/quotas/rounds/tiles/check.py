"""Exact projection checks and tests of the pressure inequalities."""
from fractions import Fraction as Q
from pathlib import Path


def check_tiles(file, K, H):
    data = (Path(__file__).parent / file).read_text().splitlines()
    S = 1000
    assert list(map(int, data[0].split())) == [K, S, H]
    rows = [list(map(int, row.split())) for row in data[1:]]
    assert len(rows) == K // 2 and all(len(row) == K // 2 for row in rows)
    ids = list(range(K // 2))
    ids += ids[::-1]
    a = [[rows[i][j] for j in ids] for i in ids]
    assert all(0 <= a[i][j] < 5*S and a[i][j] == a[j][i]
               for i in range(K) for j in range(K))

    mass = Q(sum(map(sum, a)), S*K*K)
    axial = Q(max(map(sum, a)), S*K)
    diagonal = Q(max(sum(a[i][i+j] for i in range(K-j))
                     for j in range(K)), S*K)
    assert axial <= 2 and diagonal <= 1

    def chord(h, m):
        # Offset l = h*y - m*x. Intersect both tile intervals in m*x.
        return Q(max(sum(a[i][j]*max(0, min(m*(i+1), h*(j+1)-l)
                                     - max(m*i, h*j-l))
                         for i in range(K) for j in range(K))
                     for l in range(-m*K, h*K+1)), m*S*K)

    two, three = chord(2, 1), chord(3, 1)
    assert two < 4 and three < 3
    print(file, "mass", mass, "projections", axial, diagonal, two, three)
    return mass


def arctan(x, k):
    return sum((-1)**i * x**(2*i+1) / (2*i+1) for i in range(k))


# Machin's identity, alternating series bounds.
lo = 16*arctan(Q(1, 5), 10) - 4*arctan(Q(1, 239), 11)
hi = 16*arctan(Q(1, 5), 11) - 4*arctan(Q(1, 239), 10)
assert Q(31415926, 10**7) < lo < hi < Q(31415927, 10**7)


def annulus(a):
    # Upper bound via the series for log((1+a)/(1-a)).
    return (2/(1-a) + 2*sum(a**(2*i+1)/(2*i+1) for i in range(10))
            + 2*a**21/(21*(1-a*a)))


def pressure(H, odd, mixed):
    def p(j):
        return 1-6/hi**2*sum(Q(1, k*k) for k in range(1, j+1))
    P = (2*p(odd)+p(mixed))/3
    d = Q(1, 100000)
    B = 6*H/lo**2*(P+(1-P)*2*d) + 3*d + Q(43200, 10**9)
    assert B < 1
    print("allowed divisors", odd, mixed, "pressure less than",
          (B*10**6).__ceil__(), "/ 10^6")


assert check_tiles("two.txt", 16, 5654) == Q(24809, 16000) > Q(31, 20)
assert check_tiles("three.txt", 24, 6650) == Q(226103, 144000) > Q(157, 100)
pressure(annulus(Q(69, 400)), 1, 0)
pressure(annulus(Q(401, 1000)), 1, 1)
pressure(Q(5654, 1000), 2, 1)
pressure(Q(6650, 1000), 3, 1)
