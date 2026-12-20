#include "determinant.hpp"
inline Mask pt(int i) { return Mask(1) << i; }
inline int weight(Mask v) { return __builtin_popcountll(v); }
inline int least(Mask v) { return __builtin_ctzll(v); }
struct End : Solver {
    Mask graph[44]{}, safe[44]{};
    Int inverse[44][44]{}, sums[44], linear[44], offset;
    Int scale;
    int rk;
    Mask excluded;
    Int nulls[44][44]{}, sum0[44]{};
    long long bad = 0, shortage = 0, proposals = 0, extended = 0;
    vector<Mask> options;
    void project(Mask mask, Int *v, Int &scalar) const {
        scalar = scale;
        for (int i = 0; i < 44; ++i) {
            v[i] = sums[i];
            for (Mask t = mask; t; t &= t - 1)
                v[i] -= inverse[i][least(t)];
            scalar -= v[i];
        }
        if (scalar % 9)
            throw logic_error("projection");
        scalar /= 9;
    }
    // Store d and the zero-padded d times inverse by successive bordering.
    // For a skipped pivot retain its projection for later null checks.
    void setup() {
        rk = 0;
        scale = 9;
        excluded = 0;
        for (int i = 0; i < 44; ++i) {
            sums[i] = 0;
            fill_n(inverse[i], 44, 0);
        }
        for (int k = 0; k < 44; ++k) {
            Mask m = graph[k] & (pt(k) - 1);
            Int u[44], v;
            project(m, u, v);
            Int a = 3 * scale + v;
            for (Mask t = m; t; t &= t - 1)
                a += u[least(t)];
            if (a < 0 || a >= bound)
                throw logic_error("bad terminal");
            if (a == 0) {
                excluded |= pt(k);
                continue;
            }
            Divide div(scale);
            for (int i = 0; i < k; ++i) {
                for (int j = 0; j <= i; ++j)
                    inverse[i][j] = inverse[j][i] = div(Big(a) * inverse[i][j] + Big(u[i]) * u[j]);
                if (u[i] <= -bound || u[i] >= bound)
                    throw logic_error("cross");
                inverse[i][k] = inverse[k][i] = -u[i];
            }
            inverse[k][k] = scale;
            scale = a;
            ++rk;
            for (int i = 0; i <= k; ++i) {
                Int v = accumulate(inverse[i], inverse[i] + k + 1, Int(0));
                if (v % 9)
                    throw logic_error("sums");
                sums[i] = v / 9;
            }
        }
        for (Mask t = excluded; t; t &= t - 1) {
            int i = least(t);
            project(graph[i], nulls[i], sum0[i]);
        }
        Int v = scale - accumulate(sums, sums + 44, Int(0));
        if (v % 9)
            throw logic_error("offset");
        offset = 3 * scale + v / 9;
        for (int i = 0; i < 44; ++i)
            linear[i] = 2 * sums[i] - inverse[i][i];
    }
    void row(Mask mask) {
        ++proposals;
        for (Mask s = excluded; s; s &= s - 1) {
            int i = least(s);
            Big x = sum0[i] - ((mask >> i & 1) ? scale : 0);
            for (Mask t = mask; t; t &= t - 1)
                x += nulls[i][least(t)];
            if (x)
                return;
        }
        Big v = offset;
        for (Mask s = mask; s; s &= s - 1) {
            int i = least(s);
            v += linear[i];
            for (Mask t = s & (s - 1); t; t &= t - 1)
                v -= 2 * inverse[i][least(t)];
        }
        if (v < 0 || (rk == 44 && v != 0))
            return;
        if (v >= (Big(1) << 60))
            throw logic_error("terminal length");
        if (rk == 43 && !square(Int(v)))
            return;
        ++extended;
        options.push_back(mask);
    }
    // Choose one contact on each negative class, then 1 to 5 contacts
    // among the positive extras. Track closed-neighbourhood hits.
    void add(int k, Mask free, Mask one, Mask two, Mask mask) {
        if (k > 4)
            row(mask);
        if (k == 9)
            return;
        Mask next = free & (k < 4 ? (Mask(15) << (28 + 4 * k)) : (Mask(4095) << 16));
        for (Mask s = next; s; s &= s - 1) {
            int i = least(s);
            Mask hit = pt(i) | graph[i];
            if (hit & two)
                continue;
            Mask pool = free & safe[i];
            if (k >= 4)
                pool &= ~(pt(i + 1) - 1);
            add(k + 1, pool, one | hit, two | (one & hit), mask | pt(i));
        }
    }
    virtual bool last() { return true; }
    bool terminal(int r, Int d) override {
        for (int i = 0; i < 28; ++i)
            graph[i] = g[i];
        for (int i = 0; i < 16; ++i) {
            graph[28 + i] = 0;
            for (int j = 0; j < 16; ++j) {
                if (i / 4 == j / 4 && i != j) {
                    graph[28 + i] |= pt(j);
                    graph[j] |= pt(i + 28);
                }
                if (neg(i, j))
                    graph[28 + i] |= pt(j + 28);
            }
        }
        for (int i = 0; i < 44; ++i) {
            safe[i] = 0;
            for (int j = 0; j < 44; ++j)
                if (i != j) {
                    int z = weight(graph[i] & graph[j]) + int(graph[i] >> j & 1);
                    if (z > 2) {
                        ++bad;
                        return false;
                    }
                    if (z < 2)
                        safe[i] |= pt(j);
                }
        }
        setup();
        if (r != rk || scale != d)
            throw logic_error("disagree");
        options.clear();
        add(0, pt(44) - 1, 0, 0, 0);
        int cnt[44]{};
        for (Mask m : options)
            for (Mask s = m; s; s &= s - 1)
                ++cnt[least(s)];
        for (int i = 16; i < 44; ++i)
            if (cnt[i] < (i < 28 ? 1 + pc(g[i] >> 16) : 3)) {
                ++shortage;
                return false;
            }
        return last();
    }
};
