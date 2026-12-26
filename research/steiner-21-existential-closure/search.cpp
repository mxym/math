// Exhaustive local tests for the 3-existential closure question at order 21.
// Compile in C++20. Input comes from roots.cpp. Positive candidates, if any,
// cause a nonzero exit and are printed for further analysis.
#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

namespace {
constexpr int n = 18;
constexpr int words = 7;  // At most 438 candidate triangles.
constexpr int capacity = 64 * words;
using U = std::uint64_t;
using Counter = unsigned long long;

void require(bool ok) {
    if (!ok) std::abort();
}
unsigned bit(int i) { return 1u << i; }

struct Set {
    std::array<U, words> a{};
    void insert(int t) { a[t / 64] |= U(1) << (t % 64); }
    void erase(int t) { a[t / 64] &= ~(U(1) << (t % 64)); }
    bool meets(const Set &b) const {
        U count = 0;
        for (int j = 0; j < words; ++j) count |= a[j] & b.a[j];
        return count != 0;
    }
    int common(const Set &b) const {
        int count = 0;
        for (int j = 0; j < words; ++j) count += std::popcount(a[j] & b.a[j]);
        return count;
    }
};

struct Anchor { int u, v, color; };
struct Triangle { unsigned vertices, closed; };
int partner[3][n], edge_index[n][n], triangle_index[1 << n];
unsigned neighbors[n];
Anchor anchor[27];
int count_triangles;
Triangle tri[capacity];
Set conflict[capacity], cover[126], selected;
std::vector<Set> demand[capacity];
int path[42];
Counter nodes = 0, leaves = 0, inputs = 0, fano = 0;
std::string line;

void load() {
    require(line.size() == 54);
    std::fill_n(neighbors, n, 0u);
    int h = 0;
    for (int c = 0; c < 3; ++c) {
        for (int u = 0; u < n; ++u) {
            int v = line[c * n + u] - 'A';
            require(0 <= v && v < n && v != u && !(neighbors[u] & bit(v)));
            partner[c][u] = v;
            neighbors[u] |= bit(v);
        }
        for (int u = 0; u < n; ++u) {
            int v = partner[c][u];
            require(partner[c][v] == u);
            if (u < v) anchor[h++] = {u, v, c};
        }
    }
    require(h == 27);
}

// A component of order four together with the base block is a Fano
// subsystem. Three of its lines through a point forbid 3-existential closure.
bool fano_component() {
    for (int i = 0; i < n; ++i) {
        unsigned v = neighbors[i] | bit(i);
        bool closed = true;
        for (unsigned w = v; w; w &= w - 1)
            if (neighbors[std::countr_zero(w)] & ~v) closed = false;
        if (closed) return true;
    }
    return false;
}

Set make_triangles() {
    // An edge with many common neighbors tends to be a useful first branch.
    int e = 0;
    std::fill_n(cover, 126, Set{});
    for (int score = 3; score >= 0; --score)
        for (int i = 0; i < n; ++i) for (int j = 0; j < i; ++j)
            if (!(neighbors[i] & bit(j)) && std::popcount(neighbors[i] & neighbors[j]) == score)
                edge_index[i][j] = edge_index[j][i] = e++;
    require(e == 126);

    count_triangles = 0;
    Set pool;
    for (int i = 0; i < n; ++i) for (int j = 0; j < i; ++j) {
        if (neighbors[i] & bit(j)) continue;
        for (int k = 0; k < j; ++k) {
            if ((neighbors[i] | neighbors[j]) & bit(k)) continue;
            int t = count_triangles++;
            require(t < capacity);
            unsigned p = bit(i) | bit(j) | bit(k);
            tri[t] = {p, p | neighbors[i] | neighbors[j] | neighbors[k]};
            triangle_index[p] = t;
            pool.insert(t);
            cover[edge_index[i][j]].insert(t);
            cover[edge_index[i][k]].insert(t);
            cover[edge_index[j][k]].insert(t);
        }
    }

    // A pair cannot be repeated. Two disjoint chosen triangles must have
    // a connecting matching edge, to admit a transversal with the base block.
    for (int t = 0; t < count_triangles; ++t) {
        conflict[t] = {};
        for (int s = 0; s < t; ++s)
            if (!(tri[t].closed & tri[s].vertices) ||
                std::popcount(tri[t].vertices & tri[s].vertices) >= 2) {
                conflict[t].insert(s);
                conflict[s].insert(t);
            }
    }
    return pool;
}

void make_demands() {
    for (int t = 0; t < count_triangles; ++t) demand[t].clear();
    // A chosen triangle T and two disjoint anchors B and C must have a
    // transversal whenever T misses B and C. The four possible matching
    // witnesses are tested first. Otherwise record all candidate triangles
    // containing a point of B, a point of C, and a point of T.
    for (int i = 0; i < 27; ++i) for (int j = 0; j < i; ++j) {
        auto [p, q, a] = anchor[i];
        auto [r, s, b] = anchor[j];
        if (a == b) continue;
        unsigned endpoints = bit(p) | bit(q) | bit(r) | bit(s);
        if (std::popcount(endpoints) != 4) continue;
        unsigned skip = endpoints | bit(partner[a][r]) | bit(partner[a][s])
                                  | bit(partner[b][p]) | bit(partner[b][q]);
        for (int t = 0; t < count_triangles; ++t) {
            unsigned block = tri[t].vertices;
            if (block & skip) continue;
            Set options;
            for (int u : {p, q}) for (int v : {r, s}) {
                if (neighbors[u] & bit(v)) continue;
                unsigned valid = block & ~(neighbors[u] | neighbors[v]);
                for (; valid; valid &= valid - 1) {
                    unsigned candidate = bit(u) | bit(v) | (valid & -valid);
                    int z = triangle_index[candidate];
                    require(z < count_triangles && tri[z].vertices == candidate);
                    options.insert(z);
                }
            }
            demand[t].push_back(options);
        }
    }
}

void check_leaf() {
    ++leaves;
    // The early tests need not have checked triples containing two or
    // three chosen triangles. Check all disjoint triples before reporting.
    std::array<unsigned, 70> block{};
    block[0] = bit(18) | bit(19) | bit(20);
    for (int i = 0; i < 27; ++i) {
        auto [x, y, a] = anchor[i];
        block[1 + i] = bit(x) | bit(y) | bit(18 + a);
    }
    for (int i = 0; i < 42; ++i) block[28 + i] = tri[path[i]].vertices;
    std::bitset<70> touch[70];
    for (int i = 0; i < 70; ++i) for (int j = 0; j < i; ++j)
        if (block[i] & block[j]) {
            touch[i].set(j);
            touch[j].set(i);
        }
    for (int i = 0; i < 70; ++i) for (int j = 0; j < i; ++j) {
        if (touch[i][j]) continue;
        for (int k = 0; k < j; ++k)
            if (!touch[i][k] && !touch[j][k] && (touch[i] & touch[j] & touch[k]).none())
                return;
    }
    std::cerr << "Candidate at " << line << '\n';
    for (unsigned b : block) std::cerr << b << " ";
    std::cerr << '\n';
    std::exit(2);
}

// The pool includes selected triangles. All other pool members are still
// compatible with every selection. A branching set is a necessary condition
// for a completion, and is chosen only if no selected triangle satisfies it.
void visit(int depth, const Set &pool) {
    ++nodes;
    if (depth == 42) {
        check_leaf();
        return;
    }
    int best = capacity + 1;
    const Set *branch = nullptr;
    auto inspect = [&](const Set &requirement) {
        int count = requirement.common(pool);
        if (count < best && !requirement.meets(selected)) {
            best = count;
            branch = &requirement;
        }
    };

    for (int i = depth - 1; i >= 0 && best > 1; --i)
        for (const auto &condition : demand[path[i]]) {
            inspect(condition);
            if (best <= 1) break;
        }
    for (int i = 0; i < 126 && best > 1; ++i) {
        inspect(cover[i]);
        if (depth == 0) break;
    }
    require(branch != nullptr);
    if (!best) return;
    Set remaining = pool;
    for (int k = 0; k < words; ++k) {
        U choices = pool.a[k] & branch->a[k];
        for (; choices; choices &= choices - 1) {
            int t = k * 64 + std::countr_zero(choices);
            Set next;
            for (int j = 0; j < words; ++j)
                next.a[j] = remaining.a[j] & ~conflict[t].a[j];
            path[depth] = t;
            selected.insert(t);
            visit(depth + 1, next);
            selected.erase(t);
            remaining.erase(t); // Later branches omit the earlier alternatives.
        }
    }
}
}

int main() {
    while (std::cin >> line) {
        load();
        if (fano_component()) {
            ++fano;
        } else {
            Set pool = make_triangles();
            make_demands();
            visit(0, pool);
        }
        if (++inputs % 1024 == 0) std::cerr << inputs << " roots checked\n";
    }
    require(std::cin.eof() && inputs);
    std::cout << "roots " << inputs << " fano " << fano << " nodes " << nodes << " leaves " << leaves
              << " survivors 0\n";
}
