#include <bits/stdc++.h>
using namespace std;
using B = uint64_t;
struct Mask {
    B w[4];
    void add(int i) { w[i / 64] |= 1ull << (i % 64); }
    void operator|=(const Mask &b) {
        for (int j = 0; j < 4; j++)
            w[j] |= b.w[j];
    }
    void sub(const Mask &b) {
        for (int j = 0; j < 4; j++)
            w[j] &= ~b.w[j];
    }
    int card(const Mask &b) const {
        int n = 0;
        for (int j = 0; j < 4; j++)
            n += __builtin_popcountll(w[j] & b.w[j]);
        return n;
    }
};
Mask block[196][196], lines[56], unit[196], cheap[729];
int X[196], Y[196], pr[196], N, li[196][4], placed[21], L[56], toll[56];
B calls, hits;
int cur;
bool ok(int i, int j, int k) {
    int a = X[i] * Y[j] - Y[i] * X[j], b = X[j] * Y[k] - Y[j] * X[k],
        c = X[k] * Y[i] - Y[k] * X[i];
    return !(a + b + c == 0 || a + b - c == 0 || a - b + c == 0 || a - b - c == 0);
}
void dfs(Mask avail, int depth, int budget) {
    calls++;
    if (depth == 21) {
        hits++;
        cout << cur;
        for (int j = 0; j < depth; j++)
            cout << " " << placed[j];
        cout << '\n' << flush;
        return;
    }
    int best = 1e6, k = -1, remain = budget;
    for (int h = 0; h < 56; h++)
        if (L[h]) {
            int c = avail.card(lines[h]);
            int diff = c - L[h];
            if (diff < 0) {
                if (h < 28)
                    return;
                remain += diff * toll[h];
                if (remain < 0)
                    return;
            }
            if (h < 28 || toll[h] > budget) {
                int score = 2 * diff + (L[h] == 1);
                if (score < best) {
                    best = score;
                    k = h;
                }
            }
        }
    assert(k != -1);
    int left = avail.card(lines[k]);
    for (int j = 0; j < 4; j++)
        for (B m = lines[k].w[j] & avail.w[j]; m; m &= m - 1) {
            if (left-- < L[k])
                return;
            int i = 64 * j + __builtin_ctzll(m);
            avail.w[j] ^= 1ull << (i % 64);
            if (pr[i] > remain)
                continue;
            Mask gone = unit[i];
            for (int l = 0; l < depth; l++)
                gone |= block[i][placed[l]];
            for (int h : li[i])
                if (--L[h] == 0)
                    gone |= lines[h];
            placed[depth] = i;
            Mask v = avail;
            gone |= cheap[remain - pr[i]];
            v.sub(gone);
            dfs(v, depth + 1, budget - pr[i]);
            for (int h : li[i])
                L[h]++;
        }
}
int main(int argc, char **argv) {
    for (int i = 0; i < 42; i++)
        cin >> toll[i];
    copy(toll + 28, toll + 42, toll + 42);
    for (int x = 0; x < 14; x++)
        for (int y = x % 2; y < 28; y += 2) {
            int i = N++;
            X[i] = 2 * x - 27;
            Y[i] = 2 * y - 27;
            unit[i].add(i);
            li[i][0] = min(x + y, 54 - x - y) / 2;
            li[i][1] = 27 - abs(x - y) / 2;
            li[i][2] = 28 + x;
            li[i][3] = 42 + min(y, 27 - y);
            pr[i] = -694;
            for (int h : li[i]) {
                lines[h].add(i);
                pr[i] += toll[h];
            }
            assert(pr[i] >= 0);
            for (int b = 0; b <= 728; b++)
                if (pr[i] > b)
                    cheap[b].add(i);
        }
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++) {
            if (X[i] * Y[j] == X[j] * Y[i])
                unit[i].add(j);
            for (int k = 0; k < N; k++)
                if (!ok(i, j, k))
                    block[i][j].add(k);
        }
    int b;
    while (cin >> b) {
        cur++;
        for (int j = 0; j < 28; j++)
            cin >> L[j];
        if (argc > 1 && cur < atoi(argv[1]))
            continue;
        if (argc > 2 && cur > atoi(argv[2]))
            break;
        for (int j = 28; j < 56; j++)
            L[j] = 2;
        Mask avail = {};
        for (int i = 0; i < N; i++)
            if (pr[i] <= b && L[li[i][0]] && L[li[i][1]])
                avail.add(i);
        B start = calls;
        double tim = clock();
        dfs(avail, 0, b);
        cerr << cur << " " << b << " " << (calls - start) << " " << calls << " " << hits
             << " " << (clock() - tim) / CLOCKS_PER_SEC << endl;
    }
}
