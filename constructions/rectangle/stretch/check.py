"""Verify the rectangular sweep estimates using rational arithmetic."""
from argparse import ArgumentParser
from bisect import bisect_right
import sys
from fractions import Fraction as Q
from hashlib import sha256
from itertools import accumulate
from math import isqrt
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions.")
here = Path(__file__).resolve().parent
parent = here.parents[1] / 'postpone'
B, S, U, R = 16384, 100000, 1000000, 3840
g = Q(73478515264, 51957118025)
c = Q('1.148121')
k = Q('0.16176')
floor = Q('1.0708')
join = Q('1.61')
slope = Q('0.345')


def root(t):
    return Q(isqrt(t.numerator*10**28 // t.denominator), 10**14)


def evaluate(path):
    head, sums, *rows = path.read_text().splitlines()
    m, v, r = map(int, head.split())
    assert (m, v, r) == (2394224704283, 156419696, 28170)
    assert g*g > 2 and g < Q('1.41422')
    cols = sorted(map(int, sums.split()))
    assert len(cols) == R and sum(cols) == m and min(cols) >= 0
    assert g*max(cols)/(2*R*S) < Q('1.999')
    ps = list(accumulate(cols, initial=0))

    def mass(rt):
        h = bisect_right(cols, 4*rt*R*S/g)
        return (ps[h]*g/(2*R*S) + (R-h)*2*rt)/R

    base, clipped = [], []
    for row in rows:
        mode, *nums = row.split()
        assert mode in ('base', 'clip')
        entry = tuple(map(int, nums))
        assert min(entry) >= 0
        (base if mode == 'base' else clipped).append(entry)
    assert base[0][0] == 3*B//32 and base[-1][0] == B
    largest = Q(15, 2)**2 * Q(3, 32)
    for (i, a, b), (j, f, h) in zip(base, base[1:]):
        assert i < j
        d = Q(j-i, B)
        tangent = Q(max(i*a, i*b, j*f, j*h), B*U) + Q(v,S)*d/16
        largest = max(largest, tangent**2 * B/i)
    assert largest < Q('2.4')**2 and g*g*Q('2.4')**2 < 12
    print(len(base), 'uncapped slopes. Squared envelope at most', float(largest))
    join_margin = Q(1)
    j0, margin, penalty = 19*B//32, Q(1), Q(0)
    for i, j, variation, a, b, f, h in clipped:
        assert j0 == i < j <= B and variation <= 220000000
        j0 = j
        d = Q(j-i, B)
        error = (g*variation/(64*S) + 3/(16*root(Q(i,B))))*d*d
        for t, p in ((Q(i,B), a+f), (Q(j,B), b+h)):
            rt = root(t)
            assert rt*rt <= t
            loss = c*t - t*mass(rt) + g*t*p/(2*U) + error
            margin = min(margin, k*rt*(1-t) - loss)
            if Q(j,B)*join >= 1:
                # The two extra targets after multiplication by t.
                upper_rt = rt + Q(1,10**14)
                assert upper_rt**2 > t
                line = upper_rt*(c*t + slope*(1-t))
                join_margin = min(join_margin, c*t-loss-max(floor*t, line))
            if t < 1:
                penalty = max(penalty, loss/(rt*(1-t)))
    assert j0 == B
    print(len(clipped), 'slope intervals. Required penalty at most', float(penalty))
    print('Endpoint margin at least', float(margin))
    assert margin > Q('0.00000019') and penalty < Q('0.16176')
    # Joining with the quadratic strip proof.
    print('Margin for the area and linear estimates at least', float(join_margin))
    assert join_margin > Q('0.00000019')
    assert (c-floor)**2 < k*k*Q(13**2, 19*32)
    for x, y, z in ((join, Q(2), floor), (Q(2), Q('3.43'), Q('1.0744'))):
        assert z >= floor
        for r in (x,y):
            assert z*z*r > (c + slope*(r-1))**2
    assert c/(1+Q('1.225')) - k > Q('0.354') and Q('1.225')**2 > Q(3,2)
    assert c/(1+Q('1.3')) - k > Q(1,3) and Q('1.3')**2 > Q(32,19)


def middle():
    # The independent 48-strip argument for the range 1.61 to 2.
    sys.path.insert(0, str(here.parent/'quadratic'))
    from ranges import area, verify_pi
    verify_pi()
    l, r, a, *coeff = map(Q, (here/'middle.txt').read_text().split())
    assert (l, r, a) == (join, 2, floor)
    assert len(coeff) == 96 and all(x.denominator == 1 for x in coeff)
    q, p = list(map(int,coeff[:48])), list(map(int,coeff[48:]))
    area(q, p, l, r, a)
    from multiplicity import estimate
    m, cost = estimate(q, p, Q(1))
    # Counting on both ranges.
    cap = Q('.727221')
    assert cost < cap*m**3
    assert (Q(22,7))**2 < 10
    energy = Q('1.039483') - (c**3 - a**3 + (c**4 - a**4)/48)/10
    assert g*6 < 9 and c < Q(6,5)
    assert a - energy > Q('.06075')
    assert cap < Q('.758763')
    assert a - Q('.758763')*Q('1.078')**3 > Q('.12')
    print('Counting exponent at the guaranteed size exceeds 0.06075.')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--upstream', type=Path, default=parent/'upstream')
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    base = args.upstream / 'm160.dat'
    profile = parent/'reordered'/'profile.dat'
    raw = base.read_bytes().replace(b'\r\n', b'\n')
    assert sha256(raw).hexdigest() == '606cfb7c926e3b5c7ab6398dd35b85ce50c65de4421471653bfdac8c618a3b1a'
    signed = profile.read_bytes().replace(b'\r\n', b'\n')
    assert sha256(signed).hexdigest() == '3d972db6e12f8cba0eb67141fdc095c600d2113d877b0a295972974b38ac6ca3'
    h = [list(map(int,l.split())) for l in raw.splitlines()[1:161]]
    assert sum(map(max,h)) == 114738457
    assert Q(114738457,160*S) + Q(5,160) < Q(15,2)
    table = here/'clip.txt'
    evaluate(table)
    middle()
    if args.replay:
        with TemporaryDirectory() as work:
            exe = Path(work)/'clip'
            run(['g++', '-O3', '-std=c++17', '-fsanitize=signed-integer-overflow',
                 '-fno-sanitize-recover=all', here/'clip.cpp', '-o', exe], check=True)
            out = run([exe, base, profile], capture_output=True, check=True)
            assert out.stdout == table.read_bytes()
            print('Slope records reproduced byte for byte.')


if __name__ == '__main__':
    main()
