// Integer verifier for 43 sites at side 28 and conics modulo 43.
#include <set>
#include <vector>
#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <iostream>
using namespace std;
using Mask = bitset<392>;
const int n = 392;
Mask line[111], block[n][n], cheap[763];
int wt[111], c[n], X[n], Y[n], lab[n][4], cap[111], selected[43], q[25];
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
long long visits = 0, sets = 0;
constexpr int K = 18;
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

void tests(int z, int start, int d, int cost) {
  if (d == K) {
    ++sets;
    complete(d, cost);
    return;
  }
  for (int j = start; j <= z - K + d; j++) {
    selected[d] = q[j];
    tests(z, j + 1, d + 1, cost + c[q[j]]);
  }
}

using List = vector<int>;
vector<List> seven;
// Enumerate one modular line. A seventh choice cannot be followed by an eighth.
void modular(Mask pool, int d) {
  if (d == 7) {
    assert(pool.none());
    seven.emplace_back(selected, selected + 7);
    return;
  }
  while (pool.count() >= 7 - d) {
    int i = pool._Find_first();
    pool.reset(i);
    Mask next = pool;
    for (int j = 0; j < d; j++)
      next &= ~block[i][selected[j]];
    selected[d] = i;
    modular(next, d + 1);
  }
}

set<List> seen;
long long raw = 0;
void process(const List &v) {
  ++raw;
  // Deduplicate sets of available conic sites under transposition and
  // half-turn.
  List key = v;
  for (int f = 0; f < 4; f++) {
    List image;
    for (int i : v) {
      int j = (f & 1) ? 14 * Y[i] + X[i] / 2 : i;
      image.push_back((f & 2) ? 391 - j : j);
    }
    sort(image.begin(), image.end());
    key = min(key, image);
  }
  if (!seen.insert(key).second)
    return;
  assert(v.size() <= 25);
  copy(v.begin(), v.end(), q);
  if (v.size() >= K)
    tests(v.size(), 0, 0, 0);
}

int main() {
  init();
  fill(cap, cap + 111, 2);
  for (int a = 0; a <= 43; a++) {
    Mask bag[43];
    for (int j = 0; j < 392; j++) {
      int r = a == 43 ? Y[j] : X[j] + a * Y[j];
      bag[r % 43].set(j);
    }
    for (Mask m : bag)
      modular(m, 0);
  }
  assert(seven.size() == 8);
  cout << "Sevens " << seven.size() << endl;
  constexpr int n = 28, p = 43;
  int off[n][14];
  // Order of coefficients: y^2, xy, x^2, y, x, 1.
  // Normalize to a=1 (swap x,y first if needed), or to a=c=0,b=1.
  for (int a : {0, 1})
    for (int b = 1 - a; b < (a ? p : 2); b++)
      for (int d = 0; d < p; d++) {
        for (int x = 0; x < n; x++)
          for (int j = 0; j < 14; j++) {
            int y = 2 * j + (x % 2);
            off[x][j] = ((a * y + b * x + d) * y) % p;
          }
        for (int c = 0; c < (a ? p : 1); c++)
          for (int e = 0; e < p; e++) {
            // Histogram before the constant f. Two residues add to at most 84.
            int r[2 * p] = {};
            for (int x = 0; x < n; x++) {
              int t = ((c * x + e) * x) % p;
              for (int j = 0; j < 14; j++)
                r[t + off[x][j]]++;
            }
            // v*f+k is four times the determinant of the homogeneous form.
            int v = (4 * a * c - b * b) % p;
            int k = (b * d * e - c * d * d - a * e * e) % p;
            for (int f = 0; f < p; f++) {
              int t = f ? p - f : 0;

              if ((v * f + k) % p != 0 && r[t] + r[t + p] >= 18) {
                List zeros;
                for (int x = 0; x < n; x++)
                  for (int j = 0; j < 14; j++)
                    if ((off[x][j] + (c * x + e) * x + f) % p == 0)
                      zeros.push_back(14 * x + j);
                assert(zeros.size() == r[t] + r[t + p]);
                process(zeros);
              }
            }
          }
      }
  cout << "Rich templates " << raw << " representatives " << seen.size()
       << endl;
  cout << "Conic subsets " << sets
       << " extension visits " << visits << endl;
}
