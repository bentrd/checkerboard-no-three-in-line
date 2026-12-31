#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <immintrin.h>
#include <iostream>
#include <numeric>
#include <unordered_map>
#include <vector>
#ifdef NDEBUG
#error Keep assertions enabled
#endif
using namespace std;
using V = __m512i;
using U = uint64_t;
using Mask = bitset<392>;
// Testing arbitrary extension of a legal 21- or 22-set to 43 points.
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
    if (int(pool.count()) < 43 - depth)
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

struct Point {
  int x, y, h[4], cost;
};
Point p[392];
Mask line0[128], cheap[1200];
int aux[392][2];
int price[111], d[128], taken[22];
long long trees, nodes;

int target, first, second, extra[392];
Mask common;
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
      int n = x[i] + y[j] + a[(i + j) % 3] + b[(3 + i - j) % 3] - target;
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
V inc[2][392], fixedBan[392];
// GCC/libstdc++ on x86-64. The main routine checks each singleton position.
inline V loadMask(const Mask &m) { return _mm512_maskz_loadu_epi64(127, &m); }
static_assert(sizeof(Mask) == 56);
V B[7000], ban0[128], dear[1200];
uint16_t pos[392][392];
struct Inc {
  V d, a;
};
Inc incs[392];
long long found = 0;
inline void minus0(V m, V &f, V &g) {
  alignas(64) U words[8];
  _mm512_store_si512(words, m);
  for (int k = 0; k < 7; k++)
    for (U s = words[k]; s; s &= s - 1) {
      int i = k * 64 + __builtin_ctzll(s);
      f = _mm512_sub_epi8(f, incs[i].d);
      g = _mm512_sub_epi8(g, incs[i].a);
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
// Exact-cover search. f,g count available sites, ds,ax the remaining quotas.
void fast(V pool, int depth, int budget, V f, V g, V ds, V ax) {
  ++nodes;

  // This seed is legal. Start a new extension tree with no prescribed margins.
  if (depth == target) {
    assert(budget == 0);
    ++found;

    int cost = 0;
    for (int j = 0; j < target; j++) {
      ext::selected[j] = taken[j];
      cost += ext::c[taken[j]];
    }
    ext::complete(target, cost);
    return;
  }
  if (_mm512_cmplt_epu8_mask(f, ds) || _mm512_cmplt_epu8_mask(g, ax))
    return;

  // There is always a family without doubled lines. We may choose
  // a line with remaining demand exactly one.
  U flatten = _mm512_cmpeq_epi8_mask(ds, _mm512_set1_epi8(1));
  U flatax = _mm512_cmpeq_epi8_mask(ax, _mm512_set1_epi8(1));
  V u = _mm512_mask_mov_epi8(_mm512_set1_epi8(127),
                             flatten & ((1ULL << 55) - 1), f),
    v = _mm512_mask_mov_epi8(_mm512_set1_epi8(127), flatax & ((1ULL << 56) - 1),
                             g);
  int val = smallest(_mm512_min_epu8(u, v));
  assert(val < 127);
  V sm = _mm512_set1_epi8(val);
  U mask = _mm512_cmpeq_epu8_mask(u, sm);
  int h = mask ? __builtin_ctzll(mask)
               : 55 + __builtin_ctzll(_mm512_cmpeq_epu8_mask(v, sm));
  alignas(64) U words[8];
  _mm512_store_si512(words, pool & ban0[h]);
  int ways = val;
  for (int k = 0; k < 7; k++)
    for (U s = words[k]; s; s &= s - 1) {
      int j = k * 64 + __builtin_ctzll(s);
      int credit = budget - p[j].cost;
      assert(credit >= 0);
      // All candidates for this branch lie on one line closed by j.
      V ban = dear[credit] | fixedBan[j];
#ifdef FRINGE
      // More than two labels may be doubled or intersect here.
      for (int t : p[j].h)
        if (t < 55 ? ((flatten >> t) & 1) : ((flatax >> (t - 55)) & 1))
          ban |= ban0[t];
#else
      // Each site in this pool belongs to at most one possible doubled line.
      int t = extra[j];
      if (t >= 0 &&
          (t < 55 ? ((flatten >> t) & 1) : ((flatax >> (t - 55)) & 1)))
        ban |= ban0[t];
#endif
#pragma GCC unroll 4
      for (int z = 0; z < depth; z++)
        ban |= B[pos[j][taken[z]]];
      if ((flatten >> (55 + aux[j][0])) & 1)
        ban |= ban0[111 + aux[j][0]];
      if ((flatax >> (56 + aux[j][1])) & 1)
        ban |= ban0[120 + aux[j][1]];
      taken[depth] = j;
      ban &= pool;
      V ff = f, gg = g;
      minus0(ban, ff, gg);
      fast(pool ^ ban, depth + 1, credit, ff, gg,
           _mm512_sub_epi8(ds, incs[j].d), _mm512_sub_epi8(ax, incs[j].a));
      if (!--ways)
        return;
    }
  assert(false);
}

void word(uint32_t w, int start, int len) {
  for (int i = 0; i < len; i++)
    d[start + i] = (w >> i) & 1;
}
int syms;
int flip(int h, int k) {
  if (h < 28)
    return (k & 1) ? 27 - h : h;
  if (h < 55)
    return (k & 2) ? 82 - h : h;
  int a = (h - 55) / 28, v = (h - 55) % 28;
  if (k & 1)
    a = 1 - a, v = 27 - v;
  if (k & 2)
    a = 1 - a;
  return 55 + a * 28 + v;
}
uint32_t rev(uint32_t w, int n = 28) {
  uint32_t v = 0;
  for (int k = 0; k < n; k++)
    v = v * 2 + (w >> k & 1);
  return v;
}
void fixed_search(Mask av, int b);
void search(uint32_t s, uint32_t h, uint32_t x, uint32_t y, int b) {
  // Only symmetries preserving the two labels as an unordered pair.
  if (syms) {
    using T = array<uint32_t, 4>;
    T q{s, h, x, y};
    if ((syms & 2) && T{rev(s), h, rev(y), rev(x)} < q)
      return;
    if ((syms & 4) && T{s, rev(h, 27), y, x} < q)
      return;
    if ((syms & 8) && T{rev(s), rev(h, 27), rev(x), rev(y)} < q)
      return;
  }
  word(s, 0, 28);
  word(h, 28, 27);
  word(x, 55, 28);
  word(y, 83, 28);
  if (target == 22) {
    ++d[first];
    ++d[second];
  }
  // If the two exceptional lines meet, their intersection is forbidden.
  // The chosen 22-set must have disjoint edges.
  fixed_search(cheap[b] & ~common, b);
}
void fixed_search(Mask av, int b) {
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
    f = _mm512_add_epi8(f, incs[i].d);
    g = _mm512_add_epi8(g, incs[i].a);
  }
  ++trees;
  fast(loadMask(av), 0, b, f, g, ds, ax);
}

struct Row {
  uint32_t mask;
  int cost, m, z, odd;
};
int s[5] = {0, 28, 55, 83, 111};
int fixedID[111], sz, bound, ord[28];
vector<Row> R[4];
void gen(int k, int i, int count, int cost, int m, int z, int odd,
         uint32_t mask) {
  if (count < 0 || sz - i < count || cost > bound)
    return;
  if (i == sz) {
    R[k].push_back({mask, cost, m, z, odd});
    return;
  }
  int l = ord[i], v = 2 * l - sz + 1, p = price[s[k] + l];
  for (int j = 0; j <= 1; j++) {
    if (fixedID[s[k] + l] && j != target - 21)
      continue;
    gen(k, i + 1, count - j, cost + (fixedID[s[k] + l] ? 0 : max(0, p) - j * p),
        m + j * v, z + j * v * v, odd + j * (l & 1), mask | (uint32_t(j) << l));
  }
}
long long nrows, nsolutions;

void solve(int x, int y, int h) {
  fixedID[x] = fixedID[y] = 1;
  target = h;
  // The two labels are forced to be empty at target 21 and doubled
  // at target 22. Pay their fixed charges now.
  bound = h == 22
              ? 34 + price[x] + price[y] - max(0, -price[x]) - max(0, -price[y])
              : 728 - max(0, price[x]) - max(0, price[y]);
  for (int k = 0; k < 4; k++) {
    sz = s[k + 1] - s[k];
    // A binary occupancy mask stores the first copy. Preload
    // the contribution of every second copy to the moments.
    int offset = 0, m = 0, z = 0, o = 0;
    if (h == 22)
      for (int j : {x, y})
        if (j >= s[k] && j < s[k + 1]) {
          offset++;
          int t = 2 * (j - s[k]) - sz + 1;
          m += t;
          z += t * t;
          o += (j - s[k]) & 1;
        }
    iota(ord, ord + sz, 0);
    sort(ord, ord + sz, [&](int a, int b) {
      return abs(price[s[k] + a]) > abs(price[s[k] + b]);
    });
    R[k].clear();
    gen(k, 0, h - offset, 0, m, z, o, 0);
  }
  static vector<Row> X[501];
  static unordered_map<int, vector<Row>> Y;
  for (auto &v : X)
    v.clear();
  Y.clear();
  for (auto &a : R[2]) {
    assert(abs(a.m) <= 230);
    X[a.m + 250].push_back(a);
  }
  // At least 20 distinct axial labels when the target is 22.
  // The 20 largest signed labels sum to 160, so 230 is a safe bound.
  auto key = [](int m, int z, int o) {
    assert(abs(m) <= 230 && z >= 0 && z <= 22 * 27 * 27 && 0 <= o && o <= 22);
    return ((m + 250) * 25000 + z) * 32 + o;
  };
  for (auto &a : R[3])
    Y[key(a.m, a.z, a.odd)].push_back(a);
  for (auto &p : Y)
    sort(p.second.begin(), p.second.end(),
         [](auto &x, auto &y) { return x.cost < y.cost; });
  for (auto &v : X)
    sort(v.begin(), v.end(), [](auto &x, auto &y) { return x.cost < y.cost; });
  nrows = nsolutions = 0;

  for (auto &u : R[0])
    for (auto &v : R[1]) {
      int b = bound - u.cost - v.cost;
      if (b < 0)
        continue;
      ++nrows;
      int m = u.m + v.m, n = u.m - v.m, z = 2 * (u.z + v.z);
      if (abs(m) > 230 || abs(n) > 230)
        continue;
      for (auto &a : X[m + 250]) {
        if (a.cost > b)
          break;

        if (z < a.z || z - a.z > 22 * 27 * 27)
          continue;
        auto it = Y.find(key(n, z - a.z, a.odd));
        if (it == Y.end())
          continue;
        for (auto &d : it->second) {
          if (d.cost > b - a.cost)
            break;
          ++nsolutions;
          search(u.mask, v.mask, a.mask, d.mask, b - a.cost - d.cost);
        }
      }
    }
  fixedID[x] = fixedID[y] = 0;
}
int main() {
  ext::init();
  fill(ext::cap, ext::cap + 111, 2);
  // Reinstate signed diagonal prices for the first stage.
  copy(ext::wt, ext::wt + 111, price);
  price[0] = price[27] = -160;
  price[1] = price[26] = -76;
  price[28] = price[54] = -152;
  price[29] = price[53] = -72;
  int total = 0;
  for (int v : price)
    total += max(0, v);
  assert(total - 21 * 694 == 728 && total - 22 * 694 == 34);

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
    auto unit = loadMask(t);
    alignas(64) U v[8];
    _mm512_store_si512(v, unit);
    assert(v[i / 64] == (U(1) << (i % 64)));
    incs[i] = {inc[0][i], inc[1][i]};
    // Represent every nonprincipal line of three or more sites once.
    // Code zero stands for an empty mask.
    static int codes = 0;
    for (int j = 0; j < i; j++) {
      if (pos[i][j] || ext::block[i][j].count() < 3)
        continue;
      auto &b = ext::block[i][j];
      for (int h : p[i].h)
        if (line0[h] == b)
          goto skip;
      ++codes;
      assert(codes < 7000);
      B[codes] = loadMask(b);
      for (int a = b._Find_first(); a < 392; a = b._Find_next(a))
        for (int w = b._Find_next(a); w < 392; w = b._Find_next(w))
          pos[a][w] = pos[w][a] = codes;
    skip:;
    }
  }
  for (int i = 0; i < 392; i++)
    for (int j = 0; j < i; j++) {
      Mask t = ext::block[i][j];
      if (t.count() < 3)
        t.reset();
      for (int h : p[i].h)
        if (t == line0[h])
          t.reset();
      assert(_mm512_cmpeq_epi64_mask(loadMask(t), B[pos[i][j]]) == 255);
    }
  for (int h = 0; h < 128; h++)
    ban0[h] = loadMask(line0[h]);
  for (int b = 0; b < 1200; b++)
    dear[b] = ~loadMask(cheap[b]);

#ifdef FRINGE
  target = 22;
  int b;
  while (scanf("%d", &b) == 1) {
    int check = -22 * 694;
    for (int k = 0; k < 111; k++) {
      assert(scanf("%d", d + k) == 1 && d[k] >= 0 && d[k] <= (k < 83 ? 2 : 1));
      check += price[k] * d[k];
    }
    assert(check == b && b >= 0 && b < 1200);
    fixed_search(cheap[b], b);
  }
  printf("%lld %lld %lld %lld\n", trees, nodes, found, ext::visits);
#else
  int x, y, h;
  while (scanf("%d%d%d", &x, &y, &h) == 3) {
    assert(0 <= x && x < y && y < 111 && (h == 21 || h == 22));
    first = x;
    second = y;
    syms = 0;
    for (int k = 1; k < 4; k++) {
      int i = flip(x, k), j = flip(y, k);
      if (min(i, j) == x && max(i, j) == y)
        syms |= 1 << k;
    }
    common = line0[x] & line0[y];
    for (int i = 0; i < 392; i++) {
      extra[i] = -1;
      fixedBan[i] = _mm512_setzero_si512();
      for (int j : p[i].h)
        if (h == 22 && (x == j || y == j))
          extra[i] = j;
        else
          fixedBan[i] |= ban0[j];
    }
    trees = nodes = found = ext::visits = 0;
    solve(x, y, h);
    printf("%d %d %d %d %lld %lld %lld %lld %lld %lld\n", x, y, h, bound, nrows,
           nsolutions, trees, nodes, found, ext::visits);
    fflush(stdout);
  }
#endif
}
