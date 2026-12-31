#include <bits/stdc++.h>
#ifdef VECTORIZED
#include <immintrin.h>
#endif
#ifdef NDEBUG
#error Assertions must be enabled
#endif
using namespace std;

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
M lines[111], block[392][392];
Item sites[392];
vector<int> costid[1000];
M allowed[1000][393];
int seed[43];
long long ncase = 0, spent = 0;
void prepare_sites() {
    for (int i = 0; i < 392; i++) {
        int x = i / 14, y = 2 * (i % 14) + (x % 2);
        sites[i] = {{(x + y) / 2, 41 + (x - y) / 2, x + 55, y + 83}, x, y};
        for (int h : sites[i].h)
            lines[h].set(i);
    }
    for (int i = 0; i < 392; i++)
        for (int j = 0; j < i; j++)
            for (int k = 0; k < 392; k++)
                if ((sites[i].x - sites[k].x) * (sites[j].y - sites[k].y) ==
                    (sites[i].y - sites[k].y) * (sites[j].x - sites[k].x))
                    block[i][j].set(k), block[j][i].set(k);
}
void init(vector<Target> &cuts, int start = 0) {
    for (int j = start; j < cuts.size(); j++) {
        costid[j].clear();
        vector<pair<int, int>> q;
        for (int i = 0; i < 392; i++) {
            int c = 0;
            for (int a : sites[i].h)
                c += cuts[j].a[a];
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
} L[16];

#ifdef VECTORIZED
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
    auto u = score(f, p), v = score(g, q);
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
            auto &z = L[h];
            int bin = z.bin(nb.a[h]);
            nt.a[h] = z.bound[bin];
            sub |= ~z.mp[bin];
        }
        for (int h : sites[i].h) {
            if (h < 55 ? ((elim0 >> h) & 1) : ((elim1 >> (h - 55)) & 1))
                sub |= lines[h];
        }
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
            a &= L[i].mp[L[i].bin(nb.a[i])];
        for (int i : sites[v].h)
            if (--d[i] == 0)
                a &= ~lines[i];
        for (int u = 0; u < dep; u++)
            a &= ~block[v][seed[u]];
        seed[dep] = v;
        bool ok = visit(a, d, dep + 1, nb);
        for (int i : sites[v].h)
            ++d[i];
        if (ok)
            return true;
    }
    return false;
}
#endif
bool possible(Row &r, Vec b, unsigned long long x, unsigned long long y) {
    M s;
    s.set();
    Vec thresh;
    for (int h = 0; h < 16; h++) {
        auto &z = L[h];
        int bin = z.bin(b.a[h]);
        thresh.a[h] = z.bound[bin];
        s &= z.mp[bin];
    }
    int d[111];
    for (int j = 0; j < 55; j++)
        d[j] = r.a[j];
    for (int j = 0; j < 28; j++) {
        d[j + 55] = 2 - ((x >> (j * 2)) & 3);
        d[j + 83] = 2 - ((y >> (j * 2)) & 3);
    }
    for (int j = 0; j < 111; j++)
        if (!d[j])
            s &= ~lines[j];
    ncase++;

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
    return quick(s, 0, f, g, p, q, b, thresh);
#else
    return visit(s, d, 0, b);
#endif
}

int main(int argc, char **argv) {
    assert(argc == 2 || argc == 3);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    vector<Row> S = readset();
    assert(S.size() == 74047);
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
    prepare_sites();
    init(cuts);
#ifdef VECTORIZED
    initvec();
#endif
    ifstream ids(argv[1]);
    assert(ids.good());
    int id;
    map<int, vector<Target>> extra;
    // Optional rows replace the last slots of the sixteen default prices.
    if (argc == 3) {
        ifstream more(argv[2]);
        assert(more.good());
        while (more >> id) {
            int m;
            more >> m;
            assert(more && id >= 0 && id < 74047 && !extra.count(id) && 0 < m && m <= 16);
            auto &a = extra[id];
            a.resize(m);
            for (auto &c : a) {
                for (int j = 0; j < 111; ++j) {
                    more >> c.a[j];
                    assert(more && -2000000 <= c.a[j] && c.a[j] <= 2000000 &&
                           (j < 55 || c.a[j] >= 0));
                }
                c.b0 = 2 * accumulate(c.a + 55, c.a + 111, 0);
            }
        }
        assert(more.eof());
    }
    set<int> checked;
    long long roots = 0, visits = 0;
    while (ids >> id) {

        spent = ncase = 0;
        assert(id >= 0 && id < 74047 && checked.insert(id).second);
        Row &r = S[id];
        int q[1000], budget[1000];
        for (int i = 0; i < nc; i++) {
            q[i] = i;
            auto &o = cuts[i];
            budget[i] = o.b0 + inner_product(o.a, o.a + 55, r.a, 0);
        }
        partial_sort(q, q + 16, q + nc, [&](int a, int b) {
            long long u = 1LL * budget[a] * cuts[b].mx, v = 1LL * budget[b] * cuts[a].mx;
            return u == v ? a < b : u < v;
        });
        if (extra.count(id)) {
            cuts.resize(nc);
            cuts.insert(cuts.end(), extra[id].begin(), extra[id].end());
            // Check every site cost before using a new row.
            init(cuts, nc);
            int k = 0;
            for (int i = nc; i < cuts.size(); i++, k++) {
                q[15 - k] = i;
                budget[i] = cuts[i].b0 + inner_product(cuts[i].a, cuts[i].a + 55, r.a, 0);
            }
        }
        Vec b;
        for (int j = 0; j < 16; ++j) {
            int i = q[j];
            b.a[j] = budget[i];
            for (int l = 0; l < 56; l++)
                price[l].a[j] = cuts[i].a[l + 55];
        }
        for (int i = 0; i < 392; i++)
            for (int j = 0; j < 16; j++) {
                int cost = 0;
                for (int m : sites[i].h)
                    cost += cuts[q[j]].a[m];
                vals[i].a[j] = cost;
            }
        for (int h = 0; h < 16; h++)
            L[h].setup(q[h]);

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
                for (auto &a : side[0]) {
                    Vec rem = b - a.val;
                    for (auto &d : side[1])
                        if (d.val <= rem) {
                            if (possible(r, rem - d.val, a.dig, d.dig)) {

                                cerr << "Witness in " << id << endl;
                                for (int w : seed)
                                    cerr << w << " ";
                                cerr << endl;
                                return 42;
                            }
                        }
                }
            }

        roots += ncase;
        visits += spent;
        cout << id << " " << ncase << " " << spent << "\n";
        if (checked.size() % 100 == 0)
            cout.flush();
    }
    assert(ids.eof());
    cerr << "Excluded " << checked.size() << " profiles, " << roots << " axial pairs, " << visits
         << " recursive visits.\n";
}
