#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <immintrin.h>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Assertions must be enabled
#endif
using namespace std;
using B = uint64_t;
struct M {
  B w[3];
  inline void set(int i) { w[i >> 6] |= 1ull << (i & 63); }
  inline void clr(int i) { w[i >> 6] &= ~(1ull << (i & 63)); }
  inline int low() const {
    return w[0]   ? __builtin_ctzll(w[0])
           : w[1] ? 64 + __builtin_ctzll(w[1])
                  : 128 + __builtin_ctzll(w[2]);
  }
  inline int pop() const {
    return __builtin_popcountll(w[0]) + __builtin_popcountll(w[1]) +
           __builtin_popcountll(w[2]);
  }
  inline M operator&(const M &t) const {
    return {w[0] & t.w[0], w[1] & t.w[1], w[2] & t.w[2]};
  }
  inline void take(const M &t) {
    w[0] &= ~t.w[0];
    w[1] &= ~t.w[1];
    w[2] &= ~t.w[2];
  }
};
constexpr int N = 392, D = 176;
int x[N], y[N], f[N], P[N][4], C[196], O[196][4];
int L[N][N], lc;
// Line 0 has empty mask throughout.
M reduced[7100];
int incident[N][N], sz[N];
// Build all maximal collinear sets containing at least three sites.
// The first two sites fix a primitive step in the even checkerboard lattice.
void init() {
  for (int i = 0; i < N; i++) {
    int a = x[i] = i / 14, b = y[i] = 2 * (i % 14) + (a & 1);
    int c = abs(a + b - 27) / 2, d = abs(a - b) / 2;
    int u = P[i][0] = (a + b) / 2, v = P[i][1] = 41 + (a - b) / 2;
    P[i][2] = 55 + a;
    P[i][3] = 83 + b;
    int k = f[i] = 14 * c + d;
    O[k][C[k]++] = i;
  }
  for (int i = 0; i < N; i++)
    for (int j = 0; j < i; j++)
      if (!L[i][j]) {
        int dx = x[i] - x[j], dy = y[i] - y[j];
        if ((unsigned)(x[j] - dx) < 28 && (unsigned)(y[j] - dy) < 28)
          continue;
        if ((unsigned)(x[i] + dx) >= 28 || (unsigned)(y[i] + dy) >= 28)
          continue;
        int g = gcd(dx, dy);
        if (((dx + dy) / g) & 1)
          g /= 2;
        if (g > 1)
          continue;
        lc++;
        assert(lc < 7100);
        int n = 0, p[28];
        for (int a = x[j], b = y[j]; (unsigned)a < 28 && (unsigned)b < 28;
             a += dx, b += dy) {
          int id = 14 * a + b / 2;
          for (int z = 0; z < n; z++)
            L[id][p[z]] = L[p[z]][id] = lc;
          p[n++] = id;
          incident[id][sz[id]++] = lc;
          assert(sz[id] < N);
        }
        assert(n >= 3);
      }
}
M base[160];
int need[160], cnt[160], active[160], na, idx[D], n;
int cards[196], cur[43];
long long nodes, leaves;
int best;
struct alignas(64) T {
  signed char w[128];
  void clear() {
    for (int a = 0; a < 128; a++)
      w[a] = 0;
  }
};
T wgt[D];
// h = number available minus remaining demand, d = remaining demand.
// Removing an unselected site lowers h. Selecting it lowers d and leaves
// h unchanged. All counts fit in signed bytes. Active fold counts and
// positive mandatory line counts are indexed in this order.
#ifdef VECTORIZED
using V = __m512i;
struct S {
  V h0, h1, d0, d1;
  inline void rem(int z) {
    h0 = _mm512_sub_epi8(h0, *reinterpret_cast<const V *>(&wgt[z].w[0]));
    h1 = _mm512_sub_epi8(h1, *reinterpret_cast<const V *>(&wgt[z].w[64]));
  }
  inline void add(int z) {
    d0 = _mm512_sub_epi8(d0, *reinterpret_cast<const V *>(&wgt[z].w[0]));
    d1 = _mm512_sub_epi8(d1, *reinterpret_cast<const V *>(&wgt[z].w[64]));
  }
};
inline int seek(V a, V b, int value) {
  V z = _mm512_set1_epi8(value);
  auto ma = _mm512_cmpeq_epi8_mask(a, z);
  if (ma)
    return __builtin_ctzll(ma);
  auto mb = _mm512_cmpeq_epi8_mask(b, z);
  if (mb)
    return 64 + __builtin_ctzll(mb);
  return -1;
}
inline int choose(S s) {
  if (_mm512_movepi8_mask(s.h0) | _mm512_movepi8_mask(s.h1))
    return -1;
  V a = _mm512_mask_mov_epi8(
      _mm512_set1_epi8(100),
      _mm512_cmpgt_epi8_mask(s.d0, _mm512_setzero_si512()), s.h0);
  V b = _mm512_mask_mov_epi8(
      _mm512_set1_epi8(100),
      _mm512_cmpgt_epi8_mask(s.d1, _mm512_setzero_si512()), s.h1);
  int v = seek(a, b, 0);
  if (v >= 0)
    return v;
  v = seek(a, b, 1);
  if (v >= 0)
    return v;
  v = seek(a, b, 2);
  if (v >= 0)
    return v;
  v = seek(a, b, 3);
  if (v >= 0)
    return v;
  return -1;
}
static_assert(sizeof(S) == 256);
#else
struct S {
  signed char h[128], d[128];
  void rem(int z) {
    for (int i = 0; i < 128; i++)
      h[i] -= wgt[z].w[i];
  }
  void add(int z) {
    for (int i = 0; i < 128; i++)
      d[i] -= wgt[z].w[i];
  }
};
inline int choose(const S &s) {
  int best = -1;
  for (int i = 0; i < na; i++) {
    if (s.h[i] < 0)
      return -1;
    if (s.d[i] > 0 && (best < 0 || s.h[i] < s.h[best]))
      best = i;
  }
  assert(best >= 0 && s.h[best] <= 3);
  return best;
}
#endif
// Some orbit still requires a point whenever d<n. Each orbit has
// at most four sites. Therefore the smallest active h is at most 3.
// Enumerate the first chosen point in that constraint, skipping earlier
// candidates. A branch needing r of f options has f-r+1 children.
void dfs(int d, M a, S s) {
  ++nodes;
  best = max(best, d);
  if (d == n) {
    ++leaves;
    if (n == 43) {
      printf("WIN");
      for (int j = 0; j < d; j++)
        printf(" %d", cur[j]);
      puts("");
      fflush(stdout);
      exit(42);
    }
    return;
  }
  int i = choose(s);
  if (i == -1)
    return;
  int k = active[i];
  M bestM = a & base[k];
#ifdef VECTORIZED
  int bn = reinterpret_cast<unsigned char *>(&s)[i] + 1;
#else
  int bn = s.h[i] + 1;
#endif
  while (bn--) {
    int q = bestM.low();
    bestM.clr(q);
    a.clr(q);
    M u = a;
    int p = cur[d] = idx[q];
    int y = 111 + q / 4;
    if (++cnt[y] == need[y])
      u.take(base[y]);
    for (int j = 0; j < d; j++)
      u.take(reduced[L[p][cur[j]]]);
    S t = s;
    t.add(q);
    for (int j = 0; j < 3; j++) {
      B b = a.w[j] ^ u.w[j];
      while (b) {
        t.rem(__builtin_ctzll(b) + (j << 6));
        b &= b - 1;
      }
    }
    dfs(d + 1, u, t);
    s.rem(q);
    --cnt[y];
  }
}
void solve() {
  int t = 0, U[14] = {}, V[14] = {}, R[14] = {}, start = -1;
  for (int i = 0; i < 160; i++)
    base[i] = {}, need[i] = cnt[i] = 0;
  na = 0;
  M avail = {};
  for (int h = 0; h < 196; h++)
    if (cards[h]) {
      int d = cards[h], a = h / 14, b = h % 14;
      assert(d <= C[h]);
      U[a] += d;
      V[b] += d;
      R[a + b] += d;
      R[abs(2 * a + 1 - 2 * b) / 2] += d;
      need[111 + t] = d;
      active[na++] = 111 + t;
      for (int z = 0; z < C[h]; z++) {
        int q = 4 * t + z, p = idx[q] = O[h][z];
        for (int i = 0; i < sz[p]; i++)
          reduced[incident[p][i]] = {};
        // The color-preserving symmetries act transitively on an orbit.
        // Fix the sole choice in the first singleton orbit of size four.
        if (start < 0 && d == 1 && b && z > 0)
          continue;
        avail.set(q);
        base[111 + t].set(q);
        for (int i : P[p])
          base[i].set(q);
      }
      if (start < 0 && b && d == 1)
        start = h;
      t++;
    }
  for (int q = 0; q < 4 * t; q++)
    if ((avail.w[q >> 6] >> (q & 63)) & 1) {
      int p = idx[q];
      for (int i = 0; i < sz[p]; i++)
        reduced[incident[p][i]].set(q);
    }
  // For each signed diagonal line, at most two sites can lie on its
  // reflected partner. A folded axial group has four lines of capacity
  // two. Thus any one line must use at least the folded total minus six.
  for (int i = 0; i < 28; i++)
    need[i] = U[abs(2 * i - 27) / 2] - 2;
  for (int i = 28; i < 55; i++)
    need[i] = V[abs(i - 41)] - (i == 41 ? 0 : 2);
  for (int i = 55; i < 111; i++)
    need[i] = R[abs(2 * ((i - 55) % 28) - 27) / 2] - 6;
  for (int i = 0; i < 111; i++) {
    assert(need[i] <= 2);
    if (need[i] > 0)
      active[na++] = i;
  }
  nodes = leaves = best = 0;
  assert(na <= 128);
  T H = {}, Y = {};
  for (int q = 0; q < 4 * t; q++)
    wgt[q].clear();
  for (int i = 0; i < na; i++) {
    int k = active[i];
    H.w[i] = base[k].pop() - need[k];
    Y.w[i] = need[k];
    for (int j = 0; j < 3; j++) {
      B b = base[k].w[j];
      while (b) {
        wgt[__builtin_ctzll(b) + (j << 6)].w[i] = 1;
        b &= b - 1;
      }
    }
  }
  S s;
#ifdef VECTORIZED
  memcpy(&s.h0, H.w, 64);
  memcpy(&s.h1, H.w + 64, 64);
  memcpy(&s.d0, Y.w, 64);
  memcpy(&s.d1, Y.w + 64, 64);
#else
  memcpy(s.h, H.w, 128);
  memcpy(s.d, Y.w, 128);
#endif
  dfs(0, avail, s);
}
int main() {
  init();
  assert(lc == 6517);
  long long count = 0, total = 0;
  int depth = 0;
  while (scanf("%d", &n) == 1) {
    assert(n == 43);
    fill(cards, cards + 196, 0);
    for (int j = 0; j < n; j++) {
      int k;
      assert(scanf("%d", &k) == 1 && k >= 0 && k < 196);
      cards[k]++;
    }
    solve();
    assert(!leaves);
    ++count;
    total += nodes;
    depth = max(depth, best);
  }
  printf("%lld %lld %d\n", count, total, depth);
}
