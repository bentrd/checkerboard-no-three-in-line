// An exclusion for homomorphisms to a cycle on 21 vertices.
#include <cstring>
// Enumerate five consecutive four-site blocks on one color of side 28.
// All prices and coordinates are integral. No limit on the search.
#ifdef NDEBUG
#error Enable assertions.
#endif
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>

#include <cstdint>

using namespace std;
constexpr int N = 392;
using mask = bitset<N>;
int x[N], y[N], t[N][4], w[N], m[N][N];
const int P[] = {-160, -76, 0,   68,  128, 180, 224,
                 260,  294, 328, 360, 384, 400, 408},
          Q[] = {-152, -72, 0,   64,  120, 168, 208,
                 240,  274, 310, 338, 358, 370, 374},
          A[] = {240, 198, 160, 126, 96, 70, 48, 30, 16, 6, 0, 0, 0, 0};
mask nearp[N], hit[N][N], line[111];
int h[N][4], price[111], sym[4][N];
bool bad(int i, int j, int k) {
  return (x[j] - x[i]) * (y[k] - y[i]) == (x[k] - x[i]) * (y[j] - y[i]);
}
int id(int a, int b) { return 14 * a + b / 2; }
void setup() {
  for (int i = 0; i < N; i++) {
    int a = x[i] = i / 14, b = y[i] = 2 * (i % 14) + (a % 2), s = (a + b) / 2,
        d = abs(a - b) / 2;
    sym[0][i] = i;
    sym[1][i] = id(b, a);
    sym[2][i] = id(27 - a, 27 - b);
    sym[3][i] = id(27 - b, 27 - a);
    int l[] = {a, b + 28, s + 56, 97 + (a - b) / 2};
    t[i][0] = A[min(a, 27 - a)];
    t[i][1] = A[min(b, 27 - b)];
    t[i][2] = max(0, P[min(s, 27 - s)]);
    t[i][3] = max(0, Q[13 - d]);
    w[i] = -694;
    for (int k = 0; k < 4; k++) {
      w[i] += t[i][k];
      h[i][k] = l[k];
      price[l[k]] = t[i][k];
      line[l[k]][i] = 1;
    }
    for (int j = 0; j < i; j++) {
      for (int k = 0; k < 4; k++)
        if (l[k] == h[j][k]) {
          m[i][j] = m[j][i] = 1 << k;
          nearp[i][j] = nearp[j][i] = 1;
        }
    }
  }
  for (int i = 0; i < N; i++) {
    nearp[i].set(i);
    for (int j = 0; j < i; j++) {
      for (int k = 0; k < N; k++)
        if (bad(i, j, k))
          hit[i][j].set(k);
      hit[j][i] = hit[i][j];
    }
  }
}
bool allow[N][16];
struct Layer {
  int a[4];
};
vector<Layer> layers;
// Orient masks from the distinguished-site ledger. Its direction order
// is sum, difference, column, row. Here columns and rows come first.
void form() {
  memset(allow, 1, sizeof(allow));
  int a, b, z, count = 0;
  while (cin >> a >> b >> z) {
    int i = id(a, b);
    int q = z / 4 + 4 * (z % 4);
    for (int j = 0; j < 4; j++) {
      int r = j % 2 ? ((q & 12) | ((q & 1) << 1) | ((q & 2) >> 1)) : q;
      allow[sym[j][i]][r] = false;
    }
    count++;
  }
  assert(count == 301);
  int hist[5] = {}, n = 0, B = 0, F = 0;

  for (int a = 0; a < N; a++)
    for (int b = a + 1; b < N; b++)
      if (!m[a][b]) {
        mask v = nearp[a] & nearp[b];
        int ax = 0;
        for (int c = v._Find_first(); c < N; c = v._Find_next(c))
          for (int d = v._Find_next(c); d < N; d = v._Find_next(d)) {
            if (m[c][d] || bad(a, b, c) || bad(a, b, d) || bad(c, d, a) ||
                bad(c, d, b))
              continue;
            int e = allow[a][m[a][c] | m[a][d]] + allow[b][m[b][c] | m[b][d]] +
                    allow[c][m[a][c] | m[b][c]] + allow[d][m[a][d] | m[b][d]];
            hist[e]++;
            if (e < 4)
              continue;
            int hits = 0;
            for (int u : {a, b})
              for (int v : {c, d})
                hits += t[u][__builtin_ctz(m[u][v])];
            if (hits < 660)
              continue;
            B++;
            int W = w[a] + w[b] + w[c] + w[d];
            if (W <= 84)
              F++;
            layers.push_back({{a, b, c, d}});
            ax++;
          }
        if (ax)
          n++;
      }
  cerr << "hist";
  for (auto h : hist)
    cerr << " " << h;
  cerr << endl;
  cerr << "count " << B << " cheap " << F << " pairs " << n << endl;
}
vector<int> bypair[N][N];
struct Step {
  int k, c;
};
vector<vector<Step>> nxt;
long long trials, total, small, ts[8];
int miss[N][16];
// Each admissible link contains a matching. Assign f to c and g to d,
// using the index order only if both assignments are feasible.
void setupAdj() {
  for (int i = 0; i < N; i++)
    for (int s = 0; s < 16; s++) {
      miss[i][s] = w[i];
      for (int d = 0; d < 4; d++)
        if (!(s >> d & 1))
          miss[i][s] += t[i][d];
    }
  int n = layers.size();
  nxt.resize(n);
  for (int k = 0; k < n; k++) {
    auto [a, b, c, d] = layers[k].a;
    bypair[a][b].push_back(k);
    bypair[b][a].push_back(k);
  }
  for (int i = 0; i < n; i++) {
    auto [a, b, c, d] = layers[i].a;
    mask forb = nearp[a] | nearp[b] | hit[a][b] | hit[a][c] | hit[a][d] |
                hit[b][c] | hit[b][d] | hit[c][d];
    mask q = nearp[c] & ~forb, r = nearp[d] & ~forb;
    for (int f = q._Find_first(); f < N; f = q._Find_next(f)) {
      for (int g = r._Find_first(); g < N; g = r._Find_next(g)) {
        if (nearp[f][g])
          continue;
        int u = m[c][f] | m[c][g], v = m[d][f] | m[d][g];
        if ((m[c][d] || bad(c, f, g) || bad(d, f, g)) ||
            (f > g && m[c][g] && m[d][f]))
          continue;
        int c1 =
            miss[c][u | m[c][a] | m[c][b]] + miss[d][v | m[d][a] | m[d][b]];
        if (c1 > 381)
          continue;
        for (int k : bypair[f][g]) {
          trials++;
          auto [e, j, p, z] = layers[k].a;
          if (forb[p] || forb[z] || nearp[c][p] || nearp[c][z] || nearp[d][p] ||
              nearp[d][z])
            continue;
          int cost = c1 + miss[f][m[f][c] | m[f][d] | m[f][p] | m[f][z]] +
                     miss[g][m[g][c] | m[g][d] | m[g][p] | m[g][z]];
          if (cost > 381)
            continue;
          auto walls = hit[f][g] | hit[f][p] | hit[f][z] | hit[g][p] |
                       hit[g][z] | hit[p][z];
          if (walls[a] || walls[b] || walls[c] || walls[d])
            continue;
          nxt[i].push_back({k, cost});
          total++;
          small += cost < 96;
          if (cost <= 190)
            ts[0]++;
          if (cost == 0)
            ts[1]++;
        }
      }
    }
    sort(nxt[i].begin(), nxt[i].end(),
         [](const Step &l, const Step &r) { return l.c < r.c; });
  }
  cerr << "trials " << trials << " total " << total << " small " << small
       << " ts " << ts[0] << " zero " << ts[1] << endl;
}
long long res[6][4], rule[5];
int points[24];
mask walls(int *a) {
  return hit[a[0]][a[1]] | hit[a[0]][a[2]] | hit[a[0]][a[3]] | hit[a[1]][a[2]] |
         hit[a[1]][a[3]] | hit[a[2]][a[3]];
}
// av excludes new points that would create a collinear triple with two
// earlier sites or meet a principal line of a closed layer.
void walk(int last, int d, int cost, mask av) {
  auto &st = res[d];
  int lim = (d <= 2 ? 190 : 381) - cost;
  for (auto [k, c] : nxt[last]) {
    if (c > lim)
      break;
    st[0]++;
    auto &a = layers[k].a;
    if (!av[a[0]] || !av[a[1]] || !av[a[2]] || !av[a[3]])
      continue;
    st[1]++;
    mask ww = walls(a);
    bool ok = true;
    for (int j = 0; j < 4 * d - 4; j++)
      if (ww[points[j]]) {
        ok = false;
        break;
      }
    if (!ok)
      continue;
    st[2]++;
    mask free = av & ~ww;
    for (int j = 0; j < 4 * d; j++)
      for (int l : a)
        free &= ~hit[points[j]][l];
    for (int i = 0; i < 4; i++)
      points[4 * d + i] = a[i];
    free &= ~nearp[a[0]] & ~nearp[a[1]] & ~nearp[points[4 * d - 2]] &
            ~nearp[points[4 * d - 1]];
    st[3]++;
    if (d == 4) {
      // Recompute the candidates from scratch for the 20 selected sites.
      int budget = 762;
      mask open, chosen;
      open.set();
      for (int j = 0; j < 20; j++) {
        int p = points[j];
        chosen.set(p);
        budget -= w[p];
        if (j >= 2 && j < 18)
          open &= ~nearp[p];
        for (int i = 0; i < j; i++)
          open &= ~hit[p][points[i]];
      }
      assert(chosen.count() == 20);
      while (true) {
        if (open.count() < 23) {
          rule[0]++;
          break;
        }
        int left = budget;
        int slots[4] = {};
        for (int z = 0; z < 111; z++) {
          int got = (line[z] & chosen).count();
          assert(got <= 2);
          int take = min(2 - got, int((line[z] & open).count()));
          slots[(z >= 28) + (z >= 56) + (z >= 84)] += take;
          left -= (2 - got - take) * price[z];
        }
        if (left < 0) {
          rule[1]++;
          break;
        }
        if (*min_element(slots, slots + 4) < 23) {
          rule[2]++;
          break;
        }
        mask old = open;
        for (int q = open._Find_first(); q < N; q = open._Find_next(q))
          if (w[q] > left)
            open.reset(q);
        if (open == old) {
          rule[3]++;
          for (int j = 0; j < 20; j++)
            cout << points[j] << " ";
          cout << cost + c << "\n";
          break;
        }
      }
    } else
      walk(k, d + 1, cost + c, free);
  }
}
int main() {
  setup();
  assert(accumulate(price, price + 111, 0) == 21 * 694 + 728);
  for (int c : w)
    assert(c >= 0);
  form();
  setupAdj();
  for (int i = 0; i < (int)layers.size(); i++) {
    auto &v = layers[i].a;
    int a = v[0];
    bool ok = true;
    for (int k = 0; k < 4; k++)
      if (min(sym[k][v[0]], sym[k][v[1]]) < a)
        ok = false;
    if (!ok)
      continue;
    for (int j = 0; j < 4; j++)
      points[j] = v[j];
    walk(i, 1, 0, ~(walls(v) | nearp[v[0]] | nearp[v[1]]));
  }
  for (int i = 1; i <= 4; i++) {
    cerr << "D " << i;
    for (auto u : res[i])
      cerr << " " << u;
    cerr << endl;
  }

  cerr << "rejections (sites, price, capacity) and survivors";
  for (int j = 0; j < 4; j++)
    cerr << " " << rule[j];
  cerr << endl;
  assert(!rule[3] && rule[0] + rule[1] + rule[2] == res[4][3]);
}
