#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <immintrin.h>
#include <vector>
#ifdef NDEBUG
#error This search requires assertions.
#endif
using namespace std;
using B = uint64_t;
using V = __m512i;
constexpr int N = 392, D = 43, L = 6656, F = 65536;
struct Set {
  union {
    V b;
    B w[8];
  };
  inline void add(int p) { w[p >> 6] |= 1ull << (p & 63); }
  inline int has(int p) const { return (w[p >> 6] >> (p & 63)) & 1; }
  inline int list(int *a) const {
    int n = 0;
    for (int i = 0; i < 7; i++)
      for (B s = w[i]; s; s &= s - 1)
        a[n++] = i * 64 + __builtin_ctzll(s);
    return n;
  }
};
inline int countbits(V x) {
  return _mm512_reduce_add_epi64(_mm512_popcnt_epi64(x));
}
int X[N], Y[N], idx[N][N], nl, ns[N], inc[N][128];
constexpr int target = D;
Set unit[N], wall[L];
int baseprice[L], occ[L];
// Starting prices for x, y, x+y and x-y. Only their signs matter to the proof.
int norm[111] = {
    240,  198, 160, 126, 96,  70,  48,  30,  16,  6,   0,   0,   0,   0,
    0,    0,   0,   0,   6,   16,  30,  48,  70,  96,  126, 160, 198, 240,
    240,  198, 160, 126, 96,  70,  48,  30,  16,  6,   0,   0,   0,   0,
    0,    0,   0,   0,   6,   16,  30,  48,  70,  96,  126, 160, 198, 240,
    -160, -76, 0,   68,  128, 180, 224, 260, 294, 328, 360, 384, 400, 408,
    408,  400, 384, 360, 328, 294, 260, 224, 180, 128, 68,  0,   -76, -160,
    -152, -72, 0,   64,  120, 168, 208, 240, 274, 310, 338, 358, 370, 374,
    370,  358, 338, 310, 274, 240, 208, 168, 120, 64,  0,   -72, -152};
int point[D], chosen;
long long visits, forced, branches;
constexpr int G = 70, H = 6, cli = 38;
int family[L], full[8][28], mf[8];
bool col(int p, int q, int r) {
  return (X[q] - X[p]) * (Y[r] - Y[p]) == (Y[q] - Y[p]) * (X[r] - X[p]);
}
void setup() {
  for (int i = 0; i < N; i++) {
    X[i] = i / 14;
    Y[i] = i % 14 * 2 + X[i] % 2;
    unit[i].add(i);
  }
  for (int i = 0; i < N; i++)
    for (int j = 0; j < i; j++) {
      if (idx[i][j])
        continue;
      int t[28], m = 0;
      for (int k = 0; k < N; k++)
        if (col(i, j, k))
          t[m++] = k;
      if (m < 3)
        continue;
      int l = ++nl;
      assert(l < L);
      int a = X[i] - X[j], b = Y[i] - Y[j];
      int s = a == 0    ? X[i]
              : b == 0  ? 28 + Y[i]
              : a == b  ? 97 + (X[i] - Y[i]) / 2
              : a == -b ? 56 + (X[i] + Y[i]) / 2
                        : -1;
      family[l] = s < 0 ? 0 : 1 + s / 28;
      if (family[l])
        full[family[l]][mf[family[l]]++] = l;
      baseprice[l] = s < 0 ? 0 : max(norm[s], 0) * F / 694;
      for (int a = 0; a < m; a++) {
        int p = t[a];
        wall[l].add(p);
        inc[p][ns[p]++] = l;
        assert(ns[p] < 128);
        for (int b = 0; b < a; b++) {
          int q = t[b];
          idx[p][q] = idx[q][p] = l;
        }
      }
    }
}
void success() {
  assert(chosen == target);
  for (int i = 0; i < target; i++)
    for (int j = 0; j < i; j++) {
      assert(point[i] != point[j]);
      for (int k = 0; k < j; k++)
        assert(!col(point[i], point[j], point[k]));
    }
  printf("YES %d", target);
  for (int i = 0; i < target; i++)
    printf(" %d", point[i]);
  puts("");
  fflush(stdout);
  exit(42);
}
inline V insert(V a, int p) {
  V kill = unit[p].b;
  for (int i = 0; i < chosen; i++)
    kill |= wall[idx[p][point[i]]].b;
  point[chosen++] = p;
  for (int j = 0; j < ns[p]; j++)
    occ[inc[p][j]]++;
  return a & ~kill;
}
inline void pop() {
  int p = point[--chosen];
  for (int j = 0; j < ns[p]; j++)
    occ[inc[p][j]]--;
}
struct Edge {
  int id, fee;
};
struct State {
  int n;
  Edge e[L];
};
State mainp, st[N + 1];
int active[N], val[N], rankp[N];
struct Group {
  int cap, n;
  int cand[28];
};
Group grp[L];

void dfs(V available, const State &par, int depth) {
  ++visits;
  assert(depth <= N);
  int rem = target - chosen;
  if (rem == 0) {
    success();
    return;
  }
  Set A;
  A.b = available;
  int t = A.list(active);
  if (t < rem)
    return;
  auto &p = st[depth];
  int m = 0;
  // val is the deficit F minus the incident price sum.
  for (int j = 0; j < t; j++)
    val[active[j]] = F;
  for (int j = 0; j < par.n; j++) {
    auto u = par.e[j];
    int l = u.id, c = 2 - occ[l];
    Set s;
    s.b = available & wall[l].b;
    if (countbits(s.b) <= c) {
      continue;
    }
    assert(c > 0);
    auto &g = grp[m];
    g.cap = c;
    g.n = s.list(g.cand);
    if (u.fee)
      for (int w = 0; w < g.n; w++)
        val[g.cand[w]] -= u.fee;
    p.e[m++] = u;
  }
  assert(m <= 1127);
  p.n = m;
  int B = 0;
  // Update prices heuristically. Only the exact bound b < 0 prunes a node.
  int it = depth == 0 ? G : H;
  for (int r = 0; r < it; r++) {
    int R = depth == 0 ? max(110, 280000 / (r + 14))
                       : max(180, (cli * 100) / (r + 1));
    int b = -F * rem;
    for (int j = 0; j < m; j++) {
      auto &e = grp[j];
      auto &u = p.e[j];
      int x = -e.cap * R;
      for (int k = 0; k < e.n; k++)
        x += clamp(R / 2 + val[e.cand[k]], 0, R);
      int w = clamp(x / e.n, -u.fee, 4 * F - u.fee);
      if (w) {
        u.fee += w;
        for (int k = 0; k < e.n; k++)
          val[e.cand[k]] -= w;
      }
      b += e.cap * u.fee;
    }
    for (int j = 0; j < t; j++)
      b += max(0, val[active[j]]);

    if (b < 0)
      return;
    B = b;
  }
  int maxrank = -1, bp = -1;
  V reject = {};
  for (int j = 0; j < t; j++) {
    int i = active[j];
    rankp[i] = abs(val[i]) * 3;
    if (val[i] < -B)
      reject |= unit[i].b;
    if (val[i] > B)
      bp = i;
  }
  // Omitting a positive deficit or paying an excess costs that amount.
  if (bp >= 0) {
    forced++;
    dfs(insert(available & ~reject, bp), p, depth + 1);
    pop();
    return;
  }
  if (_mm512_test_epi64_mask(reject, reject)) {
    forced++;
    dfs(available & ~reject, p, depth + 1);
    return;
  }
  for (int j = 0; j < m; j++) {
    auto &e = grp[j];
    int v = abs(p.e[j].fee) + (2 - e.cap) * 5000 + min(4, e.n - e.cap) * 1500;
    for (int k = 0; k < e.n; k++)
      rankp[e.cand[k]] += v;
  }
  for (int j = 0; j < t; j++) {
    int i = active[j], v = rankp[i];
    if (v > maxrank)
      maxrank = v, bp = i;
  }
  assert(bp >= 0);
  int cost = val[bp];
  branches++;
  if (cost < 0) {
    dfs(available & ~unit[bp].b, p, depth + 1);
  }
  dfs(insert(available, bp), p, depth + 1);
  pop();
  if (cost >= 0)
    dfs(available & ~unit[bp].b, p, depth + 1);
}

void solve(int x, int y, int u, int v) {
  chosen = visits = forced = branches = 0;
  memset(occ, 0, sizeof(occ));
  V avail = {};
  for (auto p : unit)
    avail |= p.b;
  for (int k = 0; k < 4; k++)
    for (int l = 12; l <= 15; l++) {
      int i = k == 0 ? x : k == 1 ? y : k == 2 ? u : v, j = l;
      if ((i + j) % 2)
        continue;
      if (k >= 2)
        swap(i, j);
      assert(min(i, j) >= 0 && max(i, j) < 28);
      int p = i * 14 + j / 2;
      assert(_mm512_test_epi64_mask(avail, unit[p].b));
      avail = insert(avail, p);
    }
  mainp.n = 0;
  for (int f = 1; f <= 4; f++)
    for (int i = 0; i < mf[f]; i++) {
      int k = full[f][i];
      mainp.e[mainp.n++] = {k, baseprice[k]};
    }
  for (int k = 1; k <= nl; k++) {
    if (family[k] || occ[k] != 1 || countbits(avail & wall[k].b) <= 1)
      continue;
    mainp.e[mainp.n++] = {k, 0};
  }
  dfs(avail, mainp, 0);
  printf("%d %d %d %d %lld %lld %lld\n", x, y, u, v, visits, forced, branches);
  fflush(stdout);
}

int main() {
  setup();
  // Multiset {X,Y}, with simultaneous reversal equivalent by a half turn.
  // X or Y is one of 0=(2,24), 1=(2,25), 2=(3,24), 3=(3,25).
  const int reversed[4] = {3, 1, 2, 0};
  for (int a = 0; a < 4; a++)
    for (int b = a; b < 4; b++) {
      int c = reversed[a], d = reversed[b];
      if (c > d)
        swap(c, d);
      if (4 * a + b > 4 * c + d)
        continue;
      solve(2 + a / 2, 24 + a % 2, 2 + b / 2, 24 + b % 2);
    }
}
