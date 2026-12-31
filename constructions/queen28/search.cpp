#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
using namespace std;
using Row = array<signed char, 28>;
using Mask = bitset<392>;
struct Item {
  Row row;
  int cost;
};
using Groups = map<int, vector<Item>>;
struct Point {
  int x, y, h[4], cost;
};
Point p[392];
Mask line0[111], blocked[392][392], cheap[1200];
int price[111], cap[111], d[111], taken[22];
long long pairs0, trees, nodes;
int maxdepth;
#ifdef NDEBUG
#error Assertions required
#endif
// Search exact line counts, omitting every site above the remaining credit.
void go(Mask pool, int depth, int budget) {
  ++nodes;
  if (depth > maxdepth)
    maxdepth = depth;
  if (depth == 22) {
    printf("WITNESS");
    for (int a : taken)
      printf(" %d", a);
    printf("\n");
    fflush(stdout);
    exit(42);
  }
  pool &= cheap[budget];
  int best = 10000;
  Mask opt;
  int ways = -1;
  for (int i = 0; i < 111; i++)
    if (d[i]) {
      Mask r = pool & line0[i];
      int n = r.count(), k = d[i];
      if (n < k)
        return;
      if (2 * n - 3 * k < best) {
        best = 2 * n - 3 * k;
        opt = r;
        ways = n - k + 1;
      }
    }
  assert(ways > 0);
  for (int j = opt._Find_first(); ways > 0; --ways, j = opt._Find_next(j)) {
    assert(j < 392);
    pool.reset(j);
    Mask f;
    for (int z = 0; z < depth; z++)
      f |= blocked[j][taken[z]];
    for (int h : p[j].h)
      if (!--d[h])
        f |= line0[h];
    taken[depth] = j;
    go(pool & ~f, depth + 1, budget - p[j].cost);
    for (int h : p[j].h)
      ++d[h];
  }
}
void search(const Row &x, const Row &y, int b) {
  ++pairs0;
  Mask av;
  av.set();
  for (int i = 0; i < 28; i++)
    d[i + 55] = x[i], d[i + 83] = y[i];
  for (int i = 0; i < 111; i++)
    if (!d[i])
      av &= ~line0[i];
  ++trees;
  go(av, 0, b);
}
int ord0[28], offset;
// One axis at a time. z stores the square sum and o the count on odd levels.
void gen(Groups &G, Row &a, int i, int count, int sum, int z, int o, int c,
         int budget) {
  if (c > budget || count < 0 || 2 * (28 - i) < count)
    return;
  if (i == 28) {
    if (sum == 0)
      G[z * 32 + o].push_back({a, c});
    return;
  }
  int l = ord0[i], t = 2 * l - 27, q = cap[l + offset], w = price[l + offset];
  if (abs(sum) > abs(t) * count)
    return;
  for (int j = 0; j <= q; j++) {
    a[l] = j;
    gen(G, a, i + 1, count - j, sum - j * t, z + j * t * t, o + j * (l & 1),
        c + (q - j) * w, budget);
  }
}
// Pair equal odd populations and complementary square sums.
void solve(int b) {
  int x = 0, y = 0, z = 0;
  for (int i = 0; i < 55; i++) {
    int s = (i < 28 ? 2 * i - 27 : 2 * i - 82);
    x += s * d[i];
    y += i < 28 ? s * d[i] : -s * d[i];
    z += 2 * d[i] * s * s;
  }
  Groups A, B;
  Row a{};
  offset = 55;
  gen(A, a, 0, 22, x, 0, 0, 0, b);
  offset = 83;
  gen(B, a, 0, 22, y, 0, 0, 0, b);
  for (auto &t : B)
    sort(t.second.begin(), t.second.end(),
         [](auto &v, auto &w) { return v.cost < w.cost; });
  for (auto &t : A) {
    auto it = B.find(32 * (z - t.first / 32) + t.first % 32);
    if (it == B.end())
      continue;
    for (auto &u : t.second)
      for (auto &v : it->second) {
        if (u.cost + v.cost > b)
          break;
        search(u.row, v.row, b - u.cost - v.cost);
      }
  }
}
int main() {
  for (int &v : price)
    assert(scanf("%d", &v) == 1);
  for (int &v : cap)
    assert(scanf("%d", &v) == 1);
  for (int i = 0; i < 28; i++)
    ord0[i] = i % 2 ? 27 - i / 2 : i / 2;

  for (int i = 0; i < 392; i++) {
    int x = i / 14, y = 2 * (i % 14) + x % 2;
    p[i] = {x, y, {(x + y) / 2, 41 + (x - y) / 2, 55 + x, 83 + y}, -694};
    for (int h : p[i].h)
      line0[h].set(i), p[i].cost += price[h];
    assert(p[i].cost >= 0);
    for (int j = p[i].cost; j < 1200; j++)
      cheap[j].set(i);
  }

  for (int i = 0; i < 392; i++)
    for (int j = 0; j < i; j++)
      for (int k = 0; k < 392; k++) {
        auto &a = p[i], &b = p[j], &c = p[k];
        if ((a.x - b.x) * (a.y - c.y) == (a.y - b.y) * (a.x - c.x))
          blocked[i][j].set(k), blocked[j][i].set(k);
      }
  int b, id = 0;
  while (scanf("%d", &b) == 1) {
    for (int i = 0; i < 55; i++)
      assert(scanf("%d", &d[i]) == 1);
    pairs0 = trees = nodes = maxdepth = 0;
    solve(b);
    printf("%d %d %lld %lld %d\n", id++, b, pairs0, nodes, maxdepth);
    fflush(stdout);
  }
}
