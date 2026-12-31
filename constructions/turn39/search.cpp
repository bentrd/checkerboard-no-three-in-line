#include <bits/stdc++.h>
#ifdef NDEBUG
#error Run with assertions enabled
#endif
using namespace std;
struct Profile {
    int budget, u[28], v[27];
};
int cx, cy;
long long N[9];
constexpr int H = 60;
int P[121], Q[121], J[64], js[64], r[64], nj, budget;
int W[28] = {240, 198, 160, 126, 96, 70, 48, 30, 16, 6};
int Pu[28] = {-160, -76, 0, 68, 128, 180, 224, 260, 294, 328, 360, 384, 400, 408};
int Qv[27] = {-152, -72, 0, 64, 120, 168, 208, 240, 274, 310, 338, 358, 370, 374};
struct Site {
    int x, y;
};
Site s[43];
int A[28], B[28];
bool add(int k, int a, int b) {
    assert((a + b) % 2 == 0);
    int x = cx + (a + b) / 2, y = cy + (a - b) / 2;
    assert((x + y) % 2 == 0);
    if ((unsigned)x >= 28 || (unsigned)y >= 28 || !(a || b))
        return false;
    for (int i = 0; i < k; i++) {
        auto u = s[i];
        if (u.x == x && u.y == y)
            return false;
        for (int j = 0; j < i; j++) {
            auto v = s[j];
            if ((u.x - x) * (v.y - y) == (u.y - y) * (v.x - x))
                return false;
        }
    }
    s[k] = {x, y};
    return true;
}
void solve(int *);
// Charge the seven site costs and a lower bound on all axial vacancies.
void accept() {
    N[5]++;
    int cost = 0;
    fill(A, A + 28, 2);
    fill(B, B + 28, 2);
    for (int i = 0; i < 7; i++) {
        auto [x, y] = s[i];
        --A[x];
        --B[y];
        cost += W[x] + W[y] + Pu[(x + y) / 2] + Qv[13 + (x - y) / 2] - 694;
    }
    if (cost > budget)
        return;
    N[6]++;
    int cap[28] = {}, slots = 0, fee = 0;
    for (int d = 0; d < 28; d++) {
        int c = 2, t = 0;
        for (int h : {-1, 1}) {
            int x = cx + h * d, y = cy + h * d;
            if ((unsigned)x < 28) {
                c = min(c, A[x]);
                t += W[x];
            } else
                c = 0;
            if ((unsigned)y < 28) {
                c = min(c, B[y]);
                t += W[y];
            } else
                c = 0;
        }
        if (!d)
            c /= 2;
        cap[d] = c;
        slots += c;
        fee += c * t;
    }
    for (int i = 0; i < 28; i++)
        cost += W[i] * (A[i] + B[i]);
    if (cost - fee > budget || slots < 18)
        return;
    N[7]++;
    solve(cap);
}
// Try every bijection. In diagonal coordinates a clockwise quarter-turn
// in the (U,V) plane sends (a,b) to (b,-a).
void arc(int *a, int *b, int k) {
    if (k == 3) {
        accept();
        return;
    }
    for (int j = k; j < 3; j++) {
        int u = a[k], v = b[j];
        if (!add(1 + 2 * k, u, v) || !add(2 + 2 * k, v, -u))
            continue;
        swap(b[k], b[j]);
        arc(a, b, k + 1);
        swap(b[k], b[j]);
    }
}
// The six remaining sum coordinates are three sources and three targets
// of one-step rotations. Exhaust the three-element subsets of the six slots.
void arcs() {
    int vals[6], n = 0;
    for (int j = 0; j < nj; j++) {
        int d = js[j];
        for (int v : {d, -d}) {
            for (int i = 0; i < P[H + v]; i++)
                vals[n++] = v;
            if (!d)
                break;
        }
    }
    assert(n == 6);
    N[3]++;
    int a[3], b[3];
    for (int i = 0; i < 4; i++)
        for (int j = i + 1; j < 5; j++)
            for (int k = j + 1; k < 6; k++) {
                int u = 0, v = 0;
                for (int l = 0; l < 6; l++) {
                    if (l == i || l == j || l == k)
                        a[u++] = vals[l];
                    else
                        b[v++] = vals[l];
                }
                bool ok = true;
                for (int h = 0; h < 3; h++) {
                    if (--Q[H - a[h]] < 0)
                        ok = false;
                    if (--Q[H + b[h]] < 0)
                        ok = false;
                }
                if (ok) {
                    N[4]++;
                    arc(a, b, 0);
                }
                for (int h = 0; h < 3; h++)
                    ++Q[H - a[h]], ++Q[H + b[h]];
            }
}
// r[d] is the number of copies of the radius in the 18 diagonal
// coordinates of the nine full orbits. Keep the other seven sites separate.
void fold(int j, int excess) {
    if (j == nj) {
        if (excess == 0)
            arcs();
        return;
    }
    int d = js[j];
    for (int k = J[d]; k >= max(0, J[d] - excess); k--) {
        r[d] = k;
        P[H + d] -= k;
        P[H - d] -= k;
        Q[H + d] -= k;
        Q[H - d] -= k;
        fold(j + 1, excess - J[d] + k);
        P[H + d] += k;
        P[H - d] += k;
        Q[H + d] += k;
        Q[H - d] += k;
    }
}
// Full orbits and adjacent pairs contribute equally to the two absolute
// diagonal counts. Only the singleton may create a discrepancy.
void check(Profile &h) {
    budget = h.budget;
    int nmax = 0, plus = -1, minus = -1;
    for (int i = 0; i < 28; i++)
        P[H + 2 * i - cx - cy] = h.u[i];
    for (int i = 0; i < 27; i++)
        Q[H + 2 * i - 26 - cx + cy] = h.v[i];
    nj = 0;
    for (int d = (cx + cy) % 2; d <= 54; d += 2) {
        int a = P[H + d], b = P[H - d], c = Q[H + d], e = Q[H - d];
        if (!a && !b && !c && !e)
            continue;
        int z = d ? a + b - c - e : a - c;
        if (z > 1 || z < -1)
            return;
        if (z > 0) {
            if (plus >= 0)
                return;
            plus = d;
        }
        if (z < 0) {
            if (minus >= 0)
                return;
            minus = d;
        }
        js[nj++] = d;
        J[d] = d ? min({a, b, c, e}) : min(a, c) / 2;
        nmax += J[d];
    }
    if (nmax < 18)
        return;
    N[0]++;
    for (int j = 0; j < nj; j++) {
        int u = js[j];
        if (plus >= 0 && plus != u)
            continue;
        int v = minus >= 0 ? minus : u;
        for (int a : {u, -u})
            for (int b : {v, -v}) {
                if (!P[H + a] || !Q[H + b] || !add(0, a, b))
                    continue;
                N[1]++;
                P[H + a]--;
                Q[H + b]--;
                int total = 0;
                for (int z = 0; z < nj; z++) {
                    int d = js[z];
                    J[d] = min({P[H + d], P[H - d], Q[H + d], Q[H - d]}) / (d ? 1 : 2);
                    total += J[d];
                }
                if (total >= 18) {
                    N[2]++;
                    fold(0, total - 18);
                }
                P[H + a]++;
                Q[H + b]++;
            }
    }
}
int main() {
    vector<Profile> rows;
    Profile h;
    while (cin >> h.budget) {
        for (auto &v : h.u)
            cin >> v;
        for (auto &v : h.v)
            cin >> v;
        assert(cin && h.budget >= 0 && h.budget <= 762);
        for (int v : h.u)
            assert(v >= 0 && v <= 2);
        for (int v : h.v)
            assert(v >= 0 && v <= 2);
        assert(accumulate(h.u, h.u + 28, 0) == 43 && accumulate(h.v, h.v + 27, 0) == 43);
        for (int i = 0; i < 2; i++) {
            for (int j = 0; j < 2; j++) {
                rows.push_back(h);
                reverse(h.u, h.u + 28);
            }
            reverse(h.v, h.v + 27);
        }
    }
    assert(rows.size() == 4 * 74047);
    for (int i = 0; i < 14; i++) {
        W[27 - i] = W[i];
        Pu[27 - i] = Pu[i];
        Qv[26 - i] = Qv[i];
    }
    for (int x = 0; x < 28; x++)
        for (int y = x % 2; y < 28; y += 2)
            assert(W[x] + W[y] + Pu[(x + y) / 2] + Qv[13 + (x - y) / 2] >= 694);
    for (cx = 0; cx < 14; cx++)
        for (cy = cx; cy < 28 - cx; cy++) {
            fill(N, N + 9, 0LL);
            fill(P, P + 121, 0);
            fill(Q, Q + 121, 0);
            for (auto &x : rows)
                check(x);
            if (N[0])
                cout << cx << " " << cy;
            if (N[0]) {
                for (auto v : N)
                    cout << " " << v;
                cout << endl;
            }
        }
}
// Place a whole orbit, using a representative in the half-open first
// quadrant. An unmet radius must occur in some orbit of every completion.
void dfs(int *t, int *cap, int n) {
    N[8]++;
    if (n == 43) {
        cerr << "YES\n";
        for (auto z : s)
            cerr << z.x << " " << z.y << "\n";
        exit(42);
    }
    int d = 0;
    while (d <= 54 && t[d] == 0)
        d++;
    assert(d <= 54);
    int m = min({cx, cy, 27 - cx, 27 - cy});
    for (int x = 1; x <= m; x++)
        for (int y = 0; y <= m; y++) {
            int p = x + y, q = x - y, v = abs(q);
            if (p != d && v != d)
                continue;
            if ((p + cx + cy) % 2)
                continue;
            t[p]--;
            t[v]--;
            cap[x]--;
            cap[y]--;
            if (t[p] >= 0 && t[v] >= 0 && cap[x] >= 0 && cap[y] >= 0 && add(n, p, q) &&
                add(n + 1, q, -p) && add(n + 2, -p, -q) && add(n + 3, -q, p))
                dfs(t, cap, n + 4);
            t[p]++;
            t[v]++;
            cap[x]++;
            cap[y]++;
        }
}
void solve(int *cap) {
    int t[64] = {};
    for (int h = 0; h < nj; h++)
        t[js[h]] = r[js[h]];
    assert(accumulate(t, t + 64, 0) == 18);
    dfs(t, cap, 7);
}
