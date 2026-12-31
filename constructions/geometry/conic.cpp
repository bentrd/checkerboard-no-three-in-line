#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Enable assertions for the computation
#endif
using namespace std;
struct Stats {
  int best = -1;
  array<int, 6> poly;
  long long count = 0, ties = 0;
  void record(int k, int a, int b, int c, int d, int e, int f) {
    ++count;
    if (k > best)
      best = k, poly = {a, b, c, d, e, f}, ties = 0;
    if (k == best)
      ++ties;
  }
  void dump() {
    printf("%lld templates, max %d (%lld times), equation", count, best, ties);
    for (int x : poly)
      printf(" %d", x);
    puts("");
  }
};
constexpr int n = 28;
int main() {
  const int p = 43;
  Stats s[2];
  int off[n][14];
  // Order of coefficients: y^2, xy, x^2, y, x, 1.
  // Normalize to a=1 (swap x,y first if needed), or to a=c=0,b=1.
  for (int a : {0, 1})
    for (int b = 1 - a; b < (a ? p : 2); b++)
      for (int d = 0; d < p; d++) {
        for (int x = 0; x < n; x++)
          for (int j = 0; j < 14; j++) {
            int y = 2 * j + (x % 2);
            off[x][j] = ((a * y + b * x + d) * y) % p;
          }
        for (int c = 0; c < (a ? p : 1); c++)
          for (int e = 0; e < p; e++) {
            // Histogram before the constant f. Two residues add to at most 84.
            int r[2 * p] = {};
            for (int x = 0; x < n; x++) {
              int t = ((c * x + e) * x) % p;
              for (int j = 0; j < 14; j++)
                r[t + off[x][j]]++;
            }
            // v*f+k is four times the determinant of the homogeneous form.
            int v = (4 * a * c - b * b) % p;
            int k = (b * d * e - c * d * d - a * e * e) % p;
            for (int f = 0; f < p; f++) {
              int t = f ? p - f : 0;
              s[(v * f + k) % p != 0].record(r[t] + r[t + p], a, b, c, d, e, f);
            }
          }
      }
  s[0].dump();
  s[1].dump();
  assert(s[0].count + s[1].count == 43LL * 43 * 43 * (43 * 43 + 1));
  assert(s[1].count == 143667300 && s[1].best == 25 && s[1].ties == 12);
  // Verify a witness directly, with ordinary integer determinants.
  vector<pair<int, int>> points;
  for (int x = 0; x < n; x++)
    for (int y = x % 2; y < n; y += 2) {
      if ((y * y + x * y + 3 * x * x + 9 * y + 3 * x + 30) % p == 0)
        points.emplace_back(x, y);
    }
  assert(points.size() == 25);
  for (int i = 0; i < 25; i++)
    for (int j = 0; j < i; j++)
      for (int l = 0; l < j; l++) {
        auto [x, y] = points[i];
        auto [u, v] = points[j];
        auto [r, t] = points[l];
        assert((x - r) * (v - t) != (u - r) * (y - t));
      }
  puts("25-point example verified.");
}
