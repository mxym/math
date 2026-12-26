// Separate implementation using literal sets of blocks that meet three blocks.
// Takes roots.txt on stdin. The order-19 positive control runs before the search.
#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

namespace {
using Family = std::bitset<448>;
using Block = unsigned;
constexpr Block point(int i) { return Block(1) << i; }
void check(bool good) {
    if (!good) std::abort();
}

int n;
std::vector<Block> fixed_blocks, optional_blocks;
std::vector<Family> must_cover, conditional[448];
Family incompatible[448];
unsigned long long visits = 0;
int chosen[42];

bool meet(Block x, Block y) { return bool(x & y); }
bool valid_triple(Block t) {
    for (Block b : fixed_blocks) if (std::popcount(t & b) > 1) return false;
    return true;
}

void build() {
    optional_blocks.clear();
    must_cover.clear();
    for (int i = 0; i < n; ++i)
        for (int j = i + 1; j < n; ++j)
            for (int k = j + 1; k < n; ++k) {
                Block t = point(i) | point(j) | point(k);
                if (valid_triple(t)) optional_blocks.push_back(t);
            }
    int size = int(optional_blocks.size());
    check(size <= 448);

    Family containing[18];
    for (int i = 0; i < size; ++i)
        for (Block x = optional_blocks[i]; x; x &= x - 1)
            containing[std::countr_zero(x)].set(i);

    // The three fixed blocks through each external point forbid using
    // the corresponding edges again. Demand each other pair explicitly.
    Block adjacent[18]{};
    for (int i = 0; i < n; ++i)
        for (Block b : fixed_blocks)
            if (meet(point(i), b)) adjacent[i] |= b & (point(n) - 1);
    for (int i = 0; i < n; ++i) adjacent[i] ^= point(i);
    for (int score = 3; score >= 0; --score)
        for (int i = 0; i < n; ++i) for (int j = i + 1; j < n; ++j)
            if (!meet(adjacent[i], point(j)) &&
                std::popcount(adjacent[i] & adjacent[j]) == score)
                must_cover.push_back(containing[i] & containing[j]);
    check(int(must_cover.size()) == n * (n - 4) / 2);

    // Record which fixed blocks other than the base are met by each triple.
    unsigned touches[448]{};
    for (int i = 0; i < size; ++i) {
        conditional[i].clear();
        incompatible[i].reset();
        incompatible[i].set(i);
        for (int j = 1; j < int(fixed_blocks.size()); ++j)
            if (meet(optional_blocks[i], fixed_blocks[j])) touches[i] |= point(j);
        for (int j = 0; j < i; ++j) {
            Block shared = optional_blocks[i] & optional_blocks[j];
            if (std::popcount(shared) >= 2 || (!shared && !(touches[i] & touches[j]))) {
                incompatible[i].set(j);
                incompatible[j].set(i);
            }
        }
    }

    Family meets_fixed[28], meets_optional[448];
    auto meeting = [&](Block b) {
        Family f;
        for (Block v = b & (point(n) - 1); v; v &= v - 1)
            f |= containing[std::countr_zero(v)];
        return f;
    };
    for (int i = 0; i < int(fixed_blocks.size()); ++i)
        meets_fixed[i] = meeting(fixed_blocks[i]);
    for (int i = 0; i < size; ++i) meets_optional[i] = meeting(optional_blocks[i]);

    // Direct tests of intersections replace the four-partner formula.
    for (int i = 0; i < int(fixed_blocks.size()); ++i) for (int j = 0; j < i; ++j) {
        Block a = fixed_blocks[i], b = fixed_blocks[j];
        if (meet(a, b)) continue;
        Block skip = a | b;
        for (Block c : fixed_blocks) if (meet(c, a) && meet(c, b)) skip |= c;
        Family options = meets_fixed[i] & meets_fixed[j];
        for (int t = 0; t < size; ++t)
            if (!meet(optional_blocks[t], skip))
                conditional[t].push_back(options & meets_optional[t]);
    }
}

// 'open' contains no selected blocks. Check requirements before accepting.
bool extend(int depth, Family open, const Family &used) {
    ++visits;
    auto target = n * (n - 4) / 6;
    std::size_t best = 449;
    Family choices;
    auto inspect = [&](const Family &need) {
        Family avail = need & open;
        auto length = avail.count();
        if (length < best && (used & need).none()) {
            best = length;
            choices = avail;
        }
    };
    for (int d = depth - 1; d >= 0 && best > 1; --d) {
        for (const Family &need : conditional[chosen[d]]) {
            inspect(need);
            if (best <= 1) break;
        }
    }
    if (best > 1) for (const auto &need : must_cover) {
        inspect(need);
        if (depth == 0 || best <= 1) break;
    }
    if (best == 0) return false;
    if (depth == target) return best == 449;
    check(best <= 448);
    // Reverse candidate order relative to the natural enumeration.
    for (int i = int(optional_blocks.size()) - 1; best > 0; --i) {
        check(i >= 0);
        if (!choices[i]) continue;
        --best;
        chosen[depth] = i;
        Family next = used;
        next.set(i);
        open.reset(i);
        if (extend(depth + 1, open & ~incompatible[i], next)) return true;
    }
    return false;
}

// The cyclic system A3 in Forbes, Grannell and Griggs (2005), section 5.
// Verify all eight adjacency patterns, then ensure every choice of the base
// block permits the known completion through this search.
void control() {
    std::vector<Block> blocks;
    for (auto [a, b] : {std::pair{1, 8}, std::pair{2, 5}, std::pair{4, 10}})
        for (int i = 0; i < 19; ++i)
            blocks.push_back(point(i) | point((i + a) % 19) | point((i + b) % 19));
    for (int i = 0; i < 57; ++i) for (int j = 0; j < i; ++j) {
        check(std::popcount(blocks[i] & blocks[j]) <= 1);
        for (int k = 0; k < j; ++k) {
            unsigned patterns = 0;
            for (int t = 0; t < 57; ++t) if (t != i && t != j && t != k)
                patterns |= point(int(meet(blocks[t], blocks[i])) +
                                  2 * meet(blocks[t], blocks[j]) +
                                  4 * meet(blocks[t], blocks[k]));
            check(patterns == 255);
        }
    }
    n = 16;
    for (Block base : blocks) {
        int perm[19], p = 0, q = 16;
        for (int i = 0; i < 19; ++i) perm[i] = (base & point(i)) ? q++ : p++;
        fixed_blocks = {point(16) | point(17) | point(18)};
        std::vector<Block> outside;
        for (Block b : blocks) if (b != base) {
            Block t = 0;
            for (int i = 0; i < 19; ++i) if (b & point(i)) t |= point(perm[i]);
            (meet(b, base) ? fixed_blocks : outside).push_back(t);
        }
        build();
        Family permitted;
        for (int i = 0; i < int(optional_blocks.size()); ++i)
            if (std::find(outside.begin(), outside.end(), optional_blocks[i]) != outside.end())
                permitted.set(i);
        check(permitted.count() == 32 && extend(0, permitted, {}));
    }
    std::cerr << "Order 19 positive control passed for 57 base blocks\n";
    visits = 0;
}
}

int main() {
    control();
    n = 18;
    std::string input;
    int count = 0;
    while (std::cin >> input) {
        check(input.size() == 54);
        fixed_blocks = {point(18) | point(19) | point(20)};
        unsigned links[18]{};
        for (int i = 0; i < 54; ++i) {
            int a = i % 18, b = input[i] - 'A';
            check(0 <= b && b < 18 && b != a && input[i - a + b] == 'A' + a);
            links[a] |= point(a) | point(b);
            if (a < b) fixed_blocks.push_back(point(a) | point(b) | point(18 + i / n));
        }
        bool skip = false;
        for (auto x : links) {
            check(std::popcount(x) == 4);
            if (std::count(links, links + n, x) == 4) skip = true;
        }
        if (!skip) {
            build();
            Family all;
            for (int i = 0; i < int(optional_blocks.size()); ++i) all.set(i);
            if (extend(0, all, {})) {
                std::cerr << "Local survivor " << input << '\n';
                return 2;
            }
        }
        if (++count % 2048 == 0) std::cerr << count << " roots checked\n";
    }
    check(std::cin.eof());
    std::cout << "Independent test checked " << count << " roots, " << visits << " calls\n";
}
