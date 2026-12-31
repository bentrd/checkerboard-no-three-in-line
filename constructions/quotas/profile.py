"""Exact numerical inequalities for Sections 15–17 of quotas.tex.

Python 3.10+ and the standard library suffice. The asymptotic transfer and
probability theorem are mathematical proofs and are not checked here.
"""
from fractions import Fraction as Q


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def log_lower(d, terms=10):
    """Lower bound on log(1 + 1/d) from 2 arctanh(1/(2d+1))."""
    check(d >= 1, 'positive log argument')
    return 2 * sum(Q(1, (2*a+1)*(2*d+1)**(2*a+1)) for a in range(terms))


def half_integral_upper(c, i):
    """Index i runs from one to five. All logarithm coefficients are nonpositive."""
    total = sum(v*v for v in c[:i])
    for j in range(1, i):
        coefficient = c[j-1] * (sum(c[j:i]) - (i-j)*c[j-1])
        check(coefficient <= 0, 'log coefficient')
        total += coefficient * log_lower(i-j)
    return total / len(c)


def atan_series(d, terms):
    return sum(Q((-1)**a, (2*a+1)*d**(2*a+1)) for a in range(terms))


def main():
    pi_lower = Q('3.14')
    check(pi_lower < 16*atan_series(5, 6) - 4*atan_series(239, 5), 'Machin bound')
    c = [Q(t) for t in ('4', '2.28', '1.66', '1.37', '1.19')]
    a = Q('1.67')
    w = Q('0.085')
    mass = sum(c)/5
    check(mass == Q('2.1'), 'envelope mass')
    check(c[-1] > 2*a*w, 'positive profile')
    for i, density in enumerate(c[1:], 2):
        lo, hi = density/2 - a*w**2, density/2
        if i == 2:
            check(Q('1.12') < lo <= hi < Q('1.15'), 'second strip')
        else:
            check(Q('0.57') < lo <= hi < Q('0.84'), 'later strips')
    check((Q('0.8')-w)*a > c[-1], 'diagonal correction')
    diagonal = mass - w*c[-1]
    check(diagonal == Q('1.99885') < 2, 'diagonal cap')
    bound = mass/2 - Q('0.8')*a*w**2
    check(bound > Q('1.0403'), 'real total')
    print('Real coefficient at least', bound, float(bound))
    print('Diagonal envelope at most', diagonal, float(diagonal))
    for j in range(1, 6):
        half = half_integral_upper(c, j)
        check(half < Q('3.286') < pi_lower**2/3, 'row risk')
        print('Endpoint', j, 'upper bound for J/2', float(half))
    r = Q(1, 20)
    cross = 64*(2*r-r*r)
    check(cross == Q('6.24') < 2*pi_lower**2/3, 'cross risk')
    print('Cross upper bound for J', cross, float(cross))
    print('PASS rational inequalities')


if __name__ == '__main__':
    main()
