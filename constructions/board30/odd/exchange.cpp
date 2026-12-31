#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std;
using B = uint64_t;
struct alignas(64) Bits {
  union {
    B a[8];
    __m512i v;
  };
  void add(int i) { a[i >> 6] |= 1ull << (i % 64); }
  int count() const {
    auto f = _mm512_popcnt_epi64(v);
    return _mm512_reduce_add_epi64(f);
  }
  int pop() {
    for (int j = 0; j < 8; j++)
      if (a[j]) {
        int z = __builtin_ctzll(a[j]);
        a[j] &= a[j] - 1;
        return 64 * j + z;
      }
    return -1;
  }
};
int x[450], y[450], S[45], R[46], T[64];
B nodes[45], checks[45], hits[45];
Bits block[450][450], support[45], edge[45][45], newblock[450][44];
int fails[450], kmax, m, kgoal;
bool on(int i, int j, int k) {
  return (x[i] - x[j]) * (y[i] - y[k]) == (x[i] - x[k]) * (y[i] - y[j]);
}
void insert(int k, Bits avail, int n, int need) {
  if (!need) {
    for (int i = 0; i < m; i++)
      if (!binary_search(R, R + k, i))
        T[n++] = S[i];
    assert(n == kgoal);
    for (int i = 0; i < kgoal; i++)
      for (int j = 0; j < i; j++)
        for (int h = 0; h < j; h++)
          assert(!on(T[i], T[j], T[h]));
    cout << "YES " << k;
    for (int i = 0; i < kgoal; i++)
      cout << " " << T[i];
    cout << endl;
    if (kgoal == 46)
      exit(0);
    return;
  }
  while (avail.count() >= need) {
    int i = avail.pop();
    Bits invalid = {};
    for (int j = 0; j < m; j++)
      if (!binary_search(R, R + k, j))
        invalid.v |= block[i][S[j]].v;
    for (int j = 0; j < n; j++)
      invalid.v |= block[i][T[j]].v;
    T[n] = i;
    Bits a;
    a.v = avail.v & ~invalid.v;
    insert(k, a, n + 1, need - 1);
  }
}
// A candidate has a matching of forbidden pairs in the seed. Removing one
// vertex reduces its remaining conflict count if its partner still survives.
template <int k>
inline void go(int lower, __m512i a, __m512i b, __m512i c, __m512i d) {
  const int next = k + 1;
  nodes[k] += m - lower;
  auto hit1 = a & ~(b | c | d);
  auto hit0 = ~(a | b | c | d);
  if (k + 1 == kmax) {
    Bits maybe;
    maybe.v = hit0 | hit1;
    if (maybe.count() < k + 2)
      return;
  }
  for (int j = lower; j < m; j++) {
    __m512i lost = support[j].v;
    for (int i = 0; i < k; i++)
      lost &= ~edge[j][R[i]].v;
    Bits opts;
    opts.v = hit0 | (hit1 & lost);
    if (opts.count() >= next + 1) {
      R[k] = j;
      checks[k]++;
      insert(next, opts, 0, next + 1);
    }
    if constexpr (k < 7) {
      if (next < kmax) {
        R[k] = j;
        auto u = lost & ~a, w = u & ~b;
        go<next>(j + 1, a ^ lost, b ^ u, c ^ w, d ^ (w & ~c));
      }
    }
  }
}
int main(int argc, char **argv) {
  for (int i = 0; i < 450; i++) {
    x[i] = i / 15;
    y[i] = i % 15 * 2 + (x[i] & 1);
  }
  for (int i = 0; i < 450; i++)
    for (int j = 0; j < i; j++)
      for (int l = 0; l < 450; l++)
        if (l != i && l != j && on(i, j, l)) {
          block[i][j].add(l);
          block[j][i].add(l);
        }
  kmax = atoi(argv[1]);
  kgoal = atoi(argv[2]);
  assert(kmax <= 8 && kgoal == 46);
  int n = 0;
  while (cin >> m) {
    for (int j = 0; j < m; j++)
      cin >> S[j];
    n++;
    double start = clock();
    for (int i = 0; i < m; i++) {
      support[i] = Bits{};
      for (int j = 0; j < m; j++)
        if (j != i) {
          edge[i][j] = block[S[i]][S[j]];
          support[i].v |= edge[i][j].v;
        }
    }
    Bits hit[4] = {}, skip = {};
    assert(m == 45);
    for (int i = 450; i < 512; i++)
      skip.add(i);
    for (int i = 0; i < m; i++) {
      skip.add(S[i]);
      for (int j = 0; j < i; j++) {
        __m512i a = edge[i][j].v;
        for (int r = 0; r < 4; r++) {
          auto next = a & hit[r].v;
          hit[r].v ^= a;
          a = next;
        }
        skip.v |= a;
      }
    }
    for (auto &z : hit)
      z.v |= skip.v;
    memset(checks, 0, sizeof checks);
    Bits zero;
    zero.v = ~(hit[0].v | hit[1].v | hit[2].v | hit[3].v);
    insert(0, zero, 0, kgoal - m);
    go<0>(0, hit[0].v, hit[1].v, hit[2].v, hit[3].v);
    cout << n << " checked";
    for (int k = 0; k < kmax; k++)
      cout << " " << checks[k];
    cout << " time " << (clock() - start) / CLOCKS_PER_SEC << endl;
  }
}
