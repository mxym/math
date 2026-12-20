#include <limits>
#include <stdexcept>
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <fstream>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using ll = long long;
using U = uint64_t;
U bit(int i) { return U(1) << i; }
int bc(U x) { return __builtin_popcountll(x); }
int lo(U x) { return __builtin_ctzll(x); }
int cost(int x) { return x * (x - 1) / 2; }
#define FOR(q, r) for (int q = 0; q < (r); q++)
#define EACH(x, s) for (U x##m = (s), x; x##m && ((x = lo(x##m)), true); x##m &= x##m - 1)
bool reverse_order = false;
constexpr U maskB = 3ULL << 29, maskW = 511ULL << 31, maskP = 127, maskN = 127 << 7;
// Old indices 0..6 P, 7..13 N, 14..25 high Z, 26..28 low Z,
// 29,30 B, 31..39 W. A mask represents a subset of these vertices.
struct Search {
  int rowType[40]{};
  bool (*finish)(Search&) = nullptr;
  int id, e, t0, t1, c, eb, E, low, hh, w[40]{}, oo[40]{}, d[40]{}, p[40]{}, n[40]{}, k[40]{}, ell[40]{},
      a[40]{}, b[40]{}, s[40]{}, h[40]{}, q[40][40], m[40]{};
  int rem[40]{}, cell[40][40]{}, need[40]{}, Eleft;

  U x[40]{}, H = 0, HZ = 0;
  ll stats[24]{};
  int edge(int i, int j) { return (x[i] >> j) & 1; }
  void flip(int i, int j) {
    x[i] ^= bit(j);
    x[j] ^= bit(i);
  }
  int Q(int i, int j) { return (i == j ? 14 : 2) - edge(i, j) - bc(x[i] & x[j]); }
  bool read(istream &f) {
    int n0, n1;
    if (!(f >> id >> e >> n0 >> n1))
      return false;
    H = 3 | bit(n0 + 6) | bit(n1 + 6);
    HZ = H | maskB | (((1ULL << 12) - 1) << 14);
    FOR(i, 31) h[i] = 1 + ((HZ >> i) & 1);
    FOR(i, 7) FOR(j, 7) if (bc((i + 1) & (j + 1)) & 1) flip(i, 7 + j);
    for (int i : {29, 30}) {
      f >> p[i] >> n[i];
      p[i]--;
      n[i] += 6;
      flip(i, p[i]);
      flip(i, n[i]);
    }
    f >> t0 >> t1 >> c >> eb >> w[29] >> w[30];
    FOR(i, 14) f >> w[i];
    f >> d[29] >> d[30] >> E;
    if (eb)
      flip(29, 30);
    FOR(i, t0) flip(29, 26 + i);
    FOR(i, t1) flip(30, 28 - i);
    FOR(i, 3 - t0) flip(29, 14 + i);
    FOR(i, 3 - t1) flip(30, 17 - t0 - c + i);
    low = t0 + t1 - 3;
    hh = 6 - t0 - t1 - c;
    for (int i = 14; i < 29; i++)
      w[i] = bc(x[i] & maskB) + 3 * h[i] - 4;
    FOR(i, 31) {
      oo[i] = 14 - bc(x[i]) - w[i] - 2 * h[i];
      rem[i] = w[i];
      FOR(j, 31) cell[i][j] = q[i][j] = Q(i, j);
    }
    FOR(i, 14) k[i] = bc(x[i] & H);
    for (int i : {29, 30}) {
      k[i] = k[p[i]] + k[n[i]];
      a[i] = bc(x[i] & H);
      b[i] = eb;
      ell[i] = bc(x[i] & (7ULL << 26));
      s[i] = 6 - 3 * d[i] + k[i];
    }
    int y = 31;
    FOR(i, 7) FOR(z, w[i]) p[y++] = i;
    return true;
  }
  void init() { pn(31, E); }
  // W is unordered. Sort the vertices by p, n, and finally the B bit mask.
  void pn(int j, int budget) {
    if (j == 40) {
      stats[0]++;
      fillB(29, 31, w[29]);
      return;
    }
    int v = p[j], start = (j > 31 && p[j - 1] == v ? n[j - 1] : 7);
    for (int t = start; t < 14; t++)
      if (rem[t] && cell[v][t]) {
        int A = h[v] + h[t] - 2, K = k[v] + k[t], cost0 = cost(2 - A);
        if (cost0 > budget)
          continue;
        if (e == 2 && (20 + 14 * (2 - A) - 4 * A - 6 * K) * (20 + 14 * (2 - A) - 4 * A - 6 * K) >
                          42 * (36 - 6 * edge(v, t)))
          continue;
        n[j] = t;
        a[j] = A;
        k[j] = K;
        flip(j, v);
        flip(j, t);
        --rem[t];
        --cell[v][t];
        pn(j + 1, budget - cost0);
        flip(j, v);
        flip(j, t);
        ++rem[t];
        ++cell[v][t];
      }
  }
  void fillB(int r, int j, int left) {
    if (!left) {
      if (r == 29) {
        fillB(30, 31, w[30]);
        return;
      }
      for (int i = 32; i < 40; i++)
        if (p[i] == p[i - 1] && n[i] == n[i - 1] && (x[i] & maskB) < (x[i - 1] & maskB))
          return;
      stats[1]++;
      lowZ(0, 31);
      return;
    }
    for (int i = j; i <= 40 - left; i++) {
      if (!cell[p[i]][r] || !cell[n[i]][r] || Q(i, r) < 1)
        continue;
      if (r == 30 && edge(i, 29) && Q(r, 29) < 1)
        continue;
      if (i > 31 && p[i] == p[i - 1] && n[i] == n[i - 1] && edge(i - 1, r))
        continue;
      flip(r, i);
      cell[p[i]][r]--;
      cell[n[i]][r]--;
      fillB(r, i + 1, left - 1);
      flip(r, i);
      cell[p[i]][r]++;
      cell[n[i]][r]++;
    }
  }
  // Low Z with both B contacts have one W contact each. Sort these
  // choices because their Z labels are interchangeable.
  void lowZ(int t, int start) {
    if (t < low) {
      int z = 26 + t0 - 1 - t;
      for (int j = start; j < 40; j++)
        if (Q(j, 29) > 0 && Q(j, 30) > 0) {
          flip(z, j);
          ell[j]++;
          lowZ(t + 1, j);
          ell[j]--;
          flip(z, j);
        }
      return;
    }
    int budget = E;
    for (int i = 31; i < 40; i++) {
      b[i] = bc(x[i] & maskB);
      d[i] = 2 + ell[i] - a[i];
      s[i] = 2 - 3 * d[i] + k[i];
      w[i] = need[i] = 1 - d[i] + b[i];
      oo[i] = 9 - b[i] - w[i];
      if (w[i] < 0 || (budget -= cost(d[i])) < 0)
        return;
      int vi = 20 + 14 * d[i] - 4 * a[i] - 6 * k[i];
      if (vi * vi > (90 - 24 * e) * (36 - 6 * edge(p[i], n[i])))
        return;
    }
    if (e == 2) {
      for (int i = 31; i < 40; i++) {
        int r = s[i] - edge(i, 29) * d[29] - edge(i, 30) * d[30];
        if (r < -budget)
          return;
      }
    }
    Eleft = budget;
    for (int i = 29; i < 31; i++) {
      int sigma = s[i] - eb * d[59 - i];
      EACH(j, x[i] & maskW) sigma -= d[j];
      if (sigma < 4 - Eleft || sigma > 4 + oo[i] + Eleft)
        return;
    }
    stats[2]++;
    graphs(31);
  }
  // Add an edge of W only if its endpoints and all affected pairs
  // respect X^2+X <= 2 off the diagonal.
  bool checkedge(int i, int j) {
    if (Q(i, j) <= 0)
      return false;
    EACH(r, x[i]) if (Q(j, r) <= 0) return false;
    EACH(r, x[j]) if (Q(i, r) <= 0) return false;
    return true;
  }
  void graphs(int i) {
    while (i < 40 && !need[i])
      i++;
    if (i == 40) {
      stats[3]++;
      if (valid()) {
        stats[4]++;
        more();
      }
      return;
    }
    add(i, i + 1);
  }
  void add(int i, int start) {
    if (!need[i]) {
      graphs(i + 1);
      return;
    }
    for (int j = start; j <= 40 - need[i]; j++)
      if (need[j] && checkedge(i, j)) {
        need[i]--;
        need[j]--;
        flip(i, j);
        add(i, j + 1);
        flip(i, j);
        need[i]++;
        need[j]++;
      }
  }
  // All missing common neighbors of a W and a signed point lie in O.
  // Therefore their counts give lower bounds on common O neighbors
  // of W pairs, separately on each signed shore.
  bool valid() {
    for (int i = 31; i < 40; i++) {
      int sigma = s[i];
      EACH(j, x[i] & (maskB | maskW)) sigma -= d[j];
      if (sigma < -Eleft || sigma > oo[i] + Eleft)
        return false;
      m[i] = sigma;
      FOR(j, 14) {
        int z = Q(i, j);
        if (z < 0 || z > oo[j])
          return false;
        q[i][j] = z;
      }
      for (int j = 29; j < 31; j++) {
        int z = Q(i, j);
        if (z < 0 || z > oo[j] + 3 - ell[j])
          return false;
        q[i][j] = z;
      }
    }
    stats[5]++;
    FOR(i, 14) {
      int yd = 2 + 3 * k[i] - 2 * (h[i] - 1);
      EACH(j, x[i] & (maskW | maskB)) yd -= d[j];
      int hit = Q(i, 29) + Q(i, 30);
      if (yd < -Eleft || yd > oo[i] + Eleft + min(2 * h[i], hit))
        return false;
    }
    stats[6]++;
    for (int i = 31; i < 40; i++)
      for (int j = 31; j < i; j++) {
        int u = Q(i, j);
        if (u < 0)
          return false;
        int P = 0, R = 0;
        FOR(v, 7) P += max(0, q[i][v] + q[j][v] - oo[v]);
        FOR(v, 7) R += max(0, q[i][v + 7] + q[j][v + 7] - oo[v + 7]);
        if (max(P, R) > u)
          return false;
      }
    stats[7]++;
    return true;
  }

  constexpr static U maskZ1 = 7ULL << 26, maskD = maskW | maskZ1, maskK = maskP | maskN | maskB | maskD;
  // A row records its C,D contacts. Types 0,1,2 denote O,T,high Z.
  // dev costs d(d-1)/2. The extra signed labels are tested for existence
  // on each row and then forgotten.
  struct Profile {
    U mask;
    int type, dev;
  };
  struct List {
    vector<Profile> a;
  };

  List Ls[17], Trip[40];
  U C, adj[40], poss[40], two[40], pmn[40], sig1[40], sig2[40], pclass[40];
  U xx[40];
  int Qt[40], Qo[40], Qz[40], Z, dev, mul, xxn, multot;
  int mu[17], mv[17], mi[40][40];
  int ec[40];

  U allp;
  // Bits 0..48 index potential label pairs (p,n). For each known
  // vertex, sig1 and sig2 record whether one or two of p,n are in
  // its closed neighborhood. pmn imposes positive pair capacity.
  void assignlabels() {
    allp = 0;
    FOR(i, 40) pclass[i] = sig1[i] = sig2[i] = pmn[i] = 0;
    FOR(i, 7) for (int j = 7; j < 14; j++) if (Q(i, j) > 0) {
      U b = bit(7 * i + j - 7);
      allp |= b;
      pclass[i] |= b;
      pclass[j] |= b;
      U f = adj[i], g = adj[j];
      EACH(v, f | g) sig1[v] |= b;
      EACH(v, f & g) sig2[v] |= b;
      EACH(v, (poss[i] & poss[j]) & (maskD | maskB)) pmn[v] |= b;
    }
  }
  U labels(U row) {
    U v = allp;
    EACH(h, H) if ((row >> h) & 1) v &= pclass[h];
    else v &= ~pclass[h];
    U z = 0, y = 0;
    EACH(u, row & (maskD | maskB)) {
      v &= pmn[u];
      if (!v)
        return 0;
      U M = adj[u];
      if (M & y)
        return 0;
      y |= z & M;
      z |= M;
    }
    EACH(a, y) v &= ~sig1[a];
    EACH(a, z & ~y) v &= ~sig2[a];
    return v;
  }
  bool commonok(U row) {
    U z = 0, y = 0;
    EACH(i, row) {
      U M = adj[i];
      if (M & y)
        return false;
      y |= z & M;
      z |= M;
    }
    return true;
  }
  void store(U row, int kind, int delta) {
    U v = kind == 2 ? (U)commonok(row) : labels(row);
    if (!v)
      return;
    U r = row & C;
    Profile p{row, kind, delta};
    if (bc(r) == 1) {
      if (kind != 1)
        Trip[lo(r)].a.push_back(p);
      else {
        ec[lo(r)] = true;
      }
      return;
    }
    EACH(x, r) EACH(y, r & (bit(x) - 1)) Ls[mi[x][y]].a.push_back(p);
  }
  void complete(U row, U can, int j, int type, int delta) {
    if (j == 0) {
      store(row, type, delta);
      return;
    }
    while (bc(can) >= j) {
      int i = lo(can);
      can ^= bit(i);
      complete(row | bit(i), can & poss[i], j - 1, type, delta);
    }
  }

  // Work on the 28 known vertices K. The B,B entry of Q has already
  // subtracted c common high Z at setup. Add these back because all
  // high Z are now outside K. poss and two encode capacities >=1, >=2.
  void initcov() {
    C = H | maskB;
    FOR(i, 40) if (bit(i) & maskK) {
      adj[i] = (bit(i) | x[i]) & maskK;
      poss[i] = two[i] = 0;
      EACH(j, maskK & ~bit(i)) {
        int r = Q(i, j) + (i >= 29 && i < 31 && j >= 29 && j < 31 ? c : 0);
        if (r > 0)
          poss[i] |= bit(j);
        if (r > 1)
          two[i] |= bit(j);
      }
    }
    mul = xxn = 0;
    multot = 0;
    EACH(i, C) {
      ec[i] = 0;
      Trip[i].a.clear();
      Qt[i] = 4;
      Qo[i] = oo[i];
      Qz[i] = i >= 29 ? 3 - ell[i] : 0;
      EACH(j, C & (bit(i) - 1) & poss[i]) {
        mu[mul] = i;
        mv[mul] = j;
        mi[i][j] = mul;
        Ls[mul++].a.clear();
        multot += 1 + ((two[i] >> j) & 1);
      }
    }
    Z = c;
    for (int i = 26; i < 29; i++)
      Qt[i] = 2;
    dev = Eleft;
    assignlabels();
    for (U r = C; r; r = (r - 1) & C) {
      if (bc(r & maskP) > 1 || bc(r & maskN) > 1)
        continue;
      U can = maskD;
      bool ok = true;
      EACH(i, r) {
        if ((poss[i] & r) != (r ^ bit(i))) {
          ok = false;
          break;
        }
        can &= poss[i];
      }
      if (!ok)
        continue;
      int k = bc(r), a = bc(r & H), v = k - a;
      if (k && cost(v) <= dev)
        complete(r, can & maskZ1, k - 1, 1, cost(v));
      for (U z = can & maskZ1;; z = (z - 1) & can & maskZ1) {
        int s = bc(z), delta = cost(s - a), b = k + 2 - s;
        if (delta <= dev && b >= 0) {
          U w = can & maskW;
          bool good = true;
          EACH(i, z) {
            w &= poss[i];
            if ((z & poss[i]) != (z ^ bit(i)))
              good = false;
          }
          if (good)
            complete(r | z, w, b, 0, delta);
        }
        if (!z)
          break;
      }
      if (a == 0 && (v < 2 || c > 0) && !(r & maskB & ((t0 == 3 ? bit(29) : 0) | (t1 == 3 ? bit(30) : 0))))
        complete(r, can & maskW, k + 2, 2, 0);
    }
  }
  bool fits(const Profile &p) {
    U row = p.mask, r = row & C;
    if (p.dev > dev)
      return false;
    if (p.type == 2 && r == maskB && !Z)
      return false;
    int *u = (p.type == 0 ? Qo : p.type == 1 ? Qt : Qz);
    EACH(i, (p.type == 1 ? row : r)) if (!u[i]) return false;
    EACH(i, row) if ((row & poss[i]) != (row ^ bit(i))) return false;
    FOR(i, xxn) if (bc(xx[i] & row) >= 3) return false;
    return true;
  }
  // A selected row reduces every pair capacity on its support by one.
  // Qt counts T contacts still needed on C and low Z. Qo,Qz count
  // remaining O,high Z contacts on C. Z counts high Z meeting both B.
  void put(const Profile &p) {
    U row = p.mask, r = row & C;
    int *u = (p.type == 0 ? Qo : p.type == 1 ? Qt : Qz);
    EACH(i, (p.type == 1 ? row : r))-- u[i];
    EACH(i, row) {
      U mask = row ^ bit(i);
      poss[i] &= two[i] | ~mask;
      two[i] &= ~mask;
    }
    if (p.type == 2 && r == maskB)
      Z--;
    dev -= p.dev;
    if (xxn >= 40) throw logic_error("cover capacity exceeded");
    rowType[xxn] = p.type;
    xx[xxn++] = row;
  }
  void pop(const Profile &p) {
    U row = p.mask, r = row & C;
    int *u = (p.type == 0 ? Qo : p.type == 1 ? Qt : Qz);
    EACH(i, (p.type == 1 ? row : r))++ u[i];
    EACH(i, row) {
      U mask = row ^ bit(i);
      two[i] |= mask & poss[i];
      poss[i] |= mask;
    }
    if (p.type == 2 && r == maskB)
      Z++;
    dev += p.dev;
    xxn--;
  }
  // Once C,C pairs are exhausted, each remaining O or high-Z row
  // meeting C has three contacts in D. Others need two contacts in D.
  bool singles(U left) {
    if (!left) {
      int dz = 0;
      EACH(i, maskZ1) dz += bc(poss[i] & maskZ1 & (bit(i) - 1)) + bc(two[i] & maskZ1 & (bit(i) - 1));
      return dz == dev && (!finish || finish(*this));
    }
    int mincnt = numeric_limits<int>::max(), cx = -1, jx = -1;
    EACH(i, left) {
      if (!Qo[i] && !Qz[i])
        continue;
      U w = poss[i] & maskD;
      U hit = two[i] & maskD ? two[i] & maskD : w;
      if (!hit) throw logic_error("missing demand in singles");
      int j = reverse_order ? 63 - __builtin_clzll(hit) : lo(hit);
      int n = 0;
      for (const auto &p : Trip[i].a)
        if ((p.mask & bit(j)) && fits(p))
          if (++n >= mincnt)
            break;
      if (n == 0)
        return false;
      if (n < mincnt) {
        mincnt = n;
        cx = i;
        jx = j;
      }
    }
    if (cx < 0)
      return singles(0);
    bool twice = two[cx] & bit(jx);
    for (const auto &p : Trip[cx].a)
      if ((p.mask & bit(jx)) && fits(p)) {
        if (twice) {
          put(p);
          for (const auto &r : Trip[cx].a)
            if ((reverse_order ? r.mask < p.mask : r.mask > p.mask) && (r.mask & bit(jx)) && fits(r)) {
              put(r);
              bool ok = singles(Qo[cx] + Qz[cx] ? left : left ^ bit(cx));
              pop(r);
              if (ok) {
                pop(p);
                return true;
              }
            }
          pop(p);
          continue;
        }
        put(p);
        bool ok = singles(Qo[cx] + Qz[cx] ? left : left ^ bit(cx));
        pop(p);
        if (ok)
          return true;
      }
    return false;
  }
  // Branch on a required pair from C. If its capacity is two, branch
  // on an unordered pair of distinct row masks. Repeated masks have
  // at least three common contacts and are impossible.
  bool dfs(int zleft, int npair) {
    stats[15]++;
    if (zleft > npair || zleft < 0)
      return false;
    if (!npair) {
      stats[10]++;
      if (Z)
        return false;
      EACH(i, C) {
        if (Qt[i] > 0 && !ec[i])
          return false;
        if (3 * (Qo[i] + Qz[i]) != bc(poss[i] & maskD) + bc(two[i] & maskD))
          return false;
      }
      stats[11]++;
      if (!singles(C))
        return false;
      return true;
    }
    int mincnt = numeric_limits<int>::max(), ip = -1;
    FOR(idx, mul) {
      int i = reverse_order ? mul - 1 - idx : idx;
      if (!(poss[mu[i]] & bit(mv[i])))
        continue;
      int n = 0;
      for (const auto &p : Ls[i].a) {
        if (zleft == npair && (p.type != 1 || bc(p.mask & C) > 2))
          continue;
        if (fits(p) && ++n >= mincnt)
          break;
      }
      if (n < 1)
        return false;
      if (n < mincnt) {
        mincnt = n;
        ip = i;
      }
    }
    if (ip < 0) throw logic_error("missing required pair");
    bool twice = two[mu[ip]] & bit(mv[ip]);
    for (const auto &p : Ls[ip].a) {
      if (!fits(p))
        continue;
      put(p);
      int k = bc(p.mask & C);
      bool ok = false;
      if (twice) {
        for (const auto &r : Ls[ip].a)
          if ((reverse_order ? r.mask < p.mask : r.mask > p.mask) && fits(r)) {
            put(r);
            int z = bc(r.mask & C);
            ok =
                dfs(zleft - (p.type == 1 ? k - 1 : 0) - (r.type == 1 ? z - 1 : 0), npair - cost(k) - cost(z));
            pop(r);
            if (ok)
              break;
          }
      } else
        ok = dfs(zleft - (p.type == 1 ? k - 1 : 0), npair - cost(k));
      pop(p);
      if (ok)
        return true;
    }
    return false;
  }
  void more() {
    initcov();
    if (reverse_order) {
      FOR(j, mul) reverse(Ls[j].a.begin(), Ls[j].a.end());
      EACH(j, C) reverse(Trip[j].a.begin(), Trip[j].a.end());
    }
    stats[8]++;
    if (dfs(6, multot))
      stats[9]++;
  }
};
#ifndef C99_STAR_LIBRARY
int main(int argc, char **argv) {
  ifstream f("signatures.txt");
  if (!f) {
    cerr << "Run signatures.py first.\n";
    return 2;
  }
  reverse_order = argc > 1 && string(argv[1]) == "--reverse";
  int count = 0;
  ll total[24]{};
  cout << "id pn B low W charts CC covers nodes\n";
  for (int id = 0; id < 368; id++) {
    Search A;
    if (!A.read(f) || A.id != id || !f) {
      cerr << "Bad signature file\n";
      return 2;
    }
    if ((A.H & maskN) != (bit(7) | bit(11)) || A.t0 + A.t1 != 3)
      continue;
    count++;
    A.init();
    cout << id;
    for (int k : {0, 1, 2, 3, 8, 10, 9, 15}) {
      cout << " " << A.stats[k];
      total[k] += A.stats[k];
    }
    cout << endl;
  }
  cout << "signatures " << count << ", charts " << total[8] << ", covers " << total[9] << ", nodes "
       << total[15] << endl;
  return count == 42 && total[8] == 172830 && total[9] == 0 ? 0 : 1;
}
#endif
