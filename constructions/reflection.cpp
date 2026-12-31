// All indices are zero based. Input from replay.py. Standard C++17.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#ifdef NDEBUG
#error Run with assertions enabled.
#endif
using namespace std;
constexpr int MAXPOINTS = 224, NL = 69;
using Mask = bitset<MAXPOINTS>;
struct Site {
    int u, v, cost; // doubled sum and difference coordinates
    array<int, 4> levels;
};
Site site[MAXPOINTS];
int n, fixedID[28], toll[28], need[NL], path[25];
Mask lineSet[NL], block[MAXPOINTS][MAXPOINTS];
uint64_t nodes;

// The representative (u,v) also places (u,-v). A reflected triple
// with three different representatives gives one of these sign choices.
bool forbidden(const Site &i, const Site &j, const Site &k) {
    int a = abs(i.v * (j.u - k.u));
    int b = abs(j.v * (k.u - i.u));
    int c = abs(k.v * (i.u - j.u));
    return 2 * max({a, b, c}) == a + b + c;
}

bool search(Mask available, int depth, int budget, int left) {
    ++nodes;
    if (!left)
        return true;
    int best = 10000, level = -1, slack = budget;
    for (int h = 0; h < NL; ++h)
        if (need[h]) {
            int count = int((available & lineSet[h]).count());
            int diff = count - need[h];
            if (diff < 0) {
                if (h < 41)
                    return false;
                slack += diff * toll[h - 41];
                if (slack < 0)
                    return false;
            }
            // Diagonal counts are exact. A vacancy more expensive than
            // the entire budget forces all remaining slots on that axis.
            if (h < 41 || toll[h - 41] > budget) {
                int score = 2 * diff + (need[h] == 1);
                if (score < best) {
                    best = score;
                    level = h;
                }
            }
        }
    assert(level >= 0);
    Mask options = available & lineSet[level];
    for (int i = 0; i < n; ++i)
        if (options[i]) {
            // Partition by the first chosen representative on this level.
            available.reset(i);
            if (site[i].cost > budget)
                continue;
            Mask next = available;
            for (int j = 0; j < depth; ++j)
                next &= ~block[i][path[j]];
            for (int h : site[i].levels) {
                assert(need[h] > 0);
                if (--need[h] == 0)
                    next &= ~lineSet[h];
            }
            path[depth] = i;
            if (search(next, depth + 1, budget - site[i].cost, left - 1))
                return true;
            for (int h : site[i].levels)
                ++need[h];
        }
    return false;
}

int main() {
    int parity, cases;
    cin >> parity >> cases;
    assert(parity == 0 || parity == 1);
    for (int &x : toll)
        cin >> x;
    int base = 28 - parity;
    for (int x = 0; x < 28; ++x)
        for (int y = x + parity; y < 28; y += 2) {
            int i = n++;
            assert(i < MAXPOINTS);
            auto &s = site[i];
            s.u = x + y;
            s.v = y - x;
            if (x == y) {
                fixedID[x] = i;
                continue;
            }
            cin >> s.cost;
            assert(s.cost >= 0);
            s.levels = {s.u / 2, base + (s.v - 1) / 2, 41 + x, 41 + y};
            for (int h : s.levels)
                lineSet[h].set(i);
        }
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < i; ++j)
            for (int k = 0; k < j; ++k)
                if (forbidden(site[i], site[j], site[k])) {
                    block[i][j].set(k);
                    block[j][i].set(k);
                    block[j][k].set(i);
                    block[k][j].set(i);
                    block[i][k].set(j);
                    block[k][i].set(j);
                }
    for (int c = 0; c < cases; ++c) {
        int fixed, b;
        cin >> fixed >> b;
        assert(fixed >= 0 && fixed <= 2 && b >= 0);
        for (int h = 41; h < NL; h++)
            need[h] = 2;
        for (int j = 0; j < fixed; ++j) {
            int x;
            cin >> x;
            assert(!parity && 0 <= x && x < 28);
            path[j] = fixedID[x];
            --need[41 + x];
        }
        int pairs = 0, check = 0;
        for (int h = 0; h < 41; ++h) {
            cin >> need[h];
            if (h < base)
                pairs += need[h];
            else
                check += need[h];
        }
        assert(cin && pairs == check && (pairs == 21 || pairs == 22));
        Mask available;
        for (int i = 0; i < n; i++)
            if (site[i].v && site[i].cost <= b && need[site[i].levels[0]] &&
                need[site[i].levels[1]])
                available.set(i);
        if (search(available, fixed, b, pairs)) {
            cout << "Survivor " << c;
            for (int j = 0; j < fixed + pairs; ++j)
                cout << " (" << site[path[j]].u << "," << site[path[j]].v << ")";
            cout << endl;
            return 1;
        }
    }
    cout << cases << " profiles, " << nodes << " nodes, zero survivors" << endl;
}
