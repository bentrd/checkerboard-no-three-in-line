"""Rational upper bounds for the rectangle sweep. No numerical optimizer needed."""
from fractions import Fraction as Q
from pathlib import Path


def log_interval(k):
    # log(1+1/k)=2 atanh(z), z=1/(2k+1).
    z = Q(1,2*k+1)
    lo = 2*sum(z**i/i for i in range(1,31,2))
    return lo, lo + 2*z**31/(31*(1-z*z))


def pi_lower():
    # Machin's identity, alternating series. The last retained sign is negative.
    return 16*sum((-1)**i * Q(1,(2*i+1)*5**(2*i+1)) for i in range(8)) - 4*sum((-1)**i * Q(1,(2*i+1)*239**(2*i+1)) for i in range(3))


def maximum(q):
    n = len(q)
    logs = [(0,0)] + [log_interval(k) for k in range(1,n)]
    values = []
    for j in range(1,n+1):
        # At time j/n group the rows by distance from the pivot, nearest first.
        bound = 0
        prefix = 0
        for k,w in enumerate(q[:j][::-1]):
            coeff = prefix-k*w
            assert coeff <= 0
            bound += w*(w+coeff*logs[k][0])
            prefix += w
        values.append(bound/n)
    return max(values)


def verify():
    pi = pi_lower()
    assert pi > Q('3.1415926')
    previous = 0
    data = Path(__file__).with_name('weights.txt').read_text().splitlines()
    assert len(data) == 40
    results = {}
    for row in data:
        r,*heights = row.split()
        r = Q(r)
        q = [Q(int(i),10000) for i in heights]
        n = len(q)
        assert n == 32 and r > previous and q[-1] > 0 and sorted(q,reverse=True) == q
        previous = r
        total = sum(q)/n
        results[r] = min(total,Q("1.99"))
        horizontal = q[0]/r
        diagonal = 2*sum(w*min(Q(1,n), max(0, 1/r-Q(i,n))) for i,w in enumerate(q))
        risk = 12*maximum(q)/(pi*pi*r)
        assert horizontal < 2 and diagonal < 2 and risk < 1
        if r == 2:
            assert total > Q(3,2)
        if r == Q(11,5):
            assert total > Q('1.5785')
        if r == Q('3.47'):
            assert total > 2
        else:
            assert total < 2
        print(f'{float(r):.2f} {float(total):.9f} {float(horizontal):.9f}'
              f' {float(diagonal):.9f} {float(risk):.9f}')
    assert previous == Q('3.47')
    assert Q(11,5) in results and 2 in results
    # In each adjacent interval [r,s], max(a, b*t/s) >= sqrt(a*b*t/s).
    for seed, factor in [('1.0403','1.011'),('1.1481','1.033')]:
        nodes = [(Q(1),Q(seed))] + [(r,a) for r,a in results.items() if a > Q(seed)]
        assert all(r < s and a < b for (r,a),(s,b) in zip(nodes,nodes[1:]))
        margin,r,s = min((a*b/s,r,s) for (r,a),(s,b) in zip(nodes,nodes[1:]))
        assert margin > Q(factor)**2
        print(f'At seed {seed}, factor {factor} verified. Tightest interval [{r}, {s}].')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    print('N/M, mass per column, horizontal, diagonal, risk coefficient (rounded)')
    verify()
