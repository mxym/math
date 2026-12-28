// Enumerate all 24-cliques in one residual graph. Zhang, Yongxian.
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using std::array;
using Word = std::uint64_t;
constexpr int words = 11, limit = words * 64, target = 24;
using Set = array<Word, words>;
Set neighbors[limit];
int coordinates[limit][12], path[target + 1];
long long nodes = 0, leaves = 0;
void visit(const Set &pool, int need) {
  ++nodes;
  // Remove need-1 independent sets. At least one remaining vertex
  // must be in any clique of the desired size.
  Set left = pool;
  for (int i = 0; i < need - 1; ++i) {
    Set free = left;
    bool any = false;
    for (int w = 0; w < words; ++w) {
      while (free[w]) {
        any = true;
        int j = __builtin_ctzll(free[w]);
        free[w] &= free[w] - 1;
        left[w] ^= Word(1) << j;
        const Set &adj = neighbors[64 * w + j];
        for (int u = w; u < words; ++u)
          free[u] &= ~adj[u];
      }
    }
    if (!any) return;
  }
  Set available = pool;
  for (int w = 0; w < words; ++w) {
    while (left[w]) {
      int j = __builtin_ctzll(left[w]);
      left[w] &= left[w] - 1;
      path[need] = w * 64 + j;
      if (need == 1) {
        ++leaves;
        for (int k = 1; k <= target; ++k)
          std::printf("%d%c", path[k], k == target ? '\n' : ' ');
        continue;
      }
      available[w] ^= Word(1) << j;
      Set next;
      const Set &adj = neighbors[path[need]];
      for (int u = 0; u < words; ++u)
        next[u] = available[u] & adj[u];
      visit(next, need - 1);
    }
  }
}
int main() {
  int n;
  if (std::scanf("%d", &n) != 1 || n < 0 || n > limit) return 1;
  Set pool{};
  for (int r = 0; r < n; ++r) {
    pool[r / 64] |= Word(1) << (r % 64);
    for (int &v : coordinates[r])
      if (std::scanf("%d", &v) != 1 || v < 0 || v > 6) return 2;
    for (int s = 0; s < r; ++s) {
      int t = 0;
      for (int u = 0; u < 6; ++u)
        t += coordinates[r][u] * coordinates[s][6 + u];
      t %= 7;
      if (t == 1 || t == 3 || t == 4 || t == 6) {
        neighbors[r][s / 64] |= Word(1) << (s % 64);
        neighbors[s][r / 64] |= Word(1) << (r % 64);
      }
    }
  }
  visit(pool, target);
  std::printf("done %lld %lld\n", nodes, leaves);
}
