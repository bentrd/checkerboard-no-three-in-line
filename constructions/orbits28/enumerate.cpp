#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Assertions must be enabled
#endif
using namespace std;
using P = bitset<8300>;
P ok[28][5], v;
int m, table[8300][28], card[196], ori[196], uni[43], ur[28], ax[14], added[20];
int r, pos, drop, seedid;
long long leaf, sig, sa;
// For h = 14a+b the two folded axial levels are a+b and floor(|2a+1-2b|/2).
int xx(int h) { return h / 14 + h % 14; }
int yy(int h) { return abs(2 * (h / 14) + 1 - 2 * (h % 14)) / 2; }
void save() {
  ++sig;
  {
    printf("43");
    for (int h = 0; h < 196; h++)
      for (int j = 0; j < card[h]; j++)
        printf(" %d", h);
    puts("");
  }
}
int leftv[14];
unsigned ed[14];
// The required list of a values is fixed. Assign b values in increasing
// order within each group of equal a values. Recheck all slot capacities.
void emit(int p, int lowv, unsigned v) {
  if (p == r) {
    save();
    return;
  }
  int a = added[p];
  auto bb = ed[a] & v & (-1u << lowv);
  while (bb) {
    int y = __builtin_ctz(bb);
    bb &= bb - 1;
    int h = 14 * a + y;
    if (card[h] >= (y ? 4 : 2))
      continue;
    if (ax[xx(h)] >= 8 || ax[yy(h)] >= 8 || (!y && ax[a] >= 7))
      continue;
    ++ax[xx(h)];
    ++ax[yy(h)];
    ++card[h];
    unsigned cl = !--leftv[y] ? v ^ (1u << y) : v;
    emit(p + 1, (p + 1 < r && added[p + 1] == a) ? y : 0, cl);
    ++leftv[y];
    --ax[xx(h)];
    --ax[yy(h)];
    --card[h];
  }
}
// Retained multiplicities form the exact multiset intersection.
// Only cells that lost no copies are eligible for additions.
void leafact() {
  ++leaf;
  // Retain folded profiles dominating all retained diagonal counts.
  P w = v;
  for (int k = 0; k < 28; k++)
    w &= ok[k][ur[k]];
  if (w.none())
    return;
  unsigned V0 = 0;
  for (int y = 0; y < 14; y++)
    if (ur[14 + y] < (y ? 4 : 2))
      V0 |= 1u << y;
  unsigned all = 0;
  for (int a = 0; a < 14; a++) {
    ed[a] = 0;
    if (ur[a] >= 4)
      continue;
    unsigned yy0 = V0 & ((1u << (14 - a)) - 1);
    while (yy0) {
      int y = __builtin_ctz(yy0);
      yy0 &= yy0 - 1;
      int h = 14 * a + y;
      if (card[h] < ori[h] || card[h] >= (y ? 4 : 2))
        continue;
      if (ax[xx(h)] >= 8 || ax[yy(h)] >= 8 || (!y && ax[a] >= 7))
        continue;
      ed[a] |= 1u << y;
    }
    all |= ed[a];
    if (!ed[a])
      w &= ~ok[a][ur[a] + 1];
  }
  unsigned rr = V0 & ~all;
  while (rr) {
    int y = __builtin_ctz(rr);
    rr &= rr - 1;
    w &= ~ok[y + 14][ur[14 + y] + 1];
  }
  // Remove a further profile if some missing row or column has no
  // compatible partner among the missing columns or rows.
  for (int i = w._Find_first(); i < m; i = w._Find_next(i)) {
    ++sa;
    int p = 0;
    unsigned vneed = 0;
    for (int a = 0; a < 14; a++) {
      int u = table[i][a] - ur[a];
      for (int j = 0; j < u; j++)
        added[p++] = a;
      if ((leftv[a] = table[i][a + 14] - ur[a + 14]) > 0)
        vneed |= 1u << a;
    }
    unsigned t = 0;
    int a = 0;
    for (; a < r; a++) {
      auto h = ed[added[a]] & vneed;
      if (!h)
        break;
      t |= h;
    }
    if (a < r || t != vneed)
      continue;
    emit(0, 0, vneed);
  }
}
// Enumerate deletion multisets in nondecreasing orbit order.
void rem(int a, int d) {
  if (!d) {
    leafact();
    return;
  }
  for (int j = a; j < pos; j++) {
    int h = uni[j];
    if (!card[h])
      continue;
    card[h]--;
    ur[h / 14]--;
    ur[14 + h % 14]--;
    ax[xx(h)]--;
    ax[yy(h)]--;
    rem(j, d - 1);
    card[h]++;
    ur[h / 14]++;
    ur[14 + h % 14]++;
    ax[xx(h)]++;
    ax[yy(h)]++;
  }
}
int main(int argc, char **argv) {
  assert(argc == 2);
  drop = atoi(argv[1]);
  assert(drop >= 0 && drop <= 4);
  FILE *f = fopen("mfold", "r");
  assert(f);
  int b;
  while (fscanf(f, "%d", &b) == 1) {
    assert(m < 8300);
    for (int k = 0; k < 28; k++) {
      int u;
      assert(fscanf(f, "%d", &u) == 1 && 0 <= u && u <= 4);
      table[m][k] = u;
      for (int z = 0; z <= u; z++)
        ok[k][z][m] = true;
    }
    v[m++] = true;
  }
  assert(m == 8285);
  int k;
  long long ts = 0;
  while (scanf("%d", &k) == 1) {
    assert(k == 42);
    pos = 0;
    r = 43 - k + drop;
    memset(ori, 0, sizeof(ori));
    memset(ur, 0, sizeof(ur));
    memset(ax, 0, sizeof(ax));
    for (int i = 0; i < k; i++) {
      int h;
      assert(scanf("%d", &h) == 1 && h >= 0 && h < 196 && xx(h) < 14);
      ori[h]++;
      ur[h / 14]++;
      ur[h % 14 + 14]++;
      ax[xx(h)]++;
      ax[yy(h)]++;
    }
    for (int i = 0; i < 196; i++)
      if ((card[i] = ori[i]))
        uni[pos++] = i;
    for (int u : ur)
      assert(u <= 4);
    for (int x : ax)
      assert(x <= 8);
    sig = leaf = sa = 0;
    rem(0, drop);
    ts += sig;
  }
}
