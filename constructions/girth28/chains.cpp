// Enumerate three consecutive six-site subgraphs on one color of side 28.
// All prices and coordinates are integral. No limit on the search.
#ifdef NDEBUG
#error Enable assertions.
#endif
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>

#include <cstdint>

using namespace std;
constexpr int N = 392;
using mask = bitset<N>;
int x[N], y[N], t[N][4], w[N], m[N][N];
const int P[] = {-160, -76, 0,   68,  128, 180, 224,
                 260,  294, 328, 360, 384, 400, 408},
          Q[] = {-152, -72, 0,   64,  120, 168, 208,
                 240,  274, 310, 338, 358, 370, 374},
          A[] = {240, 198, 160, 126, 96, 70, 48, 30, 16, 6, 0, 0, 0, 0};
mask nearp[N], hit[N][N], line[111];
int h[N][4], price[111], sym[4][N];
bool bad(int i, int j, int k) {
  return (x[j] - x[i]) * (y[k] - y[i]) == (x[k] - x[i]) * (y[j] - y[i]);
}
int id(int a, int b) { return 14 * a + b / 2; }
void setup() {
  for (int i = 0; i < N; i++) {
    int a = x[i] = i / 14, b = y[i] = 2 * (i % 14) + (a % 2), s = (a + b) / 2,
        d = abs(a - b) / 2;
    sym[0][i] = i;
    sym[1][i] = id(b, a);
    sym[2][i] = id(27 - a, 27 - b);
    sym[3][i] = id(27 - b, 27 - a);
    int l[] = {a, b + 28, s + 56, 97 + (a - b) / 2};
    t[i][0] = A[min(a, 27 - a)];
    t[i][1] = A[min(b, 27 - b)];
    t[i][2] = max(0, P[min(s, 27 - s)]);
    t[i][3] = max(0, Q[13 - d]);
    w[i] = -694;
    for (int k = 0; k < 4; k++) {
      w[i] += t[i][k];
      h[i][k] = l[k];
      price[l[k]] = t[i][k];
      line[l[k]][i] = 1;
    }
    for (int j = 0; j < i; j++) {
      for (int k = 0; k < 4; k++)
        if (l[k] == h[j][k]) {
          m[i][j] = m[j][i] = 1 << k;
          nearp[i][j] = nearp[j][i] = 1;
        }
    }
  }
  for (int i = 0; i < N; i++) {
    nearp[i].set(i);
    for (int j = 0; j < i; j++) {
      for (int k = 0; k < N; k++)
        if (bad(i, j, k))
          hit[i][j].set(k);
      hit[j][i] = hit[i][j];
    }
  }
}
struct block {
  int a, b, c, d, e, f, cost, L, R;
};
bool operator<(const block &a, const block &b) { return a.cost < b.cost; }
vector<block> tab[N][16];

// A first and a last singleton, with two pairs of sites between them.
// Each pair is ordered by site index. All required edges must occur,
// and no others on these six vertices.
int missing(int i, int p, int q, int r) {
  int mask = m[i][p] | m[i][q] | m[i][r];
  assert(__builtin_popcount(mask) == 3);
  return t[i][__builtin_ctz(15 ^ mask)];
}
void form() {
  static vector<int> common[N][N];
  for (int i = 0; i < N; i++)
    for (int j = i + 1; j < N; j++)
      if (!m[i][j])
        for (int k = 0; k < N; k++)
          if (m[i][k] && m[j][k])
            common[i][j].push_back(k);
  int count = 0;
  for (int b = 0; b < N; b++)
    for (int c = b + 1; c < N; c++) {
      const auto &v = common[b][c];
      for (int d : v)
        for (int e : v)
          if (d < e && !m[d][e]) {
            if (bad(b, d, e) || bad(c, d, e) || bad(b, c, d) || bad(b, c, e))
              continue;
            for (int a : v)
              if (a != d && a != e && !m[a][d] && !m[a][e]) {
                int five[] = {a, b, c, d, e};
                bool ok = true;
                for (int i = 1; i < 5; i++)
                  for (int j = i + 1; j < 5; j++)
                    if (bad(a, five[i], five[j]))
                      ok = false;
                if (!ok)
                  continue;
                int cost =
                    w[a] + 2 * (w[b] + w[c] + w[d] + w[e] +
                                missing(b, a, d, e) + missing(c, a, d, e));
                if (cost > 1524)
                  continue;
                for (int f : common[d][e])
                  if (f != a && f != b && f != c && !m[f][a] && !m[f][b] &&
                      !m[f][c]) {
                    bool legal = true;
                    for (int i = 0; i < 5; i++)
                      for (int j = i + 1; j < 5; j++)
                        if (bad(f, five[i], five[j]))
                          legal = false;
                    if (!legal)
                      continue;
                    int k = cost + w[f] +
                            2 * (missing(d, b, c, f) + missing(e, b, c, f));
                    if (k > 1524)
                      continue;
                    int l = m[a][b] | m[a][c], r = m[f][d] | m[f][e];
                    tab[a][l].push_back({a, b, c, d, e, f, k, l, r});
                    count++;
                  }
              }
          }
    }
  for (auto &gg : tab)
    for (auto &v : gg)
      sort(v.begin(), v.end());
  cerr << "Blocks " << count << endl;
}
long long stat[6][10];
int chosen[44];

// Recompute the price loss from scratch, counting no vacancy twice.
int fits(int n, mask av) {
  int cap = 0;
  int budget = 762;
  for (int i = 0; i < n; ++i)
    budget -= w[chosen[i]];
  if (budget < 0)
    return -1;
  if (int(av.count()) < 43 - n)
    return -2;
  mask use = av;
  for (int i = 0; i < n; ++i)
    use.set(chosen[i]);
  for (int d = 0; d < 111; d++) {
    int c = (line[d] & use).count();
    cap += min(2, c);
    if (c < 2) {
      budget -= (2 - c) * price[d];
      if (budget < 0)
        return -3;
    }
    if ((d == 27 || d == 55 || d == 83 || d == 110)) {
      if (cap < 43)
        return -4;
      cap = 0;
    }
  }
  return budget;
}
constexpr int limit = 1524;
void walk(int dep, int cost, const mask &avail, const mask &total, int dir,
          int target) {
  auto &p = stat[dep];
  int off = dep * 5, start = chosen[0], a = chosen[off];
  if (dep == target)
    return;
  for (const auto &[z, b, c, d, e, f, K, L, R] : tab[a][dir]) {
    if (cost + K > limit)
      break;
    p[0]++;
    if (!avail[b] || !avail[c] || !avail[d] || !avail[e] || !avail[f])
      continue;
    p[1]++;
    if (dep + 1 == target) {
      if (start > f || start > sym[1][f] || start > sym[2][f] ||
          start > sym[3][f])
        continue;
    }
    const int more[5] = {b, c, d, e, f};
    // Check old sites against new pairs. The reverse test used avail.
    mask walls;
    for (int i : more) {
      walls |= hit[a][i];
      for (int j : more)
        if (j < i)
          walls |= hit[i][j];
    }
    bool ok = true;
    for (int i = 0; i < off; i++)
      if (walls[chosen[i]]) {
        ok = false;
        break;
      }
    if (!ok)
      continue;
    p[2]++;
    // For the next block, avoid every principal line of the old
    // sites except at the join vertex. For arbitrary completions
    // allow lines through either exposed endpoint.
    mask nxt = avail & ~(nearp[a] | nearp[b] | nearp[c] | nearp[d] | nearp[e]);
    mask vv = total & ~(nearp[b] | nearp[c] | nearp[d] | nearp[e]);
    if (dep)
      vv &= ~nearp[a];
    int k = off + 1;
    for (int i : more) {
      chosen[k] = i;
      for (int u = 0; u < k; u++)
        vv &= ~hit[i][chosen[u]];
      ++k;
    }
    if (dep + 1 >= 2) {
      int t = fits(k, vv);
      if (t < 0) {
        p[3 - t]++;
        continue;
      }
    }
    p[3]++;
    if (dep + 1 == target) {
      {
        for (int i = 0; i < k; i++)
          cout << chosen[i] << " ";
        cout << cost + K << " " << vv.count() << "\n";
      }
    } else {
      walk(dep + 1, cost + K, nxt & vv, vv, 15 ^ R, target);
    }
  }
}

int main() {
  setup();
  assert(2 * accumulate(price, price + 111, 0) - 694 * 43 == 762);
  for (int i = 0; i < N; i++)
    assert(w[i] >= 0);
  form();
  for (int i = 0; i < N; i++) {
    if (i > min({sym[1][i], sym[2][i], sym[3][i]}))
      continue;
    chosen[0] = i;
    for (int f : {3, 5, 6, 9, 10, 12})
      walk(0, 0, ~mask(), ~mask(), f, 3);
  }
  for (int j = 0; j < 3; j++) {
    cerr << "Length " << j + 1;
    for (int k = 0; k < 4; k++)
      cerr << " " << stat[j][k];
    cerr << endl;
  }
}
