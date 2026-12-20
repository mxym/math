#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <memory>
#include <numeric>
#include <stdexcept>
#include <vector>
#ifdef NDEBUG
#error "replay requires assertions"
#endif
using namespace std;
using L = __uint128_t;
using M = uint32_t;
M bit(int i) { return 1U << i; }
L flag(int i) { return L(1) << i; }
int pc(M m) { return __builtin_popcount(m); }
int first(M m) { return __builtin_ctz(m); }
int count(L v) { return __builtin_popcountll(v) + __builtin_popcountll(v >> 64); }
int fst(L v) { return uint64_t(v) ? __builtin_ctzll(v) : 64 + __builtin_ctzll(v >> 64); }
struct Model {
    int id;
    M a[16], ban[16]{}, one[16]{};
    int tri[16]{};
    struct Word {
        M m, in, full;
    };
    vector<Word> w;
    L allow[100]{}, together[100]{}, at[16]{};
    long long visits = 0, covers = 0, stages[13]{};
    int n = 0;
    // Enumerate all extra words, recording the old sites on which the
    // closed-neighbourhood test is tight, and the triangles already made.
    void prep() {
        for (int i = 0; i < 16; ++i) {
            for (int j = 0; j < 16; ++j)
                if (i != j) {
                    int used = pc(a[i] & a[j]) + int(a[i] >> j & 1);
                    assert(used <= 2);
                    if (used == 2)
                        ban[i] |= bit(j);
                    if (used == 1)
                        one[i] |= bit(j);
                }
            tri[i] = pc(a[i] & ban[i]) / 2;
        }
        for (int j = 0; j < 256; ++j) {
            M u = 0, v = 0;
            for (int i = 0; i < 4; ++i)
                u |= bit(4 * i + ((j >> (2 * i)) & 3));
            bool ok = true;
            for (int i = 0; i < 16; i++) {
                if ((u >> i & 1) && (ban[i] & u)) {
                    ok = false;
                    break;
                }
                int e = pc(a[i] & u) + int(u >> i & 1);
                if (e > 2) {
                    ok = false;
                    break;
                }
                if (e == 2)
                    v |= bit(i);
            }
            if (ok) {
                for (M s = u; s; s &= s - 1)
                    at[first(s)] |= flag(n);
                ++n;
                w.push_back({u, u & v, v});
            }
        }
        assert(n < 100);
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < i; ++j) {
                M c = w[i].m & w[j].m;
                if (pc(c) > 2 || (pc(c) == 2 && (one[first(c)] & c)))
                    continue;
                bool ok = true;
                for (M s = c; s; s &= s - 1) {
                    int p = first(s);
                    if (tri[p] + int(w[i].in >> p & 1) + int(w[j].in >> p & 1) > 2) {
                        ok = false;
                        break;
                    }
                }
                if (!ok)
                    continue;
                allow[i] |= flag(j);
                allow[j] |= flag(i);
                if (pc(c) <= 1 && !(w[i].full & w[j].m) && !(w[j].full & w[i].m)) {
                    together[i] |= flag(j);
                    together[j] |= flag(i);
                }
            }
    }
    // Three words through p leave either no triangle demand or a
    // single one that some edge between these three words could supply.
    bool triple(int p, L three) {
        int i = fst(three);
        three ^= flag(i);
        int j = fst(three), k = fst(three ^ flag(j));
        if ((w[i].m & w[j].m & w[k].m) != bit(p))
            return false;
        int d = tri[p] + int(w[i].in >> p & 1) + int(w[j].in >> p & 1) + int(w[k].in >> p & 1);
        return d == 2 || (d == 1 && ((three & together[i]) || (flag(k) & together[j])));
    }
    virtual void finish(L) {}
    L active[16]{};
    int by[16]{};
    void go(L set, L pool, int depth) {
        ++visits;
        ++stages[depth];
        if (depth == 12) {
            ++covers;
            finish(set);
            return;
        }
        int low = 200, k = -1;
        for (int i = 0; i < 16; ++i)
            if (by[i] < 3) {
                int g = count(pool & at[i]) - 3 + by[i];
                if (g < 0)
                    return;
                if (g < low) {
                    low = g;
                    k = i;
                }
            }
        assert(k >= 0);
        for (L t = pool & at[k]; t; t &= t - 1) {
            int i = fst(t);
            pool ^= flag(i);
            if (count(t) + by[k] < 3)
                return;
            L next = pool & allow[i];
            M m = w[i].m;
            bool ok = true;
            for (M v = m; v; v &= v - 1) {
                int p = first(v);
                if (by[p] == 2) {
                    if (!triple(p, active[p] | flag(i))) {
                        ok = false;
                        break;
                    }
                    next &= ~at[p];
                }
            }
            if (!ok)
                continue;
            for (M v = m; v; v &= v - 1) {
                int p = first(v);
                ++by[p];
                active[p] |= flag(i);
            }
            go(set | flag(i), next, depth + 1);
            for (M v = m; v; v &= v - 1) {
                int p = first(v);
                --by[p];
                active[p] ^= flag(i);
            }
        }
    }
};
