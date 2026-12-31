#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <memory>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Enable assertions before building.
#endif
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

// Modes 0 and 11 are the vertical mirrors x=12 and x=11.
// Positive modes 1 and 2 use y=x+mode.
// Negative modes -1 and -2 use x+y=27-mode.
int axis, mode;
int d, mirror[111], outloss;
void link_levels(int i, int base, int z, int size) {
    mirror[i] = (unsigned)z < size ? base + z : -1;
}
void setup() {
    for (int i = 0; i < 28; i++) {
        if (d == 0) {
            link_levels(i, 0, 2 * axis - i, 28);
            if (i == axis)
                mirror[i] = -1;
            mirror[28 + i] = 28 + i;
            link_levels(56 + i, 84, axis + 13 - i, 27);
        } else if (d > 0) {
            link_levels(i, 28, i + d, 28);
            link_levels(28 + i, 0, i - d, 28);
            mirror[56 + i] = 56 + i;
        } else {
            link_levels(i, 28, 27 - d - i, 28);
            link_levels(28 + i, 0, 27 - d - i, 28);
            link_levels(56 + i, 56, 27 - d - i, 28);
            if (mirror[56 + i] == 56 + i)
                mirror[56 + i] = -1;
        }
    }
    for (int i = 0; i < 27; i++) {
        if (d == 0)
            link_levels(84 + i, 56, axis + 13 - i, 28);
        else if (d > 0) {
            link_levels(84 + i, 84, 26 - d - i, 27);
            if (mirror[84 + i] == 84 + i)
                mirror[84 + i] = -1;
        } else
            mirror[84 + i] = 84 + i;
    }
    outloss = 0;
    for (int i = 0; i < 111; i++) {
        if (mirror[i] >= 0)
            assert(mirror[mirror[i]] == i);
        else if (i < 56)
            outloss += 2 * ax[i % 28];
    }
}
// Enumerate diagonal multisets left over after reserving 19 pairs.
void rest(vector<Shape> &out, const int *t, int n, int base) {
    out.clear();
    Shape z{};
    int full[28], count = 0;
    for (int i = 0; i < n; i++) {
        int j = mirror[base + i] - base;
        int r = j < 0 ? 0 : i == j ? t[i] / 2 * 2 : min(t[i], t[j]);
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
        int v = full[j], w = mirror[base + v] - base;
        auto h = z;
        h.add(v);
        h.add(w);
        if (h.n == R) {
            out.push_back(h);
            continue;
        }
        assert(h.n == R - 2);
        for (int l = j + (w == v || min(t[v], t[w]) < 2); l < count; l++) {
            int u = full[l];
            auto g = h;
            g.add(u);
            g.add(mirror[base + u] - base);
            out.push_back(g);
        }
    }
}
// Charge vacancies forced by unbalanced counts on paired axial levels.
int charge(const int *x, const int *y) {
    int c = 0, f[56] = {};
    for (int i = 0; i < R; i++)
        if (++f[x[i]] > 2 || ++f[28 + y[i]] > 2)
            return 10000;
    for (int i = 0; i < 56; i++)
        if (f[i]) {
            int j = mirror[i];
            if (j < 0)
                continue;
            if (i == j)
                c += (f[i] == 1) * ax[i % 28];
            else
                c += max(0, f[i] - f[j]) * ax[j % 28];
        }
    return c;
}
// Budget, five remainder sites, and the two residual diagonal count arrays.
struct Job {
    int b, x[R], y[R], u[28], v[27];
};

struct Point {
    int x, y;
};
Point flip(Point v) {
    if (d == 0)
        return {2 * axis - v.x, v.y};
    if (d > 0)
        return {v.y - d, v.x + d};
    return {27 - d - v.y, 27 - d - v.x};
}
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
    int n = 0, weight[111], need[111], fee[196], label[196][4];
    Mask line[111], base[196], conf[196][196], forbid[196], cheap[765];
    Point site[196];
    int choice[24];
    long long nodes = 0;
    vector<Point> points;

    void prepare() {
        for (int x = 0; x < 28; x++)
            for (int y = x % 2; y < 28; y += 2) {
                Point other = flip({x, y});
                int u = other.x, v = other.y;
                if ((unsigned)u >= 28 || (unsigned)v >= 28 || x > u || (x == u && y >= v))
                    continue;
                int i = n++;
                assert(i < 192);
                site[i] = {x, y};
                int I = (x + y) / 2, J = 13 + (x - y) / 2;
                int h[4] = {x, 28 + y, 56 + I, 84 + J};
                fee[i] = ax[x] + ax[u] + ax[y] + ax[v] + p[I] + p[(u + v) / 2] + q[J] +
                         q[13 + (u - v) / 2] - 2 * 694;
                assert(fee[i] >= 0 && fee[i] < 765);
                for (int k = 0; k < 4; k++) {
                    int j = mirror[h[k]], lo = min(j, h[k]);
                    assert(lo >= 0);
                    for (int l = 0; l < k; l++)
                        assert(label[i][l] != lo);
                    label[i][k] = lo;
                    line[lo].set(i);
                    if (lo < 56)
                        weight[lo] = ax[j % 28] + ax[h[k] % 28];
                }
                for (int c = 0; c < fee[i]; c++)
                    cheap[c].set(i);
                for (int j = 0; j <= i; j++)
                    if (col(site[i], other, site[j])) {
                        base[i].set(j);
                        base[j].set(i);
                    }
            }
        assert(n <= 192);
        for (int i = 0; i < n; i++)
            for (int j = 0; j < i; j++) {
                Point w = site[i], z = site[j], t = flip(z);
                for (int k = 0; k < n; k++) {
                    Point v = site[k], l = flip(v);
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
            cout << "witness " << mode;
            for (Point h : points)
                cout << " " << h.x << " " << h.y;
            for (int i = 0; i < K; i++) {
                Point h = site[choice[i]];
                cout << " " << h.x << " " << h.y << " " << flip(h).x << " " << flip(h).y;
            }
            cout << "\n" << flush;
            exit(42);
        }
        int best = -1, score = 999, ways = 0, remain = budget;
        int free[111];
        for (int k = 0; k < 111; k++)
            if (need[k]) {
                int f = free[k] = line[k].count(cand);
                if (f < need[k]) {
                    if (k >= 56)
                        return;
                    remain -= weight[k] * (need[k] - f);
                    if (remain < 0)
                        return;
                }
            }
        for (int k = 0; k < 111; k++)
            if (need[k]) {
                int f = free[k], m = min(need[k], f);
                if (k < 56) {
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
    Mask bad[392][196];
    bool ready = false;
    // A point outside the chosen core may lie on a line between two core pairs.
    void precompute() {
        for (int x = 0; x < 28; x++)
            for (int y = x % 2; y < 28; y += 2)
                for (int i = 0; i < n; i++)
                    for (int j = 0; j < i; j++) {
                        Point h = {x, y}, w = site[i], z = site[j], l = flip(w), m = flip(z);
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

        int f[111] = {};
        for (int k = 0; k < R; k++) {
            points.push_back({h.x[k], h.y[k]});
            f[h.x[k]]++;
            f[28 + h.y[k]]++;
        }
        copy(h.u, h.u + 28, f + 56);
        copy(h.v, h.v + 27, f + 84);
        int required = 0;
        for (int k = 0; k < 111; k++) {
            int j = mirror[k];
            need[k] = 0;
            if (k > j)
                continue;
            if (k < 56)
                need[k] = (2 - max(f[k], f[j])) / (1 + (j == k));
            else {
                assert(f[k] == f[j]);
                need[k] = f[k] / (1 + (j == k));
                required += need[k];
            }
        }
        assert(required == 2 * K);
        Mask cand;
        for (int i = 0; i < n; i++) {
            if (fee[i] > h.b)
                continue;
            bool good = true;
            Point t = flip(site[i]);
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
        dfs(cand, K, h.b);
    }
};

unique_ptr<Search> solver;
int eff[28][27];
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
        int m = budget - charge(job.x, job.y);
        if (m < 0)
            return;
        searches++;
        maxfee = max(maxfee, m);
        int outside = 0;
        for (int i = 0; i < R; i++)
            outside += (mirror[job.x[i]] < 0 || mirror[28 + job.y[i]] < 0);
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

// Vertical reflection exchanges sum and difference levels.
int available[28];
void releaseBoth(int start, Shape u, Shape v) {
    if (u.n == R) {
        sort(u.r, u.r + R);
        sort(v.r, v.r + R);
        evaluate(t.remain - outloss, u, v);
        return;
    }
    for (int i = start; i < 28; i++)
        if (available[i]) {
            u.add(i);
            v.add(axis + 13 - i);
            available[i]--;
            releaseBoth(i, u, v);
            available[i]++;
            u.n--;
            v.n--;
        }
}
void crosscase() {
    Shape u{}, v{};
    for (int i = 0; i < 28; i++) {
        int z = available[i] = i > axis + 13 ? 0 : min(t.arr[i], t.arr[28 + axis + 13 - i]);
        for (int j = z; j < t.arr[i]; j++) {
            if (u.n == R)
                return;
            u.add(i);
        }
    }
    for (int i = 0; i < 27; i++) {
        int z = i > axis + 13 ? 0 : available[axis + 13 - i];
        for (int j = z; j < t.arr[28 + i]; j++) {
            if (v.n == R)
                return;
            v.add(i);
        }
    }
    assert(u.n == v.n);
    cases++;
    releaseBoth(0, u, v);
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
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

    for (int selected : {1, -1, 0, 2, -2, 11}) {
        mode = selected;
        d = mode == 11 ? 0 : mode;
        axis = mode == 11 ? 11 : 12;
        setup();

        solver = make_unique<Search>();
        solver->prepare();
        for (int i = 0; i < 28; i++)
            for (int j = 0; j < 27; j++) {
                int x = i + j - 13, y = i - j + 13;
                if ((unsigned)x >= 28 || (unsigned)y >= 28)
                    eff[i][j] = 100000;
                else
                    eff[i][j] = p[i] + q[j] - 694 + (mirror[x] < 0 ? 0 : ax[x]) +
                                (mirror[28 + y] < 0 ? 0 : ax[y]);
            }
        vector<Shape> U, V;
        cases = searches = elite = 0;
        fill(gate, gate + 8, 0);
        maxfee = 0;
        int advance = 0;
        for (auto &z : records) {
            ++advance;
            // A diagonal mirror is preserved by reflection across the other long diagonal.
            // The input order is (U,V), (U,rev V), (rev U,V), (rev U,rev V).
            if ((d > 0 && ((advance - 1) & 2)) || (d < 0 && ((advance - 1) & 1)))
                continue;
            t = z;
            if (d == 0) {
                crosscase();
                continue;
            }
            rest(U, t.arr, 28, 56);
            if (!U.size())
                continue;
            rest(V, t.arr + 28, 27, 84);
            if (!V.size())
                continue;
            cases++;
            for (auto &w : U)
                sort(w.r, w.r + R);
            for (auto &w : V)
                sort(w.r, w.r + R);
            for (auto &w : U)
                for (auto &h : V)
                    evaluate(t.remain - outloss, w, h);
        }
        cout << mode << " " << maxfee << " " << cases << " " << elite << " " << searches;
        for (int i = 0; i <= R; i++)
            cout << " " << gate[i];

        cout << " " << solver->nodes;
        cout << endl;
    }
}
