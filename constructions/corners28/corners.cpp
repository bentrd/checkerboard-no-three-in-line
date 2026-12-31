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
int point[D], chosen, cid;
long long visits, allvisits, forced, branches;
constexpr int G = 60, H = 4, cli = 38;
int family[L], tight, full[8][28], mf[8];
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
  Edge e[112];
};
State mainp, st[N + 1];
int active[N], val[N], rankp[N];
struct Group {
  int cap, n;
  int cand[28];
};
Group grp[112];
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
      if (family[l] == tight && c > 0) {
        if (countbits(s.b) < c)
          return;
        int x[28];
        s.list(x);
        forced++;
        dfs(insert(available, x[0]), par, depth + 1);
        pop();
        return;
      }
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
      // Exact-capacity lines allow a signed price. Clip for a direct arithmetic
      // bound.
      int w = clamp(x / e.n, (family[u.id] == tight ? -2 * F : 0) - u.fee,
                    4 * F - u.fee);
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
    if (family[p.e[j].id] == tight)
      v += 64000 / (e.n - e.cap);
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
struct Half {
  int count, P[16];
  V member, blocked;
};
int sizeQ[4];
vector<Half> Hh[4];
V region[5];
long long passed = 0, allcases = 0;
void scan(int a, int b, int c, int d, int n, int f, int j) {
  auto &t = Hh[a][n], &v = Hh[b][f], &w = Hh[c][j];
  ++cid;
  chosen = 0;
  visits = 0;
  tight = 8;
  memset(occ, 0, sizeof(occ));
  V avail = region[d] | region[4];
  for (Half *z : {&t, &v, &w})
    for (int g = 0; g < z->count; g++)
      avail = insert(avail, z->P[g]);

  int m = target - chosen;
  if (countbits(avail) < m)
    return;
  // If the fixed outer pair predetermines a full remaining family,
  // exploit all positions in every surviving line of the family.
  for (int i = 1; i <= 4; i++) {
    V cover = {};
    int sum = 0;
    for (int z = 0; z < mf[i]; z++) {
      int h = full[i][z];
      V g = avail & wall[h].b;
      cover |= g;
      if (_mm512_test_epi64_mask(g, g))
        sum += 2 - occ[h];
    }
    if (_mm512_test_epi64_mask(avail, ~cover))
      continue;
    if (sum < m)
      return;
    if (sum == m)
      tight = i;
  }
  ++passed;
  mainp.n = 0;
  for (int f = 1; f <= 4; f++)
    for (int i = 0; i < mf[f]; i++) {
      int k = full[f][i];
      if (family[k] == tight && !_mm512_test_epi64_mask(avail, wall[k].b))
        continue;
      mainp.e[mainp.n++] = {k, baseprice[k]};
    }
  dfs(avail, mainp, 0);
  allvisits += visits;
}
int main() {
  setup();
  for (int p = 0; p < N; p++) {
    int x = X[p], y = Y[p],
        k = (x + y <= 12    ? 0
             : x + y >= 42  ? 1
             : x - y >= 14  ? 2
             : x - y <= -14 ? 3
                            : 4);
    region[k] |= unit[p].b;
  }
  for (int z = 0; z < 4; z++) {
    assert(scanf("%d", &sizeQ[z]) == 1);
    Hh[z].resize(sizeQ[z]);
    for (auto &t : Hh[z]) {
      assert(scanf("%d", &t.count) == 1);
      t.member = V{};
      t.blocked = V{};
      assert(t.count <= 15);
      for (int i = 0; i < t.count; i++) {
        int p;
        assert(scanf("%d", &p) == 1);
        assert(_mm512_test_epi64_mask(region[z], unit[p].b));
        t.P[i] = p;
        t.member |= unit[p].b;
        for (int j = 0; j < i; j++)
          t.blocked |= wall[idx[p][t.P[j]]].b;
      }
    }
  }

  for (int a : {0, 2}) {
    int b = a + 1, c = 2 - a, d = c + 1;
    long long pairs = 0;
    int lower = a == 0 ? 15 : 17;
    for (int n = 0; n < sizeQ[a]; n++) {
      auto &t = Hh[a][n];
      for (int f = 0; f < sizeQ[b]; f++) {
        auto &v = Hh[b][f];
        if (t.count + v.count < lower)
          continue;
        if (_mm512_test_epi64_mask(t.member, v.blocked) ||
            _mm512_test_epi64_mask(v.member, t.blocked))
          continue;
        // The color-preserving reflection swapping the two opposite sectors
        // keeps both other sectors invariant. Compare the first one to the
        // swapped second.
        Set reflect = {};
        for (int ii = 0; ii < v.count; ii++) {
          int p = v.P[ii];
          int j = 14 * Y[p] + X[p] / 2;
          if (!a)
            j = 391 - j;
          reflect.add(j);
        }
        V delta = t.member ^ reflect.b;
        if (_mm512_test_epi64_mask(delta, delta)) {
          int ord[N];
          Set dt;
          dt.b = delta;
          dt.list(ord);
          if (reflect.has(ord[0]))
            continue;
        }
        pairs++;
        V P = t.member | v.member, ban = t.blocked | v.blocked;
        for (int i = 0; i < t.count; i++)
          for (int j = 0; j < v.count; j++)
            ban |= wall[idx[t.P[i]][v.P[j]]].b;
        for (int j = 0; j < sizeQ[c]; j++) {
          auto &w = Hh[c][j];
          if (_mm512_test_epi64_mask(w.member, ban) ||
              _mm512_test_epi64_mask(P, w.blocked))
            continue;
          ++allcases;
          scan(a, b, c, d, n, f, j);
        }
      }
    }
    printf("%d %lld %lld %lld %lld %lld %lld\n", a, pairs, allcases, passed,
           allvisits, forced, branches);
  }
}
