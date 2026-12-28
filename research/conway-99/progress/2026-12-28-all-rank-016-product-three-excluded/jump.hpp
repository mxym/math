#include <stdexcept>
// All rejections here use integer inequalities. If bounded arithmetic
// cannot carry an elimination, retry via the older one-column verifier.
namespace jump {
using namespace std;
using sl::A;
using sl::bit;
using sl::low;
using sl::pc;
using sl::U;
using L = long long;
using I = __int128;
struct Decline {};
constexpr int DP = 10, MX = 46;
struct Item {
  U w, seen, twice;
  L rem, against[DP];
};
using DS = vector<vector<Item>>;
inline L bounded(I x) {
  constexpr L lim = 1LL << 61;
  if (x > lim || x < -I(lim))
    throw Decline{};
  return L(x);
}
inline L divide(I x, L d) {
  // Approximate the integer quotient, and check the product.
  double a = double(x) / double(d);
  if (!(abs(a) < 2.4e18))
    throw Decline{};
  L q = llround(a);
  if (I(q) * d == x)
    return bounded(q);
  q = bounded(x / d);
  if (I(q) * d != x)
    throw Decline{};
  return q;
}
// For a fixed exterior column z, evaluate the scaled residual inner
// product with w assuming nonadjacency. Only old-board bits enter here.
struct Project {
  L c[MX], sum;
  Project(const gr::Spec &s, U z) {
    I v = s.DD;
    for (int i = 0; i < s.n; i++) {
      I h = s.nrs[i];
      for (U a = z & (bit(s.n) - 1); a; a &= a - 1)
        h -= I(9) * s.num[i][low(a)];
      v -= h;
      c[i] = bounded(9 * h);
    }
    sum = bounded(v);
  }
  L cross(U w, int n) const {
    I v = sum;
    for (U a = w & (bit(n) - 1); a; a &= a - 1)
      v += c[low(a)];
    return bounded(v);
  }
};
struct State {
  const gr::Spec &sp;
  L DD[DP + 1], root[DP];
  int maxDepth, limit;
  int used = 0;
  State(const gr::Spec &s, int d, int l) : sp(s), maxDepth(d), limit(l) {
    if (!s.exactOK || d > DP || s.n + d > MX || s.DD <= 0 || s.DD > (1LL << 56))
      throw Decline{};
    DD[0] = bounded(s.DD);
  }
  // seen and twice count old contacts plus the indicator of adjacency.
  static Item init(const gr::Spec &s, U w) {
    Item u{};
    u.w = w;
    U a = w, b = 0;
    I v = s.alls;
    for (U t = w; t; t &= t - 1) {
      int i = low(t);
      b |= a & s.B[i];
      a |= s.B[i];
      v -= I(18) * s.nrs[i];
      v += I(81) * s.num[i][i];
      for (U r = t & (t - 1); r; r &= r - 1)
        v += I(162) * s.num[i][low(r)];
    }
    u.rem = bounded(I(28) * s.DD - v);
    u.seen = a;
    u.twice = b;
    assert(u.rem >= 0);
    return u;
  }
  static bool moments(DS &ds, int n, const int (&req)[MX][MX]) {
    for (;;) {
      U lo[MX][MX]{}, hi[MX][MX]{};
      int before = 0;
      for (int c = 0; c < ds.size(); c++) {
        if (ds[c].empty())
          return false;
        U v = bit(n) - 1;
        before += ds[c].size();
        for (const auto &z : ds[c]) {
          U w = z.w;
          v &= w;
          for (U a = w; a; a &= a - 1) {
            int i = low(a);
            for (U b = a; b; b &= b - 1)
              hi[i][low(b)] |= bit(c);
          }
        }
        for (U a = v; a; a &= a - 1) {
          int i = low(a);
          for (U b = a; b; b &= b - 1)
            lo[i][low(b)] |= bit(c);
        }
      }
      U must[64]{}, other[64][MX]{};
      for (int i = 0; i < n; i++)
        for (int j = i; j < n; j++) {
          U a = hi[i][j], b = lo[i][j];
          int u = pc(a), l = pc(b), g = req[i][j];
          if (g < l || g > u)
            return false;
          if (l == u)
            continue;
          if (g == u)
            for (U z = a ^ b; z; z &= z - 1)
              must[low(z)] |= bit(i) | bit(j);
          if (g == l)
            for (U z = a ^ b; z; z &= z - 1)
              other[low(z)][i] |= bit(j);
        }
      int after = 0;
      for (int c = 0; c < ds.size(); c++) {
        auto &d = ds[c];
        int m = 0;
        for (int t = 0; t < d.size(); t++) {
          U w = d[t].w;
          if ((must[c] & w) != must[c])
            continue;
          bool ok = true;
          for (U a = w; a; a &= a - 1)
            if (other[c][low(a)] & w) {
              ok = false;
              break;
            }
          if (ok) {
            if (m != t)
              d[m] = d[t];
            m++;
          }
        }
        d.resize(m);
        if (!m)
          return false;
        after += m;
      }
      if (before == after)
        return true;
    }
  }
  bool choose(const A &b, const DS &ds, int d) {
    if (d == maxDepth)
      return false;
    int idx = 0, n = b.size();
    assert(n == sp.n + d && ds.size() == 99 - n && ds.size() <= 64);
    for (int i = 1; i < ds.size(); i++)
      if (ds[i].size() < ds[idx].size())
        idx = i;
    int req[MX][MX]{};
    U limited[MX]{}, full = 0;
    for (int i = 0; i < n; i++)
      for (int j = i; j < n; j++) {
        int v = i == j ? 14 - pc(b[i]) : 2 - int(b[i] >> j & 1) - pc(b[i] & b[j]);
        assert(v >= 0);
        req[i][j] = v;
        if (v < 2)
          limited[i] |= bit(j), limited[j] |= bit(i);
        if (i == j && v < 2)
          full |= bit(i);
      }
    for (const auto &z : ds[idx]) {
      if (++used > limit)
        return false;
      if (pc(z.w) > 14)
        continue;
      // Scale of the next Schur block is R/9 for a nonzero pivot.
      const L R = root[d] = z.rem;
      if (R % 9)
        throw Decline{};
      L den = DD[d];
      DD[d + 1] = R ? R / 9 : den;
      Project mat(sp, z.w);
      DS next;
      next.reserve(ds.size() - 1);
      bool ok = true;
      for (int j = 0; j < ds.size(); j++)
        if (j != idx) {
          auto &arr = next.emplace_back();
          arr.reserve(ds[j].size());
          for (const auto &w : ds[j]) {
            U both = z.w & w.w;
            int ct = pc(both);
            if (ct > 2 || (both & full))
              continue;
            if (ct == 2 && (limited[low(both)] & (both & (both - 1))))
              continue;
            L c = mat.cross(w.w, sp.n);
            for (int k = 0; k < d; k++)
              if (root[k])
                c = divide(I(root[k]) * c - I(z.against[k]) * w.against[k], 9 * DD[k]);
            // For an edge neither side may see a saturated old site through it.
            int possible = ct < 2 && !(z.twice & w.w) && !(w.twice & z.w);
            for (int e = 0; e <= possible; e++) {
              L h = bounded(I(c) - I(e) * 9 * den);
              I disc = I(R) * w.rem - I(h) * h;
              if (disc < 0)
                continue;
              Item &v = arr.emplace_back(w);
              v.against[d] = h;
              v.rem = R ? divide(disc, 9 * den) : w.rem;
              if (e) {
                v.w |= bit(n);
                v.twice |= v.seen & z.w;
                v.seen |= z.w;
              }
              if (ct + e)
                v.seen |= bit(n);
              if (ct + e == 2)
                v.twice |= bit(n);
            }
          }
          if (arr.empty()) {
            ok = false;
            break;
          }
        }
      if (!ok)
        continue;
      int req2[MX][MX]{};
      for (int i = 0; i < n; i++) {
        for (int j = i; j < n; j++)
          req2[i][j] = req[i][j] - int((z.w >> i) & (z.w >> j) & 1);
        req2[i][n] = 2 - int(z.w >> i & 1) - pc(z.w & b[i]);
      }
      req2[n][n] = 14 - pc(z.w);
      if (!moments(next, n + 1, req2))
        continue;
      A c = b;
      for (U a = z.w; a; a &= a - 1)
        c[low(a)] |= bit(n);
      c.push_back(z.w);
      if (!choose(c, next, d + 1))
        return false;
    }
    return true;
  }
  bool close(const A &b, const ad::DS &ds) {
    DS start;
    for (const auto &cell : ds) {
      auto &v = start.emplace_back();
      v.reserve(cell.size());
      for (U w : cell)
        if (pc(w) <= 14)
          v.push_back(init(sp, w));
      if (v.empty())
        return true;
    }
    return choose(b, start, 0);
  }
};
} // namespace jump
