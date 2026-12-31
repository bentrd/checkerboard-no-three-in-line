"""Audit the angular table's row and column statistics with rational arithmetic.

Pass paths to the upstream m160.dat and the companion proof.dat respectively.
This checks finite data only, not the geometric or probabilistic inputs.
"""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import sys


def check(ok, claim):
    if not ok:
        raise ArithmeticError(claim)


def read(path, digest):
    data = Path(path).read_bytes().replace(b'\r\n', b'\n')
    check(sha256(data).hexdigest() == digest, f'file fingerprint for {path}')
    return data.decode('ascii').splitlines()


def atanh2_lower(t):
    """Lower bound for log((1+t)/(1-t)) when 0 <= t < 1."""
    check(0 <= t < 1, 'series domain')
    return sum(2 * t**(2*i+1) / (2*i+1) for i in range(10))


def surprise_lower(p):
    """Lower bound on minus log_2 p by reducing to 1 <= q < 2."""
    check(0 < p <= 1, 'probability')
    q = 1 / p
    k = 0
    while q >= 2:
        k += 1
        q /= 2
    return k + atanh2_lower((q-1)/(q+1)) / log2_upper


def bits_lower(p):
    # Round down before summation to keep the accumulated denominator small.
    z = p * surprise_lower(p) + (1-p) * surprise_lower(1-p)
    return int(10**9 * z)


log2_upper = Q('0.693147181')
r = Q(1, 3)
check(atanh2_lower(r) + 2*r**21 / (21*(1-r*r)) < log2_upper, 'log 2 upper bound')


def main(table, corrections, mode="baseline"):
    check(mode in ("baseline","signed"), "choose baseline or signed")
    signed = mode == "signed"
    data = read(table, '606cfb7c926e3b5c7ab6398dd35b85ce50c65de4421471653bfdac8c618a3b1a')
    check(int(data[0]) == 160, 'coarse grid')
    h = [list(map(int, row.split())) for row in data[1:161]]
    rows = [list(map(int, row.split())) for row in data[161:]]
    check(len(rows) == 161 and all(len(r) == 161 for r in rows), 'clock')
    check(all(len(r) == 160 for r in h), 'density')
    for i in range(160):
        for j in range(160):
            check(h[i][j] == h[j][i] >= 0, 'nonnegative symmetric heights')
            a, b = rows[i][j], rows[i+1][j+1]
            check(a != b or a not in (rows[i+1][j], rows[i][j+1]), 'no flat clock triangle')
    m = 3840
    total = [sum(h[i//24])*24 for i in range(m)]
    data = read(corrections, '462c29a46c7012ca3c2313107e5147f69b5955d2b34b864619e2a7c60042b055'
                if signed else '9dc95546a0098077f24391aa035d4fd818bc214b9f41d0522bbfc7cd818ed768')
    check(int(data[0]) == len(data)-1 == 2101, 'groups')
    used = set()
    for line in data[1:]:
        i, j, w = map(int, line.split())
        i += 3600
        j += 3600
        check(0 <= i < m and 0 <= j < m and w >= (-h[i//24][j//24] if signed else 0), 'tile data')
        for u, v in {(i,j), (j,i)}:
            check((u,v) not in used, 'disjoint groups')
            used.add((u,v))
            total[u] += w
    g = Q(73478515264, 51957118025)
    z = [g * t / (2*m*100000) for t in total]
    c = sum(z) / m
    check(c == Q(1374404409943717381229 if signed else 1374400022148920151847,1197091999296000000000), 'mean')
    check(all(min(abs(x-k) for k in range(3)) > Q('0.0012') for x in z), 'integer gaps')
    check(all(Q('0.7935') < x < 2 for x in z), 'range')
    check(all((x > 1) == (i < 1272 or i >= 3576) for i,x in enumerate(z)), 'outer strips')
    occ = sum(min(x,1) for x in z) / m
    if signed:
        check(Q('0.92025809') < occ < Q('0.92025810'), 'occupied')
        check(Q('0.22786119') < c-occ < Q('0.22786120'), 'doubled')
    else:
        check(Q('0.9202579') < occ < Q('0.9202580'), 'occupied')
        check(Q('0.2278576') < c-occ < Q('0.2278577'), 'doubled')
    bits = {x: bits_lower(x % 1) for x in set(z)}
    entropy = Q(sum(bits[x] for x in z), m*10**9)
    check(entropy > Q('0.4688383' if signed else '0.46882'), 'binary entropy')
    print('No flat clock triangles. Row loads equal column loads by symmetry.')
    print('Mean', c)
    print('Occupied', occ, float(occ))
    print('Doubled', c-occ, float(c-occ))
    print('Mean entropy exceeds', float(entropy))
    print('PASS')


if __name__ == '__main__':
    main(*sys.argv[1:])
