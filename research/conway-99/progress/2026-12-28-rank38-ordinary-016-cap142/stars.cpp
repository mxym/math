// Test the necessary local conditions for any 24 chosen sources through x.
// Zhang, Yongxian. Use a C++17 compiler, without NDEBUG.
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <algorithm>
#include <cassert>
#include <functional>
#include <iostream>
#include <map>
#include <tuple>
#include <vector>

namespace {
constexpr int m = 24, impossible = 250;
int k;
int pairs(int n) { return n * (n - 1) / 2; }
int triples(int n) { return n * (n - 1) * (n - 2) / 6; }
struct Type {
  int r, u, least;
  int centers() const { return r - u; }
};
std::vector<Type> types;
Type a[14];
int d[14];
long long profiles, degrees, arrows, survivors;
std::map<std::tuple<int, int, int, int>, int> memo;

// Minimum sum of the remaining degrees, allowing types up through index i.
// 250 is larger than the sum of any 14 degrees.
int minimum(int i, int n, int r, int u) {
  if (u < 0 || u > r || r < n)
    return impossible;
  if (n == 0)
    return r == 0 ? 0 : impossible;
  if (i < 0 || r > n * types[i].r)
    return impossible;
  auto &val = memo[{i, n, r, u}];
  if (val)
    return val;
  Type p = types[i];
  return val = std::min(minimum(i - 1, n, r, u), p.least + minimum(i, n - 1, r - p.r, u - p.u));
}

bool capacity() {
  for (int i = 0; i < k; ++i) {
    std::vector<int> bounds;
    for (int j = 0; j < k; ++j)
      if (j != i) {
        bounds.push_back(std::min({5, a[i].r, a[j].r, a[i].centers() + a[j].centers(), d[i] - 1,
                                   d[j] - 1, (d[i] + d[j] - 2) / 3}));
      }
    std::sort(bounds.begin(), bounds.end(), std::greater<int>());
    int upper = 0;
    assert(d[i] < (int)k);
    for (int j = 0; j < d[i]; ++j)
      upper += bounds[j];
    if (upper < 3 * a[i].r - a[i].u)
      return false;
  }
  return true;
}

// Restore every degree consistent with a chosen profile.
void fill(int i, int slack, int inactive) {
  if (i == k) {
    if (slack % 2)
      return;
    // If no label is vacant, the two inactive tips must be mates.
    if (k == 12 && slack == 0)
      for (int j = 0; j < k; ++j)
        if (3 * a[j].r - 2 * a[j].u > pairs(d[j]) - std::max(0, d[j] - 5))
          return;
    ++degrees;
    int paid = 0;
    for (int j = 0; j < k; ++j)
      paid += std::max(0, 2 * a[j].u + d[j] - 12);
    if (paid > m)
      return;
    ++arrows;
    if (capacity())
      ++survivors;
    return;
  }
  Type p = a[i];
  int lo = p.least;
  if (i && p.r == a[i - 1].r && p.u == a[i - 1].u)
    lo = d[i - 1];
  int hi = std::min({12 - p.u, 3 * p.r - p.u, k - 1 - p.u, p.least + slack});
  for (d[i] = lo; d[i] <= hi; ++d[i]) {
    int left = inactive - (d[i] + p.u == k - 1);
    if (left >= 0)
      fill(i + 1, slack + p.least - d[i], left);
  }
}

// Nonincreasing type indices. The triple bound holds for every prefix.
void profiles_from(int i, int n, int r, int u, int budget) {
  if (minimum(i, n, r, u) > budget)
    return;
  int j = k - n;
  int available = triples(j) - std::max(0, j - 7) * std::max(0, j - 2);
  if (4 * m - r > 2 * m + available)
    return;
  if (n == 0) {
    assert(r == 0 && u == 0);
    ++profiles;
    fill(0, budget, 14 - k);
    return;
  }
  for (int h = i; h >= 0; --h) {
    Type p = types[h];
    if (n * p.r < r)
      break;
    a[j] = p;
    profiles_from(h, n - 1, r - p.r, u - p.u, budget - p.least);
  }
}
} // namespace

int main() {
  std::cout << "k profiles degrees after_arrows survivors\n";
  for (k = 4; k <= 14; ++k) {
    types.clear();
    memo.clear();
    profiles = degrees = arrows = survivors = 0;
    for (int r = 1; r <= 18; ++r)
      for (int u = 0; u <= r; ++u) {
        for (int v = 2; v <= 12; ++v) {
          if (v + u > std::min(12, k - 1) || v > 3 * r - u || 3 * r - u > 5 * v)
            continue;
          if (3 * r - 2 * u > pairs(v) - std::max(0, v - 6))
            continue;
          types.push_back({r, u, v});
          break;
        }
      }
    int inactive = 14 - k;
    int cap = 168 - 4 * m - 2 * (pairs(inactive) - inactive / 2);
    profiles_from(int(types.size()) - 1, k, 4 * m, 2 * m, cap);
    std::cout << k << " " << profiles << " " << degrees << " " << arrows << " " << survivors
              << "\n";
    assert(survivors == 0);
  }
}
