// Outward-rounded certificate for ResidualMarks.md
// clang++ -O3 -std=c++17 check_residual_marks.cpp -o /tmp/residual_marks
// /tmp/residual_marks
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>

using wide = unsigned __int128;
using u64 = std::uint64_t;
constexpr wide scale = wide(1000000000000ULL) * 1000000000000ULL;
constexpr wide unit = scale / 1000000000000ULL;

struct Boxes {
  const int r, d, p;
  int x[6]{}, reach[1001]{};
  Boxes(int rank, int grid, int cutoff) : r(rank), d(grid), p(cutoff) {}

  // Try all partitions into three labelled groups. The range covered
  // by a partition is open at both ends in v, on the scale 46*d.
  void partition(int i, int a, int b, int total) {
    if (3 * a >= d || 3 * b > 2 * d - 2 * total - d / 5)
      return;
    if (i <= r) {
      partition(i + 1, a, b, total);
      partition(i + 1, a + x[i], b, total);
      partition(i + 1, a, b + x[i], total);
      return;
    }
    int c = total - a - b;
    int right = std::min(
        {23 * (d - b - 2 * c),
         46 * (2 * d - a - 5 * b - 2 * c) - 10 * d - (8 * d + 99) / 100,
         32 * (2 * d - a - 5 * b - 2 * c) - 14 * (c - b)});
    reach[a] = std::max(reach[a], right);
  }

  bool covers(int q, int sum) {
    std::fill(reach, reach + d / 3 + 1, 0);
    x[r] = q;
    partition(0, 0, 0, sum + q);
    int top = reach[0];
    for (int a = 1; 3 * a <= d; ++a) {
      if (top <= 46 * a)
        return false;
      top = std::max(top, reach[a]);
    }

    return 3 * top > 46 * d;
  }
  // Three sorted upper endpoints and a separately verified residual length.
  struct Item {
    int x[3], q;
  };
  std::vector<Item> bins;
  void enumerate(int i, int low, int sum) {
    if (i == r) {
      int lo = d / 2 - sum, hi = std::min(32 * d / 100, 555 * d / 1000 - sum);
      if (lo >= hi || !covers(lo + 1, sum))
        return;
      ++lo;
      while (lo < hi) {
        int mid = (lo + hi + 1) / 2;
        if (covers(mid, sum))
          lo = mid;
        else
          hi = mid - 1;
      }
      if (2 * (sum + lo) <= d + r)
        return;
      bins.push_back({{x[0], x[1], x[2]}, lo});
      return;
    }
    int last = std::min((499 * d / 1000 - sum) / (r - i), 32 * d / 100);
    for (int j = low; j <= last; ++j) {
      x[i] = j;
      enumerate(i + 1, j, sum + j);
    }
  }
  static constexpr int step = 4;
  int stride;
  std::vector<u64> pre;
  // Encode the shared multiset of size 0, 1 or 2, then the bucket
  // of the lower endpoint sum of all additional entries.
  int get(int x, int y, int t) {
    return (((y ? y * (y - 1) / 2 + x + 32 * d / 100 : x)) * stride + t / step);
  }
  static constexpr u64 base = 1000000000000ULL;
  // For each possible shared submultiset of z, charge the reciprocal
  // mass of the remaining coordinates rounded up. Equal intervals
  // in the shared part must use the earliest available copies.
  void fill(const Item &z, u64 w) {
    auto h = z.x;
    for (int mask = 0; mask < 7; ++mask) {
      int l = 0, j = 0, tot = 0, den = 1;
      bool ok = true;
      for (int i = 0; i < 3; ++i) {
        if (mask >> i & 1) {
          if (i && h[i] == h[i - 1] && !(mask >> (i - 1) & 1)) {
            ok = false;
            break;
          }
          if (!l)
            l = h[i];
          else
            j = h[i];
        } else {
          tot += h[i] - 1;
          den *= h[i] - 1;
          if (i && h[i] == h[i - 1] && !(mask >> (i - 1) & 1))
            den *= (i == 2 && h[0] == h[i] && !(mask & 1)) ? 3 : 2;
        }
      }
      if (ok && tot <= 32 * d / 100)
        pre[get(l, j, tot)] += (w + den - 1) / den;
    }
  }

  // The shared entries in the query are now actual labelled choices.
  // Include each choice, even when some intervals coincide.
  u64 row(const Item &z, u64 w, int top) {
    auto a = z.x;
    int q = std::min(z.q, top - a[0] - a[1] - a[2] + 3);
    u64 fr = w + pre[get(0, 0, q)];
    for (int i = 0; i < 3; ++i) {
      fr += pre[get(a[i], 0, q)];
      for (int j = i + 1; j < 3; ++j)
        fr += pre[get(a[i], a[j], q)];
    }
    return fr;
  }
  wide run(int gap, int it) {
    enumerate(0, p + 1, 0);
    auto h = 32 * d / 100 + 2;
    stride = (32 * d / 100) / step + 3;
    pre.resize((h * (h + 1) / 2) * stride);
    wide tot = 0;
    size_t n = bins.size();
    printf("d=%d p=%d num=%zu\n", d, p, n);
    fflush(stdout);
    for (int low = d / 2; low < 555 * d / 1000; low += gap) {
      int top = low + gap;
      std::vector<Item> active;
      for (const auto &z : bins) {
        int s = z.x[0] + z.x[1] + z.x[2];
        if (s + z.q - 3 > low && s + top < d)
          active.push_back(z);
      }
      std::vector<u64> w(active.size(), base);
      // Use any of the five positive row tests, separately for each layer.
      wide inc = 0;
      for (int pass = 0; pass <= it; ++pass) {
        std::fill(pre.begin(), pre.end(), 0);
        for (size_t i = 0; i < active.size(); ++i)
          fill(active[i], w[i]);
        for (int i = 0; i < (h * (h + 1) / 2); ++i)
          for (int j = 1; j < stride; ++j)
            pre[i * stride + j] += pre[i * stride + j - 1];
        wide cost = 0;
        for (size_t i = 0; i < active.size(); ++i) {
          auto z = active[i];
          auto a = z.x;
          int l = (a[0] == a[1] ? 2 : 1) *
                  (a[2] == a[1] ? (a[0] == a[2] ? 3 : 2) : 1);
          u64 den = u64(a[0]) * a[1] * a[2] * l;
          int high = std::min(top, a[0] + a[1] + a[2] + z.q - 3);
          // Floor the contribution. Only the next pass needs a positive weight.
          u64 y = wide(w[i]) * base / row(z, w[i], top);
          w[i] = std::max<u64>(1, y);
          cost += wide(high - low) * y * unit / (d * den);
        }
        inc = std::max(inc, cost);
      }
      tot += inc;
    }
    printf("10^12 times the gain is at least %llu\n", u64(tot / unit));
    return tot;
  }
};
int main() {
  Boxes b{3, 1800, 26};
  wide gain = b.run(4, 4);
  return gain * 40352 > 176 * scale ? 0 : 1;
}
