#if defined(__aarch64__) && !defined(SCALAR) && defined(__ARM_NEON) &&                                 \
    __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__
#define C99_VECTOR
#include <arm_neon.h>
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <stdexcept>
#include <utility>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <numeric>
#include <unordered_set>
#include <vector>
#include <type_traits>
#include <cstdlib>
using namespace std;
using u64 = uint64_t;

inline int md(int x) {
    int t = x % 7;
    return t < 0 ? t + 7 : t;
}
const int inv7[7] = {0, 1, 4, 5, 2, 3, 6};
constexpr int yy[10] = {2, 2, 4, 4, 6, 6, 1, 3, 5, 7}, mate[10] = {5, 2, 1, 4, 3, 0, -1, -1, -1, -1};
constexpr int nn = 8; // N label 2 (7+2-1)
inline u64 bit(int i) { return 1ULL << i; }

inline int pc(u64 a) { return __builtin_popcountll(a); }
vector<pair<int, int>> edges;
int ei[10][10], deg_[10];
unordered_set<u64> been;
vector<u64> reps;
vector<array<int, 39>> maps_;
int lab = 0;
void alld(int v, u64 m) {
    if (v == 10) {
        lab++;
        if (been.count(m))
            return;
        u64 mn = m;
        for (auto &s : maps_) {
            u64 w = 0;
            for (u64 k = m; k; k &= k - 1)
                w |= bit(s[__builtin_ctzll(k)]);
            been.insert(w);
            mn = min(mn, w);
        }
        reps.push_back(mn);
        return;
    }
    auto sub = [&](auto &&self, int g, int d, u64 cur) -> void {
        if (!d) {
            alld(v + 1, cur);
            return;
        }
        for (int j = g; j <= 10 - d; j++)
            if (ei[v][j] >= 0 && deg_[j] < 3) {
                deg_[j]++;
                self(self, j + 1, d - 1, cur | bit(ei[v][j]));
                deg_[j]--;
            }
    };
    sub(sub, v + 1, 3 - deg_[v], m);
}
void catalog() {
    memset(ei, -1, sizeof(ei));
    for (int i = 0; i < 10; i++)
        for (int j = i + 1; j < 10; j++)
            if (yy[i] != yy[j] && mate[i] != j) {
                ei[i][j] = ei[j][i] = edges.size();
                edges.emplace_back(i, j);
            }
    for (int a : {1, 3, 5, 7})
        for (int b : {2, 4, 6})
            for (int c : {2, 4, 6})
                if (c != b) {
                    int f[8];
                    for (int i = 0; i < 8; i++)
                        f[i] = ((i & 1) ? a : 0) ^ ((i & 2) ? b : 0) ^ ((i & 4) ? c : 0);
                    int perm[10];
                    for (int i = 0; i < 10; i++) {
                        int j = 0;
                        for (; j < 10; j++)
                            if (yy[j] == f[yy[i]] && (i >= 6 || yy[mate[j]] == f[yy[mate[i]]]))
                                break;
                        assert(j < 10);
                        perm[i] = j;
                    }
                    array<int, 39> u;
                    for (int i = 0; i < 39; i++)
                        u[i] = ei[perm[edges[i].first]][perm[edges[i].second]];
                    maps_.push_back(u);
                }
    assert(edges.size() == 39 && maps_.size() == 24);
    alld(0, 0);
    sort(reps.begin(), reps.end());
    assert(lab == 800427);
    cerr << "Catalogue size " << reps.size() << "\n";
}

struct Base {
    u64 adj[40]{};
    void add(int i, int j) {
        adj[i] |= bit(j);
        adj[j] |= bit(i);
    }
    void init(u64 desc) {
        for (int i = 1; i < 8; i++)
            for (int j = 1; j < 8; j++)
                if (pc(i & j) & 1)
                    add(i - 1, 6 + j);
        for (int y = 0; y < 10; y++) {
            add(0, 29 + y);
            add(6 + yy[y], 29 + y);
            if (mate[y] > y)
                add(29 + y, 29 + mate[y]);
        }
        int z = 14;
        for (int n = 0; n < 39; n++)
            if (desc & bit(n)) {
                add(z, 29 + edges[n].first);
                add(z, 29 + edges[n].second);
                z++;
            }
        assert(z == 29);
    }

    int r = 0, b[40], ord[40], k = 0, M[40][40]{}, R[40][40]{}, rel[40][40]{}, disc = 1, dr;
    void prepare(u64 desc) {
        init(desc);
        for (int i = 0; i < 39; i++) {
            for (int j = 0; j < 39; j++)
                if (i != j)
                    M[i][j] = 4 - ((adj[i] >> j) & 1);
        }
        int N = 39;
        int X[40][80]{};

        for (int i = 0; i < N; i++) {
            copy(M[i], M[i] + N, X[i]);
            X[i][N + i] = 1;
        }
        for (int j = 0; j < N; j++) {
            int u = r;
            while (u < N && !X[u][j])
                u++;
            if (u == N) {
                ord[k++] = j;
                continue;
            }
            swap(X[u], X[r]);
            b[r] = j;
            int d = inv7[X[r][j]];
            for (int i = 0; i < 2 * N; i++)
                X[r][i] = X[r][i] * d % 7;
            for (int a = 0; a < N; a++)
                if (a != r && X[a][j]) {
                    int z = 7 - X[a][j];
                    for (int i = 0; i < 2 * N; i++)
                        X[a][i] = (X[a][i] + z * X[r][i]) % 7;
                }
            r++;
        }
        assert(r + k == N);
        for (int i = 0; i < r; i++)
            for (int j = 0; j < 2 * r; j++)
                X[i][j] = j < r ? M[b[i]][b[j]] : j == i + r;
        for (int j = 0; j < r; j++) {
            int u = j;
            while (u < r && !X[u][j])
                u++;
            assert(u < r);
            if (u != j)
                disc = 7 - disc, swap(X[u], X[j]);
            int a = X[j][j];
            disc = disc * a % 7;
            for (int i = 0; i < 2 * r; i++)
                X[j][i] = X[j][i] * inv7[a] % 7;
            for (int v = 0; v < r; v++)
                if (v != j && X[v][j]) {
                    int h = 7 - X[v][j];
                    for (int i = 0; i < 2 * r; i++)
                        X[v][i] = (X[v][i] + X[j][i] * h) % 7;
                }
        }
        for (int i = 0; i < r; i++)
            for (int j = 0; j < r; j++)
                R[b[i]][b[j]] = X[i][j + r];
        dr = (disc == 1 || disc == 2 || disc == 4 ? 1 : -1);
        for (int l = 0; l < k; l++) {
            int v = ord[l];
            rel[l][v] = 1;
            for (int i = 0; i < N; i++) {
                int x = 0;
                for (int j = 0; j < N; j++)
                    x += R[i][j] * M[j][v];
                rel[l][i] = md(rel[l][i] - x);
            }
        }
    }
};

// Integer Schur complements for the real projection.
using Mask = uint64_t;
using Int = int64_t;
using Wide = __int128_t;
constexpr int room = 56;
using Column = array<Int, room>;
using Demand = array<array<int, room>, room>;
void require(bool condition) {
    if (!condition)
        throw runtime_error("unexpected state or insufficient search space");
}
inline int size_of(Mask x) { return __builtin_popcountll(x); }
inline int first(Mask x) { return __builtin_ctzll(x); }
constexpr Int cap = Int(1) << 51;
Int exact(Wide n, Int d) {
    require(d > 0 && n % d == 0);
    Wide z = n / d;
    require(-cap < z && z < cap);
    return Int(z);
}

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
        child.k = k + 1;
        child.d = a ? a : d;
        for (int i = 0; i < k; ++i) {
            for (int j = 0; j < k; ++j)
                child.B[i][j] = a ? exact(Wide(a) * B[i][j] + Wide(u[i]) * u[j], d) : B[i][j];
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

using U = uint64_t;
#ifdef NDEBUG
#error "Keep assertions enabled"
#endif

struct Rem {
    U once = 0, twice = 0;
    bool ok(U m) const { return !(m & ~(once | twice)); }
    Rem use(U m) const { return {(once & ~m) | (twice & m), twice & ~m}; }
};
struct Proj {
    Column u;
    Int r, a;
};
struct Row {
    U m, near, sat;
    unsigned char a[7], h, z, l, coef[39], beta;
    int g;
};
using Id = uint32_t;
using List = vector<Id>;
struct Key {
    uint32_t near, id;
    uint16_t zz;
    uint8_t xy;
    uint16_t lift;
    uint32_t tight;
};
struct alignas(16) Batch {
    uint32_t mask[16]{}, tight[16]{}, xy0[16]{}, xy1[16]{}, ids[16]{};
};
struct Block {
    vector<Batch> v;
    unsigned sz = 0;
    void add(const Key &x, const Row &w) {
        if ((sz >> 4) == v.size())
            v.emplace_back();
        auto &b = v[sz >> 4];
        int i = sz & 15;
        b.mask[i] = x.near;
        b.tight[i] = x.tight;
        b.xy0[i] = w.a[2] - 14 + ((w.a[3] - 14) << 8) + ((w.a[4] - 14) << 16) + ((w.a[5] - 29) << 24);
        b.xy1[i] = (w.a[6] - 29) + (int(w.h) << 8) + (int(w.z) << 16) + (int(w.l) << 24);
        b.ids[i] = x.id;
        sz++;
    }
    void clear() { sz = 0; }
};
struct Tables {
    uint8_t xy[48], zz[456], beta[8];
};
struct Search : Base {
    Frame f[40];
    U bad[39]{};
    int tot[40]{}, rsum[4]{};
    vector<Proj> projections;
    vector<Row> rows;
    List parts[8][3];
    long long pairN = 0, Ucnt = 0, Vcnt = 0, core4 = 0, levels[10]{}, pass = 0;
    Rem quota;
    int number, mode = 0, ray[4]{}, firstRay = 0;
    // Modes 2/3 are planes, 5/4 are ternary with zero/nonzero old radical.
    // Nonzero image of the old radical in the ternary complement.
    void generator() {
        int c = 0;
        for (int u = 1; u < 2401; u++) {
            int x = u, v[4], t[3]{};
            for (int i = 0; i < 4; i++) {
                v[i] = x % 7;
                x /= 7;
            }
            int j = 0;
            while (!v[j])
                j++;
            if (v[j] != 1)
                continue;
            for (int l = 0; l < 4; l++) {
                int p = ord[l];
                t[0] += v[l] * (p < 7 ? 1 : p < 14 ? -1 : 0);
                t[1] += v[l] * (p < 14 ? 4 : p < 29 ? 1 : 0);
                t[2] += v[l] * (p == 0 ? 4 : int((adj[0] >> p) & 1));
            }
            if (t[0] % 7 || t[1] % 7 || t[2] % 7)
                continue;
            c++;
            firstRay = j;
            copy(v, v + 4, ray);
        }
        require(c == 1);
    }
    bool phase(int ci, int md) {
        number = ci;
        prepare(reps[ci]);
        require(r == 35 || r == 36);
        if (r == 36 && md != 1)
            return false;
        mode = r == 36 ? (dr == 1 ? 2 : 3) : (md == 1 ? 5 : 4);
        if (mode == 4)
            generator();
        sym();
        for (int i = 0; i < 39; i++) {
            for (int j = 0; j < 39; j++) {
                if (i != j && int((adj[i] >> j) & 1) + pc(adj[i] & adj[j]) == 2)
                    bad[i] |= bit(j);
                tot[i] += 4 * R[i][j];
                if (i < k)
                    rsum[i] += 4 * rel[i][j];
            }
            Column u;
            Int t, z = f[i].border(adj[i] & (bit(i) - 1), u, t);
            require(z >= 0);
            f[i].extend(f[i + 1], z, u);
            if (i != nn) {
                int count = 2 - int((adj[nn] >> i) & 1) - pc(adj[nn] & adj[i]);
                if (count == 1)
                    quota.once |= bit(i);
                if (count == 2)
                    quota.twice |= bit(i);
            }
        }
        rows.reserve(160000);
        projections.reserve(27000);
        return true;
    }
    // Each row has one positive, n, three Z and two first-star contacts.
    void offer(U m, U sat) {
        Row w{};
        w.m = m;
        w.sat = sat;
        w.near = m ^ bit(nn);
        require(pc(m) == 7);
        int index = 0;
        for (U a = m; a; a &= a - 1)
            w.a[index++] = first(a);
        int e[4] = {}, c = 0;
        for (int j = 0; j < k; j++) {
            int v = rsum[j];
            for (int i : w.a)
                v -= rel[j][i];
            e[j] = md(v);
        }
        if (mode == 4)
            c = e[firstRay];
        for (int j = 0; j < k; j++)
            if (md(e[j] - c * ray[j]))
                return;
        int bt = 0;
        for (int j = 0; j < 39; j++) {
            int v = tot[j];
            for (int i : w.a)
                v -= R[j][i];
            w.coef[j] = md(v);
            bt += 4 * w.coef[j];
        }
        w.beta = bt % 7;
        for (int i : w.a)
            bt -= w.coef[i];
        bt = md(bt);
        Proj p{};
        p.a = f[39].border(m, p.u, p.r);
        if (p.a < 0)
            return;
        w.g = int(projections.size());
        projections.push_back(p);
        auto push = [&](int s, int z, int l = 0) {
            w.l = l;
            w.h = s;
            w.z = z;
            int q = first(m) + 1, j = m >> 29 & 3;
            if (j == 3 || (j != 0 && q != 4 && q != 5))
                return;
            parts[q][j].push_back(rows.size());
            rows.push_back(w);
        };
        for (int a = 0; a < 7; a++) {
            if (r == 35) {
                for (int b = 0; b < 7; b++)
                    if (mode == 5 || b == c)
                        for (int t = 0; t < 7; t++)
                            if (!md(bt + 2 * a * b - dr * t * t))
                                push(a, b, t);
            } else
                for (int b = 0; b < 7; b++)
                    if (!md(bt + a * a + dr * b * b))
                        push(a, b);
        }
    }
    void gen(U m, U one, U two, U ban, int nd, int q, int next) {
        if (!nd && !q) {
            offer(m, two);
            return;
        }
        int high = nd ? 39 : 29;
        for (int i = next; i <= high - (nd ? nd : q); ++i) {
            U b = bit(i), s = adj[i] | b;
            if ((b & ban) || (s & two))
                continue;
            gen(m | b, one | s, two | (s & one), ban | bad[i], nd - (nd > 0), q - (nd == 0),
                nd == 1 ? 14 : i + 1);
        }
    }
    void build() {
        for (int i = 1; i < 7; i++) {
            U a = adj[i] | bit(i), b = adj[nn] | bit(nn);
            gen(bit(nn) | bit(i), a | b, a & b, bad[nn] | bad[i], 2, 3, 29);
        }
    }
    inline Int rprod(const Row &a, const Row &b, bool e = false) const {
        const auto &x = projections[a.g];
        Int z = x.r;
        for (int i : b.a)
            z += x.u[i];
        return z - e * f[39].d;
    }
    inline bool matches(const Row &a, const Row &b, bool e = false) const {
        U h = a.near & b.near;
        if (e ? (h || a.sat & b.m || b.sat & a.m) : (h & (h - 1)))
            return false;
        int v = r == 36 ? a.h * b.h + dr * a.z * b.z : a.h * b.z + a.z * b.h - dr * a.l * b.l;
        int z = a.beta + v + int(e) - 4;
        for (int i : b.a)
            z -= a.coef[i];
        if (z % 7)
            return false;
        Int g = rprod(a, b, e);
        return Wide(g) * g <= Wide(projections[a.g].a) * projections[b.g].a;
    }
    int seq[8];
    // Test the Schur matrix on the ordered prefix I,J,U,V,2,3,6,7.
    bool ps(int end) const {
        Int M[8][8]{}, d = f[39].d;
        for (int i = 0; i < end; i++) {
            const auto &w = rows[seq[i]];
            M[i][i] = projections[w.g].a;
            for (int j = 0; j < i; j++)
                M[i][j] = rprod(w, rows[seq[j]], i == 3 && j == 2);
        }
        for (int z = 0; z < end; z++) {
            if (M[z][z] < 0)
                return false;
            if (!M[z][z]) {
                for (int i = z + 1; i < end; i++)
                    if (M[i][z])
                        return false;
                continue;
            }
            for (int i = z + 1; i < end; i++)
                for (int j = z + 1; j <= i; j++) {
                    Wide x = Wide(M[z][z]) * M[i][j] - Wide(M[i][z]) * M[j][z];
                    if (i == j && x < 0)
                        return false;
                    M[i][j] = exact(x, d);
                }
            d = M[z][z];
        }
        return true;
    }
    using Pool = array<List, 6>;
    bool filter(const List &s, List &t, Rem rem, const Row &w, bool edge = false) {
        t.clear();
        for (auto id : s) {
            auto &a = rows[id];
            if (rem.ok(a.near) && matches(w, a, edge))
                t.push_back(id);
        }
        return !t.empty();
    }
    void check(const Pool &v, int dep, Rem rem) {
        levels[dep]++;
        if (dep >= 5 && !ps(dep))
            return;
        if (dep == 8) {
            require(!rem.once && !rem.twice);
            ++pass;
            cerr << "surviving " << number << " mode " << mode;
            for (int j = 0; j < 8; j++)
                cerr << " " << rows[seq[j]].m;
            cerr << endl;
            return;
        }
        for (Id id : v[dep - 4]) {
            auto &row = rows[id];
            if (!rem.ok(row.near))
                continue;
            bool good = true;
            for (int p = 4; p < dep; p++)
                if (!matches(row, rows[seq[p]])) {
                    good = false;
                    break;
                }
            if (good) {
                seq[dep] = id;
                check(v, dep + 1, rem.use(row.near));
            }
        }
    }
    bool canon[343][343]{};
    int code(const Row &a) const { return 49 * a.l + 7 * a.h + a.z; }
    // Choose only a representative of the pair of residuals for I,J.
    void sym() {
        if (r == 36) {
            for (int i = 0; i < 49; i++)
                for (int j = 0; j < 49; j++)
                    canon[i][j] = true;
            for (int t = 0; t < 2401; t++) {
                int a = t % 7, b = t / 7 % 7, c = t / 49 % 7, d = t / 343;
                if (md(a * a + dr * c * c) != 1 || md(b * b + dr * d * d - dr) ||
                    md(a * b + dr * c * d))
                    continue;
                auto f = [&](int i) {
                    return (a * (i / 7) + b * (i % 7)) % 7 * 7 + (c * (i / 7) + d * (i % 7)) % 7;
                };
                for (int i = 0; i < 49; i++)
                    for (int j = 0; j < 49; j++)
                        if (49 * f(i) + f(j) < 49 * i + j)
                            canon[i][j] = false;
            }
            return;
        }
        // For Q=2ac-dr*l^2 the first two isometries fix (1,0,0) pointwise.
        // If the old radical is zero, we may also swap the two null axes and scale.
        int g[4][343];
        for (int i = 0; i < 343; i++) {
            int a = i / 7 % 7, c = i % 7, t = i / 49;
            g[0][i] = md(t + c) * 49 + md(a + dr * (t + 4 * c)) * 7 + c;
            g[1][i] = md(-t) * 49 + a * 7 + c;
            g[2][i] = t * 49 + c * 7 + a;
            g[3][i] = t * 49 + md(3 * a) * 7 + md(5 * c);
        }
        bool seen[343][343]{};
        vector<pair<int, int>> q;
        for (int i = 0; i < 343; i++)
            for (int j = 0; j < 343; j++)
                if (!seen[i][j]) {
                    seen[i][j] = canon[i][j] = true;
                    q.clear();
                    q.emplace_back(i, j);
                    for (unsigned z = 0; z < q.size(); z++)
                        for (int t = 0; t < (mode == 4 ? 2 : 4); t++) {
                            int a = g[t][q[z].first], b = g[t][q[z].second];
                            if (!seen[a][b]) {
                                seen[a][b] = true;
                                q.emplace_back(a, b);
                            }
                        }
                }
    }
    bool canonical(const Row &a) const { return canon[code(a)][0]; }
    using Keys = vector<Key>;
    using KP = array<Keys, 6>;
    vector<Tables> tables;
    uint8_t dyn[343][343];
    vector<Key> keys;
    KP all;
    int labs[6] = {2, 3, 6, 7, 4, 5};
    uint32_t zip(U t) const { return uint32_t((t & 127) | ((t >> 7) & ~127ULL)); }
    // Precompute the two sums on the Z triple and first-star pair per physical row.
    // Table dyn supplies the negative residual dot product modulo seven.
    void tableset() {
        keys.resize(rows.size());
        tables.resize(projections.size());
        int A[39][39]{}, B[29][29][29]{}, n = 0, m = 0;
        for (int i = 29; i < 39; i++)
            for (int j = i + 1; j < 39; j++)
                A[i][j] = n++;
        for (int i = 14; i < 29; i++)
            for (int j = i + 1; j < 29; j++)
                for (int k = j + 1; k < 29; k++)
                    B[i][j][k] = m++;
        int stop = r == 35 ? 343 : 49;
        for (int i = 0; i < stop; i++)
            for (int j = 0; j < stop; j++) {
                int a = i / 7 % 7, b = i % 7, c = i / 49, h = j / 7 % 7, u = j % 7, v = j / 49;
                dyn[i][j] = md(r == 36 ? -a * h - dr * b * u : -a * u - b * h + dr * c * v);
            }
        int prev = -1;
        for (Id id = 0; id < rows.size(); id++) {
            auto &w = rows[id];
            auto &k = keys[id];
            k.near = zip(w.near);
            k.tight = zip(w.sat);
            k.lift = code(w);
            k.id = id;
            k.zz = B[w.a[2]][w.a[3]][w.a[4]];
            k.xy = A[w.a[5]][w.a[6]];
            if (w.g == prev)
                continue;
            prev = w.g;
            auto &t = tables[w.g];
            n = m = 0;
            for (int i = 29; i < 39; i++)
                for (int j = i + 1; j < 39; j++)
                    t.xy[n++] = w.coef[i] + w.coef[j];
            for (int i = 14; i < 29; i++)
                for (int j = i + 1; j < 29; j++)
                    for (int k = j + 1; k < 29; k++)
                        t.zz[m++] = w.coef[i] + w.coef[j] + w.coef[k];
            for (int i = 2; i < 8; i++)
                t.beta[i] = md(4 - w.beta + w.coef[nn] + w.coef[i - 1]);
        }
        for (int t = 0; t < 6; t++)
            for (Id id : parts[labs[t]][0])
                all[t].push_back(keys[id]);
    }
    template <bool edge = false, bool takePSD = false>
    inline bool take(const Keys &src, Keys &dst, Rem rem, const Row &w, int q) {
        auto &tb = tables[w.g];
        auto &d = dyn[code(w)];
        int x = tb.beta[q] + (edge ? 6 : 0);
        uint32_t bad = ~zip(rem.once | rem.twice);
        uint32_t m = zip(w.near), forbid = bad | (edge ? m | zip(w.sat) : 0);
        dst.clear();
        if (takePSD) {
            for (auto v : src) {
                uint32_t a = m & v.near;
                int z = x + tb.xy[v.xy] + tb.zz[v.zz] + d[v.lift];
                if ((z % 7) | (forbid & v.near) | (a & (a - 1)))
                    continue;
                auto &y = rows[v.id];
                Int g = rprod(w, y, edge);
                if (Wide(g) * g > Wide(projections[w.g].a) * projections[y.g].a)
                    continue;
                dst.push_back(v);
            }
        } else {
            for (auto v : src) {
                uint32_t a = m & v.near;
                int z = x + tb.xy[v.xy] + tb.zz[v.zz] + d[v.lift];
                uint32_t invalid = edge ? (m & v.tight) : (a & (a - 1));
                if (!((z % 7) | (forbid & v.near) | invalid))
                    dst.push_back(v);
            }
        }
        return !dst.empty();
    }
    using BP = array<Block, 6>;
#ifdef C99_VECTOR
    static uint16_t join(uint8x16_t t) {
        uint8x16_t z = {1, 2, 4, 8, 16, 32, 64, 128, 1, 2, 4, 8, 16, 32, 64, 128};
        uint8x16_t a = vandq_u8(t, z);
        return uint16_t(vaddv_u8(vget_low_u8(a))) | (uint16_t(vaddv_u8(vget_high_u8(a))) << 8);
    }
    template <bool edge, bool psd, class Dst>
    inline bool simd(const Block &s, Dst &dst, Rem rem, const Row &w, int q) {
        // Drop the common n and other negative positions in the packed masks.
        // On the U,V edge n has one closed-neighborhood hit in each row.
        uint32_t m = zip(w.near);
        uint32_t ban = ~zip(rem.once | rem.twice) | (edge ? m | zip(w.sat) : 0);
        auto mt = vdupq_n_u32(m), bt = vdupq_n_u32(ban);
        uint8x16_t Z = vld1q_u8(w.coef + 14);
        uint8x16_t Y = vextq_u8(vld1q_u8(w.coef + 23), vdupq_n_u8(0), 6);
        int x = md(4 - int(edge) - w.beta + w.coef[nn] + w.coef[q - 1]);
        uint8x16_t zc = {0, 1, 2, 3, 4, 5, 6};
        auto H = vmulq_u8(zc, vdupq_n_u8(md(r == 36 ? -w.h : -w.z)));
        auto J = vmulq_u8(zc, vdupq_n_u8(md(r == 36 ? -dr * w.z : -w.h)));
        auto L = vmulq_u8(zc, vdupq_n_u8(md(dr * w.l)));
        dst.clear();
        for (unsigned t = 0; t < s.sz; t += 16) {
            auto &b = s.v[t >> 4];
            auto i0 = vld4q_u8(reinterpret_cast<const uint8_t *>(b.xy0));
            auto i1 = vld4q_u8(reinterpret_cast<const uint8_t *>(b.xy1));
            auto zi = vaddq_u8(vqtbl1q_u8(Z, i0.val[0]), vqtbl1q_u8(Z, i0.val[1]));
            auto zj = vaddq_u8(vqtbl1q_u8(Z, i0.val[2]), vdupq_n_u8(x));
            auto yi = vaddq_u8(vqtbl1q_u8(Y, i0.val[3]), vqtbl1q_u8(Y, i1.val[0]));
            auto li = vaddq_u8(vqtbl1q_u8(H, i1.val[1]), vqtbl1q_u8(J, i1.val[2]));
            if (r == 35)
                li = vaddq_u8(li, vqtbl1q_u8(L, i1.val[3]));
            auto sum = vaddq_u8(vaddq_u8(zi, zj), vaddq_u8(yi, li));
            // 7*183=1 mod 256. Max sum 144. Multiples of 7 give residues 0..20, all others >=37.
            auto mod = vcltq_u8(vmulq_u8(sum, vdupq_n_u8(183)), vdupq_n_u8(24));
            uint32x4_t invalid[4];
            for (int p = 0; p < 4; p++) {
                uint32x4_t a = vld1q_u32(b.mask + 4 * p), h = vandq_u32(mt, a);
                uint32x4_t g = edge ? vandq_u32(mt, vld1q_u32(b.tight + 4 * p))
                                    : vandq_u32(h, vsubq_u32(h, vdupq_n_u32(1)));
                invalid[p] = vceqzq_u32(vorrq_u32(vandq_u32(a, bt), g));
            }
            auto j01 = vuzp1q_u16(vreinterpretq_u16_u32(invalid[0]), vreinterpretq_u16_u32(invalid[1]));
            auto j23 = vuzp1q_u16(vreinterpretq_u16_u32(invalid[2]), vreinterpretq_u16_u32(invalid[3]));
            auto geo = vuzp1q_u8(vreinterpretq_u8_u16(j01), vreinterpretq_u8_u16(j23));
            uint32_t ok = join(vandq_u8(mod, geo));
            if (t + 16 > s.sz)
                ok &= (1u << (s.sz - t)) - 1;
            for (; ok; ok &= ok - 1) {
                auto id = b.ids[__builtin_ctz(ok)];
                if (psd) {
                    auto &y = rows[id];
                    auto v = rprod(w, y, edge);
                    if (Wide(v) * v > Wide(projections[w.g].a) * projections[y.g].a)
                        continue;
                }
                if constexpr (is_same_v<Dst, Block>)
                    dst.add(keys[id], rows[id]);
                else
                    dst.push_back(keys[id]);
            }
        }
        if constexpr (is_same_v<Dst, Block>)
            return dst.sz > 0;
        else
            return !dst.empty();
    }
#else
    template <bool edge, bool psd, class Dst>
    bool simd(const Block &s, Dst &dst, Rem rem, const Row &w, int) {
        dst.clear();
        for (unsigned i = 0; i < s.sz; ++i) {
            auto id = s.v[i >> 4].ids[i & 15];
            auto &b = rows[id];
            if (!rem.ok(b.near))
                continue;
            if (psd) {
                if (!matches(w, b, edge))
                    continue;
            } else {
                U h = w.near & b.near;
                if (edge ? (h || w.sat & b.m || b.sat & w.m) : (h & (h - 1)))
                    continue;
                int v = r == 36 ? w.h * b.h + dr * w.z * b.z : w.h * b.z + w.z * b.h - dr * w.l * b.l;
                int value = w.beta + v + int(edge) - 4;
                for (int j : b.a)
                    value -= w.coef[j];
                if (value % 7)
                    continue;
            }
            if constexpr (is_same_v<Dst, Block>)
                dst.add(keys[id], b);
            else
                dst.push_back(keys[id]);
        }
        if constexpr (is_same_v<Dst, Block>)
            return dst.sz != 0;
        else
            return !dst.empty();
    }
#endif
    // For each I,J, intersect all six remaining lists. U,V must be adjacent.
    // Once the four singleton lists are nonempty, test PSD and search the lists.
    void go() {
        tableset();

        BP all2, a, b;
        KP c;
        for (int t = 0; t < 6; t++)
            for (auto k : all[t])
                all2[t].add(k, rows[k.id]);
        Pool d;
        Keys e;
        for (int q : {4, 5})
            for (auto i : parts[q][1]) {
                const auto &I = rows[i];
                if (!canonical(I) || !quota.ok(I.near))
                    continue;
                seq[0] = i;
                auto A = quota.use(I.near);
                bool ok = true;
                for (int t = 0; t < 6; t++)
                    if (!simd<false, true>(all2[t], a[t], A, I, labs[t])) {
                        ok = false;
                        break;
                    }
                if (!ok)
                    continue;
                for (auto j : parts[9 - q][2]) {
                    const auto &J = rows[j];
                    if (!A.ok(J.near) || !canon[code(I)][code(J)] || !matches(I, J))
                        continue;
                    ++pairN;
                    auto B = A.use(J.near);
                    seq[1] = j;
                    ok = true;
                    for (int t : {4, 5, 0, 1, 2, 3})
                        if (!simd<false, true>(a[t], b[t], B, J, labs[t])) {
                            ok = false;
                            break;
                        }
                    if (!ok)
                        continue;
                    for (unsigned it = 0; it < b[4].sz; it++) {
                        auto u = keys[b[4].v[it >> 4].ids[it & 15]];
                        const auto &U = rows[u.id];
                        seq[2] = u.id;
                        Ucnt++;
                        auto C = B.use(U.near);
                        if (!simd<true, false>(b[5], c[5], C, U, 5))
                            continue;
                        ok = true;
                        for (int t = 0; t < 4; t++)
                            if (!simd<false, false>(b[t], c[t], C, U, labs[t])) {
                                ok = false;
                                break;
                            }
                        if (!ok)
                            continue;
                        for (auto v : c[5]) {
                            Vcnt++;
                            seq[3] = v.id;
                            auto &V = rows[v.id];
                            auto D = C.use(V.near);
                            ok = true;
                            for (int t = 0; t < 4; ++t) {
                                if (!take(c[t], e, D, V, labs[t])) {
                                    ok = false;
                                    break;
                                }
                                d[t].clear();
                                for (auto r : e)
                                    d[t].push_back(r.id);
                            }
                            if (!ok)
                                continue;
                            ++core4;
                            if (ps(4))
                                check(d, 4, D);
                        }
                    }
                }
            }
    }
};
int main(int argc, char **av) {
    require(argc == 4 || argc == 5 || (argc == 2 && !strcmp(av[1], "--catalog")));
    catalog();
    if (argc == 2) {
        for (int i = 0; i < int(reps.size()); ++i) {
            int m = 0;
            for (int b = 0; b < 39; ++b)
                if (edges[b].second < 6 && (reps[i] & bit(b)))
                    ++m;
            cout << i << " " << reps[i] << " " << m << "\n";
        }
        return 0;
    }
    int start = atoi(av[1]), stop = atoi(av[2]), stride = atoi(av[3]);
    require(reps.size() == 33508 && stride > 0 && start >= 0 && stop <= 33508);
    for (int i = start; i < stop; i += stride) {
        if (argc == 5) {
            int m = 0;
            for (int b = 0; b < 39; b++)
                if (edges[b].second < 6 && (reps[i] & bit(b)))
                    ++m;
            if (m != atoi(av[4]))
                continue;
        }
        if (i == 33279 || i == 33287)
            continue; // Two previously closed cases.

        for (int md : {1, 4}) {
            Search g;
            if (!g.phase(i, md))
                continue;
            g.build();
            g.go();
            cout << i << " " << reps[i] << " " << g.mode << " " << g.r << " " << g.dr << " "
                 << g.rows.size() << " " << g.pairN << " " << g.Ucnt << " " << g.Vcnt << " " << g.core4;
            for (int d = 4; d <= 8; d++)
                cout << " " << g.levels[d];
            cout << " " << g.pass << endl;
            if (g.mode != 5)
                break;
        }
    }
}
