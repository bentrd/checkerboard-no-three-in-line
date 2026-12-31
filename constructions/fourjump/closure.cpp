#include <immintrin.h>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cassert>
#include <algorithm>
#include <array>
#include <vector>
#include <set>
#include <cstring>
#include <numeric>
using namespace std;
using B = uint64_t;
using V = __m512i;
using H = __m256i;
#ifndef WIDTH
#define WIDTH 27
#endif
#ifndef JUMP
#define JUMP 4
#endif
constexpr int W = WIDTH, N = 14 * W, D = W + 13, SYM = W == 27 ? 2 : 4, DEP = 96;
static_assert(W == 27 || W == 28);
static_assert(JUMP == 3 || JUMP == 4);
constexpr unsigned SM = (1u << 24) - 1, MAX = 13000000;
struct alignas(64) Mask {
    union {
        V v;
        B a[8];
    };
    void add(int i) { a[i / 64] |= B(1) << (i % 64); }
    int pop() {
        for (int j = 0; j < 7; j++)
            if (a[j]) {
                int i = j * 64 + __builtin_ctzll(a[j]);
                a[j] &= a[j] - 1;
                return i;
            }
        return -1;
    }
};
inline bool anybit(V a) { return _mm512_test_epi64_mask(a, a); }
inline int count(V a) { return _mm512_reduce_add_epi64(_mm512_popcnt_epi64(a)); }
Mask occ, unit[N], all, star[D], block[N][N];
V hits[5];
int x[N], y[N], sel[D], alt[N][4], lid[N][N];
bool on(int i, int j, int k) {
    return (x[i] - x[j]) * (y[i] - y[k]) == (x[i] - x[k]) * (y[i] - y[j]);
}
struct alignas(32) Tag {
    union {
        H v;
        B a[4];
    };
};
Tag z[N];
H key;
B visits, states, labels, components, seen_add, free_hist[8];
B state = 61228;
B rand64() {
    B a = state;
    a ^= a >> 12;
    a ^= a << 25;
    a ^= a >> 27;
    state = a;
    return a * 2685821657736338717ULL;
}
// A column has at most two occupied indices from 0 to 13. Pad with 15.
struct Board {
    unsigned char cols[W];
    int unpack(int *p) const {
        int m = 0;
        for (int i = 0; i < W; i++) {
            int a = cols[i] >> 4, b = cols[i] & 15;
            if (a != 15)
                p[m++] = 14 * i + a;
            if (b != 15)
                p[m++] = 14 * i + b;
        }
        return m;
    }
};
Board actual[SYM], *stored;
uint32_t slot[SM + 1];
unsigned char toggle[256][14];
inline void flip(Board &b, int p) { b.cols[p / 14] = toggle[b.cols[p / 14]][p % 14]; }
inline void flip(int p) {
    for (int g = 0; g < SYM; g++)
        flip(actual[g], alt[p][g]);
}
void setup() {
    for (int i = 0; i < N; i++) {
        x[i] = i / 14;
        y[i] = i % 14 * 2 + x[i] % 2;
        unit[i].add(i);
        all.add(i);
        z[i].a[0] = rand64();
    }
    for (int i = 0; i < N; i++) {
        int j = (26 - x[i]) * 14 + i % 14;
        alt[i][0] = i;
        if (W == 27) {
            alt[i][1] = j;
            alt[i][2] = i;
            alt[i][3] = j;
        } else {
            int t = y[i] * 14 + x[i] / 2;
            alt[i][1] = 391 - i;
            alt[i][2] = t;
            alt[i][3] = 391 - t;
        }
        for (int k = 1; k < 4; k++)
            z[i].a[k] = z[alt[i][k]].a[0];
    }
    for (int i = 2; i < N; i++)
        for (int j = 1; j < i; j++)
            for (int k = 0; k < j; k++)
                if (on(i, j, k)) {
                    block[i][j].add(k);
                    block[j][i].add(k);
                    block[i][k].add(j);
                    block[k][i].add(j);
                    block[j][k].add(i);
                    block[k][j].add(i);
                }
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++)
            if (i != j) {
                int a = x[i] - x[j], b = y[i] - y[j], g = gcd(a, b);
                if (a < 0 || (a == 0 && b < 0))
                    g = -g;
                lid[i][j] = a / g * 100 + b / g;
            }
    for (int p = 0; p < 14; p++) {
        int one = 16 * p + 15;
        toggle[255][p] = one;
        toggle[one][p] = 255;
        for (int q = 0; q < 14; q++)
            if (q != p) {
                int two = 16 * min(p, q) + max(p, q);
                toggle[one][q] = two;
                toggle[two][q] = one;
            }
    }
    stored = new Board[MAX + 1];
}
// Select a symmetry image via hashes. Always compare the complete board, including on hash ties.
inline bool enter(H h, int i = -1, int a = -1, int j = -1, int b = -1, int k = -1, int c = -1,
                  int l = -1, int d = -1) {
    auto image = [&](int g) {
        Board u = actual[g];
        if (i >= 0)
            flip(u, alt[sel[i]][g]);
        if (j >= 0)
            flip(u, alt[sel[j]][g]);
        if (k >= 0)
            flip(u, alt[sel[k]][g]);
        if (l >= 0)
            flip(u, alt[sel[l]][g]);
        if (a >= 0)
            flip(u, alt[a][g]);
        if (b >= 0)
            flip(u, alt[b][g]);
        if (c >= 0)
            flip(u, alt[c][g]);
        if (d >= 0)
            flip(u, alt[d][g]);
        return u;
    };
    H m = _mm256_min_epu64(h, _mm256_permute4x64_epi64(h, 0x4e));
    m = _mm256_min_epu64(m, _mm256_permute4x64_epi64(m, 0xb1));
    int ties = _mm256_cmpeq_epi64_mask(m, h) & ((1 << SYM) - 1);
    B hash = m[0];
    Board u = image(__builtin_ctz(ties));
    for (ties &= ties - 1; ties; ties &= ties - 1) {
        Board w = image(__builtin_ctz(ties));
        if (memcmp(&w, &u, sizeof u) < 0)
            u = w;
    }
    unsigned at = hash & SM;
    unsigned stamp = unsigned(hash >> 32) & ~SM;
    while (slot[at]) {
        unsigned w = slot[at];
        if ((w & ~SM) == stamp && !memcmp(&stored[w & SM], &u, sizeof u))
            return false;
        at = (at + 1) & SM;
    }
    if (states >= MAX) {
        fprintf(stderr, "Storage limit reached. Incomplete.\n");
        exit(2);
    }
    stored[++states] = u;
    slot[at] = stamp | states;
    return true;
}
inline int orbit() {
    int stabilizer = 1;
    for (int g = 1; g < SYM; g++)
        if (key[g] == key[0] && !memcmp(actual, actual + g, sizeof(Board)))
            stabilizer++;
    return SYM / stabilizer;
}
// Add or subtract one matching edge at every site in the supplied mask.
template <int sign> inline void vary(V q) {
    for (int i = 0; i < 5; i++) {
        V s = hits[i];
        hits[i] = s ^ q;
        q &= sign > 0 ? s : ~s;
    }
    assert(!anybit(q));
}
inline void start(const int *p) {
    memset(actual, 255, sizeof actual);
    key = H{};
    occ.v = V{};
    for (auto &c : hits)
        c = V{};
    for (int i = 0; i < D; i++) {
        sel[i] = p[i];
        flip(p[i]);
        key ^= z[p[i]].v;
        occ.add(p[i]);
        V w = {};
        for (int j = 0; j < i; j++) {
            V a = block[p[i]][p[j]].v;
            w |= a;
            star[j].v |= a;
        }
        star[i].v = w;
        vary<1>(w);
    }
}
// Toggle the old and new pair lines through each retained site.
inline void swapout(int i, int p) {
    int old = sel[i];
    flip(old);
    flip(p);
    vary<-1>(star[i].v);
    V w = {};
    for (int j = 0; j < D; j++)
        if (j != i) {
            int q = sel[j];
            V a = block[p][q].v;
            w |= a;
            star[j].v ^= a ^ block[old][q].v;
        }
    star[i].v = w;
    vary<1>(w);
    sel[i] = p;
    occ.v ^= unit[p].v ^ unit[old].v;
    key ^= z[p].v ^ z[old].v;
}
using Core = array<unsigned short, D>;
vector<Core> pending;
using Row = array<int, D + 1>;
set<Row> seen;
Row canonical(Row s) {
    Row best;
    for (int h = 0; h < SYM; h++) {
        Row t;
        for (int i = 0; i <= D; i++)
            t[i] = alt[s[i]][h];
        sort(t.begin(), t.end());
        if (!h || t < best)
            best = t;
    }
    return best;
}
inline bool ok(int a, int b) { return !anybit(occ.v & block[a][b].v); }
void inspect(Mask avail) {
    for (int p = avail.pop(); p >= 0; p = avail.pop()) {
        Row t;
        copy(sel, sel + D, t.begin());
        t[D] = p;
        t = canonical(t);
        if (seen.insert(t).second) {
            for (int i = 0; i <= D; i++)
                printf("%d%c", t[i], i == D ? '\n' : ' ');
            fflush(stdout);
        }
        Mask next = avail;
        for (int q = next.pop(); q >= 0; q = next.pop())
            if (ok(p, q)) {
                fprintf(stderr, "FOUND %d", D + 2);
                for (int i : sel)
                    fprintf(stderr, " %d", i);
                fprintf(stderr, " %d %d\n", p, q);
                exit(42);
            }
    }
}
inline void replace2(int i, int p, int j, int q) {
    int u = sel[i], v = sel[j];
    flip(u);
    flip(v);
    flip(p);
    flip(q);
    V old = block[u][v].v;
    vary<-1>(star[i].v);
    vary<-1>(star[j].v ^ old);
    V c = block[p][q].v, a = c, b = {};
    for (int h = 0; h < D; h++)
        if (h != i && h != j) {
            int r = sel[h];
            V l = block[p][r].v, m = block[q][r].v;
            a |= l;
            b |= m;
            star[h].v ^= l ^ m ^ block[u][r].v ^ block[v][r].v;
        }
    star[i].v = a;
    star[j].v = b | c;
    vary<1>(a);
    vary<1>(b);
    sel[i] = p;
    sel[j] = q;
    key ^= z[u].v ^ z[v].v ^ z[p].v ^ z[q].v;
    occ.v ^= unit[u].v ^ unit[v].v ^ unit[p].v ^ unit[q].v;
}
struct Move {
    int i, j, k, a, b, c, l = -1, d = -1;
};
using L = __uint128_t;
inline int low(L &s) {
    int i = (B)s ? __builtin_ctzll(s) : 64 + __builtin_ctzll(s >> 64);
    s &= s - 1;
    return i;
}
inline B low(B &s) {
    int i = __builtin_ctzll(s);
    s &= s - 1;
    return i;
}
// The release lists for one selected board. Two- and three-site lists use compressed bit masks.
// Four-site lists use sparse linked lists.
struct Group {
    int members[N][8], len[N], active[N], n;
    L E2[D][D], E3[D * D * D];
    B ng[D];
    int marked[D * D * D], ct;
    int edgea[2100], edgeb[2100], ne;
    static constexpr int F = D * (D - 1) * (D - 2) * (D - 3) / 24;
    struct Quad {
        int a, b, c, d, slot;
    };
    int E4[F], more[N * 16 + 1], at[N * 16 + 1], used, mul[F];
    Quad marked4[16 * N];
    int n4;
    B link[D][D], multi[D], plenty[D][D];
    // The colex rank of a four-subset after a five-comparator sorting network.
    inline int index4(int a, int b, int c, int d) {
        if (a > b)
            swap(a, b);
        if (c > d)
            swap(c, d);
        if (a > c)
            swap(a, c);
        if (b > d)
            swap(b, d);
        if (b > c)
            swap(b, c);
        return a + b * (b - 1) / 2 + c * (c - 1) * (c - 2) / 6 +
               d * (d - 1) * (d - 2) * (d - 3) / 24;
    }
    inline void add4(int a, int b, int c, int d, int p) {
        int g = index4(a, b, c, d);
        if (!E4[g])
            marked4[n4++] = {a, b, c, d, g};
        mul[g]++;
        at[++used] = p;
        more[used] = E4[g];
        E4[g] = used;
    }
    inline int size(L q) { return __builtin_popcountll(q) + __builtin_popcountll(q >> 64); }
    inline L get(int a, int b, int c) { return E3[id(a, b, c)]; }
    inline void check4(vector<Move> &out, int i, int j, int k, int l, L use, int slot = -1) {
        if (size(use) + (slot >= 0 ? mul[slot] : 0) < 4)
            return;

        int m[N], n0 = 0;
        while (use)
            m[n0++] = active[low(use)];
        if (slot >= 0)
            for (int e = E4[slot]; e; e = more[e])
                m[n0++] = at[e];
        V base = occ.v ^ unit[sel[i]].v ^ unit[sel[j]].v ^ unit[sel[k]].v ^ unit[sel[l]].v;
        H h = key ^ z[sel[i]].v ^ z[sel[j]].v ^ z[sel[k]].v ^ z[sel[l]].v;
        for (int a0 = 3; a0 < n0; a0++)
            for (int b0 = 2; b0 < a0; b0++) {
                int a = m[a0], b = m[b0];
                if (anybit(block[a][b].v & base))
                    continue;
                for (int c0 = 1; c0 < b0; c0++) {
                    int c = m[c0];
                    if (anybit((block[a][c].v | block[b][c].v) & base) || on(a, b, c))
                        continue;
                    for (int d0 = 0; d0 < c0; d0++) {
                        int d = m[d0];
                        if (anybit((block[a][d].v | block[b][d].v | block[c][d].v) & base) ||
                            on(a, b, d) || on(a, c, d) || on(b, c, d))
                            continue;
                        if (!enter(h ^ z[a].v ^ z[b].v ^ z[c].v ^ z[d].v, i, a, j, b, k, c, l, d))
                            continue;
                        out.push_back({i, j, k, a, b, c, l, d});
                    }
                }
            }
    }
    inline L lower(int a, int b, int c) { return E2[a][b] | E2[a][c] | E2[b][c] | get(a, b, c); }
    inline L rest(int a, int b, int c, int d) {
        return E2[a][d] | E2[b][d] | E2[c][d] | get(a, b, d) | get(a, c, d) | get(b, c, d);
    }
    // Try the possible fourth old sites extending a three-subset. With only singleton new lists, at
    // least 4-h lists must be nonempty.
    inline void sweep(vector<Move> &out, int a, int b, int c, L set) {
        B x = ng[a], y = ng[b], z = ng[c], r = link[a][b], s = link[a][c], t = link[b][c];
        B u = x | y | z, v = r | s | t, n2 = (x & y) | ((x | y) & z), m2 = (r & s) | ((r | s) & t);
        int h = size(set);
        B reach = u | v;
        if (h <= 2) {
            B plenty0 = multi[a] | multi[b] | multi[c] | plenty[a][b] | plenty[a][c] | plenty[b][c];
            if (h == 2)
                reach = plenty0 | n2 | m2 | (u & v);
            else
                reach = plenty0 | (x & y & z) | (r & s & t) | (u & m2) | (n2 & v);
        } else if (h >= 4)
            reach = (B(1) << D) - 1;
        reach &= ~((B(1) << a) | (B(1) << b) | (B(1) << c));
        while (reach) {
            int d = low(reach);
            check4(out, a, b, c, d, set | rest(a, b, c, d));
        }
    }
    // Try four-site lists, three-site lists, triangles, repeated pairs with a conflict, and
    // four-cycles.
    void run4(vector<Move> &out) {
        for (int i = 0; i < n4; i++) {
            auto [a, b, c, d, g] = marked4[i];
            check4(out, a, b, c, d, lower(a, b, c) | rest(a, b, c, d), g);
            E4[g] = mul[g] = 0;
        }
        for (int w = 0; w < ct; w++) {
            int slot = marked[w], a = slot / (D * D), b = slot / D % D, c = slot % D;
            sweep(out, a, b, c, E2[a][b] | E2[a][c] | E2[b][c] | E3[slot]);
        }
        for (int h = 0; h < ne; h++) {
            int i = edgea[h], j = edgeb[h];
            if (i < j)
                swap(i, j);
            L mask = E2[i][j];
            B Z = ng[i] & ng[j] & ((B(1) << j) - 1);
            while (Z) {
                int k = low(Z);
                sweep(out, i, j, k, lower(i, j, k));
            }
            if (size(mask) >= 2) {
                bool bad = false;
                L x = mask;
                while (x) {
                    int p = active[low(x)];
                    L y = x;
                    while (y)
                        if (!ok(p, active[low(y)]))
                            bad = true;
                }
                if (bad)
                    for (int k = 0; k < D; k++)
                        if (k != i && k != j)
                            sweep(out, i, j, k, lower(i, j, k));
            }
            B U = ng[i] & ((B(1) << j) - 1);
            while (U) {
                int k = low(U);
                B V = ng[k] & ng[j] & ((B(1) << i) - 1);
                while (V) {
                    int l = low(V);
                    check4(out, i, j, k, l,
                           mask | E2[i][k] | E2[j][l] | E2[k][l] | E2[i][l] | E2[j][k]);
                }
            }
        }
        for (int w = 0; w < ct; w++) {
            int slot = marked[w], a = slot / (D * D), b = slot / D % D, c = slot % D;
            link[a][b] = link[b][a] = link[a][c] = link[c][a] = link[b][c] = link[c][b] = 0;
            plenty[a][b] = plenty[b][a] = plenty[a][c] = plenty[c][a] = plenty[b][c] =
                plenty[c][b] = 0;
        }
        for (int h = 0; h < ne; h++)
            multi[edgea[h]] = multi[edgeb[h]] = 0;
        n4 = used = 0;
    }
    inline int id(int a, int b, int c) {
        if (a > b)
            swap(a, b);
        if (b > c)
            swap(b, c);
        if (a > b)
            swap(a, b);
        return (a * D + b) * D + c;
    }
    // Pair endpoints on the same line through p.
    inline int lead(int p, int h) {
        int i = members[p][h];
        for (int a = h + 1; a < len[p]; a++) {
            if (lid[p][sel[i]] == lid[p][sel[members[p][a]]]) {
                swap(members[p][a], members[p][h + 1]);
                return members[p][h + 1];
            }
        }
        assert(false);
        return -1;
    }
    inline void add2(int a, int b, L bit) {
        if (!E2[a][b])
            edgea[ne] = a, edgeb[ne++] = b, ng[a] |= B(1) << b, ng[b] |= B(1) << a;
        else
            multi[a] |= B(1) << b, multi[b] |= B(1) << a;
        E2[a][b] |= bit;
        E2[b][a] |= bit;
    }
    inline void add3(int a, int b, int c, L bit) {
        int t = id(a, b, c);
        if (!E3[t])
            marked[ct++] = t;
        auto pop = [&](int i, int j, int k) {
            B v = B(1) << k;
            if (E3[t])
                plenty[i][j] |= v, plenty[j][i] |= v;
            link[i][j] |= v;
            link[j][i] |= v;
        };
        pop(a, b, c);
        pop(a, c, b);
        pop(b, c, a);
        E3[t] |= bit;
    }
    // List the matching endpoints for each outsider with 2 to JUMP blockers. Store all choices of
    // one endpoint per matching edge.
    void addsites(V two, V three) {
        V wanted = two | three;
        if constexpr (JUMP >= 4)
            wanted |= (all.v & ~(hits[4] | hits[3] | hits[1] | hits[0] | occ.v) & hits[2]);
        Mask x;
        x.v = wanted;
        for (int p = x.pop(); p >= 0; p = x.pop()) {
            len[p] = 0;
            active[n++] = p;
        }
        if (n < 2) {
            n = 0;
            return;
        }
        int nsmall = 0;
        for (int i = 0; i < D; i++) {
            Mask s;
            s.v = star[i].v & wanted;
            for (int p = s.pop(); p >= 0; p = s.pop())
                members[p][len[p]++] = i;
        }
        for (int h = 0; h < n; h++) {
            int p = active[h];
            int *a = members[p];
            L bit = 0;
            if (len[p] != 8) {
                assert(nsmall < 128);
                bit = L(1) << nsmall;
                active[nsmall++] = p;
            }
            lead(p, 0);
            if (len[p] == 4) {
                add2(a[0], a[2], bit);
                add2(a[0], a[3], bit);
                add2(a[1], a[2], bit);
                add2(a[1], a[3], bit);
            } else if (len[p] == 8) {
                lead(p, 2);
                lead(p, 4);
                for (int i = 0; i < 2; i++)
                    for (int j = 2; j < 4; j++)
                        for (int k = 4; k < 6; k++)
                            for (int l = 6; l < 8; l++)
                                add4(a[i], a[j], a[k], a[l], p);
            } else {
                assert(len[p] == 6);
                lead(p, 2);
                for (int i = 0; i < 2; i++)
                    for (int j = 2; j < 4; j++)
                        for (int k = 4; k < 6; k++)
                            add3(a[i], a[j], a[k], bit);
            }
        }
    }
    inline void check3(vector<Move> &out, int i, int j, int k, L use) {
        if (__builtin_popcountll(use) + __builtin_popcountll(use >> 64) < 3)
            return;

        V base = occ.v ^ unit[sel[i]].v ^ unit[sel[j]].v ^ unit[sel[k]].v;
        H h = key ^ z[sel[i]].v ^ z[sel[j]].v ^ z[sel[k]].v;
        while (use) {
            int a = active[low(use)];
            L r = use;
            while (r) {
                int b = active[low(r)];
                if (anybit(block[a][b].v & base))
                    continue;
                L t = r;
                while (t) {
                    int c = active[low(t)];
                    if (anybit((block[a][c].v | block[b][c].v) & base) || on(a, b, c))
                        continue;
                    if (!enter(h ^ z[a].v ^ z[b].v ^ z[c].v, i, a, j, b, k, c))
                        continue;
                    out.push_back({i, j, k, a, b, c});
                }
            }
        }
    }
    // Collect new boards before recursion, clearing touched lists for reuse.
    void generate(vector<Move> &out) {
        if constexpr (JUMP >= 4)
            run4(out);
        for (int w = 0; w < ct; w++) {
            int slot = marked[w], a = slot / (D * D), b = slot / D % D, c = slot % D;
            check3(out, a, b, c, E2[a][b] | E2[a][c] | E2[b][c] | E3[slot]);
            E3[slot] = 0;
        }
        for (int g = 0; g < ne; g++) {
            int i = edgea[g], j = edgeb[g];
            L U = E2[i][j];
            B Z = ng[i] & ng[j] & ((B(1) << min(i, j)) - 1);
            while (Z) {
                int k = low(Z);
                check3(out, i, j, k, U | E2[i][k] | E2[j][k]);
            }
            if (!(U & (U - 1)))
                continue;
            int a = sel[i], b = sel[j];
            H h = key ^ z[a].v ^ z[b].v;
            L x = U;
            while (x) {
                int p = active[low(x)];
                L y = x;
                while (y) {
                    int q = active[low(y)];
                    if (!ok(p, q))
                        continue;
                    if (!enter(h ^ z[p].v ^ z[q].v, i, p, j, q))
                        continue;
                    out.push_back({i, j, -1, p, q, -1});
                }
            }
            for (int k = 0; k < D; k++)
                if (k != i && k != j)
                    check3(out, i, j, k, U | E2[i][k] | E2[j][k]);
        }
        for (int g = 0; g < ne; g++) {
            int i = edgea[g], j = edgeb[g];
            E2[i][j] = E2[j][i] = ng[i] = ng[j] = 0;
        }
        n = ct = ne = 0;
    }
} info;
template <int step> inline void adjust(int i, int p) {
    V links = {};
    for (int h = 0; h < D; h++)
        if (h != i && sel[h] >= 0) {
            V t = block[p][sel[h]].v;
            links |= t;
            star[h].v ^= t;
        }
    star[i].v = links;
    vary<step>(links);
    flip(p);
    sel[i] = step > 0 ? p : -1;
    key ^= z[p].v;
    occ.v ^= unit[p].v;
}
inline void replace3(int i, int a, int j, int b, int k, int c) {
    adjust<-1>(i, sel[i]);
    adjust<-1>(j, sel[j]);
    adjust<-1>(k, sel[k]);
    adjust<1>(i, a);
    adjust<1>(j, b);
    adjust<1>(k, c);
}
#ifdef FIVE
// For square 41-sets that have no one-site extension, test an additional
// direct overlap of exactly 36 with a legal 43-set. The remaining 41-sets
// have a 42-site superset covered by six.cpp.
namespace five {
constexpr int K = 5, T = 7;
int removed[K], added[T];
Mask both[D][D];
B rows, leaves, expanded;
void extend(int n, Mask opts, V kept) {
    if (n == T) {
        fprintf(stderr, "FOUND 43");
        Mask current;
        current.v = kept;
        for (int p = current.pop(); p >= 0; p = current.pop())
            fprintf(stderr, " %d", p);
        fprintf(stderr, "\n");
        exit(43);
    }
    while (count(opts.v) >= T - n) {
        int p = opts.pop();
        assert(p >= 0);
        V bad = {};
        Mask current;
        current.v = kept;
        for (int q = current.pop(); q >= 0; q = current.pop())
            bad |= block[p][q].v;
        Mask more;
        more.v = opts.v & ~bad;
        extend(n + 1, more, kept | unit[p].v);
    }
}
template <int k> void enumerate(int lo, V a, V b, V c, V d) {
    if constexpr (k == K - 1) {
        V last = ~(b | c | d);
        if (count(last) < T)
            return;
        for (int j = lo; j < D; j++) {
            V lost = star[j].v;
            for (int i = 0; i < k; i++)
                lost &= ~both[j][removed[i]].v;
            Mask opts;
            opts.v = last & (lost | ~a);
            leaves++;
            if (count(opts.v) < T)
                continue;
            expanded++;
            V keep = occ.v ^ unit[sel[j]].v;
            for (int i = 0; i < k; i++)
                keep ^= unit[sel[removed[i]]].v;
            extend(0, opts, keep);
        }
    } else {
        for (int j = lo; j <= D - K + k; j++) {
            V lost = star[j].v;
            for (int i = 0; i < k; i++)
                lost &= ~both[j][removed[i]].v;
            removed[k] = j;
            V u = lost & ~a, w = u & ~b;
            enumerate<k + 1>(j + 1, a ^ lost, b ^ u, c ^ w, d ^ (w & ~c));
        }
    }
}
void run() {
    rows++;
    if (rows % 1000 == 0)
        fprintf(stderr, "maximal %lu leaves %lu expanded %lu time %.2f\n", rows, leaves, expanded,
                double(clock()) / CLOCKS_PER_SEC);
    for (int i = 0; i < D; i++)
        for (int j = 0; j < i; j++)
            both[i][j] = block[sel[i]][sel[j]];
    V skip = ~all.v | occ.v | hits[4] | hits[3] | ~(hits[2] | hits[1]);
    enumerate<0>(0, hits[0] | skip, hits[1] | skip, hits[2] | skip, hits[3] | skip);
}
} // namespace five
#endif
// Expand the current board or save it on the pending stack at the recursion limit.
void step(int depth) {
    if (depth >= DEP) {
        Core a;
        copy(sel, sel + D, a.begin());
        pending.push_back(a);
        return;
    }
    visits++;
    if (visits % 20000 == 0)
        fprintf(stderr, "seen %lu d %d roots %lu found %zu time %.2f\n", visits, depth, components,
                seen.size(), double(clock()) / CLOCKS_PER_SEC);
    V can = all.v & ~(hits[4] | hits[3] | hits[2] | occ.v);
    Mask av;
    av.v = can & ~(hits[0] | hits[1]);
    V one = can & hits[0] & ~hits[1], two = can & hits[1] & ~hits[0],
      three = can & hits[1] & hits[0];
    int n = count(av.v), g = orbit();
    free_hist[min(n, 7)] += g;
    labels += g;
    seen_add += g * n;
    if (n)
        inspect(av);
#ifdef FIVE
    else
        five::run();
#endif

    for (int i = 0; i < D; i++) {
        int old = sel[i];
        Mask a;
        a.v = av.v | (one & star[i].v);
        if (!anybit(a.v))
            continue;
        for (int p = a.pop(); p >= 0; p = a.pop()) {
            H h = key ^ z[p].v ^ z[old].v;
            if (!enter(h, i, p))
                continue;
            swapout(i, p);
            step(depth + 1);
            swapout(i, old);
        }
    }
    vector<Move> out;
    info.addsites(two, three);
    info.generate(out);
    for (auto &m : out) {
        int i = m.i, j = m.j, k = m.k, u = sel[i], v = sel[j];
        if (m.l >= 0) {
            int l = m.l, w = sel[k], z0 = sel[l];
            adjust<-1>(i, u);
            adjust<-1>(j, v);
            adjust<-1>(k, w);
            adjust<-1>(l, z0);
            adjust<1>(i, m.a);
            adjust<1>(j, m.b);
            adjust<1>(k, m.c);
            adjust<1>(l, m.d);
            step(depth + 1);
            adjust<-1>(i, m.a);
            adjust<-1>(j, m.b);
            adjust<-1>(k, m.c);
            adjust<-1>(l, m.d);
            adjust<1>(i, u);
            adjust<1>(j, v);
            adjust<1>(k, w);
            adjust<1>(l, z0);
        } else if (k < 0) {
            replace2(i, m.a, j, m.b);
            step(depth + 1);
            replace2(i, u, j, v);
        } else {
            int w = sel[k];
            replace3(i, m.a, j, m.b, k, m.c);
            step(depth + 1);
            replace3(i, u, j, v, k, w);
        }
    }
}
void descend(const int *s) {
    start(s);
    if (!enter(key))
        return;
    components++;
    step(0);
    while (!pending.empty()) {
        int u[D];
        copy(pending.back().begin(), pending.back().end(), u);
        pending.pop_back();
        start(u);
        step(0);
    }
    assert(states == visits);
}
int main(int argc, char **argv) {
#ifdef NDEBUG
    return 2;
#endif
    setup();
    Row row;
    int inputs = 0;
    int nseed = argc > 1 ? atoi(argv[1]) : D + 1;
    assert(nseed == D || nseed == D + 1);
    while (scanf("%d", &row[0]) == 1) {
        for (int j = 1; j < nseed; j++) {
            int n = scanf("%d", &row[j]);
            assert(n == 1);
        }
        for (int i = 0; i < nseed; i++) {
            assert(row[i] >= 0 && row[i] < N);
            for (int j = 0; j < i; j++) {
                assert(row[j] != row[i]);
                for (int k = 0; k < j; k++)
                    assert(!on(row[i], row[j], row[k]));
            }
        }
        ++inputs;
        int u[D];
        copy(row.begin(), row.begin() + D, u);
        descend(u);
    }
    assert(states == visits && !(seen_add % (D + 1)));
#ifdef FIVE
    fprintf(stderr, "maximal %lu leaves %lu expanded %lu\n", five::rows, five::leaves,
            five::expanded);
#endif
    fprintf(stderr, "seeds %d components %lu orbits %lu\n", inputs, components, visits);
    fprintf(stderr, "labeled %lu %lu representatives %zu\n", labels, seen_add / (D + 1),
            seen.size());
    fprintf(stderr, "extensions");
    for (auto k : free_hist)
        fprintf(stderr, " %lu", k);
    fprintf(stderr, "\n");
    fprintf(stderr, "time %.2f\n", double(clock()) / CLOCKS_PER_SEC);
}
