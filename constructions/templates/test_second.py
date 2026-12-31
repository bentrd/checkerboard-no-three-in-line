"""Enumerate the conditional second moments independently on small examples."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil
import unittest

import seeded
import second


class CheckRefinement(unittest.TestCase):
    def examine(self, M, N, c, A, p):
        seeded.validate(M, N, c, A)
        lines = seeded.graph(M, N, c, A)
        first, second_fact = Counter(), Counter()
        caro, greedy = Fraction(), 0
        for a, b, k in product(range(p), range(p), range(1, p)):
            vertices = [v for v in lines if ((v[0]+a)**2-(v[1]+b)**2) % p == k]
            greedy += len(seeded.greedy(vertices, lines))
            for v in vertices:
                d = sum(w != v and bool(lines[v] & lines[w]) for w in vertices)
                first[v] += d
                second_fact[v] += d*(d-1)//2
                caro += Fraction(1, d+1)
        self.assertEqual(list(second.moments(lines, p)),
                         [(v, first[v], second_fact[v]) for v in lines])
        quad = second.refined_lower(lines, p, False)
        refined = second.refined_lower(lines, p)
        self.assertLessEqual(seeded.expected_lower(lines, p), quad)
        self.assertLessEqual(quad*p*p*(p-1), caro)
        self.assertLessEqual(quad, refined)
        self.assertLessEqual(refined*p*p*(p-1), greedy)

    def test_orders(self):
        for c in (0, 1):
            box = [(x, y) for x in range(6) for y in range(6) if (x+y) % 2 == c]
            self.examine(6, 6, c, [], 3)
            for i, v in enumerate(box):
                self.examine(6, 6, c, [v], 3)
                for w in box[i+1:]:
                    self.examine(6, 6, c, [v, w], 3)
        self.examine(9, 10, 0, [(0, 0), (1, 3), (6, 4)], 5)
        self.examine(10, 8, 1, [(0, 1), (2, 1), (3, 4)], 5)
        self.examine(10, 10, 0, [(8, 6), (0, 2), (5, 1)], 5)

    def test_improvements(self):
        cases = [
            ([(5, 23), (16, 20)], (20, 20, 21)),
            ([(13, 15), (20, 6)], (19, 20, 20)),
            ([(2, 22), (3, 27), (25, 7)], (20, 21, 21)),
            ([(6, 12), (3, 15), (7, 25), (18, 18)], (18, 19, 19))]
        for A, expected in cases:
            seeded.validate(28, 28, 0, A)
            lines = seeded.graph(28, 28, 0, A)
            old, quad, refined = (seeded.expected_lower(lines, 17),
                                  second.refined_lower(lines, 17, False),
                                  second.refined_lower(lines, 17))
            self.assertEqual(tuple(len(A)+ceil(t) for t in (old, quad, refined)), expected)
            _, ext = seeded.conic_witness(lines, 17, ceil(refined))
            seeded.validate(28, 28, 0, A+ext)


if __name__ == "__main__":
    unittest.main()
