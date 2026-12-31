// Recursion on the two parity classes of the first coordinate.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Enable assertions for verification.
#endif
using namespace std;
struct Cell {
  uint8_t x, y;
};
using Pattern = vector<Cell>;
using List = vector<Pattern>;
using Key = array<int, 4>; // width, height, color, size
map<Key, List> cache;
map<array<int, 3>, int> optimum;
long long trials = 0;

// Each child has size at most 35 by 35. Its checkerboard color is fixed,
// so a column and the floor of a halved ordinate distinguish all its sites.
struct Mask {
  uint64_t word[10] = {};
  void set(int x, int y) {
    assert(0 <= x && x < 35 && 0 <= y && y < 35);
    int i = 18 * x + y / 2;
    word[i / 64] |= 1ull << (i % 64);
  }
  bool meets(Mask const &m) const {
    for (int i = 0; i < 10; i++)
      if (word[i] & m.word[i])
        return true;
    return false;
  }
};
// In parent coordinates this pattern lives on (i,j) mod 2. A forbidden
// third point in the opposite child is an odd primitive step away.
struct Image {
  Mask used, ban;
  Image(Pattern const &p, int i, int j, int w, int h) {
    for (Cell c : p)
      used.set(c.x, c.y);
    for (int a = 0; a < (int)p.size(); a++)
      for (int b = 0; b < a; b++) {
        int x = 2 * p[a].x + i, y = 2 * p[a].y + j;
        int u = p[b].x - p[a].x, v = p[b].y - p[a].y;
        int g = gcd(u, v);
        u /= g;
        v /= g;
        assert(u % 2 != 0 && v % 2 != 0);
        for (int d : {-1, 1})
          for (int X = x + d * u, Y = y + d * v;
               X >= 0 && X < w && Y >= 0 && Y < h;
               X += d * 2 * u, Y += d * 2 * v)
            ban.set(X / 2, Y / 2);
      }
  }
};
Pattern expand(Pattern const &a, Pattern const &b, int e) {
  Pattern p;
  for (Cell c : a)
    p.push_back({uint8_t(2 * c.x), uint8_t(2 * c.y + e)});
  for (Cell c : b)
    p.push_back({uint8_t(2 * c.x + 1), uint8_t(2 * c.y + 1 - e)});
  return p;
}
List const &gen(int w, int h, int e, int k);
int best(int w, int h, int e) {
  array<int, 3> id = {w, h, e};
  if (optimum.count(id))
    return optimum.at(id);
  int r = min(w, h);
  for (; r > 0; r--)
    if (!gen(w, h, e, r).empty())
      break;
  return optimum[id] = r;
}
// Enumerate a single residue of x+y modulo 4. For a test of existence
// only, stop at the first witness. Calls supplying subproblems must
// always enumerate the entire list.
void solve(int w, int h, int c, int k, List &out, bool stop) {
  int e = c % 2;
  if (k > min(w, h))
    return;
  if (!k) {
    out.emplace_back();
    return;
  }
  if (k == 1) {
    for (int x = 0; x < w; x++)
      for (int y = 0; y < h; y++)
        if ((x + y) % 4 == c) {
          out.push_back({{uint8_t(x), uint8_t(y)}});
          if (stop)
            return;
        }
    return;
  }
  int w0 = (w + 1) / 2, h0 = (h + 1 - e) / 2, w1 = w / 2, h1 = (h + e) / 2;
  int e0 = (c - e) / 2, e1 = (((c + 4) - (2 - e)) / 2) % 2;
  int a = best(w0, h0, e0), b = best(w1, h1, e1);
  for (int q = max(0, k - b); q <= min(k, a); q++) {
    auto &A = gen(w0, h0, e0, q);
    auto &B = gen(w1, h1, e1, k - q);
    if (A.empty() || B.empty())
      continue;
    bool swapab = A.size() < B.size();
    auto &F = swapab ? B : A;
    auto &G = swapab ? A : B;
    vector<Image> masks;
    masks.reserve(G.size());
    for (auto &p : G)
      masks.emplace_back(p, !swapab, e ^ (!swapab), w, h);
    for (auto &p : F) {
      Image m(p, swapab, e ^ swapab, w, h);
      for (size_t j = 0; j < G.size(); j++) {
        trials++;
        if (!m.ban.meets(masks[j].used) && !m.used.meets(masks[j].ban)) {
          out.push_back(swapab ? expand(G[j], p, e) : expand(p, G[j], e));
          if (stop)
            return;
        }
      }
    }
  }
}
// Merge the lists for both possible residues modulo 4 of a given color.
// Handle the empty pattern once, independently of its putative residue.
List const &gen(int w, int h, int e, int k) {
  Key id = {w, h, e, k};
  auto it = cache.find(id);
  if (it != cache.end())
    return it->second;
  List &out = cache[id];
  if (k == 0)
    out.emplace_back();
  else
    for (int c = e; c < 4; c += 2)
      solve(w, h, c, k, out, false);
  return out;
}
void verify(Pattern const &p, int w, int h, int c) {
  for (int i = 0; i < int(p.size()); i++) {
    auto [x, y] = p[i];
    assert(x < w && y < h && (x + y) % 4 == c);
    for (int j = 0; j < i; j++) {
      int u = x - p[j].x, v = y - p[j].y;
      assert(u && v && (u + v) % (4 * (abs(u) & -abs(u))) == 0);
      for (int t = 0; t < j; t++)
        assert((x - p[t].x) * v != (y - p[t].y) * u);
    }
  }
}

void exactSquare(int n) {
  for (int c = 0; c < 4; c++) {
    int r = n;
    List out;
    for (; r >= 0; r--) {
      solve(n, n, c, r, out, true);
      if (!out.empty())
        break;
    }
    assert(out.size() && int(out[0].size()) == r);
    verify(out[0], n, n, c);
    printf("square %d %d %d", n, c, r);
    for (auto [x, y] : out[0])
      printf(" %d,%d", x, y);
    puts("");
    fflush(stdout);
  }
}
int quota(int sum) { return 23 * sum / 100; }
void bound(int sum) {
  int w = sum / 2, h = sum - w, k = quota(sum);
  for (int c = 0; c < 4; c++) {
    List out;
    solve(w, h, c, k + 1, out, true);
    if (!out.empty()) {
      verify(out[0], w, h, c);
      fprintf(stderr, "Exceeded bound %d at %d x %d residue %d\n", k, w, h, c);
      for (auto [x, y] : out[0])
        fprintf(stderr, "%d,%d ", x, y);
      return exit(42);
    }
  }
  printf("limit %d %d %d %lld\n", w, h, k, trials);
  fflush(stdout);
}
int main() {
  for (int w = 1; w <= 35; w++)
    exactSquare(w);
  // Each run of equal bounds needs only its largest rectangle.
  for (int t = 70; t <= 139; t++)
    if (t == 139 || quota(t) < quota(t + 1))
      bound(t);
}
