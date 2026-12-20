#include "hull.hpp"
struct Canon : Plus {
    vector<array<int, 16>> group;
    vector<array<int, 12>> stabilizer;
    long long kept = 0, nbases = 0;
    void load(int j) {
        id = j;
        for (int i = 0; i < 16; ++i)
            cin >> a[i];
        int n;
        cin >> n;
        assert(cin && n >= 1 && n <= 576);
        group.resize(n);
        for (auto &p : group) {
            for (int &t : p)
                cin >> t;
            assert(cin &&
                   is_permutation(
                       p.begin(), p.end(),
                       array<int, 16>{0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15}.begin()));
            for (int u = 0; u < 16; ++u)
                for (int v = 0; v < u; ++v)
                    assert((a[u] >> v & 1) == (a[p[u]] >> p[v] & 1));
        }
        prep();
    }
    // Minimize the set of twelve words, then the extra graph under
    // the stabilizer of that set. The cache refers to the last word set.
    bool minimum() {
        L subset = 0;
        for (int i = 0; i < 12; ++i)
            subset |= flag(selected[i]);
        M row[12];
        for (int i = 0; i < 12; ++i)
            row[i] = w[selected[i]].m;
        if (!is_sorted(row, row + 12))
            throw logic_error("word order");
        if (last != subset) {
            last = subset;
            passes = true;
            stabilizer.clear();
            for (const auto &p : group) {
                M next[12];
                array<int, 12> pos;
                for (int j = 0; j < 12; ++j) {
                    M u = 0;
                    for (M v = row[j]; v; v &= v - 1)
                        u |= bit(p[first(v)]);
                    next[j] = u;
                    pos[j] = int(lower_bound(row, row + 12, u) - row);
                }
                sort(next, next + 12);
                if (lexicographical_compare(next, next + 12, row, row + 12)) {
                    passes = false;
                    break;
                }
                if (equal(next, next + 12, row))
                    stabilizer.push_back(pos);
            }
            if (passes)
                ++nbases;
        }
        if (!passes)
            return false;
        if (stabilizer.size() < 2)
            return true;
        M E[12];
        for (int i = 0; i < 12; ++i)
            E[i] = g[16 + i] >> 16;
        for (auto &p : stabilizer) {
            for (int i = 0; i < 12; ++i) {
                M v = E[p[i]], d = 0;
                for (int j = 0; j < 12; ++j)
                    if (v >> p[j] & 1)
                        d |= bit(j);
                if (d < E[i])
                    return false;
                if (d > E[i])
                    break;
            }
        }
        return true;
    }
    L last = 0;
    bool passes = false;
    void check() override {
        if (minimum()) {
            ++kept;
            solve();
        }
    }
    virtual void solve() {}
};
