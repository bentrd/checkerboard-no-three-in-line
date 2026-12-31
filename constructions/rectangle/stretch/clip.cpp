// Slope envelopes and excess chord integrals for a stretched square.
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
constexpr int K = 160, D = 24, M = K * D, S = 100000, B = 16384, U = 1000000;
int grid[M + 1][M + 1];
struct Corner {
  int i, j, d;
};
vector<Corner> corners;
// Round the equal-load threshold 2/(gamma sqrt(t/B)) down, in micro-units.
I threshold(int t) {
  if (2 * t < B)
    return 0;
  I lo = 0, hi = 4 * U;
  while (hi - lo > 1) {
    I m = (lo + hi) / 2;
    // gamma < 141422 / 100000 (checked in the Python driver).
    if (Wide(m) * m * 141422 * 141422 * t <=
        Wide(4) * 100000 * 100000 * U * U * B)
      lo = m;
    else
      hi = m;
  }
  return lo;
}
pair<I, I> upper(int t, bool flip) {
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
  I size = 0, cut = threshold(t);
  for (auto [y, d] : changes) {
    I len = y - x;
    val += slope * len;
    assert(0 <= val && val <= denom * 12);
    I b = (val * (U / S) + I(t) * M - 1) / (I(t) * M);
    size = max(size, b);
    if (cut)
      total += Wide(len) * (max<I>(0, a - cut) + max<I>(0, b - cut));
    a = b;
    x = y;
    slope += d;
  }
  assert(slope == 0 && val == 0);
  Wide unit = Wide(2) * B * M;
  return {size, (total + unit - 1) / unit};
}
// A single upper rounding of 2*sqrt(2*t/B)*M*S bounds every capped
// column total in the original integer units, since gamma > sqrt(2).
I cap(int t) {
  I lo = 0, hi = 3LL * M * S;
  while (hi - lo > 1) {
    I k = (lo + hi) / 2;
    if (Wide(k) * k * B < Wide(8) * t * M * M * S * S)
      lo = k;
    else
      hi = k;
  }
  return hi;
}
I column[M + 1];
struct Bend {
  int i, j;
};
vector<Bend> bends;
I capped(int t) {
  I limit = cap(t), v = 0;
  corners.clear();
  auto value = [&](int i, int j) -> int {
    if (i < 0 || j < 0)
      return 0;
    int a = grid[i][j];
    I r = column[i];
    return r <= limit ? a : (limit * a + r - 1) / r;
  };
  for (auto [i, j] : bends) {
    int d =
        value(i, j) - value(i - 1, j) - value(i, j - 1) + value(i - 1, j - 1);
    if (d) {
      v += abs(d);
      corners.push_back({i, j, d});
    }
  }
  assert(v <= 220000000);
  return v;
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
  for (int i = 0; i <= M; i++) {
    if (i > 0 && equal(grid[i], grid[i] + M, grid[i - 1]))
      continue;
    for (int j = 0; j <= M; j++)
      if (!j || grid[i][j] != grid[i][j - 1] ||
          (i && grid[i - 1][j] != grid[i - 1][j - 1]))
        bends.push_back({i, j});
  }
  for (int i = 0; i <= M; i++)
    for (int j = 0; j <= M; j++) {
      int h = grid[i][j];
      assert(h == grid[j][i] && h >= 0 && h <= 12 * S);
      sum += h;
      column[i] += h;
      int d = h - (i ? grid[i - 1][j] : 0) - (j ? grid[i][j - 1] : 0) +
              (i && j ? grid[i - 1][j - 1] : 0);
      if (d) {
        v += abs(d);
        corners.push_back({i, j, d});
      }
    }
  assert(v <= 220000000);
  cout << sum << " " << v << " " << corners.size() << endl;
  for (int i = 0; i < M; i++) {
    I r = 0;
    for (int j = 0; j < M; j++)
      r += grid[i][j];
    if (i)
      cout << " ";
    cout << r;
  }
  cout << endl;
  for (int t = 1536; t <= B; t += 16) {
    auto [x, a] = upper(t, false);
    auto [y, b] = upper(t, true);
    cout << "base " << t << " " << x << " " << y << "\n";
  }
  int j = 9728;
  while (j < B) {
    int i = j;
    j += i >= B - 64 ? 1 : (i >= B - 1024 ? 4 : 8);
    I variation = capped(j);
    auto [p, a] = upper(i, false);
    auto [q, b] = upper(j, false);
    auto [r, c] = upper(i, true);
    auto [s, d] = upper(j, true);
    cout << "clip " << i << " " << j << " " << variation << " " << a << " " << b
         << " " << c << " " << d << "\n";
  }
}
