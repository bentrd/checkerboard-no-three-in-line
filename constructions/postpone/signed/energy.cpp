// Integer integration of cubic chord masses on a mesh of slopes.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Enable assertions.
#endif
using namespace std;
using I = int64_t;
using Wide = __int128;
constexpr int K = 160, D = 24, M = K * D, S = 100000, B = 1048576, U = 1000000;
int grid[M + 1][M + 1];
struct Corner {
  int i, j, d;
};
vector<Corner> corners;
I upper(int t, bool flip) {
  vector<pair<I, int>> changes;
  changes.reserve(corners.size());
  for (auto [i, j, d] : corners) {
    if (flip)
      j = M - j, d = -d;
    changes.emplace_back(I(j) * B - I(i) * t, -d);
  }
  sort(changes.begin(), changes.end());
  I slope = 0, val = 0, a = 0, x = changes[0].first;
  Wide total = 0;
  I denom = I(t) * M * S;
  for (auto [y, d] : changes) {
    I len = y - x;
    val += slope * len;
    assert(0 <= val && val <= denom * 12);
    I b = (val * (U / S) + I(t) * M - 1) / (I(t) * M);
    total += Wide(len) * (a + b) * (a * a + b * b);
    a = b;
    x = y;
    slope += d;
  }
  assert(slope == 0 && val == 0);
  Wide unit = Wide(4) * B * M * U * U;
  return (total + unit - 1) / unit;
}
int main(int argc, char **argv) {
  assert(argc == 3);
  ifstream base(argv[1]);
  int k;
  assert((base >> k) && k == 160);
  for (int i = 0; i < K; i++)
    for (int j = 0; j < K; j++) {
      int h;
      assert((base >> h) && 0 <= h && h <= 1200000);
      for (int a = 0; a < D; a++)
        for (int b = 0; b < D; b++)
          grid[D * i + a][D * j + b] = h;
    }
  ifstream mods(argv[2]);
  int n;
  assert((mods >> n) && n == 2101);
  while (n--) {
    int i, j, h;
    assert(mods >> i >> j >> h);
    i += 3600;
    j += 3600;
    assert(0 <= i && i <= j && j < M && -1200000 <= h && h <= 1200000);
    grid[i][j] += h;
    if (i != j)
      grid[j][i] += h;
  }
  I sum = 0, v = 0;
  for (int i = 0; i <= M; i++)
    for (int j = 0; j <= M; j++) {
      int h = grid[i][j];
      assert(h == grid[j][i] && h >= 0 && h <= 12 * S);
      sum += h;
      int d = h - (i ? grid[i - 1][j] : 0) - (j ? grid[i][j - 1] : 0) +
              (i && j ? grid[i - 1][j - 1] : 0);
      if (d) {
        v += abs(d);
        corners.push_back({i, j, d});
      }
    }
  assert(v <= 220000000);
  cout << sum << " " << v << " " << corners.size() << endl;
  for (int t = 1, step = 1; t <= B; t += step) {
    if (t == 4 * step * step)
      step *= 2;
    cout << t << " " << upper(t, false) << " " << upper(t, true) << "\n";
  }
}
