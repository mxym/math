#include "terminal.hpp"
struct Pair : End {
    int initial, keptRows, maxhits = 0;
    vector<array<Int, 44>> U;
    vector<Int> len, constant;
    vector<Mask> blocked;
    Int sum(const array<Int, 44> &v, Mask m) const {
        Int t = 0;
        for (; m; m &= m - 1)
            t += v[least(m)];
        return t;
    }
    bool pairOK(int i, int j) {
        auto x = options[i], y = options[j];
        int c = weight(x & y);
        if (c > 2)
            return false;
        if (c == 2) {
            int a = least(x & y), b = least((x & y) & ((x & y) - 1));
            if (weight(graph[a] & graph[b]) + (graph[a] >> b & 1) > 0)
                return false;
        }
        Int p = constant[i] + sum(U[i], y);
        bool edge = c < 2 && !(blocked[i] & y) && !(blocked[j] & x);
        for (int h = 0; h <= int(edge); ++h) {
            Big z = p - h * scale;
            Big det = Big(len[i]) * len[j] - z * z;
            if (det < 0)
                continue;
            if (rk >= 43 && det)
                continue;
            if (rk == 42) {
                if (det % scale || det / scale >= (Big(1) << 60))
                    throw logic_error("order 44 determinant");
                if (!square(Int(det / scale)))
                    continue;
            }
            return true;
        }
        return false;
    }

    vector<vector<char>> link;

    int demand[44]{};
    long long nodes = 0;
    // Branch on one remaining contact demand among the compatible rows.
    bool covers(vector<int> &pool, int need) {
        ++nodes;
        if (!need)
            return true;
        if (int(pool.size()) < need)
            return false;
        int u = -1, best = 999999;
        for (int i = 16; i < 44; ++i)
            if (demand[i]) {
                int hits = 0;
                for (int j : pool)
                    hits += options[j] >> i & 1;
                if (hits < demand[i])
                    return false;
                if (hits < best) {
                    best = hits;
                    u = i;
                }
            }
        if (u < 0)
            throw logic_error("degree");
        for (int j : pool)
            if (options[j] >> u & 1) {
                Mask blocked0 = 0;
                for (Mask t = options[j]; t; t &= t - 1)
                    if (--demand[least(t)] == 0)
                        blocked0 |= pt(least(t));
                vector<int> next;
                for (int k : pool)
                    if (link[j][k] && (k > j || !(options[k] >> u & 1)) && !(options[k] & blocked0))
                        next.push_back(k);

                if (covers(next, need - 1))
                    return true;

                for (Mask t = options[j]; t; t &= t - 1)
                    ++demand[least(t)];
            }
        return false;
    }
    bool last() override {
        int n = initial = int(options.size());
        len.resize(n);
        constant.resize(n);
        U.resize(n);
        blocked.resize(n);
        for (int i = 0; i < n; ++i) {
            auto m = options[i];
            project(m, U[i].data(), constant[i]);
            len[i] = 3 * scale + constant[i] + sum(U[i], m);
            blocked[i] = 0;
            for (int j = 0; j < 44; ++j)
                if (weight((graph[j] | pt(j)) & m) == 2)
                    blocked[i] |= pt(j);
        }
        link.assign(n, vector<char>(n));
        vector<int> hits(n);
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < i; ++j)
                if (pairOK(i, j)) {
                    ++hits[i];
                    ++hits[j];
                    link[i][j] = link[j][i] = 1;
                }
        keptRows = 0;
        maxhits = *max_element(hits.begin(), hits.end());
        int count[44]{};
        for (int i = 0; i < n; ++i)
            if (hits[i] >= 11) {
                ++keptRows;
                for (Mask x = options[i]; x; x &= x - 1)
                    ++count[least(x)];
            }
        for (int i = 16; i < 44; ++i)
            if (count[i] < (i < 28 ? 1 + pc(g[i] >> 16) : 3))
                return false;

        vector<int> pool;
        for (int i = 0; i < n; ++i)
            if (hits[i] >= 11)
                pool.push_back(i);
        for (int i = 16; i < 44; ++i)
            demand[i] = (i < 28 ? 1 + pc(g[i] >> 16) : 3);
        return covers(pool, 12);
    }
};
int main() {
    matchings();
    string z;
    int a;
    Int d;
    int index = 0;
    while (cin >> z) {
        Pair s;
        if (z != "live" || !(cin >> s.id >> s.kept >> a >> d) || a < 0 || a > 44)
            throw logic_error("malformed terminal header");
        for (auto &x : s.g)
            if (!(cin >> x) || x >= bit(28))
                throw logic_error("malformed row");
        for (int i = 0; i < 4; ++i)
            for (int j = i + 1; j < 4; ++j) {
                int &v = s.use[i][j];
                if (!(cin >> v) || v < 0 || v >= 24)
                    throw logic_error("malformed matching");
            }
        bool ok = s.terminal(a, d);
        if (s.bad || s.shortage || s.extended != s.initial)
            throw logic_error("failed to reproduce terminal");
        cout << index++ << " " << s.id << " " << s.kept << " " << a << " " << s.initial << " "
             << s.keptRows << " " << s.maxhits << " " << s.nodes << " " << ok << endl;
        if (ok)
            throw logic_error("unresolved case");
    }
}
