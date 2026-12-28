namespace pre {
using namespace std;
using sl::A;
using sl::bit;
using sl::low;
using sl::pc;
using sl::U;
struct Projection {
  const A &base;
  gr::Spec ip;
  struct Projected {
    double c[29], sum;
    U mask;
    double product(U y) const {
      double v = sum;
      for (U a = y; a; a &= a - 1)
        v -= 9 * c[low(a)];
      return v;
    }
  };
  vector<Projected> proj;
  unordered_map<U, int> where;
  vector<vector<double>> cross;
  int count = 0;
  Projection(const A &b) : base(b), ip(b) {}
  void prepare(const A &cols, int r) {
    proj.clear();
    where.clear();
    cross.clear();
    count = 0;
    if (ip.neg || ip.uncertain || ip.np < 29)
      return;
    for (U z : cols)
      if (z & bit(r)) {
        Projected t{};
        t.mask = z;
        for (int j = 0; j < 29; j++) {
          double v = ip.vbase[j];
          for (int k = 0; k < 5; k++)
            v += ip.vtab[j][k][z >> (6 * k) & 63];
          t.c[j] = v;
          t.sum += v;
        }
        where[z] = count++;
        proj.push_back(t);
      }
    cross.resize(count);
    for (int i = 0; i < count; i++) {
      cross[i].resize(count);
      for (int j = 0; j <= i; j++)
        cross[i][j] = cross[j][i] = 1 + 27 * (i == j) - proj[i].product(proj[j].mask);
    }
  }
  bool witness(const sl::Sleeve &s, const int *idx, const double *w) const {
    double v[36] = {};
    for (int i = 0; i < 7; i++) {
      v[i + 29] = w[i];
      for (int j = 0; j < 29; j++)
        v[j] -= w[i] * proj[idx[i]].c[j];
    }
    double mx = 0;
    for (double x : v) {
      if (!isfinite(x))
        return false;
      mx = max(mx, abs(x));
    }
    if (!(mx > 0))
      return false;
    long long z[36], su = 0, q = 0;
    for (int i = 0; i < 36; i++) {
      double y = (v[i] / mx) * 1000000.;
      if (!isfinite(y) || abs(y) > 1000001)
        return false;
      z[i] = llround(y);
      su += z[i];
      q += 27 * z[i] * z[i];
      U e = i < 29 ? base[i] : s.z[i - 29] | s.links[i - 29];
      for (U a = e & (bit(i) - 1); a; a &= a - 1)
        q -= 18 * z[i] * z[low(a)];
    }
    return q + su * su < 0;
  }
  bool bad(const sl::Sleeve &s) const {
    if (!count)
      return ip.neg;
    int idx[7], p[7];
    double h[7][7]{}, l[7][7]{};
    for (int i = 0; i < 7; i++) {
      idx[i] = where.at(s.z[i]);
      p[i] = i;
      for (int j = 0; j <= i; j++)
        h[i][j] = h[j][i] = cross[idx[i]][idx[j]] - 27 * (i != j && idx[i] == idx[j]) -
                            9 * int(s.links[i] >> (29 + j) & 1);
    }
    for (int t = 0; t < 7; t++) {
      int im = t, ng = -1;
      for (int k = t; k < 7; k++) {
        if (h[p[k]][p[k]] < -1.e-7) {
          ng = p[k];
          break;
        }
        if (h[p[k]][p[k]] > h[p[im]][p[im]])
          im = k;
      }
      if (ng >= 0) {
        double x[7] = {};
        x[ng] = 1;
        for (int k = t - 1; k >= 0; k--)
          for (int j = k + 1; j < 7; j++)
            x[p[k]] -= x[p[j]] * l[p[j]][k];
        return witness(s, idx, x);
      }
      swap(p[t], p[im]);
      int i = p[t];
      double d = h[i][i];
      if (!(d > 1.e-7))
        return false;
      for (int j = t + 1; j < 7; j++)
        l[p[j]][t] = h[p[j]][i] / d;
      for (int j = t + 1; j < 7; j++)
        for (int k = t + 1; k <= j; k++)
          h[p[j]][p[k]] = h[p[k]][p[j]] = h[p[j]][p[k]] - l[p[j]][t] * h[p[k]][i];
    }
    return false;
  }
};
} // namespace pre
