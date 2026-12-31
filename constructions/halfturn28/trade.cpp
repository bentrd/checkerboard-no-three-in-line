#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std;
using B = uint64_t;
struct alignas(64) Bits {
    union {
        B a[8];
        __m512i v;
    };
    void add(int i) { a[i >> 6] |= 1ull << (i % 64); }
    int count() const {
        auto f = _mm512_popcnt_epi64(v);
        return _mm512_reduce_add_epi64(f);
    }
    int pop() {
        for (int j = 0; j < 7; j++)
            if (a[j]) {
                int z = __builtin_ctzll(a[j]);
                a[j] &= a[j] - 1;
                return 64 * j + z;
            }
        return -1;
    }
};
int x[392], y[392], S[42], R[43], T[64];
B nodes[43], checks[43], hits[43];
Bits block[392][392], support[42], edge[42][42], newblock[392][42];
int fails[392], kmax;
bool on(int i, int j, int k) {
    return (x[i] - x[j]) * (y[i] - y[k]) == (x[i] - x[k]) * (y[i] - y[j]);
}
void insert(int k, Bits avail, int n, int need) {
    if (!need) {
        for (int i = 0; i < 42; i++)
            if (!binary_search(R, R + k, i))
                T[n++] = S[i];
        assert(n == 43);
        for (int i = 0; i < 43; i++)
            for (int j = 0; j < i; j++)
                for (int h = 0; h < j; h++)
                    assert(!on(T[i], T[j], T[h]));
        cout << "YES " << k;
        for (int i = 0; i < 43; i++)
            cout << " " << T[i];
        cout << endl;
        exit(0);
    }
    while (avail.count() >= need) {
        int i = avail.pop();
        Bits invalid = {};
        for (int j = 0; j < 42; j++)
            if (!binary_search(R, R + k, j))
                invalid.v |= block[i][S[j]].v;
        for (int j = 0; j < n; j++)
            invalid.v |= block[i][T[j]].v;
        T[n] = i;
        Bits a;
        a.v = avail.v & ~invalid.v;
        insert(k, a, n + 1, need - 1);
    }
}
// A candidate has a matching of forbidden pairs in the seed. Removing one
// vertex reduces its remaining conflict count if its partner still survives.
template <int k> inline void go(int lower, __m512i a, __m512i b, __m512i c, __m512i d) {
    const int next = k + 1;
    nodes[k] += 42 - lower;
    auto hit1 = a & ~(b | c | d);
    auto hit0 = ~(a | b | c | d);
    for (int j = lower; j < 42; j++) {
        __m512i lost = support[j].v;
        for (int i = 0; i < k; i++)
            lost &= ~edge[j][R[i]].v;
        Bits opts;
        opts.v = hit0 | (hit1 & lost);
        if (opts.count() > next) {
            R[k] = j;
            checks[k]++;
            insert(next, opts, 0, next + 1);
        }
        if constexpr (k < 9) {
            if (next < kmax) {
                R[k] = j;
                auto u = lost & ~a, w = u & ~b;
                go<next>(j + 1, a ^ lost, b ^ u, c ^ w, d ^ (w & ~c));
            }
        }
    }
}
int main(int argc, char **argv) {
    for (int i = 0; i < 392; i++) {
        x[i] = i / 14;
        y[i] = i % 14 * 2 + (x[i] & 1);
    }
    for (int i = 0; i < 392; i++)
        for (int j = 0; j < i; j++)
            for (int l = 0; l < 392; l++)
                if (l != i && l != j && on(i, j, l)) {
                    block[i][j].add(l);
                    block[j][i].add(l);
                }
    kmax = atoi(argv[1]);
    assert(kmax >= 1 && kmax <= 10);
    int n = 0;
    while (cin >> S[0]) {
        for (int j = 1; j < 42; j++)
            cin >> S[j];
        n++;
        double start = clock();
        for (int i = 0; i < 42; i++) {
            support[i] = Bits{};
            for (int j = 0; j < 42; j++)
                if (j != i) {
                    edge[i][j] = block[S[i]][S[j]];
                    support[i].v |= edge[i][j].v;
                }
        }
        Bits hit[4] = {};
        for (int p = 0; p < 512; p++) {
            int q = 15;
            if (p < 392 && !count(S, S + 42, p)) {
                q = 0;
                for (int i = 0; i < 42; i++)
                    for (int j = 0; j < i; j++)
                        if (on(p, S[i], S[j]))
                            q++;
                assert(q > 0);
                if (q > kmax)
                    q = 15;
            }
            for (int u = 0; u < 4; u++)
                if ((q >> u) & 1)
                    hit[u].add(p);
        }
        memset(checks, 0, sizeof checks);
        go<0>(0, hit[0].v, hit[1].v, hit[2].v, hit[3].v);
        cout << n << " checked";
        for (int k = 0; k < kmax; k++)
            cout << " " << checks[k];
        cout << " time " << (clock() - start) / CLOCKS_PER_SEC << endl;
    }
}
