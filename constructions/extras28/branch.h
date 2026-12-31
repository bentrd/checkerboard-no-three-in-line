// Included by alternative.cpp in the split version of the fixed-margin search.
// av and its counts f,g include only ordinary sites. At most one site
// from special may be selected. A deficit forces that site immediately.
bool branch(M av, M special, int dep, __m512i f, __m512i g, __m512i p, __m512i q, Vec b,
            Vec thresh) {
    ++spent;
    if (dep == 43) {
        cerr << "YES ";
        for (int i : seed)
            cerr << i << " ";
        cerr << endl;
        return true;
    }

    uint64_t missing0 = _mm512_cmplt_epu8_mask(f, p);
    uint64_t missing1 = _mm512_cmplt_epu8_mask(g, q);
    const bool forced = missing0 || missing1;
    M cand;
    int ways, l = -1;
    if (forced) {
        for (; missing0; missing0 &= missing0 - 1) {
            int k = __builtin_ctzll(missing0);
            special &= lines[k < 55 ? k : k + 56];
        }
        for (; missing1; missing1 &= missing1 - 1) {
            int k = __builtin_ctzll(missing1);
            special &= lines[k < 56 ? k + 55 : k + 64];
        }
        cand = special;
        ways = cand.count();
    } else {
        // 2*(free - required) + 2 - required. Its integer half plus one
        // is the number of possibilities for the first selected site.
        auto score = [](__m512i m, __m512i n) {
            auto t = _mm512_sub_epi8(m, n);
            return _mm512_mask_sub_epi8(inf, _mm512_cmpgt_epu8_mask(n, zero),
                                        _mm512_add_epi8(_mm512_add_epi8(t, t), _mm512_set1_epi8(2)),
                                        n);
        };
        auto u = _mm512_mask_mov_epi8(inf, (1ull << 55) - 1, score(f, p));
        auto v = _mm512_mask_mov_epi8(inf, (1ull << 56) - 1, score(g, q));
        int s = smallest(_mm512_min_epu8(u, v));
        assert(s < 127);
        auto sm = _mm512_set1_epi8(s);
        uint64_t k = _mm512_cmpeq_epu8_mask(u, sm);
        l = k ? __builtin_ctzll(k) : 55 + __builtin_ctzll(_mm512_cmpeq_epu8_mask(v, sm));
        cand = av & lines[l];
        ways = s / 2 + 1;
    }
    auto elim0 = _mm512_cmpeq_epu8_mask(p, one);
    auto elim1 = _mm512_cmpeq_epu8_mask(q, one);
    for (int i = cand._Find_first(); ways > 0; i = cand._Find_next(i), --ways) {
        assert(i < 392);
        if (!forced) {
            av.reset(i);
            f = _mm512_sub_epi8(f, inc[0][i]);
            g = _mm512_sub_epi8(g, inc[1][i]);
        }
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
        M ns = special & ~sub;
        sub &= av;
        auto ff = f, gg = g;
        for (int j = sub._Find_first(); j < 392; j = sub._Find_next(j)) {
            ff = _mm512_sub_epi8(ff, inc[0][j]);
            gg = _mm512_sub_epi8(gg, inc[1][j]);
        }
        seed[dep] = i;
        auto pp = _mm512_sub_epi8(p, inc[0][i]), qq = _mm512_sub_epi8(q, inc[1][i]);
        if (forced || ns.none()) {
            if (quick(av ^ sub, dep + 1, ff, gg, pp, qq, nb, nt))
                return true;
        } else if (branch(av ^ sub, ns, dep + 1, ff, gg, pp, qq, nb, nt))
            return true;
    }
    if (!forced && (special & lines[l]).any())
        return branch(av, special, dep, f, g, p, q, b, thresh);
    return false;
}
