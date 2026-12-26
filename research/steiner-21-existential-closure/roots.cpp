// Enumerate independent triples of disjoint perfect matchings on 18 vertices.
// C++20. No graph database or graph isomorphism library is required.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <set>
#include <vector>

namespace {
constexpr int n = 18;
constexpr unsigned all = (1u << n) - 1;
using Map = std::array<int, n>;
using Matchings = std::array<Map, 3>;
using Key = std::array<unsigned char, n * 3>;

Matchings m;
std::set<Key> seen;
std::vector<int> lengths;
std::uint64_t all_green, orbit_sum, kept;
struct Change { Map image, inverse; };
std::vector<Change> changes;

void require(bool ok) {
    if (!ok) std::abort();
}

// Put the alternating red-blue cycles into standard order again. Choose
// each unused cycle of the required length and each possible initial vertex.
void reorder(int part, int start, unsigned unused, Change &change) {
    if (part == int(lengths.size())) {
        changes.push_back(change);
        return;
    }
    for (unsigned roots = unused; roots; roots &= roots - 1) {
        int x = std::countr_zero(roots);
        int y = x;
        unsigned cycle = 0;
        for (int j = 0; ; ++j) {
            cycle |= 1u << y;
            y = m[j % 2][y];
            if (y == x) break;
        }
        if (std::popcount(cycle) != lengths[part]) continue;
        for (int j = 0; j < lengths[part]; ++j) {
            change.image[y] = start + j;
            change.inverse[start + j] = y;
            y = m[j % 2][y];
        }
        reorder(part + 1, start + lengths[part], unused ^ cycle, change);
    }
}

// A key is a complete list of the three partner maps in some labeling.
// Try all color orders. Within a connected component label by breadth-first
// traversal along edges in that color order, trying every root. Components
// carry local labels, so their lengths are recovered when each search ends.
Key key() {
    std::array<int, 3> order{0, 1, 2};
    Key best;
    best.fill(255);
    do {
        std::vector<std::vector<unsigned char>> components;
        unsigned left = all;
        while (left) {
            unsigned roots = left & -left;
            bool first = true;
            std::vector<unsigned char> smallest;
            while (roots) {
                int r = std::countr_zero(roots);
                roots &= roots - 1;
                Map label, queue;
                label.fill(-1);
                label[r] = 0;
                queue[0] = r;
                int size = 1;
                std::vector<unsigned char> v;
                v.reserve(3 * n);
                for (int i = 0; i < size; ++i) {
                    int x = queue[i];
                    for (int c : order) {
                        int y = m[c][x];
                        if (label[y] < 0) {
                            label[y] = size;
                            queue[size++] = y;
                            if (first) roots |= 1u << y;
                        }
                        v.push_back(label[y]);
                    }
                }
                if (first) left ^= roots | (1u << r);
                if (first || v < smallest) smallest = v;
                first = false;
            }
            components.push_back(smallest);
        }
        std::sort(components.begin(), components.end());
        Key code;
        int pos = 0;
        for (const auto &v : components)
            for (auto j : v) code[pos++] = j;
        require(pos == n * 3);
        best = std::min(best, code);
    } while (std::next_permutation(order.begin(), order.end()));
    return best;
}

void emit() {
    ++all_green;
    unsigned stabilizer = 0;
    auto &green = m[2];
    for (const auto &change : changes) {
        int i = 0;
        for (; i < n; ++i) {
            int y = change.image[green[change.inverse[i]]];
            if (y < green[i]) return;
            if (y > green[i]) break;
        }
        if (i == n) ++stabilizer;
    }
    require(stabilizer > 0 && changes.size() % stabilizer == 0);
    orbit_sum += changes.size() / stabilizer;
    ++kept;
    if (seen.insert(key()).second) {
        for (const auto &row : m) for (int x : row) std::putchar('A' + x);
        std::putchar('\n');
    }
}

void third(unsigned free) {
    if (!free) {
        emit();
        return;
    }
    int x = std::countr_zero(free);
    free ^= 1u << x;
    unsigned candidates = free & ~(1u << m[0][x]) & ~(1u << m[1][x]);
    for (; candidates; candidates &= candidates - 1) {
        int y = std::countr_zero(candidates);
        m[2][x] = y;
        m[2][y] = x;
        third(free ^ (1u << y));
    }
}

void partition(int remaining, int least) {
    if (remaining) {
        for (int k = least; k <= remaining; k += 2) {
            lengths.push_back(k);
            partition(remaining - k, k);
            lengths.pop_back();
        }
        return;
    }
    int offset = 0;
    for (int k : lengths) {
        for (int j = 0; j < k; ++j) {
            int a = offset + j;
            int b = offset + (j + 1) % k;
            m[j % 2][a] = b;
            m[j % 2][b] = a;
        }
        offset += k;
    }

    changes.clear();
    Change change;
    reorder(0, 0, all, change);
    all_green = orbit_sum = kept = 0;
    auto old = seen.size();
    third(all);
    require(all_green == orbit_sum);
    for (auto k : lengths) std::fprintf(stderr, "%d ", k);
    std::fprintf(stderr, "  changes %zu  matchings %llu  orbits %llu  added %zu\n",
        changes.size(), (unsigned long long)all_green, (unsigned long long)kept, seen.size() - old);
}
}

int main() {
    partition(n, 4);
    std::fprintf(stderr, "Representatives %zu\n", seen.size());
    return std::ferror(stdout) ? EXIT_FAILURE : EXIT_SUCCESS;
}
