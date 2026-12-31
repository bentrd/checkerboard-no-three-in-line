#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <immintrin.h>
using namespace std;
using B = uint64_t;
using V = __m512i;
constexpr int N = 392;
union alignas(64) Set {
  V v;
  B a[8];
  void add(int i) { a[i >> 6] |= B(1) << (i & 63); }
  int first() const {
    for (int j = 0; j < 7; j++)
      if (a[j])
        return 64 * j + __builtin_ctzll(a[j]);
    return -1;
  }
};
inline int count(V a) {
  return _mm512_reduce_add_epi64(_mm512_popcnt_epi64(a));
}
inline bool some(V a) { return _mm512_test_epi64_mask(a, a); }
Set unit[N], all, edge, cols[6500 + 30], line[N][N];
V table[3][128][N], conf[N], maskpair[20][20], mates[N], column[20];
int X[N], Y[N], sel[50], base[20][2], np, depth, run;
long long visits, groups, branches, found42, entered, attempt;
bool col(int p, int q, int r) {
  return (X[p] - X[q]) * (Y[r] - Y[q]) == (X[r] - X[q]) * (Y[p] - Y[q]);
}
void setup() {
  for (int i = 0; i < N; i++) {
    X[i] = i / 14;
    Y[i] = i % 14 * 2 + X[i] % 2;
    unit[i].add(i);
    all.add(i);
    if (i >= 378)
      edge.add(i);
  }
  for (int i = 0; i < N; i++)
    for (int j = 0; j < i; j++) {
      if (some(line[i][j].v))
        continue;
      Set s = {};
      int p[28], m = 0;
      for (int z = 0; z < N; z++)
        if (col(i, j, z))
          s.add(z), p[m++] = z;
      if (m >= 3)
        for (int a = 0; a < m; a++)
          for (int b = 0; b < a; b++)
            line[p[a]][p[b]] = line[p[b]][p[a]] = s;
    }
}
void prepare() {
  for (auto &m : mates)
    m = V{};
  for (int a = 0; a < np; a++) {
    int x = base[a][0], y = base[a][1];
    mates[x] = unit[y].v;
    mates[y] = unit[x].v;
    column[a] = unit[x].v | unit[y].v | line[x][y].v;
    for (int b = 0; b < a; b++) {
      V v = {};
      for (int p : base[a])
        for (int q : base[b])
          v |= line[p][q].v;
      maskpair[a][b] = maskpair[b][a] = v;
    }
  }
  for (int z = 0; z < 3; z++)
    for (int m = 1; m < (1 << min(7, np - 7 * z)); m++) {
      int a = 7 * z + __builtin_ctz(m);
      int x = base[a][0], y = base[a][1];
      for (int i = 0; i < N; i++)
        table[z][m][i] = table[z][m & (m - 1)][i] | line[i][x].v | line[i][y].v;
    }
}
int m0;
V *t1, *t2, *t3;
inline V incompatible(int p) {
  V kill = t1[p] | t2[p] | t3[p] | mates[p];
  for (int j = m0; j < depth; j++)
    kill |= line[p][sel[j]].v;
  return kill;
}
void success() {
  assert(depth == 42 || depth == 43);
  for (int i = 0; i < depth; i++)
    for (int j = 0; j < i; j++) {
      assert(sel[i] != sel[j]);
      for (int k = 0; k < j; k++)
        assert(!col(sel[i], sel[j], sel[k]));
    }
  printf("YES %d %d %d", depth, run, m0);
  for (int i = 0; i < depth; i++)
    printf(" %d", sel[i]);
  puts("");
  fflush(stdout);
  if (depth == 43)
    exit(42);
  found42++;
}
void branch(V av, int x27) {
  visits++;
  if (depth == 43)
    success();
  if (depth == 42 && x27 == 0)
    success();
  int need = 43 - depth;
  if (need <= 1) {
    if (!some(av))
      return;
    Set s;
    s.v = av;
    sel[depth++] = s.first();
    success();
    return;
  }
  if (!x27 && count(av & ~edge.v) >= need - 1)
    need--;
  if (count(av) < need)
    return;
  V sub = av;
  while (need > 1) {
    if (count(sub) < need)
      return;
    V group = sub;
    need--;
    while (some(group)) {
      Set s;
      s.v = group;
      int p = s.first();
      sub &= ~unit[p].v;
      group &= sub & incompatible(p);
    }
  }
  // The prior classes cover at most required_original-1 sites.
  // Pick the first site in the leftover suffix.
  V choices = sub;
  while (some(choices)) {
    Set s;
    s.v = choices;
    int p = s.first();
    choices &= ~unit[p].v;
    av &= ~unit[p].v;
    V remain = av & ~incompatible(p);
    sel[depth++] = p;
    branches++;
    branch(remain, x27 + (p >= 378));
    depth--;
  }
}
void test(int mask) {
  groups++;
  V av = all.v;
  depth = 0;
  for (unsigned b = mask; b; b &= b - 1) {
    int i = __builtin_ctz(b);
    av &= ~column[i];
    sel[depth++] = base[i][0];
    sel[depth++] = base[i][1];
    for (unsigned q = b & (b - 1); q; q &= q - 1)
      av &= ~maskpair[i][__builtin_ctz(q)];
  }
  if (count(av) < 42 - depth)
    return;
  entered++;
  m0 = depth;
  t1 = table[0][mask & 127];
  t2 = table[1][(mask >> 7) & 127];
  t3 = table[2][mask >> 14];
  branch(av, 0);
}
void groupset(int todo, int lower, int mask) {
  if (!todo) {
    test(mask);
    return;
  }
  for (int c = lower; c <= np - todo; c++)
    groupset(todo - 1, c + 1, mask ^ (1 << c));
}
int main(int argc, char **argv) {
  int lo = atoi(argv[1]), hi = atoi(argv[2]);
  setup();
  int m;
  while (scanf("%d", &m) == 1) {
    run++;
    assert(m == 40 || m == 38);
    np = m / 2;
    for (int i = 0; i < np; i++)
      assert(scanf("%d%d", &base[i][0], &base[i][1]) == 2);
    prepare();
    for (int i = lo; i <= hi; i++)
      groupset(i, 0, (1 << np) - 1);
    fprintf(stderr,
            "r %d groups %lld active %lld visits %lld branches %lld rect42 "
            "%lld time %.3f\n",
            run, groups, entered, visits, branches, found42,
            double(clock()) / CLOCKS_PER_SEC);
  }
}
