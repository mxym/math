#include "partial.hpp"
struct Plus : Model {
    M g[28]{};
    int selected[12]{};
    using E = pair<int, int>;
    vector<vector<E>> demand;
    vector<E> more;
    long long fixed = 0, optional = 0;
    long long h[70]{};
    bool ok(int i, int j) const {
        if (pc(g[i] >> 16) >= 4 || pc(g[j] >> 16) >= 4 || pc(g[i] & g[j]) >= 2)
            return false;
        for (M u = g[j]; u; u &= u - 1) {
            int v = first(u);
            if (pc(g[i] & g[v]) + int(g[i] >> v & 1) >= 2)
                return false;
        }
        for (M u = g[i]; u; u &= u - 1) {
            int v = first(u);
            if (pc(g[j] & g[v]) + int(g[j] >> v & 1) >= 2)
                return false;
        }
        return true;
    }
    void toggle(int i, int j) {
        g[i] ^= bit(j);
        g[j] ^= bit(i);
    }
    virtual void check() {}
    // Only disjoint words may be joined after all triangle demands
    // have been met. Extra degree and pair constraints are monotone.
    void choose(int k) {
        ++optional;
        check();
        for (int r = k; r < int(more.size()); ++r) {
            auto [i, j] = more[r];
            if (!ok(i, j))
                continue;
            toggle(i, j);
            choose(r + 1);
            toggle(i, j);
        }
    }
    void pay(int k) {
        if (k == int(demand.size())) {
            ++fixed;
            more.clear();
            for (int i = 16; i < 28; ++i)
                for (int j = 16; j < i; ++j)
                    if (!(g[i] & g[j] & 65535) && ok(i, j))
                        more.push_back({i, j});
            ++h[more.size()];
            choose(0);
            return;
        }
        for (auto [i, j] : demand[k])
            if (ok(i, j)) {
                toggle(i, j);
                pay(k + 1);
                toggle(i, j);
            }
    }
    void finish(L s) override {
        copy(a, a + 16, g);
        for (int i = 16; i < 28; ++i) {
            int x = fst(s);
            s ^= flag(x);
            selected[i - 16] = x;
            g[i] = w[x].m;
            for (M v = g[i]; v; v &= v - 1)
                g[first(v)] |= bit(i);
        }
        for (int i = 0; i < 28; ++i)
            for (int j = 0; j < i; ++j)
                if (pc(g[i] & g[j]) + int(g[i] >> j & 1) > 2)
                    return;
        demand.clear();
        for (int i = 0; i < 16; ++i) {
            int c = 0;
            for (M v = g[i]; v; v &= v - 1)
                c += pc(g[first(v)] & g[i]);
            if (c == 4)
                continue;
            assert(c == 2);
            vector<E> list;
            for (M v = g[i] & ~65535u; v; v &= v - 1)
                for (M u = v & (v - 1); u; u &= u - 1) {
                    int j = first(v), k = first(u);
                    if (ok(j, k))
                        list.emplace_back(j, k);
                }
            if (list.empty())
                return;
            demand.push_back(list);
        }
        sort(demand.begin(), demand.end(),
             [](const auto &x, const auto &y) { return x.size() < y.size(); });
        pay(0);
    }
};
