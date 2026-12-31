"""Small independent checks. Run python3 -B test_seeded.py."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import unittest

import seeded


def collinear(v, w, s):
    return ((v[0]-s[0])*(w[1]-s[1]) == (v[1]-s[1])*(w[0]-s[0]))


def legal(points):
    return len(set(points)) == len(points) and not any(
        collinear(*t) for t in combinations(points, 3))


class Check(unittest.TestCase):
    def exhaustive(self, M, N, c, seeds, p):
        # Compute the graph directly from integer determinants.
        W = [(x, y) for x in range(M) for y in range(N)
             if (x+y) % 2 == c and legal(seeds + [(x, y)])]
        adj = {v: {w for w in W if w != v and any(collinear(v, w, s) for s in seeds)}
               for v in W}
        lines = seeded.graph(M, N, c, seeds)
        self.assertEqual(W, list(lines))
        for v in W:
            self.assertEqual(adj[v], {w for w in W if w != v and lines[v] & lines[w]})

        occurrences, degrees = Counter(), Counter()
        caro = Fraction(0)
        for a, b, k in product(range(p), range(p), range(1, p)):
            vertices = [v for v in W if ((v[0]+a)**2-(v[1]+b)**2) % p == k]
            self.assertTrue(legal(vertices))
            extension = seeded.greedy(vertices, lines)
            self.assertTrue(legal(seeds + extension))
            current = Fraction(0)
            for v in vertices:
                occurrences[v] += 1
                d = len(adj[v].intersection(vertices))
                degrees[v] += d
                current += Fraction(1, 1+d)
            self.assertGreaterEqual(len(extension), current)
            caro += current
        self.assertTrue(all(occurrences[v] == (p-1)**2 for v in W))
        self.assertEqual(seeded.conditional_numerators(lines, p), {v: degrees[v] for v in W})
        self.assertLessEqual(seeded.expected_lower(lines, p), caro/(p*p*(p-1)))
        report = seeded.solve(M, N, seeds, c, p)
        self.assertEqual(report["points"][:len(seeds)], seeds)
        self.assertTrue(legal(report["points"]))
        self.assertGreaterEqual(report["size"], report["bound"])
        a, b, k = report["conic"]
        self.assertTrue(0 < k < p)
        self.assertTrue(all(((x+a)**2-(y+b)**2) % p == k
                            for x, y in report["points"][len(seeds):]))

    def test_orders(self):
        for c in (0, 1):
            points = [(x, y) for x in range(6) for y in range(6) if (x+y) % 2 == c]
            for length in (0, 1, 2):
                for seeds in combinations(points, length):
                    self.exhaustive(6, 6, c, list(seeds), 3)
        self.exhaustive(9, 10, 0, [(0, 0), (1, 3), (6, 4)], 5)
        self.exhaustive(10, 8, 1, [(0, 1), (2, 1), (3, 4)], 5)
        self.exhaustive(1, 1, 1, [], 3)
        self.exhaustive(1, 6, 0, [(0, 0), (0, 2)], 3)

    def test_examples(self):
        A = [(0, 6), (0, 10), (1, 5), (1, 19)]
        for M, n, expected in [(27, 1, (377, "45029/2312", 21, 22)),
                               (28, 2, (378, "130295/6936", 21, 24)),
                               (28, 4, (358, "13672/867", 20, 20))]:
            r = seeded.solve(M, 28, A[:n], fraction=True)
            self.assertEqual((r["eligible"], r["extension_mean_lower"],
                              r["bound"], r["size"]), expected)
            self.assertTrue(legal(r["points"]))

    def test_errors(self):
        cases = [(6, 6, [(0, 0), (0, 0)]), (6, 6, [(1, 0), (0, 0)]),
                 (6, 6, [(0, 0), (1, 1), (2, 2)]), (6, 6, [(0, 6)]),
                 (5, 6, [], 0, 2), (7, 6, [], 0, 3), (6, 6, [], 0, 9)]
        for args in cases:
            with self.assertRaises(ValueError):
                seeded.solve(*args)


if __name__ == "__main__":
    unittest.main()
