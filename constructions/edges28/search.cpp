#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#ifdef __AVX512F__
#include <immintrin.h>
#endif
using namespace std;
using B = uint64_t;
struct Mask {
    B w[7] = {};
    void add(int i) { w[i / 64] |= 1ull << (i % 64); }
    Mask operator&(const Mask &o) const {
        Mask r;
        for (int j = 0; j < 7; j++)
            r.w[j] = w[j] & o.w[j];
        return r;
    }
    void del(const Mask &o) {
        for (int j = 0; j < 7; j++)
            w[j] &= ~o.w[j];
    }
    bool any() const {
        B v = 0;
        for (int j = 0; j < 7; j++)
            v |= w[j];
        return v;
    }
};
constexpr int N = 392;
int X[N], Y[N], W[111], H[N][4];
// Consecutive indices 2t, 2t+1 form one complete pair. J maps to the board index.
int F(int i) { return i ^ 1; }
int rep(int i) { return i & ~1; }
int J(int u) { return u % 2 ? 391 - u / 2 : u / 2; }

Mask arc[N], support[N][N], forbid[N][N], rad[N], allpairs;
bool col(int p, int q, int r) {
    return (X[q] - X[p]) * (Y[r] - Y[p]) == (X[r] - X[p]) * (Y[q] - Y[p]);
}
alignas(64) int loss[448], discount[392][448];
int opp(int t) { return t < 28 ? 27 - t : t < 55 ? 82 - t : t < 83 ? 137 - t : 193 - t; }
long long edges, count4, tests, noncol, strict, hit, ct[11];
int chosen[5];
Mask level[111], pairban[196][196], oneban[196];
int room[111], billing[196], targets;
Mask target[10];
long long nodes, trees;
int placed[19];
int width(const Mask &v) {
    int t = 0;
    for (int z = 0; z < 7; z++)
        t += __builtin_popcountll(v.w[z]);
    return t;
}
// need records the unmet lines through a single and the opposite of another.
void branch(Mask av, int d, int b, unsigned need) {
    nodes++;
    if (d == 19) {
        if (need)
            return;
        cout << "YES";
        for (int p : chosen)
            cout << " " << J(p);
        for (int p : placed)
            cout << " " << J(p) << " " << J(F(p));
        cout << endl;
        exit(42);
    }
    int slack = width(av) - 19 + d;
    if (slack < 0)
        return;
    int spare = b, ways = slack + 1, best = 10000, l = -1;
    Mask opts = av;
    for (unsigned w = need; w; w &= w - 1) {
        int j = __builtin_ctz(w);
        auto m = av & target[j];
        int n = width(m);
        if (!n)
            return;
        if (2 * n - 1 < best) {
            best = 2 * n - 1;
            opts = m;
            ways = n;
        }
    }
    int a[111];
    for (int i = 0; i < 111; i++)
        if (room[i] && W[i]) {
            int h = a[i] = width(av & level[i]);
            if (h < room[i]) {
                spare -= (room[i] - h) * W[i];
                if (spare < 0)
                    return;
            }
        }
    for (int i = 0; i < 111; i++)
        if (room[i] && W[i]) {
            int q = min(room[i], a[i]) - spare / W[i];
            if (q <= 0)
                continue;
            int t = 2 * a[i] - q;
            if (t < best) {
                best = t;
                opts = av & level[i];
                ways = a[i] - q + 1;
            }
        }
    if (best == 10000) {
        for (int i = 0; i < 111; i++)
            if (room[i] && W[i] && a[i] && (l < 0 || W[l] < W[i]))
                l = i;
        if (l >= 0) {
            opts = av & level[l];
            ways = a[l];
        }
    }
    for (int j = 0; j < 7; j++)
        for (B s = opts.w[j]; s; s &= s - 1) {
            int i = j * 64 + __builtin_ctzll(s);
            av.w[j] ^= 1ull << (i % 64);
            if (billing[i / 2] <= spare) {
                Mask m = av;
                m.del(oneban[i / 2]);
                for (int a = 0; a < d; a++)
                    m.del(pairban[i / 2][placed[a] / 2]);
                for (int h : H[i]) {
                    h = min(h, opp(h));
                    assert(room[h] > 0);
                    if (!--room[h])
                        m.del(level[h]);
                }
                unsigned z = need;
                for (unsigned u = need; u; u &= u - 1) {
                    int k = __builtin_ctz(u);
                    if ((target[k].w[j] >> (i % 64)) & 1)
                        z ^= 1u << k;
                }
                placed[d] = i;
                branch(m, d + 1, b - billing[i / 2], z);
                for (int h : H[i])
                    room[min(h, opp(h))]++;
            }
            if (--slack < 0)
                return;
            if (--ways == 0) {
                if (l >= 0)
                    branch(av, d, b, need);
                return;
            }
        }
}
void solve(int *C, int b, Mask av) {
    for (int i = 0; i < 111; i++)
        room[i] = i > opp(i) ? 0 : i == 41 ? 1 - !!C[i] : 2 - max(C[i], C[opp(i)]);
    for (int i = 0; i < 111; i++)
        if (!room[i])
            av.del(level[i]);
    for (int i = 0; i < N; i += 2) {
        if (billing[i / 2] > b)
            av.w[i / 64] &= ~(1ull << (i % 64));
    }
    for (int i = 0; i < targets; i++)
        if (!(av & target[i]).any())
            return;
    trees++;
    for (int p = 0; p < N; p += 2)
        if (av.w[p / 64] & (1ull << (p % 64))) {
            Mask m = rad[p];
            for (int i : chosen) {
                for (int j = 0; j < 7; j++)
                    m.w[j] |= forbid[i][p].w[j] | forbid[i][F(p)].w[j];
            }
            oneban[p / 2] = m;
        }
    branch(av, 0, b, (1u << targets) - 1);
}

// Test the exact capacity loss of the five singles.
void visit() {
    int C[111] = {};
    int b = 2116;
    for (int h = 0; h < 5; h++)
        for (int k : H[chosen[h]]) {
            int l = opp(k);
            if (++C[k] > 2)
                return;
            if (k == l) {
                if (C[k] == 1)
                    b -= W[k];
            } else if (C[k] > C[l])
                b -= W[k];
        }
    if (b < 0)
        return;
    strict++;
    int count = 0;
    Mask av = allpairs;
    for (int i = 0; i < 5; i++) {
        int p = chosen[i];
        av.del(rad[p]);
        for (int j = 0; j < i; j++) {
            int q = chosen[j];
            for (int k = 0; k < j; k++)
                if (col(p, q, chosen[k]))
                    return;
            av.del(forbid[p][q]);
        }
    }
    noncol++;
    for (int i = 0; i < 5; i++)
        for (int j = 0; j < i; j++) {
            int p = chosen[i], q = chosen[j];
            if (col(p, F(p), q))
                continue;
            if (!(av & support[p][q]).any())
                return;
            target[count++] = support[p][q];
        }
    hit++;
    ct[count]++;
    targets = count;
    solve(C, b, av);
}
// Enumerate five singles in increasing index order. Include all required cross edges.
void first4(int d, int b, Mask m) {
    if (d == 4) {
        count4++;
        for (int j = 0; j < 7; j++)
            if (auto v = m.w[j]) {
                for (int k = 0; k < 64; k += 16)
                    if ((v >> k) & 65535) {
                        int a = j * 64 + k;
#ifdef __AVX512F__
                        auto z = _mm512_load_si512(loss + a);
                        for (int p = 0; p < 4; p++)
                            z = _mm512_sub_epi32(z, _mm512_load_si512(discount[chosen[p]] + a));
                        unsigned u = _mm512_cmple_epi32_mask(z, _mm512_set1_epi32(b)) & (v >> k);
#else
                        unsigned u = 0;
                        for (int z = 0; z < 16; z++)
                            if ((v >> (k + z)) & 1) {
                                int value = loss[a + z];
                                for (int p = 0; p < 4; p++)
                                    value -= discount[chosen[p]][a + z];
                                if (value <= b)
                                    u |= 1u << z;
                            }
#endif
                        while (u) {
                            int p = a + __builtin_ctz(u);
                            chosen[4] = p;
                            tests++;
                            visit();
                            u &= u - 1;
                        }
                    }
            }
        return;
    }
    for (int j = 0; j < 7; j++)
        for (B v = m.w[j]; v; v &= v - 1) {
            int i = j * 64 + __builtin_ctzll(v);
            int f = b - loss[i];
            for (int a = 0; a < d; a++)
                f += discount[i][chosen[a]];
            chosen[d] = i;
            first4(d + 1, f, m & arc[i]);
        }
}
int main() {
    for (int i = 55; i < 83; i++) {
        cin >> W[i];
        W[i + 28] = W[i];
    }
    for (int i = 0; i < 55; i++) {
        cin >> W[i];
        W[i] = max(W[i], 0);
    }
    assert(cin);
    int full = 0;
    for (int h = 0; h < 111; h++) {
        assert(0 <= W[h] && W[h] <= 1000 && W[h] == W[opp(h)]);
        if (h <= opp(h))
            full += W[h] * (h == 41 ? 1 : 2);
    }
    assert(full - 19 * 694 == 2116);
    for (int i = 0; i < N; i++) {
        int x = X[i] = J(i) / 14, y = Y[i] = 2 * (J(i) % 14) + x % 2;
        H[i][0] = (x + y) / 2;
        H[i][1] = 41 + (x - y) / 2;
        H[i][2] = 55 + x;
        H[i][3] = 83 + y;
        for (int k : H[i])
            loss[i] += W[k];
        if (i % 2 == 0)
            allpairs.add(i);
    }
    for (int i = 0; i < N; i++) {
        for (int k = 0; k < N; k += 2)
            if (col(i, F(i), k))
                rad[i].add(k);
        for (int j = 0; j < N; j++)
            if (rep(i) != rep(j)) {
                for (int h = 0; h < 4; h++)
                    if (H[i][h] == opp(H[j][h]))
                        discount[i][j] += W[H[i][h]];
                for (int k = 0; k < N; k += 2) {
                    if (col(i, j, k) || col(i, j, F(k)))
                        forbid[i][j].add(k);
                    if (k == rep(i) || k == rep(j))
                        continue;
                    if (col(i, F(j), k) || col(i, F(j), F(k)))
                        support[i][j].add(k);
                }
                if (j > i && (support[i][j].any() || col(i, F(i), j))) {
                    arc[i].add(j);
                    edges++;
                }
            }
    }
    for (int i = 0; i < N; i += 2) {
        billing[i / 2] = loss[i] - 694;
        assert(billing[i / 2] >= 0);
        for (int h : H[i])
            level[min(h, opp(h))].add(i);
        for (int j = 0; j < N; j += 2)
            if (i != j) {
                for (int k = 0; k < 7; k++)
                    pairban[i / 2][j / 2].w[k] = forbid[i][j].w[k] | forbid[i][F(j)].w[k];
            }
    }
    for (int t = 0; t < 196; t++) {
        int i = 2 * t;
        chosen[0] = i;
        first4(1, 2116 - loss[i], arc[i]);
    }
    cout << "pair edges " << edges << " four singles " << count4 << " discount " << tests
         << " capacities " << strict << " triples " << noncol << " witnesses " << hit << " trees "
         << trees << " nodes " << nodes << " hits 0" << endl;
    for (int n = 0; n < 11; n++)
        if (ct[n])
            cout << n << " mandatory lines " << ct[n] << endl;
}
