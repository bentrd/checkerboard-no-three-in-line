// Group checker. The ID file has one cluster per row with its size first.
// Requires the AVX-512 build. Read the original 74,047 rows on stdin.
#ifndef VECTORIZED
#error Build with -DVECTORIZED -march=native
#endif
#include <bits/stdc++.h>
#ifdef VECTORIZED
#include <immintrin.h>
#endif
#ifdef NDEBUG
#error Assertions must be enabled
#endif
using namespace std;

#ifdef NARROW
constexpr bool narrow = true; // Omit column x = 27. The 64 profiles come from rectangle/replay.py.
#else
constexpr bool narrow = false;
#endif

constexpr int N = 2800, W = 140, E = 14;

struct Row {
    int b, a[55], x = 0, y = 0, z = 0;
};
vector<Row> readset() {
    vector<Row> S;
    Row r;
    while (cin >> r.b) {
        r.x = r.y = 0;
        r.z = 0;
        for (int x = -27; x <= 27; x += 2)
            r.z += 4 * x * x;
        for (int j = 0; j < 55; j++) {
            int u = (j < 28 ? 2 * j - 27 : 2 * j - 82);
            cin >> r.a[j];
            assert(cin && 0 <= r.a[j] && r.a[j] <= 2);
            r.x -= u * r.a[j];
            r.y -= (j < 28 ? 1 : -1) * u * r.a[j];
            r.z -= 2 * u * u * r.a[j];
        }
        assert(accumulate(r.a, r.a + 28, 0) == 43 && accumulate(r.a + 28, r.a + 55, 0) == 43);
        assert(abs(r.x) <= W && abs(r.y) <= W && r.z >= 0 && r.z <= 2658 && r.z % 8 == 2);
        S.push_back(r);
    }
    return S;
}
constexpr int ncut = 207;

size_t root[2 * W + 1][E][N / 8];
struct Node {
    int child, par;
};
vector<Node> g[28];
int NN;
// Build the deficit DP, indexing coordinates in order 1,-1,3,-3,...,27,-27.
void build(int Z) {
    unordered_map<int, int> A, B;
    auto pack = [](int t, int x, int y, int z) {
        return t + (x + 400) * 16 + y * 16 * 800 + z * 16 * 800 * 16;
    };
    A[pack(0, 0, 0, 0)] = 0;
    NN = 1;
    for (int k = 0; k < 28; k++) {
        int u = (k % 2 == 0 ? 1 : -1) * (1 + 2 * (k / 2)), kx = (u + 27) / 2;
        B.clear();
        for (auto [id, v] : A) {
            int t = id % 16, x = (id / 16) % 800 - 400, y = (id / 16 / 800) % 16,
                z = id / 16 / 800 / 16;
            for (int l = 0; l <= 2; l++) {
                if (t + l > 13 || t + l + 2 * (27 - k) < 13 ||
                    z + l * u * u + (13 - t - l) * u * u > Z)
                    continue;
                auto [pos, in] =
                    B.emplace(pack(t + l, x + l * u, y + l * (kx % 2), z + l * u * u), NN);
                if (in)
                    NN++;
                g[kx].push_back({pos->second, 3 * v + l});
            }
        }
        swap(A, B);
    }

    for (auto [id, v] : A) {
        int t = id % 16, x = (id / 16) % 800 - 400, y = (id / 16 / 800) % 16,
            z = id / 16 / 800 / 16;
        if (t == 13 && abs(x) <= W)
            root[x + W][y][z / 8] = v;
    }
}

struct Vec {
    alignas(64) int a[16];
    Vec operator+(const Vec &v) const {
        Vec w;
        for (int j = 0; j < 16; j++)
            w.a[j] = a[j] + v.a[j];
        return w;
    }
    Vec operator-(const Vec &v) const {
        Vec w;
        for (int j = 0; j < 16; j++)
            w.a[j] = a[j] - v.a[j];
        return w;
    }
    bool operator<=(const Vec &v) const {
#ifdef VECTORIZED
        return _mm512_cmpgt_epi32_mask(_mm512_load_si512(a), _mm512_load_si512(v.a)) == 0;
#else
        for (int i = 0; i < 16; ++i)
            if (a[i] > v.a[i])
                return false;
        return true;
#endif
    }
};
struct Nat {
    int p[3];
};
struct Target {
    int a[111], mx, b0;
};
int lpos[28];
vector<Nat> pred;
Vec price[56];
struct Def {
    Vec val;
    unsigned long long dig;
};
vector<Def> side[2];
// Reverse every path to one target DP state, in parallel across all sixteen prices.
void walk(int k, int a, int s, const Vec &v, const Vec &budget, unsigned long long dig) {
    if (k < 0) {
        assert(a == 0);
        side[s].push_back({v, dig});
        return;
    }
    for (int j = 0; j < 3; j++) {
        if (narrow && s == 0 && lpos[k] == 27 && j != 2)
            continue;
        int u = pred[a].p[j];
        if (u < 0)
            continue;
        if (!j) {
            walk(k - 1, u, s, v, budget, dig);
            continue;
        }
        int i = lpos[k];
        Vec z = v + price[i + 28 * s];
        if (j == 2)
            z = z + price[i + 28 * s];
        if (z <= budget)
            walk(k - 1, u, s, z, budget, dig + ((unsigned long long)j << (2 * i)));
    }
}

using M = bitset<392>;
struct Item {
    int h[4], x, y;
};
alignas(64) M lines[128], block[392][392];
Item sites[392];
int extra[392][2];
static constexpr int MAX = 4096;
alignas(64) int siteprice[392][MAX];
alignas(64) int selected[16];
vector<int> costid[MAX];
M allowed[MAX][393];
int seed[43];
long long ncase = 0, spent = 0;
void geometry() {
    for (int i = 0; i < 392; i++) {
        int x = i / 14, y = 2 * (i % 14) + (x % 2);
        sites[i] = {{(x + y) / 2, 41 + (x - y) / 2, x + 55, y + 83}, x, y};
        extra[i][0] = 111 + (x % 3) * 3 + y % 3;
        extra[i][1] = 120 + (x % 4) * 2 + ((y % 4) / 2);
        for (int h : sites[i].h)
            lines[h].set(i);
        for (int h : extra[i])
            lines[h].set(i);
    }
    for (int i = 0; i < 392; i++)
        for (int j = 0; j < i; j++)
            for (int k = 0; k < 392; k++)
                if ((sites[i].x - sites[k].x) * (sites[j].y - sites[k].y) ==
                    (sites[i].y - sites[k].y) * (sites[j].x - sites[k].x))
                    block[i][j].set(k), block[j][i].set(k);
}
void init(vector<Target> &cuts) {
    for (int j = 0; j < cuts.size(); j++) {
        vector<pair<int, int>> q;
        for (int i = 0; i < 392; i++) {
            int c = 0;
            for (int a : sites[i].h)
                c += cuts[j].a[a];
            siteprice[i][j] = c;
            q.push_back({c, i});
            assert(c >= 0);
        }
        sort(q.begin(), q.end());
        int t = 0, prev = -1;
        for (auto [c, i] : q) {
            if (c != prev) {
                prev = c;
                costid[j].push_back(c);
                allowed[j][t + 1] = allowed[j][t];
                t++;
            }
            allowed[j][t].set(i);
        }
    }
}

#ifdef VECTORIZED
__m512i inc[2][392];
void initvec() {
    for (int i = 0; i < 392; i++) {
        ((uint8_t *)&inc[0][i])[55 + extra[i][0] - 111] = 1;
        ((uint8_t *)&inc[1][i])[56 + extra[i][1] - 120] = 1;
    }
    for (int i = 0; i < 392; i++)
        for (int a : sites[i].h)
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

#endif
Vec vals[392];
// Group the 392 costs of one price vector into at most 256 ordered buckets.
// B = 0 always has an exact mask. For B > 0 round the budget upwards.
// A budget above the last cost admits every site.
struct Lookup {
    M mp[256];
    int bound[256];
    int shift = 0;
    void setup(int h) {
        shift = 0;
        while ((costid[h].back() >> shift) > 255)
            shift++;
        auto &k = costid[h];
        int t = 0;
        for (int i = 0; i < 256; i++) {
            int upper = i ? (i << shift) + (1 << shift) - 1 : 0;
            while (t < k.size() && k[t] <= upper)
                t++;
            mp[i] = allowed[h][t];
            bound[i] = t ? k[t - 1] : 0;
        }
    }
    int bin(int b) {
        assert(b >= 0);
        return b ? min(255, max(1, b >> shift)) : 0;
    }
} L[MAX];

#ifdef VECTORIZED

struct alignas(64) Candidate {
    M s;
    __m512i p, q;
    int credit[MAX];
};
vector<Candidate> cloud;
bool quick(M av, int dep, __m512i f, __m512i g, __m512i p, __m512i q, Vec b, Vec thresh) {
    ++spent;
    if (dep == 43) {
        cerr << "YES ";
        for (int i : seed)
            cerr << i << " ";
        cerr << endl;
        return true;
    }

    if (_mm512_cmplt_epu8_mask(f, p) || _mm512_cmplt_epu8_mask(g, q))
        return false;
    // 2*(free - required) + 2 - required. Its integer half plus one
    // is the number of possibilities for the first selected site.
    auto score = [](__m512i m, __m512i n) {
        auto t = _mm512_sub_epi8(m, n);
        return _mm512_mask_sub_epi8(inf, _mm512_cmpgt_epu8_mask(n, zero),
                                    _mm512_add_epi8(_mm512_add_epi8(t, t), _mm512_set1_epi8(2)), n);
    };
    auto u = _mm512_mask_mov_epi8(inf, (1ull << 55) - 1, score(f, p));
    auto v = _mm512_mask_mov_epi8(inf, (1ull << 56) - 1, score(g, q));
    int s = smallest(_mm512_min_epu8(u, v));
    assert(s < 127);
    auto sm = _mm512_set1_epi8(s);
    uint64_t k = _mm512_cmpeq_epu8_mask(u, sm);
    int l = k ? __builtin_ctzll(k) : 55 + __builtin_ctzll(_mm512_cmpeq_epu8_mask(v, sm));
    auto cand = av & lines[l];
    int ways = s / 2 + 1;
    auto elim0 = _mm512_cmpeq_epu8_mask(p, one);
    auto elim1 = _mm512_cmpeq_epu8_mask(q, one);
    for (int i = cand._Find_first(); ways > 0; i = cand._Find_next(i), --ways) {
        assert(i < 392);
        av.reset(i);
        f = _mm512_sub_epi8(f, inc[0][i]);
        g = _mm512_sub_epi8(g, inc[1][i]);
        if (!(vals[i] <= b))
            continue;
        M sub;
        Vec nb = b - vals[i], nt = thresh;
        // A mask cannot lose sites until the remaining budget falls
        // below the largest cost it admits. Only then consult the table.
        unsigned changes =
            _mm512_cmpgt_epi32_mask(_mm512_load_si512(nt.a), _mm512_load_si512(nb.a));
        for (; changes; changes &= changes - 1) {
            int h = __builtin_ctz(changes);
            auto &z = L[selected[h]];
            int bin = z.bin(nb.a[h]);
            nt.a[h] = z.bound[bin];
            sub |= ~z.mp[bin];
        }
        for (int h : sites[i].h) {
            if (h < 55 ? ((elim0 >> h) & 1) : ((elim1 >> (h - 55)) & 1))
                sub |= lines[h];
        }
        if ((elim0 >> (55 + extra[i][0] - 111)) & 1)
            sub |= lines[extra[i][0]];
        if ((elim1 >> (56 + extra[i][1] - 120)) & 1)
            sub |= lines[extra[i][1]];
        for (int j = 0; j < dep; j++)
            sub |= block[i][seed[j]];
        sub &= av;
        auto ff = f, gg = g;
        for (int j = sub._Find_first(); j < 392; j = sub._Find_next(j)) {
            ff = _mm512_sub_epi8(ff, inc[0][j]);
            gg = _mm512_sub_epi8(gg, inc[1][j]);
        }
        seed[dep] = i;
        if (quick(av ^ sub, dep + 1, ff, gg, _mm512_sub_epi8(p, inc[0][i]),
                  _mm512_sub_epi8(q, inc[1][i]), nb, nt))
            return true;
    }
    return false;
}
#else
bool visit(M m, int d[], int dep, Vec b) {

    spent++;
    for (int i = 111; i < 128; i++)
        if (d[i] > (lines[i] & m).count())
            return false;
    int f = 5000, idx = -1;
    for (int i = 0; i < 111; i++)
        if (d[i]) {
            int a = int((lines[i] & m).count()) - d[i];
            if (a < 0)
                return false;
            if (2 * a - d[i] < f) {
                f = 2 * a - d[i];
                idx = i;
            }
        }
    if (idx < 0)
        return true;
    M q = lines[idx] & m;
    int k = q.count() - d[idx] + 1;
    for (int v = q._Find_first(); k > 0; k--, v = q._Find_next(v)) {
        m.reset(v);
        if (!(vals[v] <= b))
            continue;
        Vec nb = b - vals[v];
        M a = m;
        for (int i = 0; i < 16; i++)
            a &= L[selected[i]].mp[L[selected[i]].bin(nb.a[i])];
        for (int i : sites[v].h)
            if (--d[i] == 0)
                a &= ~lines[i];
        for (int h : extra[v])
            if (!--d[h])
                a &= ~lines[h];
        for (int u = 0; u < dep; u++)
            a &= ~block[v][seed[u]];
        seed[dep] = v;
        bool ok = visit(a, d, dep + 1, nb);
        for (int i : sites[v].h)
            ++d[i];
        for (int h : extra[v])
            d[h]++;
        if (ok)
            return true;
    }
    return false;
}
#endif
alignas(64) int pp[56][MAX], diag[MAX], mx[MAX];
int nr, pad;
vector<Target> raw;
// These additional prices may have either sign on the axes.
// They are used only after fixing all four sets of populations.
void bank() {
    ifstream f("allprices");
    f >> nr;
    assert(nr >= 16 && nr <= MAX);
    pad = (nr + 15) & ~15;
    raw.resize(nr);
    for (int j = 0; j < nr; j++) {
        auto &o = raw[j];
        for (int k = 0; k < 111; k++) {
            f >> o.a[k];
            assert(f && o.a[k] >= -2000000 && o.a[k] <= 2000000);
            if (k >= 55)
                pp[k - 55][j] = o.a[k];
        }
        o.b0 = 2 * accumulate(o.a + 55, o.a + 111, 0);
        for (int i = 0; i < 392; i++) {
            int c = 0;
            for (int k : sites[i].h)
                c += o.a[k];
            assert(c >= 0);
            mx[j] = max(mx[j], c);
        }
    }
}
void prepare(Row &r) {
    for (int j = 0; j < nr; j++)
        diag[j] = raw[j].b0 + inner_product(raw[j].a, raw[j].a + 55, r.a, 0);
}
vector<int> pool[2];
int *bill(int v, size_t i) { return pool[v].data() + i * pad; }
// Precompute two arrays for each split of the moment. The column array
// contains the full-slot budget less the column bill. The row array
// contains just the row bill. Their difference is the exact budget.
void expand(int v) {
    pool[v].resize(side[v].size() * pad);
    for (size_t i = 0; i < side[v].size(); i++) {
        auto z = side[v][i].dig;
        int *p = bill(v, i);
        if (!v)
            memcpy(p, diag, pad * 4);
        else
            memset(p, 0, pad * 4);
        for (; z; z &= z - 1) {
            int a = __builtin_ctzll(z);
            const int *c = pp[v * 28 + (a / 2)];
            int weight = (v ? 1 : -1) * (1 << (a & 1));
            for (int j = 0; j < pad; j++)
                p[j] += weight * c[j];
        }
    }
}

long long survivor = 0, applied = 0;
alignas(64) int credit[MAX];
M ground;
static inline const M &admitted(int j, int b) {
    auto &t = L[j];
    return t.mp[t.bin(b)];
}

// Entries 111..119 are (x,y) mod 3. Entries 120..127 are same-parity
// classes (x,y) mod 4, in lexicographic order.
bool residues(int *d) {
    int X[4] = {}, Y[4] = {}, x[3] = {}, y[3] = {}, a[3] = {}, b[3] = {}, P = 0, Q = 0;
    for (int i = 0; i < 28; i++) {
        X[i % 4] += d[i + 55];
        Y[i % 4] += d[i + 83];
        x[i % 3] += d[i + 55];
        y[i % 3] += d[i + 83];
        a[(2 * i) % 3] += d[i];
        if (i % 2)
            P += d[i];
        if (i < 27) {
            b[(2 * i + 1) % 3] += d[i + 28];
            if (!(i % 2))
                Q += d[i + 28];
        }
    }
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++) {
            int n = x[i] + y[j] + a[(i + j) % 3] + b[(3 + i - j) % 3] - 43;
            if (n < 0 || n % 3)
                return false;
            d[111 + 3 * i + j] = n / 3;
        }
    int O = X[1] + X[3], t = P + Q - O;
    if (t < 0 || t % 2)
        return false;
    t /= 2;
    int c = X[0] + Y[0] - t, e = X[1] + Y[1] + P - t - O;
    if (c % 2 || e % 2)
        return false;
    d[120] = c / 2;
    d[121] = X[0] - d[120];
    d[124] = Y[0] - d[120];
    d[125] = X[2] - d[124];
    d[122] = e / 2;
    d[123] = X[1] - d[122];
    d[126] = Y[1] - d[122];
    d[127] = X[3] - d[126];
    for (int j = 120; j < 128; j++)
        if (d[j] < 0)
            return false;
    return true;
}
bool evaluate(Row &r, const int *x, const int *y, uint64_t xt, uint64_t yt) {
#ifdef VECTORIZED
    for (int k = 0; k < pad; k += 16) {
        auto v = _mm512_sub_epi32(_mm512_loadu_si512(x + k), _mm512_loadu_si512(y + k));
        if (_mm512_movepi32_mask(v))
            return false;
        _mm512_store_si512(credit + k, v);
    }
#else
    for (int j = 0; j < nr; j++) {
        credit[j] = x[j] - y[j];
        if (credit[j] < 0)
            return false;
    }
#endif
    survivor++;
    M s = ground;
    int d[128];
    copy(r.a, r.a + 55, d);
    for (int k = 0; k < 56; k++) {
        d[55 + k] = 2 - ((k < 28 ? xt : yt) >> (2 * (k % 28)) & 3);
        if (!d[55 + k])
            s &= ~lines[55 + k];
    }
    if (!residues(d))
        return false;
    for (int i = 111; i < 128; i++)
        if (!d[i])
            s &= ~lines[i];
#ifdef VECTORIZED
    for (int k = 0; k < pad; k += 16) {
        auto v = _mm512_load_si512(credit + k);
        for (unsigned m = _mm512_cmplt_epi32_mask(v, _mm512_load_si512(mx + k)); m; m &= m - 1) {
            auto j = k + __builtin_ctz(m);
            s &= admitted(j, credit[j]);
        }
    }
#else
    for (int j = 0; j < nr; j++)
        if (credit[j] < mx[j])
            s &= admitted(j, credit[j]);
#endif
#ifdef VECTORIZED
    __m512i f = zero, g = zero, p = zero, q = zero;
    for (int i = s._Find_first(); i < 392; i = s._Find_next(i)) {
        f = _mm512_add_epi8(f, inc[0][i]);
        g = _mm512_add_epi8(g, inc[1][i]);
    }
    for (int i = 0; i < 55; i++)
        ((unsigned char *)&p)[i] = d[i];
    for (int i = 0; i < 56; i++)
        ((unsigned char *)&q)[i] = d[55 + i];
    for (int i = 0; i < 9; i++)
        ((uint8_t *)&p)[55 + i] = d[111 + i];
    for (int i = 0; i < 8; i++)
        ((uint8_t *)&q)[56 + i] = d[120 + i];
    if (_mm512_cmplt_epu8_mask(f, p) || _mm512_cmplt_epu8_mask(g, q))
        return false;
#else
    for (int i = 0; i < 128; i++)
        if ((s & lines[i]).count() < d[i])
            return false;
#endif
    applied++;

    Candidate m = {s, p, q};
    memcpy(m.credit, credit, 4 * nr);
    cloud.push_back(m);
    return false;
}
struct alignas(64) Case {
    M s;
    __m512i p, q, c;
};
Case cases[64];
uint64_t allow[392];

bool batchvisit(M av, int dep, __m512i f, __m512i g, __m512i c, __m512i d, __m512i paid,
                uint64_t U) {
    ++spent;

    assert(U);
    if (dep == 43) {
        cerr << "WITNESS!";
        for (auto i : seed)
            cerr << " " << i;
        cerr << endl;
        return true;
    }
    auto maxp = zero, maxq = zero, minp = inf, minq = inf, B = zero;
    auto lim0 = _mm512_add_epi8(f, c), lim1 = _mm512_add_epi8(g, d);
    M h;
    uint64_t active = 0;
    // Retain every member whose quotas and budgets still permit the prefix.
    // f and g count available sites, c and d count selected sites.
    for (uint64_t u = U; u; u &= u - 1) {

        auto &m = cases[__builtin_ctzll(u)];
        if (_mm512_cmplt_epu8_mask(m.p, c) || _mm512_cmplt_epu8_mask(m.q, d) ||
            _mm512_cmplt_epu8_mask(lim0, m.p) || _mm512_cmplt_epu8_mask(lim1, m.q) ||
            _mm512_cmpgt_epi32_mask(paid, m.c))
            continue;
        maxp = _mm512_max_epu8(maxp, m.p);
        maxq = _mm512_max_epu8(maxq, m.q);
        minp = _mm512_min_epu8(minp, m.p);
        minq = _mm512_min_epu8(minq, m.q);
        B = _mm512_max_epi32(B, m.c);
        h |= m.s;
        active |= u & -u;
    }
    if (!active)
        return false;
    auto p = _mm512_sub_epi8(maxp, c), q = _mm512_sub_epi8(maxq, d);
    auto p0 = _mm512_sub_epi8(minp, c), q0 = _mm512_sub_epi8(minq, d);
    Vec b, thresh;
    _mm512_store_si512(b.a, _mm512_sub_epi32(B, paid));
    for (int k = 0; k < 16; ++k) {
        auto &z = L[selected[k]];
        int t = z.bin(b.a[k]);
        h &= z.mp[t];
        thresh.a[k] = z.bound[t];
    }
    for (uint64_t u = _mm512_cmpeq_epu8_mask(p, zero) & _mm512_cmpgt_epu8_mask(f, zero); u;
         u &= u - 1) {
        int l = __builtin_ctzll(u);
        h &= ~lines[l < 55 ? l : l + 56];
    }
    for (uint64_t u = _mm512_cmpeq_epu8_mask(q, zero) & _mm512_cmpgt_epu8_mask(g, zero); u;
         u &= u - 1) {
        int l = __builtin_ctzll(u);
        h &= ~lines[l < 56 ? l + 55 : l + 64];
    }
    // The projected union and maximum budgets can leave superfluous sites.
    // Any site still usable by a surviving member remains in the mask.
    auto sub = av & ~h;
    for (int j = sub._Find_first(); j < 392; j = sub._Find_next(j)) {
        f = _mm512_sub_epi8(f, inc[0][j]);
        g = _mm512_sub_epi8(g, inc[1][j]);
    }
    av &= h;
    if (!(active & (active - 1))) {

        return quick(av, dep, f, g, p, q, b, thresh);
    }
    if (_mm512_cmplt_epu8_mask(f, p0) || _mm512_cmplt_epu8_mask(g, q0))
        return false;
    // The mask just shrank enough to invalidate at least one member.
    // Recompute the aggregate before branching.
    if (_mm512_cmplt_epu8_mask(f, p) || _mm512_cmplt_epu8_mask(g, q)) {

        return batchvisit(av, dep, f, g, c, d, paid, active);
    }
    auto score = [](__m512i m, __m512i n) {
        auto t = _mm512_sub_epi8(m, n);
        return _mm512_mask_sub_epi8(inf, _mm512_cmpgt_epu8_mask(n, zero),
                                    _mm512_add_epi8(_mm512_add_epi8(t, t), _mm512_set1_epi8(2)), n);
    };

    // Choose only an ordinary line with common remaining demand. All
    // alternatives share both axial profiles. A choice exists until depth 43.
    auto u = _mm512_mask_mov_epi8(inf, (1ull << 55) - 1, score(f, p0));
    auto v = _mm512_mask_mov_epi8(inf, (1ull << 56) - 1, score(g, q0));
    u = _mm512_mask_mov_epi8(u, _mm512_cmpneq_epu8_mask(p, p0), inf);
    v = _mm512_mask_mov_epi8(v, _mm512_cmpneq_epu8_mask(q, q0), inf);
    int s = smallest(_mm512_min_epu8(u, v));
    assert(s < 127);
    auto sm = _mm512_set1_epi8(s);
    uint64_t k = _mm512_cmpeq_epu8_mask(u, sm);
    int l = k ? __builtin_ctzll(k) : 55 + __builtin_ctzll(_mm512_cmpeq_epu8_mask(v, sm));
    auto cand = av & lines[l];
    int ways = s / 2 + 1;
    for (int i = cand._Find_first(); ways > 0; i = cand._Find_next(i), --ways) {
        assert(i < 392);
        av.reset(i);
        f = _mm512_sub_epi8(f, inc[0][i]);
        g = _mm512_sub_epi8(g, inc[1][i]);
        if (!(vals[i] <= b) || !(active & allow[i]))
            continue;
        M del;
        for (int j = 0; j < dep; j++)
            del |= block[i][seed[j]];
        del &= av;
        auto ff = f, gg = g;
        for (int j = del._Find_first(); j < 392; j = del._Find_next(j)) {
            ff = _mm512_sub_epi8(ff, inc[0][j]);
            gg = _mm512_sub_epi8(gg, inc[1][j]);
        }
        seed[dep] = i;
        if (batchvisit(av ^ del, dep + 1, ff, gg, _mm512_add_epi8(c, inc[0][i]),
                       _mm512_add_epi8(d, inc[1][i]),
                       _mm512_add_epi32(paid, _mm512_load_si512(vals[i].a)), active & allow[i]))
            return true;
    }
    return false;
}

bool visitGroup(const vector<int> &ids) {
    M s;
    __m512i p = zero, q = zero, p0 = inf, q0 = inf;
    fill(credit, credit + nr, 0);
    for (int id : ids) {
        auto &m = cloud[id];
        s |= m.s;
        p = _mm512_max_epu8(p, m.p);
        q = _mm512_max_epu8(q, m.q);
        p0 = _mm512_min_epu8(p0, m.p);
        q0 = _mm512_min_epu8(q0, m.q);
        for (int j = 0; j < nr; ++j)
            credit[j] = max(credit[j], m.credit[j]);
    }
    __m512i f = zero, g = zero;
    for (int i = s._Find_first(); i < 392; i = s._Find_next(i)) {
        f = _mm512_add_epi8(f, inc[0][i]);
        g = _mm512_add_epi8(g, inc[1][i]);
    }
    // Rank rows by the numbers of sites affordable at two smaller
    // budgets. This determines only the choice of prices for the tree.
    pair<int, int> scores[MAX];
    for (int j = 0; j < nr; j++) {
        int z = credit[j];
        int a = (s & admitted(j, z / 4)).count();
        int b = (s & admitted(j, z / 24)).count();
        scores[j] = {a * 3 + b, j};
    }
    partial_sort(scores, scores + 16, scores + nr);
    Vec b, thresh;
    for (int h = 0; h < 16; h++) {
        int j = selected[h] = scores[h].second;
        b.a[h] = credit[j];
        thresh.a[h] = L[j].bound[L[j].bin(credit[j])];
    }
    for (int i = s._Find_first(); i < 392; i = s._Find_next(i)) {
        for (int h = 0; h < 16; h++)
            vals[i].a[h] = siteprice[i][selected[h]];
    }
#ifdef VECTORIZED
    if (ids.size() == 1)
        return quick(s, 0, f, g, p, q, b, thresh);
    fill(allow, allow + 392, 0);
    int T = ids.size();
    assert(T <= 63);
    for (int k = 0; k < T; ++k) {
        auto &m = cloud[ids[k]];
        auto &o = cases[k];
        o.p = m.p;
        o.q = m.q;
        o.s = m.s;
        for (int i = m.s._Find_first(); i < 392; i = m.s._Find_next(i))
            allow[i] |= 1ull << k;
        Vec temp;
        for (int l = 0; l < 16; ++l)
            temp.a[l] = m.credit[selected[l]];
        o.c = _mm512_load_si512(temp.a);
    }
    return batchvisit(s, 0, f, g, zero, zero, zero, (1ull << T) - 1);
#else
    return visit(s, d, 0, b);
#endif
}
#ifndef FIXED_MARGINS
int main(int argc, char **argv) {
    assert(argc == 2);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    vector<Row> S = readset();
    assert(S.size() == (narrow ? 64 : 74047));
    build(2658);
    pred.resize(NN, {{-1, -1, -1}});
    for (int k = 0; k < 28; k++) {
        int u = (k % 2 == 0 ? 1 : -1) * (1 + 2 * (k / 2)), kx = (u + 27) / 2;
        lpos[k] = kx;
        for (auto &[d, p] : g[kx]) {
            assert(pred[d].p[p % 3] == -1);
            pred[d].p[p % 3] = p / 3;
        }
    }
    ifstream f("cuts.txt");
    assert(f.good());
    int nc = ncut * 4;
    vector<Target> cuts(nc);
    for (int i = 0; i < ncut; i++) {
        auto &v = cuts[i].a;
        for (int j = 0; j < 111; j++) {
            f >> v[j];
            assert(f && -2000000 <= v[j] && v[j] <= 2000000 && (j < 55 || v[j] >= 0));
        }
        for (int t = 1; t <= 3; t++) {
            auto &b = cuts[i + ncut * t].a;
            for (int j = 0; j < 28; j++) {
                b[j] = (t & 2) ? v[27 - j] : v[j];
                if (j < 27)
                    b[28 + j] = (t & 1) ? v[54 - j] : v[28 + j];
                int u = (t & 2) ? 27 - j : j;
                b[55 + j] = (t == 3) ? v[55 + u] : v[83 + u];
                b[83 + j] = (t == 3) ? v[83 + u] : v[55 + u];
            }
        }
    }
    for (auto &o : cuts) {
        o.mx = max(1, *max_element(o.a + 55, o.a + 111));
        o.b0 = 2 * accumulate(o.a + 55, o.a + 111, 0);
    }
    geometry();
    for (auto &o : cuts)
        for (auto &site : sites) {
            int cost = 0;
            for (int k : site.h)
                cost += o.a[k];
            assert(cost >= 0);
        }
    bank();
    init(raw);
    for (int i = 0; i < nr; i++)
        L[i].setup(i);
#ifdef VECTORIZED
    initvec();
#endif
    ifstream ids(argv[1]);
    assert(ids.good());
    int id;
    set<int> checked;

    // Independent reversals of U and V are board symmetries preserving this color.
    // Normalize both centered first moments to be nonnegative.
    for (auto &r : S) {
        int a = -(r.x + r.y) / 2, b = -(r.x - r.y) / 2;
        if (a < 0)
            reverse(r.a, r.a + 28);
        if (b < 0)
            reverse(r.a + 28, r.a + 55);
        r.x = -abs(a) - abs(b);
        r.y = abs(b) - abs(a);
    }
    alignas(64) static int D[128][MAX];

    int K;
    while (ids >> K) {
        assert(K >= 1 && K <= 63);
        vector<int> group(K);
        for (int &w : group) {
            ids >> w;
            assert(ids && w >= 0 && w < S.size() && checked.insert(w).second);
        }
        id = group[0];
        Row &r = S[id];
        for (int w : group)
            assert(S[w].x == r.x && S[w].y == r.y && S[w].z == r.z);

        long long shared = 0, matched = 0;
        spent = ncase = 0;
        for (int h = 0; h < group.size(); ++h) {
            prepare(S[group[h]]);
            memcpy(D[h], diag, pad * 4);
        }
        prepare(r);
        for (int h = 0; h < group.size(); ++h)
            for (int j = 0; j < pad; ++j)
                D[h][j] -= diag[j];

        survivor = applied = 0;
        int q[1000], budget[1000];
        for (int i = 0; i < nc; i++) {
            q[i] = i;
            auto &o = cuts[i];
            // A common upper bound for the slot bill. Every member is covered.
            budget[i] = INT_MIN;
            for (int w : group)
                budget[i] = max(budget[i], o.b0 + inner_product(o.a, o.a + 55, S[w].a, 0));
        }
        // Only the order changes. walk charges the mandatory vacancies itself.
        auto priority = [&](int i) { return budget[i] - (narrow ? 2 * cuts[i].a[82] : 0); };
        partial_sort(q, q + 16, q + nc, [&](int a, int b) {
            long long u = 1LL * priority(a) * cuts[b].mx, v = 1LL * priority(b) * cuts[a].mx;
            return u == v ? a < b : u < v;
        });
        Vec b;
        for (int j = 0; j < 16; ++j) {
            int i = q[j];
            b.a[j] = budget[i];
            for (int l = 0; l < 56; l++)
                price[l].a[j] = cuts[i].a[l + 55];
        }

        for (int e = 0; e <= 13; e++)
            for (int z = 5; z + 5 <= r.z; z += 8) {
                int ax = root[W + r.x][e][z / 8], ay = root[W + r.y][e][(r.z - z) / 8];
                if (!ax || !ay)
                    continue;
                side[0].clear();
                side[1].clear();
                walk(27, ax, 0, Vec{}, b, 0);
                if (side[0].empty())
                    continue;
                Vec win;
                for (int j = 0; j < 16; j++)
                    win.a[j] = 1000000000;
                for (auto &o : side[0])
                    for (int j = 0; j < 16; j++)
                        win.a[j] = min(win.a[j], o.val.a[j]);
                walk(27, ay, 1, Vec{}, b - win, 0);
                if (side[1].empty())
                    continue;
                expand(0);
                expand(1);

                for (auto &a : side[0]) {
                    Vec rem = b - a.val;
                    for (auto &d : side[1])
                        if (d.val <= rem) {

                            ++ncase;
                            cloud.clear();
                            vector<int> here;
                            for (int k = 0; k < group.size(); ++k) {
                                auto &m = S[group[k]];
                                ground.set();
                                for (int l = 0; l < 55; ++l)
                                    if (!m.a[l])
                                        ground &= ~lines[l];
                                alignas(64) int xx[MAX];
                                auto base = bill(0, &a - side[0].data());
                                for (int j = 0; j < pad; ++j)
                                    xx[j] = base[j] + D[k][j];
                                int n = cloud.size();
                                evaluate(m, xx, bill(1, &d - side[1].data()), a.dig, d.dig);
                                if (cloud.size() > n)
                                    here.push_back(n);
                            }

                            if (here.empty())
                                continue;
                            ++shared;
                            matched += here.size();
#ifdef INDIVIDUAL
                            for (int l : here)
                                if (visitGroup({l}))
                                    return 42;
#else
                            if (visitGroup(here))
                                return 42;
#endif
#ifdef PROGRESS
                            if ((shared & 1023) == 0)
                                cerr << "prefix " << id << " " << ncase << " " << survivor << " "
                                     << applied << " " << shared << " " << spent << endl;
#endif
                        }
                }
            }
        cout << K << " " << id << " " << ncase << " " << survivor << " " << applied << " " << shared
             << " " << spent << endl;
        assert(matched == applied);
    }
    assert(ids.eof());
}
#endif
