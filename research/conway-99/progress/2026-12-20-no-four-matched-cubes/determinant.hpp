#include "uniform.hpp"
#include <cmath>
#include <stdexcept>
using Int = int64_t;
using Big = __int128_t;
using Mask = uint64_t;
constexpr Int bound = Int(1) << 52;
bool square(Int d) {
    if (d < 0)
        return false;
    Int s = Int(sqrt((double)d));
    while (s * s > d)
        --s;
    while ((s + 1) * (s + 1) <= d)
        ++s;
    return s * s == d;
}
// Faster quotient guess using unsigned arithmetic. Either implementation
// must satisfy the same exact signed multiplication and range checks.
struct Divide {
    Int d;
    Mask inv = 1;
    int shift = 0;
    Divide(Int n) : d(n) {
        if (d <= 0 || d >= bound)
            throw logic_error("bad scale");
#ifndef SIMPLE
        shift = __builtin_ctzll(d);
        Mask x = Mask(d) >> shift;
        inv = (3 * x) ^ 2;
        for (int i = 0; i < 4; ++i)
            inv *= 2 - x * inv;
#endif
    }
    inline Int operator()(Big a) const {
#ifdef SIMPLE
        Int q = Int(a / d);
#else
        Int q = Int(Mask(__uint128_t(a) >> shift) * inv);
#endif
        if (q >= bound || q <= -bound || Big(q) * d != a)
            throw logic_error("nonexact step");
        return q;
    }
};
template <int N> struct State {
    Int a[N][N];
    Int d;
    int rank;
    bool pivot(int m, int n) {
        for (int k = 0; k < m; ++k) {
            Int h = a[k][k];
            if (h < 0)
                return false;
            if (h == 0) {
                for (int i = k + 1; i < n; ++i)
                    if (a[i][k])
                        return false;
                continue;
            }
            Divide div(d);
            for (int i = k + 1; i < n; ++i) {
                Int z = a[i][k];
                Big t = Big(h) * a[i][i] - Big(z) * z;
                if (t < 0)
                    return false;
                a[i][i] = div(t);
                for (int j = k + 1; j < i; ++j)
                    a[i][j] = div(Big(h) * a[i][j] - Big(z) * a[j][k]);
            }
            d = h;
            ++rank;
        }
        return true;
    }
};
using Perm = array<int, 4>;
array<Perm, 24> permutations;
void matchings() {
    Perm p{0, 1, 2, 3};
    int j = 0;
    do {
        permutations[j++] = p;
    } while (next_permutation(p.begin(), p.end()));
    assert(j == 24);
}
struct Stats {
    long long p28 = 0, p32 = 0, p36 = 0, triples = 0, p40 = 0, quad = 0, p44 = 0, r44 = 0, sq = 0,
              less = 0, live = 0;
    void show() {
        cout << ' ' << p28 << ' ' << p32 << ' ' << p36 << ' ' << triples << ' ' << p40 << ' ' << quad
             << ' ' << p44 << ' ' << r44 << ' ' << sq << ' ' << less << ' ' << live;
    }
};
struct Solver : Canon, Stats {
    State<44> base;
    int use[4][4]{};
    vector<int> maps[4][4];

    virtual bool terminal(int, Int) { return true; }
    bool neg(int i, int j) const {
        if (i / 4 == j / 4)
            return false;
        if (i > j)
            swap(i, j);
        return permutations[use[i / 4][j / 4]][i % 4] == j % 4;
    }
    // The 28-site elimination is shared. Only the matching entries in
    // the remaining principal block must be supplied before continuing.
    template <int N> bool sub(int mask) {
        State<N> t;
        t.rank = base.rank;
        t.d = base.d;
        int order[N], count = 0;
        for (int v = mask; v; v &= v - 1) {
            int h = 4 * first(v);
            for (int j = 0; j < 4; ++j)
                order[count++] = h + j;
        }
        assert(count == N);
        for (int i = 0; i < N; ++i)
            for (int j = 0; j <= i; ++j) {
                int x = order[i], y = order[j];
                t.a[i][j] = base.a[28 + x][28 + y] - (neg(x, y) ? base.d : 0);
            }
        if (!t.pivot(N, N))
            return false;
        if constexpr (N == 16) {
            ++p44;
            if (t.rank == 44) {
                ++r44;
                if (!square(t.d))
                    return true;
                ++sq;
            } else
                ++less;
            if (terminal(t.rank, t.d)) {
                ++live;
                cerr << "live " << id << " " << kept << " " << t.rank << " " << t.d;
                for (int i = 0; i < 28; ++i)
                    cerr << " " << g[i];
                for (int i = 0; i < 4; ++i)
                    for (int j = i + 1; j < 4; ++j)
                        cerr << " " << use[i][j];
                cerr << endl;
            }
        }
        return true;
    }
    int tripleMask, ai[6], aj[6];

    M triMask[4][24][24]{}, done[4][24][24]{};
    bool validTriple(int mask) {
        int u = first(mask), v = first(mask & ~bit(u)), w = first(mask & ~(bit(u) | bit(v)));
        int x = use[u][v], y = use[u][w], z = use[v][w], j = 6 - u - v - w;
        if (!(done[j][x][y] & bit(z))) {
            done[j][x][y] |= bit(z);
            ++triples;
            if (sub<12>(mask)) {
                ++p40;
                triMask[j][x][y] |= bit(z);
            }
        }
        return triMask[j][x][y] & bit(z);
    }
    void complete(int k) {
        if (k == 6) {
            ++quad;
            sub<16>(15);
            return;
        }
        int u = ai[k], v = aj[k];
        for (int x : maps[u][v]) {
            use[u][v] = x;
            if (k == 2 && !validTriple(tripleMask))
                continue;
            bool ok = true;
            for (int i = 3; i < k; ++i)
                if (!validTriple(bit(u) | bit(v) | bit(ai[i]) | bit(aj[i]))) {
                    ok = false;
                    break;
                }
            if (ok)
                complete(k + 1);
        }
    }
    void solve() override {

        for (int i = 0; i < 44; ++i) {
            for (int j = 0; j <= i; ++j) {
                bool edge = i < 28 ? (g[i] >> j & 1) : (j < 16 && (i - 28) / 4 == j / 4 && i - 28 != j);
                base.a[i][j] = 1 + 27 * (i == j) - 9 * edge;
            }
        }
        base.d = 9;
        base.rank = 0;
        if (!base.pivot(28, 44))
            return;
        ++p28;
        for (int i = 0; i < 4; ++i)
            if (!sub<4>(bit(i)))
                return;
        ++p32;
        for (int i = 0; i < 4; ++i)
            for (int j = i + 1; j < 4; ++j) {
                auto &a = maps[i][j];
                a.clear();
                for (int k = 0; k < 24; ++k) {
                    use[i][j] = k;
                    if (sub<8>(bit(i) | bit(j)))
                        a.push_back(k);
                }
                if (a.empty())
                    return;
            }
        ++p36;
        for (auto &a : done)
            for (auto &v : a)
                fill_n(v, 24, 0);
        for (auto &a : triMask)
            for (auto &v : a)
                fill_n(v, 24, 0);
        int b = -1, score = 1000000;
        for (int i = 0; i < 4; ++i) {
            int n = 1;
            for (int j = 0; j < 4; ++j)
                if (i != j)
                    for (int k = j + 1; k < 4; ++k)
                        if (k != i)
                            n *= maps[j][k].size();
            if (n < score)
                score = n, b = i;
        }
        int m = 0;
        for (int side = 0; side <= 1; ++side)
            for (int i = 0; i < 4; ++i)
                for (int j = i + 1; j < 4; ++j)
                    if ((i == b || j == b) == bool(side)) {
                        ai[m] = i;
                        aj[m++] = j;
                    }
        tripleMask = 15 ^ bit(b);
        complete(0);
    }
};
