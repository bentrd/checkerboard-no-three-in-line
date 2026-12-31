#!/usr/bin/env python3
"""Certify exact fractional thresholds in both colors with integer arithmetic."""
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import lzma
import sys

HERE = Path(__file__).resolve().parent
LIMIT = 188


def require(ok, message):
    if not ok:
        raise ValueError(message)


def lattice_min(k, t):
    """Minimum second moment on levels t+4Z with mass k, capacity one."""
    r = (t + 2 * (k - 1)) % 4
    return 4 * k * (k*k - 1) // 3 + k * min(r, 4 - r)**2


def obstruction(m, n, e):
    """If true, there is no feasible population of mass 2m."""
    if any((n + 1 - ((x + e) % 2)) // 2 < 2 for x in range(m)):
        return True
    vacancies = [(n + 1 - j) // 2 - (m + 1 - (j ^ e)) // 2 for j in (0, 1)]
    if min(vacancies) < 0:
        return True
    for a, b in product((-1, 0, 1, 2), repeat=2):
        X = m * (m*m - 1) // 3 + m * a*a
        Y = n * (n*n - 1) // 3 + n * b*b
        for j, k in enumerate(vacancies):
            Y -= lattice_min(k, 2*j + 1 - n - b)
        U = lattice_min(m, 2*e + 2 - m - n - a - b)
        V = lattice_min(m, 2*e + n - m - a + b)
        if 2*(X + Y) < U + V:
            return True
    return False


def threshold(m, e):
    if m == 1:
        return 3 + e
    h = (3*m + isqrt(33*m*m)) // 6 + 1
    t = 3*h*(h - m) - 2*m*m
    extra = t in (1, 3, 9) or (t == 4 and m % 2 == 1)
    return h + int(extra and (m, e) != (13, 1))


def expand(m, n, e, weights):
    """Expand reflection orbits of sites that preserve the selected color."""
    board = {}
    i = 0
    for x in range(m):
        for y in range((x + e) % 2, n, 2):
            if (x, y) in board:
                continue
            orbit = {(x, y)}
            if m % 2:
                orbit.add((m - 1 - x, y))
            if n % 2:
                orbit.add((x, n - 1 - y))
            if (m + n) % 2 == 0:
                orbit.add((m - 1 - x, n - 1 - y))
            for z in orbit:
                require(z not in board, (m, n, e, "duplicate", z))
                board[z] = weights[i]
            i += 1
    require(i == len(weights), (m, n, e, "unused weights"))
    return board


def check_board(m, n, e, d, board):
    """Check all sites, columns, and potentially overweight line directions."""
    case = (m, n, e)
    require(d > 0, (case, "denominator"))
    columns = [0] * m
    for (x, y), w in board.items():
        require(0 <= x < m and 0 <= y < n and (x + y) % 2 == e, (case, x, y))
        require(0 <= w <= d, (case, x, y, w))
        columns[x] += w
    require(columns == [2*d] * m, (case, "column sums"))
    # A line needs at least s+1 same-color sites to exceed 2d.
    s = 2*d // max(board.values())
    qmax = (n - 1) // s
    nonzeros = [(x, y, w) for (x, y), w in board.items() if w]
    for p in range((m - 1) // s + 1):
        for q in range(-qmax, qmax + 1):
            if (p == 0 and q <= 0) or gcd(p, q) != 1:
                continue
            span = s * (1 + (p + q) % 2)
            if p * span >= m or abs(q) * span >= n:
                continue
            sums = {}
            for x, y, w in nonzeros:
                c = q*x - p*y
                sums[c] = sums.get(c, 0) + w
            require(max(sums.values()) <= 2*d, (case, "direction", p, q))


def records():
    certs = {}
    with lzma.open(HERE / "cert.xz", "rt", encoding="ascii") as f:
        for line in f:
            m, n, e, d, *weights = map(int, line.split())
            require(1 <= m <= LIMIT and e in (0, 1), (m, n, e))
            require(n == threshold(m, e) and (m, e) not in certs, (m, n, e))
            certs[m, e] = d, weights
    return certs


def board_for(certs, m, e):
    n = threshold(m, e)
    if (m, e) in certs:
        d, weights = certs[m, e]
        return n, d, expand(m, n, e, weights)
    require(e == 1 and threshold(m, 0) == n and m*n % 2 == 0, (m, e, "missing"))
    d, weights = certs[m, 0]
    board = expand(m, n, 0, weights)
    if m % 2 == 0:
        return n, d, {(m - 1 - x, y): v for (x, y), v in board.items()}
    return n, d, {(x, n - 1 - y): v for (x, y), v in board.items()}


def table():
    yield "M\tN_even\tN_odd"
    for m in range(1, LIMIT + 1):
        yield f"{m}\t{threshold(m,0)}\t{threshold(m,1)}"


def main(args):
    certs = records()
    if args:
        m, e = map(int, args)
        require(1 <= m <= LIMIT and e in (0, 1), "usage: check.py [M color]")
        n, d, board = board_for(certs, m, e)
        check_board(m, n, e, d, board)
        print(f"# M={m} N={n} color={e} denominator={d}")
        print("x\ty\tnumerator")
        for (x, y), w in sorted(board.items()):
            if w:
                print(x, y, w, sep="\t")
        return
    require((HERE / "thresholds.tsv").read_text().splitlines() == list(table()), "table")
    for m, e in product(range(1, LIMIT + 1), (0, 1)):
        n, d, board = board_for(certs, m, e)
        check_board(m, n, e, d, board)
        for k in range(m, n):
            require(obstruction(m, k, e), (m, k, e, "lower bound missing"))
        require(not obstruction(m, n, e), (m, n, e, "contradiction"))
    print(f"Verified both colors for M=1..{LIMIT} ({len(certs)} stored boards).")


if __name__ == "__main__":
    main(sys.argv[1:])
