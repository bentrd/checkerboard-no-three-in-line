#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <immintrin.h>
#include <iostream>
#include <map>
#include <vector>
#ifdef NDEBUG
#error Keep assertions enabled
#endif
using namespace std;
using V = __m512i;
using U = uint64_t;
using Row = array<signed char, 28>;
using Mask = bitset<392>;
// Testing arbitrary extension of a given legal 22-set to 43 points.
namespace ext {
const int n = 392;
Mask line[111], block[n][n], cheap[763];
int wt[111], c[n], X[n], Y[n], lab[n][4], cap[111], selected[43];
int a[] = {240, 198, 160, 126, 96, 70, 48, 30, 16, 6, 0, 0, 0, 0};
int s[] = {0, 0, 0, 68, 128, 180, 224, 260, 294, 328, 360, 384, 400, 408};
int h[] = {0, 0, 0, 64, 120, 168, 208, 240, 274, 310, 338, 358, 370, 374};
void init() {
  for (int i = 0; i < 28; i++)
    wt[55 + i] = wt[83 + i] = a[min(i, 27 - i)], wt[i] = s[min(i, 27 - i)];
  for (int i = 0; i < 27; i++)
    wt[28 + i] = h[min(i, 26 - i)];
  int cost = 0;
  for (int u : wt)
    cost += 2 * u;
  assert(cost - 43 * 694 == 762);
  for (int i = 0; i < n; i++) {
    int x = X[i] = i / 14, y = Y[i] = i % 14 * 2 + x % 2;
    int t = 0;
    c[i] = -694;
    for (int j : {(x + y) / 2, 41 + (x - y) / 2, x + 55, y + 83})
      lab[i][t++] = j, line[j].set(i), c[i] += wt[j];
    assert(c[i] >= 0);
    for (int k = c[i]; k <= 762; k++)
      cheap[k].set(i);
  }
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++)
      for (int k = 0; k < n; k++) {
        if ((X[i] - X[k]) * (Y[j] - Y[k]) == (X[j] - X[k]) * (Y[i] - Y[k]))
          block[i][j].set(k), block[j][i].set(k);
      }
}
long long visits = 0;
void go(Mask pool, int depth, int budget) {
  ++visits;
  if (depth == 43) {
    printf("WITNESS");
    for (int i : selected)
      printf(" %d", i);
    puts("");
    fflush(stdout);
    exit(42);
  }
  int active[111], count[111], room[111], cnt = 0;
  int slack = budget;
  for (;;) {
    if (pool.count() < 43 - depth)
      return;
    int t = budget;
    cnt = 0;
    int slots[4] = {};
    for (int h = 0; h < 111; h++)
      if (cap[h]) {
        int free = (pool & line[h]).count(), m = min(free, cap[h]);
        t -= (cap[h] - m) * wt[h];
        if (t < 0)
          return;
        if (m) {
          count[h] = free;
          room[h] = m;
          active[cnt++] = h;
          slots[(h >= 28) + (h >= 55) + (h >= 83)] += m;
        }
      }
    for (int m : slots)
      if (m + depth < 43)
        return;
    if ((pool & ~cheap[t]).none()) {
      slack = t;
      break;
    }
    pool &= cheap[t];
  }
  int winner = -1, best = -1;
  for (int k = 0; k < cnt; k++) {
    int h = active[k];
    int f = count[h], m = room[h], v = wt[h];
    int req = v ? max(0, m - slack / v) : 0;
    int score = ((req ? 600 : 0) + v * 2 + 10) * (1 + m) / (2 * f - m);
    if (score > best)
      winner = h, best = score;
  }
  assert(winner >= 0);

  Mask opts = pool & line[winner];
  for (int j = opts._Find_first(); j < n; j = opts._Find_next(j)) {
    pool.reset(j);
    Mask banned;
    for (int i = 0; i < depth; i++)
      banned |= block[j][selected[i]];
    for (int h : lab[j])
      if (!--cap[h])
        banned |= line[h];
    selected[depth] = j;
    go(pool & ~banned, depth + 1, budget - c[j]);
    for (int h : lab[j])
      ++cap[h];
  }
  if (room[winner] * wt[winner] <= slack)
    go(pool, depth, budget);
}

// Test extension of the sites already selected, from scratch.
void complete(int d, int cost) {
  if (cost > 762)
    return;
  Mask pool;
  pool.set();
  for (int i = 0; i < d; i++) {
    for (int h : lab[selected[i]])
      assert(--cap[h] >= 0);
    for (int j = 0; j < i; j++)
      pool &= ~block[selected[i]][selected[j]];
  }
  go(pool, d, 762 - cost);
  for (int i = 0; i < d; i++)
    for (int h : lab[selected[i]])
      ++cap[h];
}

} // namespace ext

struct Item {
  Row row;
  int cost;
};
using Groups = map<int, vector<Item>>;
struct Point {
  int x, y, h[4], cost;
};
Point p[392];
Mask line0[128], cheap[1200];
int aux[392][2];
int price[111], cap[111], d[128], taken[22];
long long pairs0, trees, nodes;

int lim, jmacro;
// Extra cells: the nine residue pairs modulo three and eight modulo four.
bool residues(int *d) {
  int X[4] = {}, Y[4] = {}, x[3] = {}, y[3] = {}, a[3] = {}, b[3] = {}, P = 0,
      Q = 0;
  for (int i = 0; i < 28; i++) {
    X[i % 4] += d[i + 55];
    Y[i % 4] += d[i + 83];
    x[i % 3] += d[i + 55];
    y[i % 3] += d[i + 83];
    a[(2 * i) % 3] += d[i];
    if (i % 2)
      P += d[i];
    if (i < 27) {
      b[(2 * i + 1) % 3] += d[i + 28];
      if (!(i % 2))
        Q += d[i + 28];
    }
  }
  for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++) {
      int n = x[i] + y[j] + a[(i + j) % 3] + b[(3 + i - j) % 3] - 22;
      if (n < 0 || n % 3)
        return false;
      d[111 + 3 * i + j] = n / 3;
    }
  int O = X[1] + X[3], t = P + Q - O;
  if (t < 0 || t % 2)
    return false;
  t /= 2;
  int c = X[0] + Y[0] - t, e = X[1] + Y[1] + P - t - O;
  if (c % 2 || e % 2)
    return false;
  d[120] = c / 2;
  d[121] = X[0] - d[120];
  d[124] = Y[0] - d[120];
  d[125] = X[2] - d[124];
  d[122] = e / 2;
  d[123] = X[1] - d[122];
  d[126] = Y[1] - d[122];
  d[127] = X[3] - d[126];
  for (int j = 120; j < 128; j++)
    if (d[j] < 0)
      return false;
  return true;
}
// Vectors of 55+9 and 56+8 bytes. Every site hits three classes per vector.
V inc[2][392], unit[392], fixedBan[392];
bool doubleHere[392];
// GCC/libstdc++ on x86-64. The main routine checks each singleton position.
inline V loadMask(const Mask &m) { return _mm512_maskz_loadu_epi64(127, &m); }
static_assert(sizeof(Mask) == 56);
V B[392][392], ban0[128], dear[1200];
long long found = 0;
inline void minus0(V m, V &f, V &g) {
  alignas(64) U words[8];
  _mm512_store_si512(words, m);
  for (int k = 0; k < 7; k++)
    for (U s = words[k]; s; s &= s - 1) {
      int i = k * 64 + __builtin_ctzll(s);
      f = _mm512_sub_epi8(f, inc[0][i]);
      g = _mm512_sub_epi8(g, inc[1][i]);
    }
}
inline int smallest(V t) {
  auto a = _mm256_min_epu8(_mm512_castsi512_si256(t),
                           _mm512_extracti64x4_epi64(t, 1));
  auto b =
      _mm_min_epu8(_mm256_castsi256_si128(a), _mm256_extracti128_si256(a, 1));
  b = _mm_min_epu8(b, _mm_srli_epi16(b, 8));
  return _mm_extract_epi16(_mm_minpos_epu16(b), 0);
}
inline V score0(V f, V d) {
  auto t = _mm512_sub_epi8(f, d);
  return _mm512_mask_sub_epi8(
      _mm512_set1_epi8(127), _mm512_cmpgt_epi8_mask(d, _mm512_setzero_si512()),
      _mm512_add_epi8(_mm512_add_epi8(t, t), _mm512_set1_epi8(2)), d);
}
// Exact-cover tree on 22 sites. f,g are free counts, ds,ax remaining quotas.
void fast(V pool, int depth, int budget, V f, V g, V ds, V ax) {
  ++nodes;

  // This seed is legal. Start a new extension tree with no prescribed margins.
  if (depth == 22) {
    ++found;
    int cost = 0;
    for (int j = 0; j < 22; j++) {
      ext::selected[j] = taken[j];
      cost += ext::c[taken[j]];
    }
    ext::complete(22, cost);
    return;
  }
  if (_mm512_cmplt_epu8_mask(f, ds) || _mm512_cmplt_epu8_mask(g, ax))
    return;
  V u = _mm512_mask_mov_epi8(_mm512_set1_epi8(127), (1ULL << 55) - 1,
                             score0(f, ds)),
    v = _mm512_mask_mov_epi8(_mm512_set1_epi8(127), (1ULL << 56) - 1,
                             score0(g, ax));
  int val = smallest(_mm512_min_epu8(u, v));
  assert(val < 127);
  V sm = _mm512_set1_epi8(val);
  U mask = _mm512_cmpeq_epu8_mask(u, sm);
  int h = mask ? __builtin_ctzll(mask)
               : 55 + __builtin_ctzll(_mm512_cmpeq_epu8_mask(v, sm));
  alignas(64) U words[8];
  _mm512_store_si512(words, pool & ban0[h]);
  int ways = 1 + val / 2;
  U flatten = _mm512_cmpeq_epi8_mask(ds, _mm512_set1_epi8(1));
  U flatax = _mm512_cmpeq_epi8_mask(ax, _mm512_set1_epi8(1));
  for (int k = 0; k < 7; k++)
    for (U s = words[k]; s; s &= s - 1) {
      int j = k * 64 + __builtin_ctzll(s);
      pool ^= unit[j];
      f = _mm512_sub_epi8(f, inc[0][j]);
      g = _mm512_sub_epi8(g, inc[1][j]);
      int credit = budget - p[j].cost;
      assert(credit >= 0);
      V ban = dear[credit] | fixedBan[j];
      for (int z = 0; z < depth; z++)
        ban |= B[j][taken[z]];
      if (doubleHere[j] && (jmacro < 55 ? ((flatten >> jmacro) & 1)
                                        : ((flatax >> (jmacro - 55)) & 1)))
        ban |= ban0[jmacro];
      if ((flatten >> (55 + aux[j][0])) & 1)
        ban |= ban0[111 + aux[j][0]];
      if ((flatax >> (56 + aux[j][1])) & 1)
        ban |= ban0[120 + aux[j][1]];
      taken[depth] = j;
      ban &= pool;
      V ff = f, gg = g;
      minus0(ban, ff, gg);
      fast(pool ^ ban, depth + 1, credit, ff, gg,
           _mm512_sub_epi8(ds, inc[0][j]), _mm512_sub_epi8(ax, inc[1][j]));
      if (!--ways)
        return;
    }
  assert(false);
}
// Reversals preserving a diagonal assignment can still permute axial words.
bool symS, symH;
void search(const Row &x, const Row &y, int b) {
  if (symS && lexicographical_compare(y.rbegin(), y.rend(), x.begin(), x.end()))
    return;
  if (symH && y < x)
    return;
  if (symS && symH &&
      lexicographical_compare(x.rbegin(), x.rend(), x.begin(), x.end()))
    return;

  ++pairs0;
  Mask av = cheap[b];
  for (int i = 0; i < 28; i++)
    d[i + 55] = x[i], d[i + 83] = y[i];
  if (!residues(d))
    return;
  V ds = {}, ax = {}, f = {}, g = {};
  for (int h = 0; h < 111; h++)
    if (!d[h])
      av &= ~line0[h];
    else
      ((unsigned char *)(h < 55 ? &ds : &ax))[h < 55 ? h : h - 55] = d[h];

  for (int h = 111; h < 128; h++)
    if (!d[h])
      av &= ~line0[h];
    else
      ((unsigned char *)(h < 120 ? &ds : &ax))[h < 120 ? h - 56 : h - 64] =
          d[h];
  for (int i = av._Find_first(); i < 392; i = av._Find_next(i)) {
    f = _mm512_add_epi8(f, inc[0][i]);
    g = _mm512_add_epi8(g, inc[1][i]);
  }
  ++trees;
  fast(loadMask(av), 0, b, f, g, ds, ax);
}

int ord0[28], a0;
// At the distinguished axis force the doubled level. All other levels are binary.
void gen(Groups &G, Row &a, int i, int count, int sum, int z, int o, int c,
         int budget) {
  if (c > lim || c > budget || count < 0 || 2 * (28 - i) < count)
    return;
  if (i == 28) {
    if (sum == 0)
      G[z * 32 + o].push_back({a, c});
    return;
  }
  int l = ord0[i], t = 2 * l - 27, q = cap[l + a0], w = price[l + a0];
  if (abs(sum) > abs(t) * count)
    return;
  for (int j = (q == 2 ? 2 : 0); j <= q; j++) {
    a[l] = j;
    gen(G, a, i + 1, count - j, sum - j * t, z + j * t * t, o + j * (l & 1),
        c + (q - j) * w, budget);
  }
}
// Join axial words by signed sums, joint square sum and equal odd populations.
void solve(int b) {
  symS = symH = false;
  if (jmacro >= 41 && jmacro <= 47) {
    symS = equal(d, d + 14, make_reverse_iterator(d + 28));
    if (jmacro == 41) {
      if (lexicographical_compare(make_reverse_iterator(d + 55),
                                  make_reverse_iterator(d + 28), d + 28,
                                  d + 55))
        return;
      symH = equal(d + 28, d + 41, make_reverse_iterator(d + 55));
    }
  }

  int x = 0, y = 0, z = 0;
  for (int i = 0; i < 55; i++) {
    int s = (i < 28 ? 2 * i - 27 : 2 * i - 82);
    x += s * d[i];
    y += i < 28 ? s * d[i] : -s * d[i];
    z += 2 * d[i] * s * s;
  }
  Groups A, B;
  Row a{};
  a0 = 55;
  gen(A, a, 0, 22, x, 0, 0, 0, b);
  a0 = 83;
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
// No cutoff. Case 69 has all capacities one, including on the indexed line.
int main() {
  ext::init();
  fill(ext::cap, ext::cap + 111, 2);
  for (int &v : price)
    assert(scanf("%d", &v) == 1);

  for (int i = 0; i < 28; i++)
    ord0[i] = i % 2 ? 27 - i / 2 : i / 2;

  for (int i = 0; i < 392; i++) {
    int x = i / 14, y = 2 * (i % 14) + x % 2;
    p[i] = {x, y, {(x + y) / 2, 41 + (x - y) / 2, 55 + x, 83 + y}, -694};
    for (int h : p[i].h) {
      line0[h].set(i);
      p[i].cost += price[h];
      ((unsigned char *)&inc[h >= 55][i])[h < 55 ? h : h - 55] = 1;
    }
    assert(p[i].cost >= 0);
    aux[i][0] = 3 * (x % 3) + y % 3;
    aux[i][1] = 2 * (x % 4) + y % 4 / 2;
    line0[111 + aux[i][0]].set(i);
    line0[120 + aux[i][1]].set(i);
    ((unsigned char *)&inc[0][i])[55 + aux[i][0]] = 1;
    ((unsigned char *)&inc[1][i])[56 + aux[i][1]] = 1;
    for (int j = p[i].cost; j < 1200; j++)
      cheap[j].set(i);
  }
  for (int i = 0; i < 392; i++) {
    Mask t;
    t.set(i);
    unit[i] = loadMask(t);
    alignas(64) U v[8];
    _mm512_store_si512(v, unit[i]);
    assert(v[i / 64] == (U(1) << (i % 64)));
    for (int j = 0; j < 392; j++)
      B[i][j] = loadMask(ext::block[i][j]);
  }
  for (int h = 0; h < 128; h++)
    ban0[h] = loadMask(line0[h]);
  for (int b = 0; b < 1200; b++)
    dear[b] = ~loadMask(cheap[b]);
  int b;
  while (scanf("%d%d", &jmacro, &lim) == 2) {
    assert(0 <= jmacro && jmacro < 111 && lim <= 762);
    for (int i = 0; i < 392; i++) {
      fixedBan[i] = _mm512_setzero_si512();
      doubleHere[i] = false;
      for (int h : p[i].h)
        if (h != jmacro)
          fixedBan[i] |= ban0[h];
        else
          doubleHere[i] = true;
    }
    // Here cap is the separate array of capacities for the 22-site test.
    for (int &v : cap)
      assert(scanf("%d", &v) == 1);
    int cases = 0;
    pairs0 = trees = nodes = found = ext::visits = 0;
    while (scanf("%d", &b) == 1 && b >= 0) {
      assert(b <= lim);
      for (int i = 0; i < 55; i++)
        assert(scanf("%d", &d[i]) == 1);
      ++cases;
      solve(b);
    }
    printf("%d %d %lld %lld %lld %lld %lld\n", jmacro, cases, pairs0, trees,
           nodes, found, ext::visits);
    fflush(stdout);
  }
}
