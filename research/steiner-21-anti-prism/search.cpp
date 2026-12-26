// Exhaustive test for prism-free completions of an STS(21) root.
// Input from ../steiner-21-existential-closure/roots.cpp. C++20.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <string>

namespace {
using Mask = unsigned;
using Count = unsigned long long;
constexpr int v = 21, n = 18;
constexpr Mask bit(int i) { return Mask(1) << i; }
constexpr Mask all = bit(v) - 1;
void require(bool ok) { if (!ok) std::abort(); }

int third[v][v];
Mask used[v];  // For each point, itself and all points already paired with it.
Count visited = 0, total = 0;
bool direct = false;

// Entries with the same three outer points form a stack of triangle cores.
// There are at most binom(21,3) possible three-point cores in a partial system.
struct Entry { int key, prev; Mask core; };
Entry entries[1331];
int top = 0, head[v * v * v]{};

void rollback(int mark) {
    while (top > mark) {
        auto e = entries[top--];
        head[e.key] = e.prev;
    }
}

bool record(int a, int b, int c, Mask core) {
    int x = std::min({a, b, c}), z = std::max({a, b, c}), y = a + b + c - x - z;
    int key = (v * x + y) * v + z;
    for (int h = head[key]; h; h = entries[h].prev)
        if (!(entries[h].core & core)) return false;
    require(top < 1330);
    entries[++top] = {key, head[key], core};
    head[key] = top;
    return true;
}

// Alternative test. Seek a second triangle with outer points a,b,c in
// the blocks already present. Its a- and b-blocks intersect at p.
bool test_direct(int a, int b, int c, Mask core) {
    Mask starts = used[a] & used[b] & ~(core | bit(a) | bit(b) | bit(c));
    for (; starts; starts &= starts - 1) {
        int p = std::countr_zero(starts);
        int q = third[p][a], r = third[p][b];
        if (third[q][r] == c && !((bit(q) | bit(r)) & core)) return false;
    }
    return true;
}

// Each new triangle uses one pair of x,y,z as two of its core points.
// The third core point w had both incident pairs covered previously.
bool insert(int x, int y, int z) {
    Mask block = bit(x) | bit(y) | bit(z);
    for (int i = 0; i < 3; ++i) {
        require(!(used[x] & bit(y)));
        for (Mask m = used[x] & used[y] & ~block; m; m &= m - 1) {
            int w = std::countr_zero(m);
            int a = third[w][x], b = third[w][y];
            Mask core = bit(x) | bit(y) | bit(w);
            if (direct ? !test_direct(a, b, z, core) : !record(a, b, z, core))
                return false;
        }
        int old = x;
        x = y;
        y = z;
        z = old;
    }
    used[x] |= block;
    used[y] |= block;
    used[z] |= block;
    third[x][y] = third[y][x] = z;
    third[y][z] = third[z][y] = x;
    third[z][x] = third[x][z] = y;
    return true;
}

void remove_block(int x, int y, int z) {
    used[x] ^= bit(y) | bit(z);
    used[y] ^= bit(x) | bit(z);
    used[z] ^= bit(x) | bit(y);
    third[x][y] = third[y][x] = third[x][z] = third[z][x] =
        third[y][z] = third[z][y] = -1;
}

void extend(int left) {
    ++visited;
    if (left == 0) {
        for (Mask points : used) require(points == all);
        ++total;
        return;
    }
    int x = 0;
    while (x < n && used[x] == all) ++x;
    require(x < n);
    int y = std::countr_zero(all ^ used[x]);
    int mark = top;
    for (Mask free = all & ~(used[x] | used[y]); free; free &= free - 1) {
        int z = std::countr_zero(free);
        if (insert(x, y, z)) {
            extend(left - 1);
            remove_block(x, y, z);
        }
        rollback(mark);
    }
}

bool initialize(const std::string &line) {
    require(line.size() == 54);
    rollback(0);
    for (int i = 0; i < v; ++i) {
        used[i] = bit(i);
        std::fill_n(third[i], v, -1);
    }
    require(insert(18, 19, 20));
    for (int k = 0; k < 3; ++k) for (int i = 0; i < n; ++i) {
        int j = line[n * k + i] - 'A';
        require(0 <= j && j < n && i != j && line[n * k + j] == 'A' + i);
        if (i < j && !insert(i, j, n + k)) return false;
    }
    return true;
}
}

int main(int argc, char **argv) {
    direct = argc == 2 && std::string(argv[1]) == "--direct";
    require(argc == 1 || direct);
    std::string line;
    int roots = 0, searched = 0;
    while (std::cin >> line) {
        ++roots;
        if (!initialize(line)) continue;
        ++searched;
        Count before = total;
        extend(42);
        if (total != before) std::cout << line << " " << total - before << "\n";
    }
    require(std::cin.eof() && roots > 0);
    std::cout << roots << " " << searched << " " << visited << " " << total << "\n";
}
