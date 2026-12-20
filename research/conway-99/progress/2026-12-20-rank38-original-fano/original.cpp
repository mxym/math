#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <stdexcept>
#include <utility>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <numeric>
#include <unordered_set>
#include <vector>
using namespace std;
using u64 = uint64_t;
inline int md(int x) {
    int t = x % 7;
    return t < 0 ? t + 7 : t;
}
const int inv7[7] = {0, 1, 4, 5, 2, 3, 6};
constexpr int yy[10] = {2, 2, 4, 4, 6, 6, 1, 3, 5, 7},
              mate[10] = {5, 2, 1, 4, 3, 0, -1, -1, -1, -1};
constexpr int nn = 8; // N label 2 (7+2-1)
inline u64 bit(int i) {
    return 1ULL << i;
}
inline int pc(u64 a) {
    return __builtin_popcountll(a);
}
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
    void prepare(u64 desc, bool original) {
        init(desc);
        if (original)
            M[39][39] = 2;
        for (int i = 0; i < 39; i++) {
            for (int j = 0; j < 39; j++)
                if (i != j)
                    M[i][j] = 4 - ((adj[i] >> j) & 1);
            if (original)
                M[39][i] = M[i][39] = i < 7 ? 1 : i < 14 ? 6 : 0;
        }
        int N = 39 + original;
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
inline int size_of(Mask x) {
    return __builtin_popcountll(x);
}
inline int first(Mask x) {
    return __builtin_ctzll(x);
}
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
    unsigned char a[7], h, z, coef[39], beta;
    int g;
};
using Id = uint32_t;
using List = vector<Id>;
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
    // Mode 1 line, 2 anisotropic plane, 3 split plane with zero radical, 4 with nonzero radical.
    // In a split complement the old radical might span a null line.
    // Express its coordinates on the nonpivot sites, up to a common scalar.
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
        prepare(reps[ci], true);
        require(r == 36 || r == 37);
        if (md == 4 && !(r == 36 && dr == -1))
            return false;
        mode = (md == 4 ? 4 : (r == 37 ? 1 : (dr == 1 ? 2 : 3)));
        if (mode == 4)
            generator();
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
        rows.reserve(30000);
        projections.reserve(27000);
        return true;
    }
    // m has seven old contacts. The marker pairing, at index 39, is zero.
    // First compute the radical evaluations and the projected finite norm.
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
        auto push = [&](int s, int z) {
            w.h = s;
            w.z = z;
            int q = first(m) + 1, j = m >> 29 & 3;
            if (j == 3 || (j != 0 && q != 4 && q != 5))
                return;
            parts[q][j].push_back(rows.size());
            rows.push_back(w);
        };
        for (int a = 0; a < 7; a++) {
            if (mode == 1) {
                if (!md(bt + dr * a * a))
                    push(a, 0);
            } else if (mode == 4) {
                if (!md(bt + 2 * a * c))
                    push(a, c);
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
        int v = mode == 1 ? dr * a.h * b.h
                          : (mode == 4 ? a.h * b.z + a.z * b.h : a.h * b.h + dr * a.z * b.z);
        int z = a.beta + v + int(e) - 4;
        for (int i : b.a)
            z -= a.coef[i];
        if (z % 7)
            return false;
        Int g = rprod(a, b, e);
        return Wide(g) * g <= Wide(projections[a.g].a) * projections[b.g].a;
    }
    int seq[8];
    // Positive pivots of the real Schur complement. All arithmetic is integral.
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
    bool canonical(const Row &a) const {
        if (mode == 4)
            return true;
        if (a.h > 3 || a.z > 3)
            return false;
        if (mode == 2 && a.h < a.z)
            return false;
        return true;
    }
    // I and J see the two old duplicates. U,V are the remaining mate pair.
    // The last four singleton contacts are mated to old positive sites.
    void go() {
        Pool a, b, c, d;
        int qlab[6] = {2, 3, 6, 7, 4, 5};
        for (int q : {4, 5})
            for (auto i : parts[q][1]) {
                const auto &I = rows[i];
                if (!canonical(I) || !quota.ok(I.near))
                    continue;
                seq[0] = i;
                auto A = quota.use(I.near);
                bool ok = true;
                for (int t = 0; t < 6; t++)
                    if (!filter(parts[qlab[t]][0], a[t], A, I)) {
                        ok = false;
                        break;
                    }
                if (!ok)
                    continue;
                for (auto j : parts[9 - q][2]) {
                    const auto &J = rows[j];
                    if (!A.ok(J.near) || (!I.h && !I.z && !canonical(J)) || !matches(I, J))
                        continue;
                    ++pairN;
                    auto B = A.use(J.near);
                    seq[1] = j;
                    ok = true;
                    for (int t = 0; t < 6; ++t)
                        if (!filter(a[t], b[t], B, J)) {
                            ok = false;
                            break;
                        }
                    if (!ok)
                        continue;
                    for (auto u : b[4]) {
                        const auto &U = rows[u];
                        seq[2] = u;
                        Ucnt++;
                        if (!ps(3))
                            continue;
                        auto C = B.use(U.near);
                        if (!filter(b[5], c[5], C, U, true))
                            continue;
                        ok = true;
                        for (int t = 0; t < 4; ++t)
                            if (!filter(b[t], c[t], C, U)) {
                                ok = false;
                                break;
                            }
                        if (!ok)
                            continue;
                        for (auto v : c[5]) {
                            Vcnt++;
                            seq[3] = v;
                            if (!ps(4))
                                continue;
                            auto &V = rows[v];
                            auto D = C.use(V.near);
                            ++core4;
                            ok = true;
                            for (int t = 0; t < 4; ++t)
                                if (!filter(c[t], d[t], D, V)) {
                                    ok = false;
                                    break;
                                }
                            if (ok)
                                check(d, 4, D);
                        }
                    }
                }
            }
    }
};
int main(int argc, char **av) {
    require(argc == 4);
    catalog();
    int start = atoi(av[1]), stop = atoi(av[2]), stride = atoi(av[3]);
    require(reps.size() == 33508 && stride > 0 && start >= 0 && stop <= 33508);
    for (int i = start; i < stop; i += stride) {
        for (int md : {1, 4}) {
            Search g;
            if (!g.phase(i, md))
                continue;
            g.build();
            g.go();
            cout << i << " " << reps[i] << " " << g.mode << " " << g.r << " " << g.dr << " "
                 << g.rows.size() << " " << g.pairN << " " << g.Ucnt << " " << g.Vcnt << " "
                 << g.core4;
            for (int d = 4; d <= 8; d++)
                cout << " " << g.levels[d];
            cout << " " << g.pass << endl;
            if (g.mode != 3)
                break;
        }
    }
}
