// Test for three signed eight-site pieces, using only integer pair counts.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using M = uint32_t;
using V = __uint128_t;
constexpr M bit(int i) { return M(1) << i; }
constexpr V pt(int i) { return V(1) << i; }
constexpr M ALL = bit(24) - 1;
int pop(M x) { return __builtin_popcount(x); }
int low(M x) { return __builtin_ctz(x); }
int weight(V x) { return __builtin_popcountll(x) + __builtin_popcountll(x >> 64); }
int first(V x) { return uint64_t(x) ? __builtin_ctzll(x) : 64 + __builtin_ctzll(x >> 64); }
void require(bool ok) {
    if (!ok)
        throw runtime_error("invalid input or failed invariant");
}

struct Local {
    // a[i] is the contact set of exterior site i.
    M a[75]{}, one[75], two[75];
    V allowed[75], meet[24], zero;
    long long killed = 0, refined = 0;
    bool fill(M left, M twice, V pool, int n) const {
        if (!left)
            return n >= 0 && weight(pool & zero) >= n;
        if (n <= 0)
            return false;
        V candidates = 0;
        int best = 100;
        for (M x = left; x; x &= x - 1) {
            int j = low(x);
            V s = meet[j] & pool;
            int b = weight(s);
            if (b < 1 + int(twice >> j & 1))
                return false;
            if (b < best) {
                best = b;
                candidates = s;
                if (b == 1)
                    break;
            }
        }
        while (candidates) {
            int i = first(candidates);
            candidates ^= pt(i);
            pool ^= pt(i);
            M hit = a[i];
            require(!(hit & ~left));
            V next = pool;
            for (M v = hit & ~twice; v; v &= v - 1)
                next &= ~meet[low(v)];
            if (fill(left & (twice | ~hit), twice & ~hit, next, n - 1))
                return true;
        }
        return false;
    }
    bool test(int i, int force = -1) const {
        V pool = allowed[i];
        M left = one[i], tw = two[i];
        int k = 14 - pop(a[i]);
        if (force >= 0) {
            if (a[force] & ~left)
                return false;
            pool &= ~pt(force);
            --k;
            left &= tw | ~a[force];
            tw &= ~a[force];
        }
        for (M v = ALL & ~left; v; v &= v - 1)
            pool &= ~meet[low(v)];
        return fill(left, tw, pool, k);
    }
    template <class Adj> bool check(const Adj &g) {
        fill_n(meet, 24, V(0));
        zero = 0;
        for (int i = 0; i < 75; ++i) {
            if (a[i] == 0)
                zero |= pt(i);
            for (M x = a[i]; x; x &= x - 1)
                meet[low(x)] |= pt(i);
            one[i] = two[i] = 0;
            for (int j = 0; j < 24; j++) {
                int q = 2 - pop(a[i] & (g[j] | bit(j)));
                require(q >= 0);
                if (q)
                    one[i] |= bit(j);
                if (q == 2)
                    two[i] |= bit(j);
            }
            allowed[i] = 0;
            for (int j = 0; j < 75; j++)
                if (i != j && pop(a[i] & a[j]) <= 1)
                    allowed[i] |= pt(j);
        }
        int order[75];
        for (int i = 0; i < 75; ++i)
            order[i] = i;
        stable_sort(order, order + 75, [&](int i, int j) { return pop(a[i]) > pop(a[j]); });
        for (int i : order)
            if (!test(i)) {
                ++killed;
                return false;
            }
        bool changed = true;
        while (changed) {
            changed = false;
            for (int i : order) {
                if (!test(i)) {
                    ++refined;
                    return false;
                }
                for (V t = allowed[i]; t; t &= t - 1) {
                    int j = first(t);
                    if (!test(i, j)) {
                        allowed[i] &= ~pt(j);
                        allowed[j] &= ~pt(i);
                        changed = true;
                    }
                }
            }
        }
        return true;
    }
};

constexpr int capacity = 384;
using Set = bitset<capacity>;
struct Chart : Local {
    M g[24], safe[24], neigh[24];
    vector<M> masks;
    Set meetpair[300], bad[capacity];
    vector<int> used[capacity];
    int req[300], order[300], ncol = 0;
    long long nodes = 0, done = 0, live = 0;
    int signsum(M m, int k) {
        int v = (m >> (8 * k)) & 255;
        return pop(v & 15) - pop(v >> 4);
    }
    void words(M m, M pool, M hit, M full) {
        if (m && signsum(m, 0) == signsum(m, 1) && signsum(m, 0) == signsum(m, 2))
            masks.push_back(m);
        for (; pool; pool &= pool - 1) {
            int i = low(pool);
            if (neigh[i] & full)
                continue;
            words(m | bit(i), safe[i] & pool, hit | neigh[i], full | (hit & neigh[i]));
        }
    }
    int missing(int i, int j) const {
        return (i == j ? 14 : 2) - pop(g[i] & g[j]) - int(g[i] >> j & 1);
    }
    void init() {
        for (M &v : g)
            require(bool(cin >> v) && v <= ALL);
        for (int i = 0; i < 24; ++i) {
            require(!(g[i] & bit(i)));
            neigh[i] = g[i] | bit(i);
            safe[i] = 0;
            for (int j = 0; j < 24; j++) {
                require((g[i] >> j & 1) == (g[j] >> i & 1) && missing(i, j) >= 0);
                if (j > i && missing(i, j))
                    safe[i] |= bit(j);
            }
        }
        words(0, ALL, 0, 0);
        int n = int(masks.size());
        require(n <= capacity);
        for (int i = 0; i < 24; ++i)
            for (int j = 0; j <= i; ++j) {
                int q = missing(i, j);
                if (!q)
                    continue;
                for (int k = 0; k < n; ++k)
                    if ((masks[k] >> i) & (masks[k] >> j) & 1) {
                        meetpair[ncol].set(k);
                        used[k].push_back(ncol);
                    }
                order[ncol] = ncol;
                req[ncol++] = q;
            }
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (pop(masks[i] & masks[j]) > 2)
                    bad[i].set(j);
        stable_sort(order, order + ncol, [&](int x, int y) {
            return int(meetpair[x].count()) - req[x] < int(meetpair[y].count()) - req[y];
        });
    }
    void go(int k, Set pool) {
        ++nodes;
        int col = -1, best = capacity + 1;
        for (int h = 0; h < ncol; h++) {
            int i = order[h];
            if (!req[i])
                continue;
            int r = (meetpair[i] & pool).count();
            if (!r)
                return;
            if (r < best) {
                best = r;
                col = i;
                if (r == 1)
                    break;
            }
        }
        if (col < 0) {
            ++done;
            std::fill(a + k, a + 75, 0);
            if (check(g))
                ++live;
            return;
        }
        if (k == 75)
            return;
        auto poss = meetpair[col] & pool;
        for (int j = 0; j < int(masks.size()); j++)
            if (poss[j]) {
                Set next = pool & ~bad[j];
                for (int i : used[j])
                    if (!--req[i])
                        next &= ~meetpair[i];
                a[k] = masks[j];
                go(k + 1, next);
                for (int i : used[j])
                    ++req[i];
                pool.reset(j);
            }
    }
};
int main() {
    int index;
    while (cin >> index) {
        Chart s;
        s.init();
        Set pool;
        for (size_t j = 0; j < s.masks.size(); ++j)
            pool.set(j);
        s.go(0, pool);
        cout << index << " " << s.masks.size() << " " << s.nodes << " " << s.done << " " << s.killed
             << " " << s.refined << " " << s.live << endl;
        require(s.done == s.killed + s.refined);
    }
    require(cin.eof());
}
