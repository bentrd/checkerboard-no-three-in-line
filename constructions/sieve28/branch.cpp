#include <bits/stdc++.h>
using namespace std;
constexpr int N = 392;
using Mask = bitset<N>;
using B = long long;
int X[N], Y[N], h[N][4], d[111], chosen[43], rootDepth = 3;
Mask block[N][N], line[111];
B nodes, rays, subs, prefix;
int proc = 0, np = 1;
struct Prices {
    B p[111], cost[N], levels[N];
    int m;
    Mask gone[N + 1];
    B load(const Mask &av) {
        B b = 0;
        for (int i = 0; i < 111; i++) {
            cin >> p[i];
            assert(cin && p[i] >= -10000000000LL && p[i] <= 10000000000LL && (i < 55 || p[i] >= 0));
            b += p[i] * d[i];
        }
        m = 0;
        for (int i = av._Find_first(); i < N; i = av._Find_next(i)) {
            cost[i] = 0;
            for (int a : h[i])
                cost[i] += p[a];
            assert(cost[i] >= 0);
            levels[m++] = cost[i];
        }
        sort(levels, levels + m);
        m = unique(levels, levels + m) - levels;
        for (int i = 0; i <= m; i++)
            gone[i].reset();
        for (int i = av._Find_first(); i < N; i = av._Find_next(i)) {
            int j = lower_bound(levels, levels + m, cost[i]) - levels;
            gone[j].set(i);
        }
        for (int j = m - 1; j >= 0; j--)
            gone[j] |= gone[j + 1];
        return b;
    }
    const Mask &expensive(B b) const { return gone[upper_bound(levels, levels + m, b) - levels]; }
} fees[6];
#ifdef VECTORIZED
#include <immintrin.h>
__m512i inc[2][N], axis[8];
void initvec() {
    for (int i = 0; i < N; i++)
        for (int a : h[i])
            if (a < 55)
                ((unsigned char *)&inc[0][i])[a] = 1;
            else
                ((unsigned char *)&inc[1][i])[a - 55] = 1;
}
const auto zero = _mm512_setzero_si512();
const auto inf = _mm512_set1_epi8(127);
const auto one = _mm512_set1_epi8(1);
int smallest(__m512i t) {
    auto a = _mm256_min_epu8(_mm512_castsi512_si256(t), _mm512_extracti64x4_epi64(t, 1));
    auto b = _mm_min_epu8(_mm256_castsi256_si128(a), _mm256_extracti128_si256(a, 1));
    b = _mm_min_epu8(b, _mm_srli_epi16(b, 8));
    return _mm_extract_epi16(_mm_minpos_epu16(b), 0);
}
uint64_t bigger(B b) {
    uint64_t x = 0;
    auto m = _mm512_set1_epi64(b);
    for (int j = 0; j < 7; j++)
        x |= (uint64_t)_mm512_cmpgt_epi64_mask(axis[j], m) << (8 * j);
    return x;
}
void fast(Mask av, int dep, B budget, __m512i fd, __m512i fa, __m512i dd, __m512i da) {
    nodes++;
    if (dep == 43) {
        cout << "YES";
        for (int i : chosen)
            cout << " " << i;
        cout << endl;
        exit(42);
    }
    if (_mm512_cmplt_epu8_mask(fd, dd))
        return;
    auto &t = fees[rootDepth];
    B b = budget;
    auto room = _mm512_min_epu8(fa, da);
    auto unpaid = _mm512_sub_epi8(da, room);
    for (uint64_t u = _mm512_cmpgt_epu8_mask(unpaid, zero); u; u &= u - 1) {
        int j = __builtin_ctzll(u);
        b -= t.p[55 + j] * ((unsigned char *)&unpaid)[j];
        if (b < 0)
            return;
    }
    auto ra =
        _mm512_mask_mov_epi8(_mm512_maskz_subs_epu8(bigger(b / 2), room, one), bigger(b), room);
    auto score = [](__m512i f, __m512i r) {
        auto diff = _mm512_sub_epi8(f, r);
        return _mm512_mask_sub_epi8(
            inf, _mm512_cmpgt_epu8_mask(r, zero),
            _mm512_add_epi8(_mm512_add_epi8(diff, diff), _mm512_set1_epi8(2)), r);
    };
    auto sun = score(fd, dd), sky = score(fa, ra);
    int s = smallest(_mm512_min_epu8(sun, sky));
    assert(s < 127);
    auto val = _mm512_set1_epi8(s);
    uint64_t mask = _mm512_cmpeq_epu8_mask(sun, val);
    int k = mask ? __builtin_ctzll(mask) : 55 + __builtin_ctzll(_mm512_cmpeq_epu8_mask(sky, val));
    int ways = s / 2 + 1;
    Mask opts = av & line[k];
    for (int i = opts._Find_first(); i < N && ways > 0; i = opts._Find_next(i)) {
        ways--;
        av.reset(i);
        fd = _mm512_sub_epi8(fd, inc[0][i]);
        fa = _mm512_sub_epi8(fa, inc[1][i]);
        if (t.cost[i] > b)
            continue;
        Mask sub = t.expensive(b - t.cost[i]);
        for (int v : h[i]) {
            assert(d[v] > 0);
            if (--d[v] == 0)
                sub |= line[v];
        }
        for (int j = 0; j < dep; j++)
            sub |= block[i][chosen[j]];
        sub &= av;
        auto f = fd, g = fa;
        for (int j = sub._Find_first(); j < N; j = sub._Find_next(j)) {
            f = _mm512_sub_epi8(f, inc[0][j]);
            g = _mm512_sub_epi8(g, inc[1][j]);
        }
        chosen[dep] = i;
        fast(av ^ sub, dep + 1, budget - t.cost[i], f, g, _mm512_sub_epi8(dd, inc[0][i]),
             _mm512_sub_epi8(da, inc[1][i]));
        for (int v : h[i])
            d[v]++;
    }
}
void runfast(Mask av, int dep, B b) {
    auto f = zero, g = zero, j = zero, l = zero;
    for (int i = av._Find_first(); i < N; i = av._Find_next(i)) {
        f = _mm512_add_epi8(f, inc[0][i]);
        g = _mm512_add_epi8(g, inc[1][i]);
    }
    for (int i = 0; i < 55; i++)
        ((unsigned char *)&j)[i] = d[i];
    for (int i = 0; i < 56; i++)
        ((unsigned char *)&l)[i] = d[55 + i];
    for (int i = 0; i < 7; i++)
        axis[i] = _mm512_loadu_si512(fees[rootDepth].p + 55 + 8 * i);
    nodes--;
    fast(av, dep, b, f, g, j, l);
}

#endif
void dfs(Mask av, int dep, B budget) {
    if (dep <= rootDepth)
        prefix++;
    nodes++;
    if (dep == 43) {
        cout << "YES";
        for (int i : chosen)
            cout << " " << i;
        cout << endl;
        exit(42);
    }
    int k = -1, score = 10000, ways = -1;
    int c[111];
    for (int i = 0; i < 55; i++)
        if (d[i]) {
            c[i] = (av & line[i]).count();
            if (c[i] < d[i])
                return;
        }
    Prices &t = fees[min(dep, rootDepth)];
    B b = budget;
    if (dep <= rootDepth) {
        rays++;
        b = budget = t.load(av);
        if (b < 0)
            return;
        av &= ~t.expensive(b);
        if (dep == rootDepth) {
            subs++;
            // Count the common prefix in each partition, but explore the rest once.
            if (subs % np != proc)
                return;
#ifdef VECTORIZED
            runfast(av, dep, b);
            return;
#endif
        }
    }
    if (dep < rootDepth) {
        for (int i = 0; i < 55; i++)
            if (d[i]) {
                int s = int((av & line[i]).count()) - d[i];
                if (s < 0)
                    return;
                if (s < score)
                    score = s, k = i;
            }
        ways = score + 1;
    } else {
        if (dep == rootDepth) {
            for (int i = 0; i < 55; i++)
                if (d[i]) {
                    c[i] = (av & line[i]).count();
                    if (c[i] < d[i])
                        return;
                }
        }
        for (int i = 55; i < 111; i++)
            if (d[i] && t.p[i]) {
                c[i] = (av & line[i]).count();
                if (c[i] < d[i]) {
                    b -= (d[i] - c[i]) * t.p[i];
                    if (b < 0)
                        return;
                }
            }
        for (int i = 0; i < 111; i++)
            if (d[i]) {
                int r = d[i];
                if (i >= 55) {
                    if (t.p[i] == 0 || b >= t.p[i] * r)
                        continue;
                    r = min(r, c[i]) - b / t.p[i];
                    if (r <= 0)
                        continue;
                }
                int s = 2 * (c[i] - r) + (r == 1);
                if (s < score)
                    score = s, k = i, ways = c[i] + 1 - r;
            }
    }
    assert(k >= 0 && ways > 0);
    Mask opts = av & line[k];
    for (int i = opts._Find_first(); i < N && ways > 0; i = opts._Find_next(i)) {
        ways--;
        av.reset(i);
        if (t.cost[i] > b)
            continue;
        Mask sub = av;
        for (int v : h[i]) {
            assert(d[v] > 0);
            if (--d[v] == 0)
                sub &= ~line[v];
        }
        for (int j = 0; j < dep; j++)
            sub &= ~block[i][chosen[j]];
        if (dep >= rootDepth)
            sub &= ~t.expensive(b - t.cost[i]);
        chosen[dep] = i;
        dfs(sub, dep + 1, budget - t.cost[i]);
        for (int v : h[i])
            d[v]++;
    }
}
int main(int argc, char **argv) {
    assert(argc == 4);
    rootDepth = atoi(argv[1]);
    assert(rootDepth == 3 || rootDepth == 5);
    for (int i = 0; i < N; i++) {
        int x = X[i] = i / 14, y = Y[i] = i % 14 * 2 + (x & 1);
        h[i][0] = (x + y) / 2;
        h[i][1] = 41 + (x - y) / 2;
        h[i][2] = 55 + x;
        h[i][3] = 83 + y;
        for (int v : h[i])
            line[v].set(i);
    }
    for (int i = 0; i < N; i++)
        for (int j = 0; j < i; j++)
            for (int k = 0; k < N; k++)
                if ((X[k] - X[i]) * (Y[j] - Y[i]) == (Y[k] - Y[i]) * (X[j] - X[i]))
                    block[i][j].set(k), block[j][i].set(k);

#ifdef VECTORIZED
    initvec();
#endif
    proc = atoi(argv[2]);
    np = atoi(argv[3]);
    assert(0 <= proc && proc < np && np <= 128);
    int id;
    {
        cin >> id;
        assert(cin);
        Mask av;
        av.set();
        for (int i = 0; i < 111; i++) {
            d[i] = 2;
            if (i < 55) {
                cin >> d[i];
                assert(cin && d[i] >= 0 && d[i] <= 2);
            }
            if (!d[i])
                av &= ~line[i];
        }
        nodes = rays = subs = 0;
        dfs(av, 0, 0);
        string extra;
        assert(!(cin >> extra));
        cout << id << " " << rays << " " << subs << " " << nodes << " " << prefix << endl;
    }
}
