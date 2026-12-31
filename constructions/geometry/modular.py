"""Centroid obstruction from one price vector. No search ledger needed."""
from argparse import ArgumentParser
from pathlib import Path
import runpy


def charges(prices):
    # States are (occupied slots, signed sum modulo 43).
    # All charges are nonnegative, so clipping at 850 preserves every
    # value used below. Capacity 2 is a relaxation at the two corners.
    states = {(0, 0): 0}
    for i, t in enumerate(prices):
        q = 2*i - len(prices) + 1
        new = {}
        for (m, r), c in states.items():
            for k in range(min(2, 43-m)+1):
                cost = c + 2*max(t, 0) - k*t
                key = m+k, (r+k*q) % 43
                if cost < new.get(key, 851):
                    new[key] = cost
        states = new
    return {r:c for (m,r),c in states.items() if m == 43}


def norm2(x):
    return min(x % 43, -x % 43)**2


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('prices', type=Path, help='path to prices.py')
    p = runpy.run_path(str(parser.parse_args().prices))
    p['verify']()
    assert min(p['AXIS']) >= 0 and p['CAP'] - 43*p['FEE'] == 762
    a, b = charges(p['SUM']), charges(p['DIF'])
    assert (a[0], b[0]) == (476, 374)
    print('Minimum diagonal charge at a zero sum modulo 43', a[0]+b[0])
    # a+b and a-b equal twice the coordinate sums modulo 43.
    # Multiplication by 22 divides by 2 modulo 43.
    res = [norm2(22*(x+y)) + norm2(22*(x-y))
           for x,u in a.items() for y,v in b.items() if u+v <= 762]
    assert min(res) == 9
    print('Minimum squared residue norm using only the diagonal charges', min(res))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    main()
