#define FIXED_MARGINS
#define ONE_INTERSECTION
#include "../alternative28/alternative.cpp"

int main() {
    geometry();
    bank();
    init(raw);
    for (int i = 0; i < nr; ++i)
        L[i].setup(i);
#ifdef VECTORIZED
    initvec();
#endif
    int n = 0, id;
    while (cin >> id) {
        Row r{};
        int d[111];
        for (int &k : d) {
            cin >> k;
            assert(cin && k >= 0 && k <= 2);
        }
        copy(d, d + 55, r.a);
        prepare(r);
        uint64_t xt = 0, yt = 0;
        alignas(64) int x[MAX] = {}, y[MAX] = {};
        for (int j = 0; j < nr; ++j)
            x[j] = diag[j];
        for (int j = 0; j < 28; j++) {
            xt |= uint64_t(2 - d[55 + j]) << (2 * j);
            yt |= uint64_t(2 - d[83 + j]) << (2 * j);
        }
        for (int j = 0; j < nr; j++)
            for (int k = 55; k < 111; k++)
                x[j] -= raw[j].a[k] * (2 - d[k]);
        ground.set();
        for (int k = 0; k < 55; k++)
            if (!d[k])
                ground &= ~lines[k];
        // Up to one site may lie on two singles. None may lie on three.
        overlap.reset();
        assert(count(d, d + 111, 1) == 34);
        {
            for (int p = 0; p < 392; p++) {
                int w = 0;
                for (int k : sites[p].h)
                    w += d[k] == 1;
                if (w == 2)
                    overlap.set(p);
                if (w > 2)
                    ground.reset(p);
            }
        }
        spent = survivor = applied = 0;
        if (evaluate(r, x, y, xt, yt)) {
            cerr << "Witness " << id << endl;
            for (int v : seed)
                cerr << v << " ";
            return 42;
        }
        cout << id << " " << survivor << " " << applied << " " << spent << endl;
        n++;
    }
    assert(cin.eof() && n);
}
