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
#include <immintrin.h>
__m512i incidence[196], limits;
void dfs(Mask avail, int depth, int budget, __m512i f, __m512i d) {
    calls++;
    if (depth == 21) {
        hits++;
        cout << cur;
        for (int j = 0; j < depth; j++)
            cout << " " << placed[j];
        cout << '\n' << flush;
        return;
    }

    auto zero = _mm512_setzero_si512();
    auto two = _mm512_set1_epi8(2);
    auto one = _mm512_set1_epi8(1);
    auto inf = _mm512_set1_epi8(127);
    const B diag = (1ull << 28) - 1;
    B lost = _mm512_cmplt_epu8_mask(f, d);
    if (lost & diag)
        return;
    int remain = budget;
    __m512i room = d;
    if (lost) {
        room = _mm512_min_epu8(f, d);
        auto must = _mm512_sub_epi8(d, room);
        auto bills = _mm512_maddubs_epi16(limits, must);
        remain -= _mm512_reduce_add_epi32(_mm512_madd_epi16(bills, _mm512_set1_epi16(1)));
        if (remain < 0)
            return;
    }
    B hard = diag | _mm512_cmpgt_epu8_mask(limits, _mm512_set1_epi8(min(remain, 255)));
    B half = _mm512_cmpgt_epu8_mask(limits, _mm512_set1_epi8(min(remain / 2, 255)));
    auto need = _mm512_mask_mov_epi8(_mm512_maskz_subs_epu8(half, room, one), hard, room);
    auto diff = _mm512_sub_epi8(f, need);
    auto score =
        _mm512_mask_sub_epi8(inf, _mm512_cmpgt_epu8_mask(need, zero),
                             _mm512_add_epi8(_mm512_add_epi8(diff, diff), two), need);
    auto half1 =
        _mm256_min_epu8(_mm512_castsi512_si256(score), _mm512_extracti64x4_epi64(score, 1));
    auto half2 =
        _mm_min_epu8(_mm256_castsi256_si128(half1), _mm256_extracti128_si256(half1, 1));
    half2 = _mm_min_epu8(half2, _mm_srli_epi16(half2, 8));
    int cost = _mm_extract_epi16(_mm_minpos_epu16(half2), 0);
    int k = __builtin_ctzll(_mm512_cmpeq_epu8_mask(score, _mm512_set1_epi8(cost)));
    int ways = 1 + cost / 2;
    for (int j = 0; j < 4; j++)
        for (B m = lines[k].w[j] & avail.w[j]; m; m &= m - 1) {
            if (!ways--)
                return;
            int i = 64 * j + __builtin_ctzll(m);
            avail.w[j] ^= 1ull << (i % 64);
            f = _mm512_sub_epi8(f, incidence[i]);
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
            __m512i F = f;
            for (int m = 0; m < 4; m++) {
                B lost = gone.w[m] & avail.w[m];
                v.w[m] ^= lost;
                while (lost) {
                    F = _mm512_sub_epi8(F, incidence[64 * m + __builtin_ctzll(lost)]);
                    lost &= lost - 1;
                }
            }
            dfs(v, depth + 1, budget - pr[i], F, _mm512_sub_epi8(d, incidence[i]));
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
    for (int i = 0; i < N; i++)
        for (int h : li[i])
            ((uint8_t *)&incidence[i])[h] = 1;
    for (int h = 28; h < 56; h++)
        ((uint8_t *)&limits)[h] = toll[h];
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
        __m512i f = {}, d = {};
        for (int i = 0; i < N; i++)
            if ((avail.w[i / 64] >> (i % 64)) & 1)
                f = _mm512_add_epi8(f, incidence[i]);
        for (int h = 0; h < 56; h++)
            ((uint8_t *)&d)[h] = L[h];
        dfs(avail, 0, b, f, d);
        cerr << cur << " " << b << " " << (calls - start) << " " << calls << " " << hits
             << " " << (clock() - tim) / CLOCKS_PER_SEC << endl;
    }
}
