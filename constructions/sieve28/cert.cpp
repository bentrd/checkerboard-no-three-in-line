#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct Profile {
    int cost, level[28];
    array<long long, 207> value;
};
int main(int argc, char **argv) {
    int u, v;
    cin >> u >> v;
    vector<Profile> A(u), B(v);
    for (int m : {28, 27})
        for (auto &p : (m == 28 ? A : B)) {
            cin >> p.cost;
            for (int i = 0; i < m; i++)
                cin >> p.level[i];
            assert(cin);
        }
    ifstream f("cuts.txt");
    for (int t = 0; t < 207; t++) {
        long long price[111], r = 0;
        for (int j = 0; j < 111; j++) {
            f >> price[j];
            assert(f && price[j] >= -100000000 && price[j] <= 100000000);
            if (j >= 55) {
                assert(price[j] >= 0);
                r += 2 * price[j];
            }
        }
        for (int x = 0; x < 28; x++)
            for (int y = x % 2; y < 28; y += 2) {
                assert(price[(x + y) / 2] + price[41 + (x - y) / 2] + price[55 + x] +
                           price[83 + y] >=
                       0);
            }
        for (auto &p : A) {
            p.value[t] = r;
            for (int j = 0; j < 28; j++)
                p.value[t] += price[j] * p.level[j];
        }
        for (auto &p : B) {
            p.value[t] = 0;
            for (int j = 0; j < 27; j++)
                p.value[t] += price[28 + j] * p.level[j];
        }
    }
    string extra;
    assert(!(f >> extra));
    int total = 0, living = 0;
    vector<int> budget(763, 0);
    bool emit = argc == 2 && string(argv[1]) == "--emit";
    for (auto &a : A)
        for (auto &b : B) {
            int r = 762 - a.cost - b.cost;
            if (r < 0)
                break;
            total++;
            bool bad = false;
            for (int j = 0; j < 207; j++)
                if (a.value[j] + b.value[j] < 0) {
                    bad = true;
                    break;
                }
            if (bad)
                continue;
            living++;
            budget[r]++;
            if (emit) {
                cout << r;
                for (int i = 0; i < 28; i++)
                    cout << " " << a.level[i];
                for (int i = 0; i < 27; i++)
                    cout << " " << b.level[i];
                cout << "\n";
            }
        }
    assert(total == 336736 && living == 74047);
    cerr << total << " diagonal pairs before cuts, " << living << " remain.\n";
    for (int i = 0; i <= 762; i++)
        if (budget[i]) {
            cerr << "Minimum remaining budget " << i << " (attained by " << budget[i]
                 << " pairs)\n";
            break;
        }
}
