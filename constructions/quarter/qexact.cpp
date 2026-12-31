// Exhaustive quarter-turn search. Coordinates are centered on the board.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <iostream>
using namespace std;
struct Pt {
    int x, y;
};
Pt rot(Pt a) { return {-a.y, a.x}; }
bool col(Pt a, Pt b, Pt c) { return (b.x - a.x) * (c.y - a.y) == (b.y - a.y) * (c.x - a.x); }
const int W = 4, MAX = W * 64;
struct Bit {
    uint64_t z[W];
    void add(int i) { z[i / 64] |= 1ull << (i % 64); }
    void join(const Bit &b) {
        for (int j = 0; j < W; j++)
            z[j] |= b.z[j];
    }
    void sub(const Bit &b) {
        for (int j = 0; j < W; j++)
            z[j] &= ~b.z[j];
    }
    int count(const Bit &b) const {
        int n = 0;
        for (int j = 0; j < W; j++)
            n += __builtin_popcountll(z[j] & b.z[j]);
        return n;
    }
};
int N, n, s, k, e, d, w[90], h[90], q, cols[4][MAX], cost[MAX], path[30];
uint64_t nodes, hits;
Pt P[MAX][4];
Bit adj[MAX][MAX], ban[MAX], lineSet[90], dbl[90], high[3001];
void dfs(Bit av, int dep, int B) {
    nodes++;
    if (dep == k) {
        hits++;
        cout << "solution";
        for (int j = 0; j < k; j++)
            for (Pt p : P[path[j]])
                cout << " " << p.x + s << "," << p.y + s;
        cout << endl;
        return;
    }
    int best = 10000, l = -1, b = B, free[90];
    for (int i = 0; i < q + s + 1; i++)
        if (h[i]) {
            int ct = free[i] = av.count(lineSet[i]);
            if (ct < h[i] && !(ct == 1 && h[i] == 2 && av.count(dbl[i]))) {
                if (i < q)
                    return;
                b -= w[i] * (h[i] - ct);
                if (b < 0)
                    return;
            }
        }
    for (int i = 0; i < q + s + 1; i++)
        if (h[i]) {
            int need = h[i];
            if (i >= q) {
                if (w[i] == 0)
                    continue;
                int ct = free[i] + (free[i] == 1 && h[i] == 2 && av.count(dbl[i]));
                need = min(h[i], ct) - b / w[i];
                if (need <= 0)
                    continue;
            }
            int score = 2 * free[i] - need;
            if (score < best) {
                best = score;
                l = i;
            }
        }
    assert(l >= 0);
    for (int j = 0; j < W; j++)
        for (uint64_t u = av.z[j] & lineSet[l].z[j]; u; u &= u - 1) {
            int i = j * 64 + __builtin_ctzll(u);
            av.z[j] ^= 1ull << (i % 64);
            if (cost[i] > b)
                continue;
            Bit gone = ban[i];
            gone.join(high[b - cost[i]]);
            for (int z = 0; z < dep; z++)
                gone.join(adj[i][path[z]]);
            for (int z = 0; z < 4; z++) {
                int a = cols[z][i];
                assert(h[a] > 0);
                if (--h[a] == 0)
                    gone.join(lineSet[a]);
                else
                    gone.join(dbl[a]);
            }
            path[dep] = i;
            Bit next = av;
            next.sub(gone);
            dfs(next, dep + 1, B - cost[i]);
            for (int z = 0; z < 4; z++)
                h[cols[z][i]]++;
        }
}
int main() {
    cin >> n >> e >> k >> d;
    s = n / 2;
    q = s + 1 - e;
    for (int i = 0; i <= s; i++)
        cin >> w[q + i];
    for (int i = 0; i < q; i++)
        cin >> w[i];
    for (int x = 1; x <= s; x++)
        for (int y = 0; y <= s; y++)
            if ((x + y) % 2 == e) {
                int i = N++;
                assert(N <= MAX);
                P[i][0] = {x, y};
                for (int j = 1; j < 4; j++)
                    P[i][j] = rot(P[i][j - 1]);
                cols[0][i] = (x + y) / 2;
                cols[1][i] = abs(x - y) / 2;
                cols[2][i] = q + x;
                cols[3][i] = q + y;
                cost[i] = -d;
                for (int j = 0; j < 4; j++) {
                    int a = cols[j][i];
                    cost[i] += w[a];
                    lineSet[a].add(i);
                    if ((j & 1) && a == cols[j - 1][i])
                        dbl[a].add(i);
                }
                assert(cost[i] >= 0);
                for (int b = 0; b < min(cost[i], 3001); b++)
                    high[b].add(i);
            }
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++) {
            Pt a = P[i][0], b = P[j][0];
            if (i == j) {
                ban[i].add(i);
                continue;
            }
            for (int l = 1; l < 4; l++)
                for (Pt c : P[j])
                    if (col(a, P[i][l], c)) {
                        ban[i].add(j);
                        ban[j].add(i);
                    }
            for (int z = 0; z < j && j < i; z++) {
                bool clash = false;
                for (Pt c : P[j])
                    for (Pt f : P[z])
                        clash |= col(a, c, f);
                if (clash) {
                    adj[i][j].add(z);
                    adj[j][i].add(z);
                    adj[j][z].add(i);
                    adj[z][j].add(i);
                    adj[i][z].add(j);
                    adj[z][i].add(j);
                }
            }
        }
    int B, count = 0;
    while (cin >> B) {
        assert(B >= 0 && B <= 3000);
        for (int j = 0; j < q; j++)
            cin >> h[j];
        for (int j = 0; j <= s; j++)
            h[q + j] = j ? 2 : 1;
        Bit av = {};
        for (int i = 0; i < N; i++)
            if (cost[i] <= B)
                av.add(i);
        for (int j = 0; j < q; j++) {
            if (!h[j])
                av.sub(lineSet[j]);
            if (h[j] < 2)
                av.sub(dbl[j]);
        }
        dfs(av, 0, B);
        cerr << ++count << " " << B << " " << nodes << " " << hits << " "
             << double(clock()) / CLOCKS_PER_SEC << endl;
    }
}
