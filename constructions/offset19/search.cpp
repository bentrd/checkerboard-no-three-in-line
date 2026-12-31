#include <bits/stdc++.h>
using namespace std;
constexpr int K = 19, R = 43 - 2 * K;
struct Profile {
    int remain, arr[55];
};
struct Shape {
    int r[R], n = 0;
    void add(int v) { r[n++] = v; }
};
int ax[28] = {240, 198, 160, 126, 96, 70, 48, 30, 16, 6};
int p[28] = {-160, -76, 0, 68, 128, 180, 224, 260, 294, 328, 360, 384, 400, 408};
int q[27] = {-152, -72, 0, 64, 120, 168, 208, 240, 274, 310, 338, 358, 370, 374};
// Enumerate diagonal multisets left over after reserving 19 pairs.
void rest(vector<Shape> &out, const int *t, int n, int center) {
    out.clear();
    Shape z{};
    int full[16], count = 0;
    for (int i = 0; i < n; i++) {
        int j = center - i;
        int r = j < 0 || j >= n ? 0 : i == j ? t[i] / 2 * 2 : min(t[i], t[j]);
        if (r && i <= j)
            full[count++] = i;
        for (int h = r; h < t[i]; h++) {
            if (z.n == R)
                return;
            z.add(i);
        }
    }
    if (z.n == R) {
        out.push_back(z);
        return;
    }
    for (int j = 0; j < count; j++) {
        int v = full[j];
        auto h = z;
        h.add(v);
        h.add(center - v);
        if (h.n == R) {
            out.push_back(h);
            continue;
        }
        assert(h.n == R - 2);
        for (int l = j + (2 * v == center || min(t[v], t[center - v]) < 2); l < count; l++) {
            int u = full[l];
            auto g = h;
            g.add(u);
            g.add(center - u);
            out.push_back(g);
        }
    }
}
// Minimum axial vacancy charge inside the rectangle where pairs can fit.
int charge(int a, const int *pos) {
    int c = 0, f[28] = {};
    for (int i = 0; i < R; i++)
        if (++f[pos[i]] > 2)
            return 10000;
    for (int k = 0; k < R; k++) {
        int x = pos[k], j = a - x;
        if (j < 0 || j >= 28)
            continue;
        bool seen = false;
        for (int z = 0; z < k; z++)
            if (pos[z] == x)
                seen = true;
        if (seen)
            continue;
        if (x == j)
            c += (f[x] == 1) * ax[x];
        else
            c += max(0, f[x] - f[j]) * ax[j];
    }
    return c;
}
struct Job {
    int b, x[R], y[R], u[28], v[27];
};
struct Point {
    int x, y;
};
Point flip(Point v, int a, int b) { return {a - v.x, b - v.y}; }
bool col(Point A, Point B, Point C) {
    return (A.x - C.x) * (B.y - C.y) == (A.y - C.y) * (B.x - C.x);
}
struct Mask {
    uint64_t w[3] = {};
    void set(int i) { w[i / 64] |= 1ull << (i % 64); }
    void reset(int i) { w[i / 64] &= ~(1ull << (i % 64)); }
    int count(const Mask &o) const {
        int c = 0;
        for (int j = 0; j < 3; j++)
            c += __builtin_popcountll(o.w[j] & w[j]);
        return c;
    }
    void remove(const Mask &o) {
        for (int j = 0; j < 3; j++)
            w[j] &= ~o.w[j];
    }
    void join(const Mask &o) {
        for (int j = 0; j < 3; j++)
            w[j] |= o.w[j];
    }
};
struct Search {
    int n = 0, A, B, weight[56], need[56], fee[196], label[196][4];
    Mask line[56], base[196], conf[196][196], forbid[196], cheap[765];
    Point site[196];
    int choice[24];
    long long nodes = 0;
    vector<Point> points;
    void prepare(int a, int b) {
        A = a;
        B = b;
        int cen[4] = {(a + b) / 2, 26 + (a - b) / 2, a, b};
        int top[4] = {27, 26, 27, 27};
        for (int x = 0; x < 28; x++)
            for (int y = x % 2; y < 28; y += 2) {
                int u = a - x, v = b - y;
                if ((unsigned)u >= 28 || (unsigned)v >= 28 || x > u || (x == u && y >= v))
                    continue;
                assert(n < 192);
                int i = n++;
                site[i] = {x, y};
                int I = (x + y) / 2, J = 13 + (x - y) / 2;
                int z[4] = {I, J, x, y};
                int X = 2 * x - a, Y = 2 * y - b;
                fee[i] = ax[x] + ax[u] + ax[y] + ax[v] + p[I] + p[cen[0] - I] + q[J] +
                         q[cen[1] - J] - 2 * 694;
                assert(fee[i] >= 0 && fee[i] < 765);
                for (int k = 0; k < 4; k++) {
                    int lo = min(z[k], cen[k] - z[k]), w = 14 * k + lo - max(0, cen[k] - top[k]);
                    assert(w >= 14 * k && w < 14 * (k + 1));
                    label[i][k] = w;
                    line[w].set(i);
                    if (k >= 2)
                        weight[w] = ax[z[k]] + ax[cen[k] - z[k]];
                }
                for (int c = 0; c < fee[i]; c++)
                    cheap[c].set(i);
                for (int j = 0; j <= i; j++) {
                    int U = 2 * site[j].x - a, V = 2 * site[j].y - b;
                    if (X * V == Y * U) {
                        base[i].set(j);
                        base[j].set(i);
                    }
                }
            }
        assert(n <= 192);
        for (int i = 0; i < n; i++)
            for (int j = 0; j < i; j++) {
                Point w = site[i], z = site[j], t = flip(z, a, b);
                for (int k = 0; k < n; k++) {
                    Point v = site[k], l = flip(v, a, b);
                    if (col(w, z, v) || col(w, z, l) || col(w, t, v) || col(w, t, l))
                        conf[i][j].set(k);
                }
                conf[j][i] = conf[i][j];
            }
    }
    // Find the first chosen pair in the most restricted required level.
    void dfs(Mask cand, int slots, int budget) {
        nodes++;
        if (!slots) {
            cout << "witness " << A << " " << B;
            for (Point h : points)
                cout << " " << h.x << " " << h.y;
            for (int i = 0; i < K; i++) {
                Point h = site[choice[i]];
                cout << " " << h.x << " " << h.y << " " << A - h.x << " " << B - h.y;
            }
            cout << "\n" << flush;
            exit(42);
        }
        int best = -1, score = 999, ways = 0, remain = budget;
        int free[56];
        for (int k = 0; k < 56; k++)
            if (need[k]) {
                int f = free[k] = line[k].count(cand);
                if (f < need[k]) {
                    if (k < 28)
                        return;
                    remain -= weight[k] * (need[k] - f);
                    if (remain < 0)
                        return;
                }
            }
        for (int k = 0; k < 56; k++)
            if (need[k]) {
                int f = free[k], m = min(need[k], f);
                if (k >= 28) {
                    if (!weight[k])
                        continue;
                    m -= remain / weight[k];
                }
                if (m <= 0)
                    continue;
                int s = 2 * (f - m) + 2 - m;
                if (s < score) {
                    best = k;
                    ways = f - m + 1;
                    score = s;
                }
            }
        assert(best >= 0);
        for (int j = 0; j < 3; j++)
            for (uint64_t u = cand.w[j] & line[best].w[j]; u; u &= u - 1) {
                if (!ways--)
                    return;
                int i = 64 * j + __builtin_ctzll(u);
                cand.reset(i);
                if (fee[i] > remain)
                    continue;
                Mask child = cand;
                child.remove(forbid[i]);
                child.remove(cheap[remain - fee[i]]);
                for (int k = slots; k < K; k++)
                    child.remove(conf[i][choice[k]]);
                for (int k : label[i])
                    if (!--need[k])
                        child.remove(line[k]);
                choice[slots - 1] = i;
                dfs(child, slots - 1, budget - fee[i]);
                for (int k : label[i])
                    need[k]++;
            }
    }
    Mask bad[392][192];
    bool ready = false;
    // A point outside the chosen core may lie on a line between two core pairs.
    void precompute() {
        for (int x = 0; x < 28; x++)
            for (int y = x % 2; y < 28; y += 2)
                for (int i = 0; i < n; i++)
                    for (int j = 0; j < i; j++) {
                        Point h = {x, y}, w = site[i], z = site[j], l = flip(w, A, B),
                              m = flip(z, A, B);
                        if (col(h, w, z) || col(h, w, m) || col(h, l, z) || col(h, l, m)) {
                            bad[x * 14 + y / 2][i].set(j);
                            bad[x * 14 + y / 2][j].set(i);
                        }
                    }
        ready = true;
    }
    void run(const Job &h) {
        assert(h.b >= 0 && h.b <= 762);
        if (!ready)
            precompute();

        points.clear();
        int xx[28] = {}, yy[28] = {};
        for (int k = 0; k < R; k++) {
            points.push_back({h.x[k], h.y[k]});
            xx[h.x[k]]++;
            yy[h.y[k]]++;
        }
        fill(need, need + 56, 0);
        Mask cand;
        for (int i = 0; i < n; i++) {
            auto [x, y] = site[i];
            int u = A - x, v = B - y;
            int I = (x + y) / 2, J = 13 + (x - y) / 2;
            need[label[i][0]] = h.u[I] / (1 + (2 * I == (A + B) / 2));
            need[label[i][1]] = h.v[J] / (1 + (2 * J == 26 + (A - B) / 2));
            need[label[i][2]] = (2 - max(xx[x], xx[u])) / (1 + (x == u));
            need[label[i][3]] = (2 - max(yy[y], yy[v])) / (1 + (y == v));
            if (fee[i] > h.b)
                continue;
            bool good = true;
            Point t = flip(site[i], A, B);
            for (auto z : points) {
                if (col(z, site[i], t))
                    good = false;
                for (auto w : points)
                    if ((w.x != z.x || w.y != z.y) && (col(z, w, site[i]) || col(z, w, t)))
                        good = false;
            }
            for (int k : label[i])
                if (!need[k])
                    good = false;
            if (good) {
                cand.set(i);
                forbid[i] = base[i];
                for (auto h : points)
                    forbid[i].join(bad[14 * h.x + h.y / 2][i]);
            }
        }
        if (accumulate(need, need + 14, 0) != K || accumulate(need + 14, need + 28, 0) != K)
            return;
        dfs(cand, K, h.b);
    }
};

unique_ptr<Search> solver;
int A, B, eff[28][27], outloss;

long long cases, searches, elite, gate[8];
int maxfee;

Profile t;
Job job;
int ri[R], rj[R], cost[R][R], lower[R + 1];
// Match the five leftover sum levels with the five difference levels.
template <int k> inline void match(int available, int budget) {
    if (budget < lower[k])
        return;
    if constexpr (k == R) {
        int m = budget - charge(A, job.x) - charge(B, job.y);
        if (m < 0)
            return;
        searches++;
        maxfee = max(maxfee, m);
        int outside = 0;
        for (int i = 0; i < R; i++)
            outside += (job.x[i] > A || job.y[i] > B || job.y[i] < B - 27);
        gate[outside]++;
        job.b = m;
        copy(t.arr, t.arr + 28, job.u);
        copy(t.arr + 28, t.arr + 55, job.v);
        for (int i : ri)
            job.u[i]--;
        for (int j : rj)
            job.v[j]--;
        solver->run(job);
    } else {
        int u = ri[k], last = -1;
        for (int mask = available; mask; mask &= mask - 1) {
            int i = __builtin_ctz(mask), v = rj[i];
            if (last == v)
                continue;
            last = v;
            int m = budget - cost[k][i];
            if (m < lower[k + 1])
                continue;
            int x = u + v - 13, y = u - v + 13;
            assert((unsigned)x < 28 && (unsigned)y < 28);
            if constexpr (k > 0)
                if (ri[k - 1] == u && x <= job.x[k - 1])
                    continue;
            bool ok = true;
            for (int a = 0; a < k; a++) {

                for (int b = 0; b < a; b++)
                    if ((x - job.x[a]) * (y - job.y[b]) == (x - job.x[b]) * (y - job.y[a]))
                        ok = false;
            }
            if (!ok)
                continue;
            job.x[k] = x;
            job.y[k] = y;
            match<k + 1>(available ^ (1 << i), m);
        }
    }
}
// The row and column minima separately bound any perfect matching cost.
void evaluate(int budget, const Shape &u, const Shape &v) {
    int m = 0, cm[R];
    fill(cm, cm + R, 100000);
    for (int i = 0; i < R; i++) {
        ri[i] = u.r[i];
        rj[i] = v.r[i];
        int best = 100000;
        for (int j = 0; j < R; j++) {
            int a = cost[i][j] = eff[u.r[i]][v.r[j]];
            best = min(best, a);
            cm[j] = min(cm[j], a);
        }
        m += best;
    }
    if (m > budget || accumulate(cm, cm + R, 0) > budget)
        return;
    elite++;
    for (int i = R - 1; i >= 0; i--)
        lower[i] = lower[i + 1] + *min_element(cost[i], cost[i] + R);
    match<0>((1 << R) - 1, budget);
}
int main() {
    for (int i = 0; i < 14; i++) {
        ax[27 - i] = ax[i];
        p[27 - i] = p[i];
        q[26 - i] = q[i];
    }
    vector<Profile> records;
    Profile h{};
    while (cin >> h.remain) {
        for (int &v : h.arr) {
            if (!(cin >> v) || v < 0 || v > 2)
                abort();
        }
        assert(h.remain >= 0 && h.remain <= 762);
        assert(accumulate(h.arr, h.arr + 28, 0) == 43 &&
               accumulate(h.arr + 28, h.arr + 55, 0) == 43);
        for (int i = 0; i < 2; i++) {
            for (int j = 0; j < 2; j++) {
                records.push_back(h);
                reverse(h.arr + 28, h.arr + 55);
            }
            reverse(h.arr, h.arr + 28);
        }
    }
    assert(records.size() == 4 * 74047);
    for (int d = 1; d <= 6; d++)
        for (int e = -d; e <= d; e += 2) {

            A = 27 - d;
            B = 27 - e;
            solver = make_unique<Search>();
            solver->prepare(A, B);
            // Start with every line missing its reflected level charged as empty.
            outloss = 0;
            for (int i = 0; i < 28; i++)
                outloss += 2 * ax[i] * ((i > A) + (i > B || i < B - 27));
            for (int i = 0; i < 28; i++)
                for (int j = 0; j < 27; j++) {
                    int x = i + j - 13, y = i - j + 13;
                    if ((unsigned)x >= 28 || (unsigned)y >= 28 || (2 * x == A && 2 * y == B)) {
                        eff[i][j] = 100000;
                        continue;
                    }
                    eff[i][j] =
                        p[i] + q[j] - 694 + (x > A ? 0 : ax[x]) + (y > B || y < B - 27 ? 0 : ax[y]);
                }
            vector<Shape> U, V;
            cases = searches = elite = 0;
            fill(gate, gate + 8, 0);
            maxfee = 0;
            for (auto &z : records) {
                t = z;
                rest(U, t.arr, 28, (A + B) / 2);
                if (!U.size())
                    continue;
                rest(V, t.arr + 28, 27, 26 + (A - B) / 2);
                if (!V.size())
                    continue;
                cases++;
                for (auto &w : U)
                    sort(w.r, w.r + R);
                for (auto &z : V)
                    sort(z.r, z.r + R);
                for (auto &w : U)
                    for (auto &z : V)
                        evaluate(t.remain - outloss, w, z);
            }
            cout << d << " " << e << " " << maxfee << " " << cases << " " << elite << " "
                 << searches;
            for (int i = 0; i <= R; i++)
                cout << " " << gate[i];
            cout << " " << solver->nodes << endl;
        }
}
