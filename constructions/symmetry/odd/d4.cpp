// All D4-invariant one-colour no-three-in-line sets, odd sides up to N.
#include <algorithm>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <numeric>
#include <set>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Keep assertions enabled
#endif
using namespace std;
using P = pair<int, int>;
using U = uint64_t;
using Mask = bitset<256>;
constexpr int M = 30;
int id[2 * M + 1][2 * M + 1], weight[256], path[128];
P rep[256];
Mask later[256], ban[256][256];
U cnt[M + 1][2 * (2 * M + 1) + 1][3];
vector<int> witness[M + 1][2];

set<P> orbit(int a, int b) {
    set<P> points;
    for (int x : {-a, a})
        for (int y : {-b, b}) {
            points.emplace(x, y);
            points.emplace(y, x);
        }
    return points;
}

void visit(Mask pool, int depth, int size, int special) {
    int r = depth ? rep[path[depth - 1]].first : 0;
    assert(size <= 2 * (2 * r + 1) && special <= 2);
    U &count = cnt[r][size][special];
    assert(count < numeric_limits<U>::max());
    ++count;
    for (int kind = 0; kind < 2; ++kind) {
        if (kind && (special || size == 1))
            break;
        auto &v = witness[r][kind];
        if (v.empty() || size > v[0]) {
            v = {size};
            v.insert(v.end(), path, path + depth);
        }
    }
    // A next index must be greater than every index already chosen.
    // Filter conflicts with i and with each pair ending at i.
    for (int i = pool._Find_first(); i < 256; i = pool._Find_next(i)) {
        Mask next = pool & later[i];
        for (int k = 0; k < depth; ++k)
            next &= ~ban[path[k]][i];
        path[depth] = i;
        visit(next, depth + 1, size + weight[i], special + (weight[i] == 4));
    }
}

void solve(int m, int colour) {
    for (auto &row : id)
        fill(row, row + 2 * M + 1, -1);
    int n = 0;
    Mask pool;
    for (int a = 0; a <= m; ++a)
        for (int b = 0; b <= a; ++b) {
            if ((a + b) % 2 != colour)
                continue;
            assert(n < 256);
            rep[n] = {a, b};
            auto points = orbit(a, b);
            weight[n] = points.size();
            for (auto [x, y] : points)
                id[x + M][y + M] = n;
            pool.set(n++);
        }
    for (int i = 0; i < n; ++i) {
        auto [x, y] = rep[i];
        later[i].reset();
        for (int j = i + 1; j < n; ++j) {
            Mask &bad = ban[i][j];
            bad.reset();
            // A common symmetry may take the first point to rep[i].
            // Try all images of the second, then walk both primitive rays.
            for (auto [u, v] : orbit(rep[j].first, rep[j].second)) {
                int g = gcd(u - x, v - y);
                int dx = (u - x) / g, dy = (v - y) / g;
                for (int s : {-1, 1}) {
                    int a = x + s * dx, b = y + s * dy;
                    for (; abs(a) <= m && abs(b) <= m; a += s * dx, b += s * dy) {
                        if (a == u && b == v)
                            continue;
                        int k = id[a + M][b + M];
                        if (k >= 0)
                            bad.set(k);
                    }
                }
            }
            if (!bad[i] && !bad[j])
                later[i].set(j);
        }
    }
    for (int r = 0; r <= m; ++r) {
        for (auto &v : witness[r])
            v.clear();
        for (auto &row : cnt[r])
            fill(row, row + 3, 0);
    }
    visit(pool, 0, 0, 0);

    // Every union first fits on the square of radius r stored above.
    // Prefix sums recover all smaller boards from one traversal.
    vector<int> best[2];
    for (int r = 0; r <= m; ++r) {
        int side = 2 * r + 1;
        for (int kind = 0; kind < 2; ++kind) {
            auto &v = witness[r][kind], &record = best[kind];
            if (!r || (!v.empty() && v[0] > record[0]))
                record = v;
            cout << (kind ? "F " : "W ") << side << " " << colour << " " << record[0];
            for (size_t j = 1; j < record.size(); ++j) {
                auto [x, y] = rep[record[j]];
                cout << " " << x << " " << y;
            }
            cout << "\n";
        }
        for (int t = 0; t <= 2 * side; ++t)
            for (int b = 0; b <= 2; ++b) {
                U &v = cnt[r][t][b];
                if (r) {
                    U prev = cnt[r - 1][t][b];
                    assert(prev <= numeric_limits<U>::max() - v);
                    v += prev;
                }
                if (v)
                    cout << "C " << side << " " << colour << " " << t << " " << b << " " << v
                         << "\n";
            }
    }
    cout.flush();
}

int main() {
    int N;
    cin >> N;
    assert(cin && N >= 1 && N <= 2 * M + 1 && N % 2);
    for (int c : {0, 1})
        solve(N / 2, c);
}
