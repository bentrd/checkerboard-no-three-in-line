#include <algorithm>
#include <bitset>
#include <cassert>
#include <iostream>

#ifdef NDEBUG
#error Enable assertions to run the census.
#endif

using namespace std;
constexpr int n = 28, goal = 35, bound = (n*n + 2)/3;
using Mask = bitset<bound>;
Mask lines[2*n], blocked[bound][bound];
int a[bound], b[bound], capacity[2*n], chosen[goal];
int levels, sites, residue;
long long visits, solutions;

void visit(Mask available, int d) {
    ++visits;
    if (d == goal) {
        ++solutions;
        cout << "set " << residue;
        for (int i : chosen) cout << " " << a[i] << " " << b[i];
        cout << "\n";
        return;
    }
    int total = 0, used[2*n] = {}, score = 1000, level = -1;
    for (int h = 0; h < levels; ++h) {
        if (capacity[h] == 0) continue;
        int m = int((available & lines[h]).count());
        used[h] = min(m, capacity[h]);
        total += used[h];
        if (used[h] && 2*m - 3*used[h] < score) {
            level = h;
            score = 2*m - 3*used[h];
        }
    }
    const int left = goal - d;
    if (total < left) return;
    assert(level >= 0);
    // All the other levels together can contribute at most 'other' sites.
    const int other = total - used[level];
    Mask options = available & lines[level];
    const int required = max(1, left - other);
    int ways = int(options.count()) - required + 1;
    for (int i = options._Find_first(); ways > 0; i = options._Find_next(i), --ways) {
        assert(i < sites && capacity[level] > 0);
        // Here i is the first site taken from this level among current options.
        available.reset(i);
        chosen[d] = i;
        Mask remove;
        for (int j = 0; j < d; ++j) remove |= blocked[i][chosen[j]];
        if (--capacity[level] == 0) remove |= lines[level];
        visit(available & ~remove, d+1);
        ++capacity[level];
    }
    if (other >= left) visit(available & ~lines[level], d);
}

int main() {
    for (residue = 0; residue <= 1; ++residue) {
        sites = levels = 0;
        visits = solutions = 0;
        Mask available;
        for (int r = 1-n; r < n; ++r) {
            if ((r-residue)%3) continue;
            lines[levels].reset();
            for (int x = 0; x < n; ++x) if (0 <= x+r && x+r < n) {
                assert(sites < bound);
                a[sites] = x;
                b[sites] = x+r;
                available.set(sites);
                lines[levels].set(sites);
                ++sites;
            }
            capacity[levels++] = 2;
        }
        for (int i = 0; i < sites; ++i) for (int j = 0; j < i; ++j) {
            Mask line;
            for (int k = 0; k < sites; ++k)
                if ((a[k]-a[i])*(b[j]-b[i]) == (b[k]-b[i])*(a[j]-a[i]))
                    line.set(k);
            blocked[i][j] = blocked[j][i] = line;
        }
        visit(available, 0);
        cout << "total " << residue << " " << sites << " " << levels << " "
             << solutions << " " << visits << endl;
    }
}
