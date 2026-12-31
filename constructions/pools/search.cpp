#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <set>
#include <vector>
#ifdef NDEBUG
#error Enable assertions to run the census
#endif

using namespace std;
using B = uint64_t;
using M = __uint128_t;
inline int pop(M b) {
  return __builtin_popcountll(b) + __builtin_popcountll(b >> 64);
}
inline int low(M b) {
  return B(b) ? __builtin_ctzll(b) : 64 + __builtin_ctzll(b >> 64);
}
inline M bit(int i) { return M(1) << i; }
constexpr int N = 392, D = 125;
int X[N], Y[N], widx[N][N], lines;
M ban[D][D], dom[7100], uni;
int n, id[D], idx[D][4], setid;
long long visits, success;
int sofar[44];
void init() {
  for (int i = 0; i < N; i++) {
    X[i] = i / 14;
    Y[i] = i % 14 * 2 + (i / 14) % 2;
  }
  for (int i = 0; i < N; i++)
    for (int j = 0; j < i; j++)
      if (!widx[i][j]) {
        int h[30], k = 0;
        for (int z = 0; z < N; z++)
          if ((X[z] - X[i]) * (Y[j] - Y[i]) == (X[j] - X[i]) * (Y[z] - Y[i]))
            h[k++] = z;
        if (k < 3)
          continue;
        int L = ++lines;
        assert(lines < 7100 && k <= 28);
        for (int u = 0; u < k; u++)
          for (int r = 0; r < u; r++)
            widx[h[u]][h[r]] = widx[h[r]][h[u]] = L;
      }
}
constexpr int F = 4096;
struct Edge {
  M mask;
  int w;
  int T[6], sz;
};
Edge E[7200];
int le;
int C[7100];
int inc[D][100], len[D];
void prepare() {
  for (int j = 0; j < le; j++)
    E[j] = {};
  le = 111;
  uni = bit(n) - 1;
  for (int i = 0; i < n; i++) {
    len[i] = 0;
    int x = X[id[i]], y = Y[id[i]];
    idx[i][0] = (x + y) / 2;
    idx[i][1] = 41 + (x - y) / 2;
    idx[i][2] = 55 + x;
    idx[i][3] = 83 + y;
    for (int a : idx[i])
      E[a].mask |= bit(i);
  }
  int list[7100], ls = 0;
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++) {
      int l = widx[id[i]][id[j]];
      if (!l)
        continue;
      if (!dom[l])
        list[ls++] = l;
      dom[l] |= bit(i) | bit(j);
    }
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++)
      ban[i][j] = ban[j][i] = dom[widx[id[i]][id[j]]];
  for (int j = 0; j < ls; j++) {
    int u = list[j];
    M a = dom[u];
    dom[u] = 0;
    if (pop(a) < 3)
      continue;
    int t = low(a), v = low(a & (a - 1));
    bool special = true;
    for (int z = 0; z < 4; z++)
      if (idx[t][z] == idx[v][z])
        special = false;
    if (special)
      E[le++].mask = a;
  }
  for (int i = 0; i < le; i++) {
    Edge &e = E[i];
    e.w = 0;
    e.sz = pop(e.mask);
    assert(e.sz <= 4);
    int cnt = 0;
    for (M a = e.mask; a; a &= a - 1) {
      int u = low(a);
      inc[u][len[u]++] = i;
      assert(len[u] < 100);
      e.T[cnt++] = u;
    }
  }
}

constexpr int mtarget = 41;
struct Price {
  int w[1024], s[D]; // s = F − sum w
};
using Solution = array<int, mtarget>;
set<Solution> leaves;
long long total = 0, allsols = 0;
inline void record(int d) {
  ++success;
  Solution s;
  for (int i = 0; i < d; i++)
    s[i] = id[sofar[i]];
  sort(s.begin(), s.end());
  leaves.insert(s);
}
struct Brief {
  int k, h, t[4];
};
constexpr int iters = 2, rad = 300;
void search(int d, M a, const Price &seed, const int *active, int z) {
  ++visits;
  if (d == mtarget) {
    record(d);
    return;
  }
  int l = mtarget - d;
  if (pop(a) < l)
    return;
  Price pp;
  int b = -F * l, ac[1024], m = 0;
  for (M u = a; u; u &= u - 1) {
    int i = low(u);
    pp.s[i] = seed.s[i];
  }
  Brief edges[1024];
  for (int j = 0; j < z; j++) {
    int k = active[j], w = seed.w[k];
    M f = E[k].mask & a;
    int t = pop(f);
    if (t <= C[k]) {
      // With at most the capacity left, this line can be dropped forever.
      if (w)
        for (; f; f &= f - 1)
          pp.s[low(f)] += w;
      continue;
    }
    assert(t <= 4 && C[k] > 0);
    auto &e = edges[m];
    e.k = k;
    e.h = t;
    pp.w[k] = w;
    for (int ii = 0; ii < t; ii++) {
      e.t[ii] = low(f);
      f &= f - 1;
    }
    ac[m++] = k;
  }
  // A price update of delta changes F minus the incident price sum
  // by -delta on every live site of the line.
  int steps = !d && z == le ? 60 : iters;
  for (int y = 0; y < steps; y++) {
    int R = steps == 60 ? max(80, 24000 / (y + 10)) : rad;
    int sum = -F * l;
    for (int j = 0; j < m; j++) {
      auto &e = edges[j];
      int k = e.k, t = e.h;
      int x = -C[k] * R;
      for (int q = 0; q < t; q++)
        x += clamp(R / 2 + int(pp.s[e.t[q]]), 0, R);
      int w = pp.w[k], delta = max(-w, x / t);
      if (delta) {
        pp.w[k] += delta;
        for (int q = 0; q < t; q++)
          pp.s[e.t[q]] -= delta;
      }
      sum += C[k] * (w + delta);
    }
    for (M u = a; u; u &= u - 1)
      sum += max(0, int(pp.s[low(u)]));
    // Even taking every positive site deficit cannot pay for l sites.
    if (sum < 0)
      return;
    b = sum;
  }
  int k = -1;
  // Branch ordering has no effect on exhaustiveness.
  int rank[D] = {};
  for (int j = 0; j < m; j++) {
    int u = edges[j].k;
    int val = pp.w[u] + 300 * (2 - C[u]) + 200 * (edges[j].h - C[u]);
    for (int ii = 0; ii < edges[j].h; ii++) {
      int i = edges[j].t[ii];
      rank[i] += val;
    }
  }
  int best = -1;
  for (M u = a; u; u &= u - 1) {
    int i = low(u);
    int v = rank[i] + 3 * abs(pp.s[i]);
    if (pp.s[i] > b || pp.s[i] < -b)
      v += 1000000;
    if (v > best)
      best = v, k = i;
  }
  assert(k != -1);
  a ^= bit(k);
  // Taking k must pay its excess. Omitting k must pay its deficit.
  if (-pp.s[k] <= b) {
    M kill = 0;
    for (int q = 0; q < d; q++)
      kill |= ban[k][sofar[q]];
    for (int q = 0; q < len[k]; q++)
      --C[inc[k][q]];
    sofar[d] = k;
    search(d + 1, a & ~kill, pp, ac, m);
    for (int q = 0; q < len[k]; q++)
      ++C[inc[k][q]];
  }
  if (pp.s[k] <= b)
    search(d, a, pp, ac, m);
}

int main() {
  init();
  assert(lines == 6517);
  for (setid = 0; scanf("%d", &n) == 1; setid++) {
    assert(42 <= n && n <= 84);
    for (int i = 0; i < n; i++) {
      assert(scanf("%d", id + i) == 1);
      assert(id[i] >= 0 && id[i] < N && (!i || id[i - 1] < id[i]));
    }
    prepare();
    assert(le < 1024);
    Price pp = {};
    int ac[1024];
    for (int i = 0; i < n; i++)
      pp.s[i] = F;
    for (int i = 0; i < le; i++)
      C[i] = 2, ac[i] = i;
    visits = success = 0;
    search(0, uni, pp, ac, le);
    total += visits;
    allsols += success;
    assert(success >= 42);
    if (setid % 500 == 499)
      fprintf(stderr, "%d pools, %lld visits, %zu distinct leaves, CPU %.1fs\n",
              setid + 1, total, leaves.size(),
              clock() / double(CLOCKS_PER_SEC));
  }
  printf("%d %lld %lld %zu\n", setid, total, allsols, leaves.size());
  for (const auto &s : leaves) {
    for (int i = 0; i < mtarget; i++)
      printf("%d%c", s[i], i + 1 == mtarget ? '\n' : ' ');
  }
}
