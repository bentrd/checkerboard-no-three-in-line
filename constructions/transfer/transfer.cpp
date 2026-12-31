// Exhaustive centered transfers to a single color. Read domains from check.py.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>

namespace {
using Word = std::uint64_t;
using Lines = std::bitset<128>;
constexpr int max_sites = 450, max_points = 48;

int low_bit(Word w) {
    assert(w);
#if defined(__GNUC__) || defined(__clang__)
    return __builtin_ctzll(w);
#else
    int i = 0;
    while ((w & 1) == 0) { w >>= 1; ++i; }
    return i;
#endif
}

struct Sites {
    std::array<Word, 8> word{};
    void add(int p) { word[p/64] |= Word{1} << (p%64); }
    void remove(int p) { word[p/64] &= ~(Word{1} << (p%64)); }
    void exclude(const Sites& set) {
        for (int j = 0; j < 8; ++j) word[j] &= ~set.word[j];
    }
    void include(const Sites& set) {
        for (int j = 0; j < 8; ++j) word[j] |= set.word[j];
    }
    Sites intersect(const Sites& set) const {
        Sites s;
        for (int j = 0; j < 8; ++j) s.word[j] = word[j] & set.word[j];
        return s;
    }
    int count() const {
        int n = 0;
        for (Word w : word) {
#if defined(__GNUC__) || defined(__clang__)
            n += __builtin_popcountll(w);
#else
            for (; w; w &= w-1) ++n;
#endif
        }
        return n;
    }
    int pop_first() {
        for (int j = 0; j < 8; ++j) {
            if (!word[j]) continue;
            int p = 64*j + low_bit(word[j]);
            word[j] &= word[j]-1;
            return p;
        }
        return -1;
    }
};

int side, target, required, size_of_source;
int x[max_sites], y[max_sites], excess[max_sites];
int price[128], budget;
Lines through[max_sites];
Sites all, blocked[max_sites][max_sites], domain[max_points];
int selected[max_points], priority[max_points];
Word assignments, insertions;

bool collinear(int p, int q, int r) {
    return (x[p]-x[q])*(y[r]-y[q]) == (y[p]-y[q])*(x[r]-x[q]);
}

// One price per column, row, sum diagonal and difference diagonal.
// All three sequences are symmetric, with row prices equal to column prices.
void prepare(int n) {
    side = n;
    target = n == 28 ? 43 : 46;
    int floor_price = n == 28 ? 694 : 178;
    const int axis28[] = {240,198,160,126,96,70,48,30,16,6,0,0,0,0};
    const int sum28[]  = {0,0,0,68,128,180,224,260,294,328,360,384,400,408};
    const int diff28[] = {0,0,0,64,120,168,208,240,274,310,338,358,370,374};
    const int axis30[] = {65,54,44,35,27,20,14,9,5,2,0,0,0,0,0};
    const int sum30[]  = {0,0,0,0,16,30,42,52,60,69,79,87,93,97,99};
    const int diff30[] = {0,0,0,17,32,45,56,65,74,83,92,99,104,107,108};
    for (int i = 0; i < n/2; ++i) {
        price[i] = price[n-1-i] = price[n+i] = price[2*n-1-i] =
            n == 28 ? axis28[i] : axis30[i];
        price[2*n+i] = price[3*n-1-i] = n == 28 ? sum28[i] : sum30[i];
        price[3*n+i] = price[4*n-2-i] = n == 28 ? diff28[i] : diff30[i];
    }
    budget = -floor_price*target;
    for (int v : price) { assert(v >= 0); budget += 2*v; }
    int count = n*n/2;
    for (int p = 0; p < count; ++p) {
        all.add(p);
        int a = x[p] = p / (n/2);
        int b = y[p] = 2*(p % (n/2)) + a%2;
        excess[p] = -floor_price;
        for (int l : {a, n+b, 2*n+(a+b)/2, 3*n+n/2-1+(a-b)/2}) {
            through[p].set(l);
            excess[p] += price[l];
        }
        assert(excess[p] >= 0);
    }
    // A triple in any direction is forbidden. Store its third site for
    // either order of the first two sites and for all three choices of pair.
    for (int p = 0; p < count; ++p)
        for (int q = 0; q < p; ++q)
            for (int r = 0; r < q; ++r) {
                if (!collinear(p,q,r)) continue;
                blocked[p][q].add(r); blocked[q][p].add(r);
                blocked[p][r].add(q); blocked[r][p].add(q);
                blocked[q][r].add(p); blocked[r][q].add(p);
            }
}

Sites after_choice(Sites available, int p, int depth) {
    available.remove(p);
    for (int j = 0; j < depth; ++j) available.exclude(blocked[p][selected[j]]);
    selected[depth] = p;
    return available;
}

[[noreturn]] void witness() {
    std::cerr << "A placement was found";
    for (int i = 0; i < target; ++i) {
        std::cerr << ' ' << selected[i];
        for (int j = 0; j < i; ++j) {
            assert(selected[i] != selected[j]);
            for (int k = 0; k < j; ++k)
                assert(!collinear(selected[i], selected[j], selected[k]));
        }
    }
    std::cerr << '\n';
    std::exit(1);
}

// Choose the unrestricted points in increasing order.
void finish(Sites available, int depth, int credit) {
    ++insertions;
    if (depth == target) witness();
    while (available.count() >= target-depth) {
        int p = available.pop_first();
        if (excess[p] <= credit)
            finish(after_choice(available,p,depth), depth+1, credit-excess[p]);
    }
}

// This extra bound is valid here when every remaining point needs a donor.
// Count at most one potential hit per line per donor, even if several
// options reach the line. Track the two largest minimum site costs since
// at most two donors can be omitted in this case.
struct Bound {
    Lines once, twice;
    int total = 0, highest = 0, second = 0;
    void hit(const Lines& l) { twice |= once & l; once |= l; }
    void donor(Sites options) {
        Lines possible;
        int least = 100000;
        for (int p = options.pop_first(); p >= 0; p = options.pop_first()) {
            possible |= through[p];
            least = std::min(least, excess[p]);
        }
        hit(possible);
        total += least;
        second = std::max(second, std::min(highest, least));
        highest = std::max(highest, least);
    }
    int minimum(int omissions) const {
        assert(0 <= omissions && omissions <= 2);
        int cost = total;
        if (omissions >= 1) cost -= highest;
        if (omissions == 2) cost -= second;
        for (int l = 0; l < 4*side-1; ++l)
            cost += price[l] * (2 - int(once[l]) - int(twice[l]));
        return cost;
    }
};

template<bool all_matched>
void match(const Sites& available, Word pending, int left, int depth, int credit) {
    ++assignments;
    if (depth == required) {
        if constexpr (all_matched) witness();
        else finish(available, depth, credit);
        return;
    }
    if (available.count() < target-depth) return;

    Bound bound;
    if constexpr (all_matched)
        for (int j = 0; j < depth; ++j) bound.hit(through[selected[j]]);
    Sites pool;
    int next = -1, fewest = max_sites+1;
    for (Word w = pending; w; w &= w-1) {
        int i = low_bit(w);
        Sites options = domain[i].intersect(available);
        int n = options.count();
        if (n == 0) {
            if (left == 0) return;
            pending &= ~(Word{1} << i);
            --left;
            continue;
        }
        pool.include(options);
        if constexpr (all_matched) bound.donor(options);
        if (next < 0 || n < fewest || (n == fewest && priority[i] > priority[next])) {
            next = i;
            fewest = n;
        }
    }
    if (pool.count() < required-depth) return;
    if constexpr (all_matched)
        if (bound.minimum(left) > credit) return;

    assert(next >= 0);
    pending &= ~(Word{1} << next);
    Sites options = domain[next].intersect(available);
    for (int p = options.pop_first(); p >= 0; p = options.pop_first()) {
        if (excess[p] > credit) continue;
        Sites rest = after_choice(available,p,depth);
        match<all_matched>(rest, pending, left, depth+1, credit-excess[p]);
    }
    if (left > 0) match<all_matched>(available, pending, left-1, depth, credit);
}
} // namespace

int main() {
    int n;
    if (!(std::cin >> n) || (n != 28 && n != 30)) return 2;
    prepare(n);
    int id;
    while (std::cin >> id >> size_of_source >> required) {
        assert(required <= target && required > 0);
        assert(required <= size_of_source && size_of_source <= max_points);
        for (int i = 0; i < size_of_source; ++i) {
            domain[i] = {};
            priority[i] = 0;
            int count;
            std::cin >> count;
            assert(std::cin && 0 <= count && count <= n*n/2);
            for (int j = 0; j < count; ++j) {
                int p;
                std::cin >> p;
                assert(std::cin && p >= 0 && p < n*n/2);
                domain[i].add(p);
                priority[i] += excess[p] + std::min({x[p],y[p],n-1-x[p],n-1-y[p]});
            }
            priority[i] /= std::max(count,1);
        }
        assignments = insertions = 0;
        Word pending = (Word{1} << size_of_source)-1;
        int omit = size_of_source-required;
        if (required == target) {
            assert(omit <= 2);
            match<true>(all,pending,omit,0,budget);
        } else {
            match<false>(all,pending,omit,0,budget);
        }
        std::cout << id << ' ' << assignments << ' ' << insertions << std::endl;
    }
}
