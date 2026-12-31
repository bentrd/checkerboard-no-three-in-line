"""Twenty-two matches on 28 by 28. No libraries beyond Python 3."""
from itertools import combinations


def check():
    source, image = [], []
    for q, levels in [(1, [0]), (2, [-1, 1]), (3, [-3, 3]),
                      (4, [-6, 6]), (6, [-8, 2]), (12, [-4, -2])]:
        for u in (-q, q):
            for v in levels:
                assert 12 % u == 0 and 6*v % u == 0
                a, b = 13+u, 3+v
                c, d = 14+12//u, 6*v//u
                source.append((a+b, a-b))
                image.append((c+d, c-d))
    for board in (source, image):
        assert len(set(board)) == len(board) == 22
        assert all(0 <= min(x,y) and max(x,y) < 28 and (x+y)%2 == 0
                   for x,y in board)
        for (x,y),(a,b),(c,d) in combinations(board,3):
            assert (x-a)*(y-d) != (x-c)*(y-b)
    return source, image


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for p,q in zip(*check()):
        print(p, '->', q)
