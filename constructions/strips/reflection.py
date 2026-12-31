"""No reflected full arm for odd widths 3 through 19. Python 3.10+."""
from math import gcd


def verify(q):
    m = q // 2
    # Candidate (x, y) stands for the two local sites (x, +/-y).
    pairs = [(x, y) for x in range(-m, m + 1)
             for y in range(1, 2*q - abs(x)) if (x + y) % 2]
    n = len(pairs)
    # First 2q bits are odd diagonal labels, last q are columns.
    def labels(x, y):
        a = (x - y + 2*q - 1) // 2
        b = (x + y + 2*q - 1) // 2
        return (1 << a) | (1 << b) | (1 << (2*q + x + m))

    hits = [labels(x, y) for x, y in pairs]
    cover = [sum(1 << i for i in range(n) if hits[i] & (1 << j))
             for j in range(3*q)]
    conflict = [sum(1 << j for j, (_, v) in enumerate(pairs)
                    if y == v or hits[i] & hits[j])
                for i, (_, y) in enumerate(pairs)]

    # For each possible first pair, gather both signs of every other
    # pair by the exact rational slope from the first positive site.
    third = [[0] * n for _ in pairs]
    for i, (x, y) in enumerate(pairs):
        lines = {}
        for j, (u, v) in enumerate(pairs):
            if x == u:
                continue
            for z in (v, -v):
                a, b = z - y, u - x
                d = gcd(a, b) if b > 0 else -gcd(a, b)
                lines.setdefault((a // d, b // d), []).append(j)
        for group in lines.values():
            if len(group) >= 2:
                mask = sum(1 << j for j in group)
                for j in group:
                    third[i][j] |= mask

    visits = 0

    def search(pool, need, chosen):
        nonlocal visits
        visits += 1
        if not need:
            raise RuntimeError([pairs[j] for j in chosen])
        left, best = need, n + 1
        while left:
            bit = left & -left
            left ^= bit
            opts = pool & cover[bit.bit_length() - 1]
            if not opts:
                return
            if opts.bit_count() < best:
                best, branch = opts.bit_count(), opts
        while branch:
            bit = branch & -branch
            branch ^= bit
            i = bit.bit_length() - 1
            banned = conflict[i]
            for j in chosen:
                banned |= third[i][j]
            search(pool & ~banned, need & ~hits[i], chosen + (i,))

    search((1 << n) - 1, (1 << (3*q)) - 1, ())
    return n, visits


if __name__ == '__main__':
    expected = [(7, 4), (21, 10), (41, 35), (69, 132), (103, 537),
                (145, 2799), (193, 17500), (249, 115461), (311, 880828)]
    for q, record in zip(range(3, 20, 2), expected):
        result = verify(q)
        print(q, *result, flush=True)
        if result != record:
            raise RuntimeError(('unexpected counts', q, result))
