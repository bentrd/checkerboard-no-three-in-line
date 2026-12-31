#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <iostream>
#ifdef NDEBUG
#error Assertions must be enabled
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

Mask support[N][N], forbid[N][N], rad[N], allpairs;
bool col(int p, int q, int r) {
    return (X[q] - X[p]) * (Y[r] - Y[p]) == (X[r] - X[p]) * (Y[q] - Y[p]);
}
bool clash(int p, int q, int r) {
    return col(p, q, r) || col(p, q, F(r)) || col(p, F(q), r) || col(p, F(q), F(r));
}
int loss[N];
int opp(int t) { return t < 28 ? 27 - t : t < 55 ? 82 - t : t < 83 ? 137 - t : 193 - t; }
long long tests, noncol, hit;
int chosen[7];
Mask level[111], pairban[196][196];
int room[111], billing[196], targets;
Mask target[35];
long long nodes, trees;
int placed[18];
int width(const Mask &v) {
    int t = 0;
    for (int z = 0; z < 7; z++)
        t += __builtin_popcountll(v.w[z]);
    return t;
}
// need records the unmet triples of singles. Each requires a witness from the core.
void branch(Mask av, int d, int b, B need) {
    nodes++;
    if (d == 18) {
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
    int slack = width(av) - 18 + d;
    if (slack < 0)
        return;
    int spare = b, ways = slack + 1, best = 10000, l = -1;
    Mask opts = av;
    for (B w = need; w; w &= w - 1) {
        int j = __builtin_ctzll(w);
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
    // When the smallest witness list is very short, try it without other price tests.
    if (best > 3) {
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
    }
    for (int j = 0; j < 7; j++)
        for (B s = opts.w[j]; s; s &= s - 1) {
            int i = j * 64 + __builtin_ctzll(s);
            av.w[j] ^= 1ull << (i % 64);
            if (billing[i / 2] <= spare) {
                Mask m = av;
                m.del(rad[i]);
                for (int q : chosen)
                    for (int z = 0; z < 7; z++)
                        m.w[z] &= ~(forbid[q][i].w[z] | forbid[q][F(i)].w[z]);
                for (int a = 0; a < d; a++)
                    m.del(pairban[i / 2][placed[a] / 2]);
                for (int h : H[i]) {
                    h = min(h, opp(h));
                    assert(room[h] > 0);
                    if (!--room[h])
                        m.del(level[h]);
                }
                B z = need;
                for (B u = need; u; u &= u - 1) {
                    int k = __builtin_ctzll(u);
                    if ((target[k].w[j] >> (i % 64)) & 1)
                        z ^= 1ull << k;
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
    branch(av, 0, b, (1ull << targets) - 1);
}

// Check the full seven singles and form the unions of witness masks.
void visit() {
    int C[111] = {};
    int b = 2810;
    for (int h = 0; h < 7; h++)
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

    int count = 0;
    Mask av = allpairs;
    for (int i = 0; i < 7; i++) {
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
    for (int i = 0; i < 7; i++)
        for (int j = 0; j < i; j++)
            for (int k = 0; k < j; k++) {
                int p = chosen[i], q = chosen[j], r = chosen[k];
                if (col(p, F(p), q) || col(p, F(p), r) || col(q, F(q), r) || clash(p, q, r))
                    continue;
                Mask m;
                for (int z = 0; z < 7; z++)
                    m.w[z] = support[p][q].w[z] | support[p][r].w[z] | support[q][r].w[z];
                if (!(av & m).any())
                    return;
                target[count++] = m;
            }
    hit++;
    targets = count;
    solve(C, b, av);
}
Mask straight[111], banpt[N], cheap[4][409];
int C[111];
// Upper-bound how much a continuation could reduce the price of unmatched singles.
bool can_finish(int d, const Mask &av, int B0, int &winner) {
    int k = 7 - d;
    int needed = 694 * k - 2 * B0;
    if (k == 1)
        needed = max(needed, 694 - B0);
    int best = -1000000;
    winner = -1;
    int gain = 0;
    for (int fam = 0; fam < 4; fam++) {
        int mx[8] = {};
        for (int u = 0; u < d; u++) {
            int i = H[chosen[u]][fam];
            int j = opp(i);
            if (!W[i] || (j == i ? C[i] != 1 : C[i] <= C[j]))
                continue;
            int ct = width(av & straight[j]);
            if (!ct)
                continue;
            int val = W[i] - 7 * ct;
            if (val > best) {
                best = val;
                winner = j;
            }
            int g = W[i];
            for (int a = 0; a < k; a++)
                if (mx[a] < g)
                    swap(mx[a], g);
        }
        for (int a = 0; a < k; a++)
            gain += mx[a];
    }
    return gain >= needed;
}
// Each retained candidate must individually fit every remaining line budget.
inline void affordable(int d, int b, Mask &av) {
    if (b >= 408)
        return;
    for (int f = 0; f < 4; f++) {
        Mask q = cheap[f][b];
        for (int j = 0; j < d; j++) {
            int i = H[chosen[j]][f], k = opp(i);
            if (W[i] <= b)
                continue;
            if (k == i ? C[i] == 1 : C[i] > C[k])
                for (int z = 0; z < 7; z++)
                    q.w[z] |= straight[k].w[z];
        }
        av = av & q;
        if (!av.any())
            return;
    }
}
// Branch by the first chosen point of a possible matching line, or skip that line.
void gen(int d, Mask av, int b) {
    if (b < 0)
        return;

    int l = -1;
    bool interior = chosen[0] >= 28;
    if (interior && d >= 4)
        affordable(d, b, av);
    int w = width(av);
    if (interior && w < 7 - d)
        return;
    if ((!interior || ((d < 6 || w > 72) && w > 9)) && !can_finish(d, av, b, l))
        return;
    Mask a = l < 0 ? av : av & straight[l];
    for (int j = 0; j < 7; j++)
        for (B s = a.w[j]; s; s &= s - 1) {
            int i = j * 64 + __builtin_ctzll(s);
            av.w[j] ^= 1ull << (i % 64);
            int f = b;
            for (int k : H[i]) {
                int r = opp(k);
                if (k == r ? !C[k] : C[k] >= C[r])
                    f -= W[k];
            }
            if (f < 0)
                continue;
            if (d == 6) {
                chosen[6] = i;
                tests++;
                visit();
                continue;
            }
            Mask m = av;
            m.del(banpt[i]);
            for (int k : H[i])
                if (++C[k] == 2)
                    m.del(straight[k]);
            chosen[d] = i;
            gen(d + 1, m, f);
            for (int k : H[i])
                C[k]--;
        }
    if (l >= 0)
        gen(d, av, b);
}
void start(int lo, int hi) {
    for (int i = 0; i < N; i++) {
        for (int h : H[i])
            straight[h].add(i);
        for (int z = 0; z < 4; z++)
            for (int b = W[H[i][z]]; b <= 408; b++)
                cheap[z][b].add(i);
        banpt[i].add(i);
        banpt[i].add(F(i));
    }
    for (int t = lo; t < hi; t++) {
        int i = 2 * t;
        Mask m;
        auto tpair = [](int a) {
            int p = 14 * Y[a] + X[a] / 2;
            return min(p, 391 - p);
        };
        if (tpair(i) < t)
            continue;
        for (int k = i + 2; k < N; k++)
            if (tpair(k) >= t)
                m.add(k);
        chosen[0] = i;
        for (int h : H[i])
            C[h]++;
        gen(1, m, 2810 - loss[i]);
        for (int h : H[i])
            C[h]--;
        cout << t << " " << tests << " " << noncol << " " << hit << " " << trees << " " << nodes
             << endl;
        tests = noncol = hit = trees = nodes = 0;
    }
}
int main(int argc, char **argv) {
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
        assert(0 <= W[h] && W[h] <= 408 && W[h] == W[opp(h)]);
        if (h <= opp(h))
            full += W[h] * (h == 41 ? 1 : 2);
    }
    assert(full - 18 * 694 == 2810);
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

                for (int k = 0; k < N; k += 2) {
                    if (col(i, j, k) || col(i, j, F(k)))
                        forbid[i][j].add(k);
                    if (k == rep(i) || k == rep(j))
                        continue;
                    if (col(i, F(j), k) || col(i, F(j), F(k)))
                        support[i][j].add(k);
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
    int lo = argc > 1 ? atoi(argv[1]) : 0, hi = argc > 2 ? atoi(argv[2]) : 196;
    assert(0 <= lo && lo < hi && hi <= 196);
    start(lo, hi);
}
