// Use the published full-margin kernel, with complete margins supplied by verify.py.
#define FIXED_MARGINS
#include "alternative.cpp"
int main() {
    geometry();
    bank();
    init(raw);
    for (int j=0;j<nr;++j) L[j].setup(j);
#ifdef VECTORIZED
    initvec();
#endif
    Row r{};
    ground.set();
    for (int j=0;j<55;++j) {
        cin >> r.a[j];
        assert(cin && r.a[j]>=0 && r.a[j]<=2);
        if (!r.a[j]) ground &= ~lines[j];
    }
    prepare(r);
    int id, n;
    while (cin >> id >> n) {
        survivor = applied = spent = 0;
        for (int i=0;i<n;++i) {
            uint64_t x,y;
            cin >> x >> y;
            assert(cin && x<(1ULL<<56) && y<(1ULL<<56));
            side[0]={{Vec{},x}};
            side[1]={{Vec{},y}};
            expand(0);
            expand(1);
            if (evaluate(r,bill(0,0),bill(1,0),x,y)) {
                cerr << "WITNESS";
                for (int v:seed) cerr << " " << v;
                cerr << endl;
                return 42;
            }
        }
        cout << id << " " << n << " " << survivor << " " << applied << " " << spent << endl;
    }
    assert(cin.eof());
}
