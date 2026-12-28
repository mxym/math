// Rank-independent test of an induced 35-site core. C++17 with signed __int128.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using namespace std;
using Mask = uint64_t;
using Int = int64_t;
using Wide = __int128_t;
constexpr int core = 35, room = 56;
using Column = array<Int, room>;
using Demand = array<array<int, room>, room>;
void require(bool condition) {
    if (!condition)
        throw runtime_error("unexpected state or insufficient search space");
}
inline int size_of(Mask x) { return __builtin_popcountll(x); }
inline int first(Mask x) { return __builtin_ctzll(x); }
constexpr Mask bit(int i) { return Mask(1) << i; }
constexpr Int cap = Int(1) << 50;
Int exact(Wide n, Int d) {
    require(d > 0 && n % d == 0);
    Wide z = n / d;
    require(-cap < z && z < cap);
    return Int(z);
}

// The faster quotient guess is always checked by signed multiplication.
struct Divide {
    Int d;
    Mask inverse = 1;
    int shift = 0;
    Divide(Int n) : d(n) {
        require(d > 0 && d < cap);
#ifndef SIMPLE
        shift = __builtin_ctzll(d);
        Mask x = Mask(d) >> shift;
        inverse = (3 * x) ^ 2;
        for (int j = 0; j < 4; ++j)
            inverse *= 2 - x * inverse;
#endif
    }
    inline Int operator()(Wide a) const {
#ifdef SIMPLE
        return exact(a, d);
#else
        Int q = Int(Mask(__uint128_t(a) >> shift) * inverse);
        require(q > -cap && q < cap && Wide(q) * d == a);
        return q;
#endif
    }
};
Int sum_on(const Column &v, Mask m) {
    Int answer = 0;
    while (m) {
        answer += v[first(m)];
        m &= m - 1;
    }
    return answer;
}

// For M=3I-A+J/9 keep a positive definite principal block.
// d=9 det(M_block), B=d M_block^{-1}, padded by zeros on omitted indices.
struct Frame {
    int k = 0;
    Int d = 9;
    Column B[room], sums;
    Int border(Mask m, Column &u, Int &r) const {
        require(size_of(m) <= 14 && (m >> k) == 0);
        Int s = 0;
        for (int i = 0; i < k; ++i) {
            u[i] = sums[i] - sum_on(B[i], m);
            s += u[i];
        }
        require((d - s) % 9 == 0);
        r = (d - s) / 9;
        return 3 * d + r + sum_on(u, m);
    }
    void extend(Frame &child, Int a, const Column &u) const {
        require(k + 1 < room && 0 <= a && a < cap);
        Divide divide(d);
        child.k = k + 1;
        child.d = a ? a : d;
        for (int i = 0; i < k; ++i) {
            for (int j = 0; j <= i; ++j)
                child.B[i][j] = child.B[j][i] =
                    a ? divide(Wide(a) * B[i][j] + Wide(u[i]) * u[j]) : B[i][j];
            Int off = a ? -u[i] : 0;
            require(-cap < off && off < cap);
            child.B[i][k] = child.B[k][i] = off;
        }
        child.B[k][k] = a ? d : 0;
        for (int i = 0; i <= k; ++i) {
            Int s = accumulate(child.B[i].begin(), child.B[i].begin() + k + 1, Int(0));
            require(s % 9 == 0);
            child.sums[i] = s / 9;
        }
    }
};

struct Option {
    Mask m;
    Int a;
};
struct Test {
    Mask adj[room]{};
    Frame frame[room];
    vector<Option> choices[room];
    long long nodes = 0;
    int largest = 0;

    // Compute all remaining common-neighbour counts. Upper triangle only.
    void demands(int k, Demand &D) const {
        for (int i = 0; i < k; i++) {
            require(!(adj[i] & bit(i)) && (adj[i] >> k) == 0);
            for (int j = i; j < k; j++) {
                D[i][j] = (i == j ? 14 : 2 - int((adj[i] >> j) & 1)) - size_of(adj[i] & adj[j]);
                require(D[i][j] >= 0);
            }
        }
    }

    void generate(const Demand &D, Mask m, int h, int z, int from) {
        if (!h && !z) {
            Column u;
            Int r;
            Int a = frame[core].border(m, u, r);
            require(a < cap);
            if (a >= 0)
                choices[core].push_back({m, a});
            return;
        }
        int end = h ? 24 : 35;
        for (int i = from; i < end; i++) {
            if (end - i < (h ? h : z))
                break;
            bool ok = true;
            for (Mask q = m; q; q &= q - 1)
                if (!D[first(q)][i]) {
                    ok = false;
                    break;
                }
            if (!ok)
                continue;
            // Only old closed neighbourhoods containing i have gained an entry.
            Mask t = m | bit(i);
            for (Mask q = adj[i] | bit(i); q; q &= q - 1) {
                int v = first(q);
                if (size_of((adj[v] | bit(v)) & t) > 2) {
                    ok = false;
                    break;
                }
            }
            if (ok)
                generate(D, t, h - (h > 0), z - (h == 0), h == 1 ? 24 : i + 1);
        }
    }

    // True requests the complete second-stage test. In particular, a
    // node limit or a satisfied H,H block never eliminates a graph.
    bool special(int k) {
        ++hnode;
        if (hnode > 1500)
            return true;
        const vector<Option> &old = choices[k];
        require(k + 1 < room && old.size() < (1u << 26));
        int C[8][8]{};
        for (const auto &o : old) {
            Mask A = (o.m >> 16) & 255;
            for (Mask x = A; x; x &= x - 1)
                for (Mask y = x & (x - 1); y; y &= y - 1)
                    ++C[first(x)][first(y)];
        }
        int minimum = 100000000;
        Mask request = 0, last = 0;
        for (int i = 0; i < 8; i++)
            for (int j = i + 1; j < 8; j++) {
                int r = 2 - size_of(adj[i + 16] & adj[j + 16]);
                if (r == 0)
                    continue;
                require(r > 0);
                if (C[i][j] < r)
                    return false;
                if (C[i][j] < minimum) {
                    minimum = C[i][j];
                    request = bit(i + 16) | bit(j + 16);
                }
            }
        if (!request)
            return true;
        Demand D;
        demands(k, D);
        for (int i = 0; i < k; ++i)
            if (D[i][i] == 1)
                last |= bit(i);
        const Frame &s = frame[k];
        const Divide divide(s.d);
        for (const auto &y : old) {
            if ((y.m & request) != request)
                continue;
            Column u;
            Int r;
            require(s.border(y.m, u, r) == y.a);
            Mask full = 0;
            for (int i = 0; i < k; i++) {
                int v = size_of((adj[i] | bit(i)) & y.m);
                require(v <= 2);
                if (v == 2)
                    full |= bit(i);
            }

            auto &next = choices[k + 1];
            next.clear();
            for (const auto &q : old) {
                Mask common = q.m & y.m;
                int c = size_of(common);
                if (c > 2 || (common & last))
                    continue;
                if (c == 2 && D[first(common)][first(common & (common - 1))] < 2)
                    continue;

                Int prod = r + sum_on(u, q.m);
                auto append = [&](bool edge) {
                    Int w = prod - (edge ? s.d : 0);
                    Wide det = Wide(y.a) * q.a - Wide(w) * w;
                    if (det < 0)
                        return;
                    Int a = y.a ? divide(det) : q.a;
                    next.push_back({q.m | (edge ? bit(k) : 0), a});
                };
                append(false);
                if (c == 2 || (q.m & full) || size_of(q.m) == 14 || size_of(y.m) == 14)
                    continue;
                bool ok = true;
                for (Mask a = y.m; a; a &= a - 1) {
                    int i = first(a);
                    if (size_of((adj[i] | bit(i)) & q.m) >= 2) {
                        ok = false;
                        break;
                    }
                }
                if (ok)
                    append(true);
            }

            s.extend(frame[k + 1], y.a, u);
            adj[k] = y.m;
            for (Mask a = y.m; a; a &= a - 1)
                adj[first(a)] |= bit(k);
            const bool found = special(k + 1);
            for (Mask a = y.m; a; a &= a - 1)
                adj[first(a)] ^= bit(k);
            if (found)
                return true;
        }

        return false;
    }
    int hnode = 0;
    void visit(int k) {
        ++nodes;
        largest = max(largest, k);
        const vector<Option> &old = choices[k];
        if (old.size() < unsigned(99 - k))
            return;
        require(old.size() < (1u << 26));
        Demand D, count{};
        demands(k, D);
        for (const auto &q : old) {
            for (Mask a = q.m; a; a &= a - 1)
                for (Mask b = a; b; b &= b - 1)
                    ++count[first(a)][first(b)];
        }
        Mask request = 0, last = 0;
        int minimum = 1 << 27;
        for (int i = 0; i < k; i++) {
            if (D[i][i] == 1)
                last |= bit(i);
            for (int j = i; j < k; j++) {
                if (count[i][j] < D[i][j])
                    return;
                if (D[i][j] && count[i][j] < minimum) {
                    minimum = count[i][j];
                    request = bit(i) | bit(j);
                }
            }
        }
        // A size limit or a fully satisfied demand matrix must never certify a branch.
        require(request && k + 1 < room);

        const Frame &s = frame[k];
        const Divide divide(s.d);
        for (const auto &y : old) {
            if ((y.m & request) != request)
                continue;
            Column u;
            Int r;
            require(s.border(y.m, u, r) == y.a);
            Mask full = 0;
            for (int i = 0; i < k; i++) {
                int v = size_of((adj[i] | bit(i)) & y.m);
                require(v <= 2);
                if (v == 2)
                    full |= bit(i);
            }

            auto &next = choices[k + 1];
            next.clear();
            for (const auto &q : old) {
                Mask common = q.m & y.m;
                int c = size_of(common);
                if (c > 2 || (common & last))
                    continue;
                if (c == 2 && D[first(common)][first(common & (common - 1))] < 2)
                    continue;

                Int prod = r + sum_on(u, q.m);
                auto append = [&](bool edge) {
                    Int w = prod - (edge ? s.d : 0);
                    Wide det = Wide(y.a) * q.a - Wide(w) * w;
                    if (det < 0)
                        return;
                    Int a = y.a ? divide(det) : q.a;
                    next.push_back({q.m | (edge ? bit(k) : 0), a});
                };
                append(false);
                if (c == 2 || (q.m & full) || size_of(q.m) == 14 || size_of(y.m) == 14)
                    continue;
                bool ok = true;
                for (Mask a = y.m; a; a &= a - 1) {
                    int i = first(a);
                    if (size_of((adj[i] | bit(i)) & q.m) >= 2) {
                        ok = false;
                        break;
                    }
                }
                if (ok)
                    append(true);
            }
            if (next.size() < unsigned(98 - k))
                continue;
            s.extend(frame[k + 1], y.a, u);
            adj[k] = y.m;
            for (Mask a = y.m; a; a &= a - 1)
                adj[first(a)] |= bit(k);
            visit(k + 1);
            for (Mask a = y.m; a; a &= a - 1)
                adj[first(a)] ^= bit(k);
        }
    }

    void run() {
        Demand D;
        demands(core, D);
        for (int k = 0; k < core; k++) {
            Mask m = adj[k] & (bit(k) - 1);
            Int r;
            Column u;
            Int a = frame[k].border(m, u, r);
            if (a < 0)
                return;
            frame[k].extend(frame[k + 1], a, u);
        }
        for (int p = 0; p < 8; p++)
            for (int q = 8; q < 16; q++)
                if (D[p][q])
                    for (int h = 0; h <= 5; h++)
                        generate(D, bit(p) | bit(q), h, h + 1, h ? 16 : 24);
        visit(core);
    }
};

