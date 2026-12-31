"""Finite rational checks for rows.tex. Python 3 standard library."""
from fractions import Fraction as Q
from math import gcd

weights = {2: 63, 3: 60, 5: 18, 7: 99}
gamma = {1: 220, 2: 39, 3: 25, 4: 16, 5: 17, 6: -9,
         10: -9, 12: -8, 15: -7, 20: -4, 30: 3, 60: 2}


def divisors(q):
    return [d for d in range(1, q+1) if q % d == 0]


def prime(p):
    return len(divisors(p)) == 2


def mobius(q):
    if any(q % (d*d) == 0 for d in divisors(q)[1:]):
        return 0
    return (-1)**sum(prime(p) for p in divisors(q))


def ramanujan(q, t):
    return sum(d * mobius(q//d) for d in divisors(gcd(q, t)))


def weight(q):
    value = Q(1, q)
    for p in divisors(q):
        if prime(p):
            value *= Q(p,p+1)
    loss = sum(Q(m,240)*(1 if q % (p*p) else Q(p-1,p))
               for p,m in weights.items() if q % p == 0)
    return value * (1 - loss)


if not __debug__:
    raise RuntimeError('Assertions must be enabled.')
assert sum(weights.values()) == 240 and min(weights.values()) > 0
assert all(60 % q == 0 for q in gamma)
for q in range(1,61):
    assert weight(q) <= Q(1,12) + Q(gamma.get(q,0),240), q
values = [sum(v*ramanujan(q,t) for q,v in gamma.items()) for t in range(60)]
assert max(values) == 291
print('Maximum over 60 residues', max(values))
print('Values at divisors', [(d, values[d%60]) for d in divisors(60)])
risk = 8*6/Q('3.14')**2 * (Q(1,12)+Q(291,2400))
print('Upper bound on the leading risk coefficient', risk, float(risk))
assert risk < Q('0.997')
