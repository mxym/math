// Independent audit of the representative list from roots.cpp.
// Method: normalize each ordered pair of colors to alternating cycles, then
// minimize the third matching and count the maps that attain this minimum.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>

namespace {
constexpr int n = 18;
constexpr unsigned full = (1u << n) - 1;
using Matching = std::array<int, n>;
using Count = std::uint64_t;
using Partition = std::vector<int>;
using Key = std::pair<Partition, Matching>;
std::array<Matching, 3> edge;
std::array<int, 3> color;
Matching cycle_size;
Key best;
Count automorphisms;

void require(bool condition) {
    if (!condition) std::abort();
}

// cycles now contains the sorted lengths in the first two colors.
void relabel(const Partition &cycles, int depth, unsigned unused, Matching &map, int pos) {
    if (!unused) {
        Matching final;
        for (int i = 0; i < n; ++i) final[map[i]] = map[edge[color[2]][i]];
        if (final < best.second) {
            best.second = final;
            automorphisms = 0;
        }
        if (final == best.second) ++automorphisms;
        return;
    }
    for (unsigned p = unused; p; p &= p - 1) {
        int x = std::countr_zero(p);
        if (cycle_size[x] != cycles[depth]) continue;
        unsigned rest = unused;
        for (int i = 0; i < cycles[depth]; ++i) {
            rest ^= 1u << x;
            map[x] = pos + i;
            x = edge[color[i % 2]][x];
        }
        relabel(cycles, depth + 1, rest, map, pos + cycles[depth]);
    }
}

void normalize() {
    color = {0, 1, 2};
    best.first = {n + 1};
    do {
        Partition cycles;
        unsigned todo = full;
        while (todo) {
            int start = std::countr_zero(todo), x = start, size = 0;
            do {
                todo ^= 1u << x;
                x = edge[color[size++ % 2]][x];
            } while (x != start);
            for (int k = 0; k < size; ++k) {
                cycle_size[x] = size;
                x = edge[color[k % 2]][x];
            }
            cycles.push_back(size);
        }
        std::sort(cycles.begin(), cycles.end());
        if (cycles < best.first) {
            best.first = cycles;
            best.second.fill(n);
            automorphisms = 0;
        }
        if (cycles == best.first) {
            Matching map;
            relabel(cycles, 0, full, map, 0);
        }
    } while (std::next_permutation(color.begin(), color.end()));
    require(automorphisms > 0);
}

// Count perfect matchings avoiding a union of prescribed cycles by recurrence.
Count memo[1 << n];
unsigned forbidden[n];
Count count(unsigned mask) {
    if (!mask) return 1;
    if (memo[mask] != 0) return memo[mask] - 1;
    int x = std::countr_zero(mask);
    unsigned free = mask ^ (1u << x);
    Count result = 0;
    for (unsigned p = free & ~forbidden[x]; p; p &= p - 1)
        result += count(free ^ (p & -p));
    memo[mask] = result + 1;
    return result;
}
Count factorial(int k) {
    Count answer = 1;
    for (int j = 2; j <= k; ++j) answer *= j;
    return answer;
}

// Divide both sides of the orbit mass identity by 18!, then multiply
// by a common denominator. Test divisibility at each step.
Count denominator = 1;
std::map<Count, Count> bins;
std::map<Count, Count> terms;
void predict(Partition &cycles, int left, int upper) {
    if (left) {
        for (int k = std::min(left, upper); k >= 4; k -= 2) {
            cycles.push_back(k);
            predict(cycles, left - k, k);
            cycles.pop_back();
        }
        return;
    }
    Count sym = 1;
    int start = 0;
    int frequency[n + 1]{};
    for (int size : cycles) {
        ++frequency[size];
        sym *= size;
        for (int i = 0; i < size; ++i) {
            int next = start + (i + 1) % size, prev = start + (i + size - 1) % size;
            forbidden[start + i] = (1u << prev) | (1u << next);
        }
        start += size;
    }
    for (int x : frequency) sym *= factorial(x);
    std::fill_n(memo, 1 << n, Count(0));
    terms[sym] += count(full);
    denominator = std::lcm(denominator, sym);
}
}

int main() {
    std::set<Key> distinct;
    std::string line;
    while (std::cin >> line) {
        require(line.size() == 54);
        for (int c = 0; c < 3; ++c)
            for (int j = 0; j < n; ++j) {
                int x = line[n * c + j] - 'A';
                require(0 <= x && x < n && x != j && line[n * c + x] == 'A' + j);
                for (int b = 0; b < c; ++b) require(x != edge[b][j]);
                edge[c][j] = x;
            }
        normalize();
        require(distinct.insert(best).second);
        ++bins[automorphisms];
        denominator = std::lcm(denominator, automorphisms);
    }
    require(std::cin.eof());
    Partition cycles;
    predict(cycles, n, n);
    require(denominator <= 1000000000 && distinct.size() < 1000000);
    Count observed = 0, expected = 0;
    for (auto [size, freq] : bins) {
        require(denominator % size == 0);
        observed += (denominator / size) * 6 * freq;
    }
    for (auto [size, freq] : terms) {
        require(denominator % size == 0);
        expected += (denominator / size) * freq;
    }
    require(observed == expected);
    std::cout << "Distinct representatives " << distinct.size() << "\n"
              << "Orbit mass divided by 18! equals " << observed << "/" << denominator << "\n";
}
