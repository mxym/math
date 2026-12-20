#define C99_STAR_LIBRARY
#include "search.cpp"
#include <limits>
#include <stdexcept>

struct Extended : Search {
  ll cache_chart = -1;
  U ss[40]{};
  Extended() {
    finish = [](Search &s) { return static_cast<Extended &>(s).finalcover(); };
  }

  U req[40], req2[40], rawrow[80], al[80];
  int ty[80], nxt;
  // The split into C,D does not use up pair counts against low
  // signed labels. req and req2 encode these fixed demands.
  void initHall() {
    EACH(i, maskK) {
      req[i] = poss[i] & ((maskP | maskN) & ~H);
      req2[i] = two[i] & req[i];
    }
  }
  // Hall inequalities for the low signed labels required at one c.
  bool match(int i) {
    U ass[2][72];
    int cnt[2] = {0, 0};
    FOR(j, nxt) if ((rawrow[j] & bit(i)) && ty[j] != 2) {
      int u = ty[j];

      if (u && !(rawrow[j] & maskP))
        ass[0][cnt[0]++] = al[j];
      if (u && !(rawrow[j] & maskN))
        ass[1][cnt[1]++] = al[j];
    }
    FOR(l, 2) {
      U d = req[i] & (l == 0 ? maskP : maskN), t = d & req2[i];
      if (cnt[l] != bc(d) + bc(t))
        return false;
      for (U S = d; S; S = (S - 1) & d) {
        U all = 0;
        EACH(k, S) all |= pclass[k];
        int avail = 0;
        FOR(j, cnt[l]) avail += bool(ass[l][j] & all);
        if (avail < bc(S) + bc(S & t))
          return false;
      }
    }
    return true;
  }

  // Bits 0..48 index ordered signed pairs. A row at high Z instead
  // takes the special value none, which has no signed labels.
  static constexpr U none = 1ULL << 50;
  struct Rule {
    U opts;
    int amt, n, vs[72];
  };
  Rule rules[300];
  int totals, ln;
  U mutual[72][2], share2[72][2];
  U lowlab;
  int prv[72];
  int tmode[80];
  U lowchoices[40][40];
  void makelow() {
    lowlab = (maskP | maskN) ^ H;
    EACH(i, maskD)
    EACH(j, maskD & (bit(i) - 1)) lowchoices[i][j] =
        labels(bit(i) | bit(j)) | ((bit(i) | bit(j)) & maskZ1 ? 0 : none);
  }
  // Only called on a row-count mismatch. A negative demand was
  // omitted from the positive masks and rules out the full chart.
  bool invalid_chart() {
    EACH(i, maskK) EACH(j, maskK & (bit(i) - 1)) {
      int q = Q(i, j);
      if ((bit(i) & maskB) && (bit(j) & maskB))
        q += c;
      if (q < 0)
        return true;
    }
    return false;
  }

  // Append one row for each remaining pair in D. Each rule lists
  // rows whose labels can contribute to its prescribed count.
  bool lowsetup() {
    int N = nxt;
    EACH(i, maskD) EACH(j, poss[i] & maskD & (bit(i) - 1)) {
      U v = lowchoices[i][j];
      if (!v)
        return false;
      int n = 1 + ((two[i] >> j) & 1);
      FOR(z, n) {
        if (N >= 71) {
          if (invalid_chart())
            return false;
          throw logic_error("Exterior row overflow");
        }
        al[N] = v;
        rawrow[N] = bit(i) | bit(j);
        ty[N] = 0;
        tmode[N] = 0;
        N++;
      }
    }
    if (N != 71) {
      if (invalid_chart())
        return false;
      throw logic_error("Unexpected number of exterior rows");
    }
    ln = N;
    totals = 0;
    FOR(i, N) {
      if (ty[i] == 2)
        al[i] = none;
      prv[i] = -1;
      for (int j = i - 1; j >= 0; j--)
        if (rawrow[i] == rawrow[j] && ty[i] == ty[j]) {
          prv[i] = j;
          break;
        }
    }
    EACH(i, C | maskD | bit(16)) {
      int n = 0, z[72];
      FOR(j, N) if (i == 16 ? tmode[j] : bool(rawrow[j] & bit(i))) z[n++] = j;
      if (i >= 31) {
        if (totals >= 300)
          throw logic_error("Too many constraints");
        auto &r = rules[totals++];
        r.opts = none;
        r.amt = 3 - ell[i];
        r.n = 0;
        FOR(k, n) if (al[z[k]] & none) r.vs[r.n++] = z[k];
        if (r.n < r.amt)
          return false;
      }
      EACH(j, lowlab) {
        int d = i == 16 ? 2 : ((req[i] >> j) & 1) + ((req2[i] >> j) & 1);
        if (!d)
          continue;
        if (totals >= 300)
          throw logic_error("Too many constraints");
        auto &r = rules[totals++];
        r.opts = pclass[j];
        r.amt = d;
        r.n = 0;
        FOR(k, n) if (al[z[k]] & r.opts) r.vs[r.n++] = z[k];
        if (r.n < d)
          return false;
      }
    }
    EACH(i, maskP & lowlab) EACH(j, maskN & lowlab & req[i]) {
      int d = 1 + ((req2[i] >> j) & 1);
      if (totals >= 300)
        throw logic_error("Too many constraints");
      auto &r = rules[totals++];
      r.opts = pclass[i] & pclass[j];
      r.amt = d;
      r.n = 0;
      FOR(k, N) if (al[k] & r.opts) r.vs[r.n++] = k;
      if (r.n < d)
        return false;
    }
    FOR(i, N) {
      mutual[i][0] = mutual[i][1] = share2[i][0] = share2[i][1] = 0;
      FOR(j, N) if (i != j && ty[i] != 2 && ty[j] != 2) {
        int m = bc(rawrow[i] & rawrow[j]);
        if (m == 0)
          continue;
        mutual[i][j / 64] |= bit(j % 64);
        if (m == 2)
          share2[i][j / 64] |= bit(j % 64);
      }
    }
    return true;
  }

  // After fixing labels all 71 rows on K are known. Solve the
  // common-neighbor equation separately at each remaining vertex.
  // A 128-bit bitset suffices for any subset of the 71 rows.
  struct SideRow {
    U contacts;
    int type;
  };
  SideRow Hrow[72];
  using Wide = __uint128_t;
  Wide meets[40], bytype[3];
  // a,b encode outstanding counts >=1 and 2. Branch on an outstanding
  // K vertex with fewest usable rows. Retiring each attempted row also
  // removes repeated orderings of choices when two rows are required.
  bool localdfs(U a, U b, Wide valid, int nt, int no, int nz) {
    if (!(nt + no + nz))
      return !a;
    if (!a || nt < 0 || no < 0 || nz < 0)
      return false;
    if (!nt)
      valid &= ~bytype[1];
    if (!no)
      valid &= ~bytype[0];
    if (!nz)
      valid &= ~bytype[2];
    int num = 100;
    Wide can = 0;
    EACH(j, a) {
      Wide v = valid & meets[j];
      int r = bc(U(v)) + bc(U(v >> 64));
      if (r < int(1 + ((b >> j) & 1)))
        return false;
      if (r < num) {
        num = r;
        can = v;
      }
    }
    while (can) {
      int j = U(can) ? lo(U(can)) : 64 + lo(U(can >> 64));
      Wide q = Wide(1) << j;
      can ^= q;
      valid ^= q;
      U r = Hrow[j].contacts;
      Wide w = valid;
      EACH(t, r & ~b) w &= ~meets[t];
      int ty = Hrow[j].type;
      if (localdfs(a & (~r | b), b & ~r, w, nt - (ty == 1), no - (ty == 0), nz - (ty == 2)))
        return true;
    }
    return false;
  }
  bool edgetest(const U *V) {
    FOR(i, 40) meets[i] = 0;
    FOR(j, 3) bytype[j] = 0;
    FOR(i, ln) {
      int type = V[i] == none ? 2 : tmode[i] ? 1 : 0;
      U r = rawrow[i];
      if (type != 2) {
        int ell = lo(V[i]);
        r |= bit(ell / 7) | bit(7 + ell % 7);
      }
      Hrow[i] = {r, type};
      Wide w = Wide(1) << i;
      bytype[type] |= w;
      EACH(j, r) meets[j] |= w;
    }
    FOR(i, ln) {
      U v = Hrow[i].contacts;
      U a = maskK, b = a;
      EACH(j, v) {
        U m = adj[j];
        if (m & maskK & ~a)
          return false;
        a &= b | ~m;
        b &= ~m;
      }
      int y = Hrow[i].type, nt = y ? 4 : 2, nz = y == 2 ? 0 : 3 - bc(v & maskZ1), no = 14 - bc(v) - nt - nz;
      Wide ok = 0;
      FOR(j, ln) {
        U u = Hrow[j].contacts;
        if (i == j || (u & ~a) || bc(u & v) > 1)
          continue;
        ok |= Wide(1) << j;
      }
      if (!localdfs(a, b, ok, nt, no, nz))
        return false;
    }
    return true;
  }

  // Propagate interval bounds for duplicate rows, intersection
  // restrictions and the exact rule counts. Branch on inclusion in
  // a rule, or on all values in one smallest non-singleton domain.
  bool lowdfs(const U *in, int dep = 0) {
    stats[21]++;
    U V[72];
    FOR(i, ln) V[i] = in[i];
    U set[2] = {0, 0};
    bool changed = true;
    while (changed) {
      changed = false;
      FOR(i, ln) {
        U v = V[i];
        if (!v)
          return false;
        if (prv[i] >= 0) {
          U &u = V[prv[i]];
          if (!u)
            return false;
          U m = v & ~(bit(lo(u)) - 1), w = u & (bit(64 - __builtin_clzll(v)) - 1);
          if (!m || !w)
            return false;
          if (v != m || u != w) {
            V[i] = v = m;
            u = w;
            changed = true;
          }
        }
        if (v & none)
          continue;
        if (bc(v) == 1 && !(set[i / 64] & bit(i % 64))) {
          set[i / 64] |= bit(i % 64);
          int raw = lo(v), p = raw / 7, n = raw % 7 + 7;
          U x = (((lowlab >> p) & 1) ? pclass[p] : 0) | (((lowlab >> n) & 1) ? pclass[n] : 0);
          FOR(t, 2) {
            U f = share2[i][t];
            EACH(y, f) {
              int j = y + 64 * t;
              if (V[j] & x) {
                V[j] &= ~x;
                changed = true;
                if (!V[j])
                  return false;
              }
            }
            if ((lowlab & bit(p)) && (lowlab & bit(n)))
              EACH(y, mutual[i][t] & ~f) {
                int j = y + 64 * t;
                if (V[j] & v) {
                  V[j] &= ~v;
                  changed = true;
                  if (!V[j])
                    return false;
                }
              }
          }
        }
      }
      FOR(k, totals) {
        auto &r = rules[k];
        int must = 0, can = 0;
        U op = r.opts;
        FOR(j, r.n) {
          U v = V[r.vs[j]];
          can += bool(v & op);
          must += !(v & ~op);
        }
        if (can < r.amt || must > r.amt)
          return false;
        if (can == must)
          continue;
        if (can == r.amt || must == r.amt) {
          U h = can == r.amt ? op : ~op;
          FOR(j, r.n) {
            U &v = V[r.vs[j]];
            if ((v & op) && (v & ~op)) {
              v &= h;
              changed = true;
            }
          }
        }
      }
    }
    if (dep == 0)
      stats[22]++;
    int mincnt = numeric_limits<int>::max(), idx = -1;
    FOR(i, ln) {
      int b = bc(V[i]);
      if (!b)
        return false;
      if (b > 1 && b < mincnt) {
        mincnt = b;
        idx = i;
      }
    }
    if (idx < 0) {
      stats[23]++;
      return edgetest(V);
    }
    if (mincnt > 2) {
      int choice = -1, cand = numeric_limits<int>::max();
      U option = 0;
      FOR(k, totals) {
        auto &r = rules[k];
        int must = 0, can = 0, last = -1;
        U op = r.opts;
        FOR(j, r.n) {
          U v = V[r.vs[j]];
          if (v & op) {
            if (v & ~op) {
              can++;
              last = r.vs[j];
            } else
              must++;
          }
        }
        if (can >= 2 && can < cand && r.amt - must == 1) {
          choice = last;
          option = op;
          cand = can;
          if (can == 2)
            break;
        }
      }
      if (cand < mincnt && choice >= 0) {
        U w = V[choice];
        V[choice] = w & option;
        if (lowdfs(V, dep + 1))
          return true;
        V[choice] = w & ~option;
        return lowdfs(V, dep + 1);
      }
    }
    U v = V[idx];
    EACH(j, v) {
      V[idx] = bit(j);
      if (lowdfs(V, dep + 1))
        return true;
    }
    return false;
  }
  bool lowcheck() {
    if (!lowsetup())
      return false;
    stats[17]++;
    return lowdfs(al);
  }

  // Hook for one completed projected cover. All calls for a chart
  // have the same signed pair allowances and low signed demands.
  bool finalcover() {
    stats[12]++;
    if (cache_chart != stats[8]) {
      cache_chart = stats[8];
      initHall();
      makelow();
      EACH(i, C) ss[i] = labels(bit(i));
    }
    FOR(i, xxn) {
      rawrow[i] = xx[i];
      tmode[i] = rowType[i] == 1;
      ty[i] = rowType[i] == 2 ? 2 : 1;
      al[i] = ty[i] == 2 ? none : labels(xx[i]);
    }
    nxt = xxn;
    EACH(i, C) {
      if (!ss[i] && Qt[i])
        return false;
      FOR(j, Qt[i]) {
        if (nxt >= 71)
          throw logic_error("Too many T rows");
        rawrow[nxt] = bit(i);
        al[nxt] = ss[i];
        tmode[nxt] = 1;
        ty[nxt++] = 1;
      }
    }
    EACH(i, C) if (!match(i)) return false;
    stats[13]++;
    return lowcheck();
  }
};

int main(int argc, char **argv) {
  ifstream f("signatures.txt");
  if (!f) {
    cerr << "Run signatures.py first.\n";
    return 2;
  }
  int first = 108, last = 144;
  for (int j = 1; j < argc; j++) {
    string arg = argv[j];
    if (arg == "--reverse")
      reverse_order = true;
    else if (arg == "--range" && j + 2 < argc) {
      first = stoi(argv[++j]);
      last = stoi(argv[++j]);
    } else
      return 2;
  }
  if (first < 0 || last >= 368 || first > last)
    return 2;
  cout << "id charts projected Hall domains assignments survivors nodes\n";
  int count = 0;
  ll total[24]{};
  for (int id = 0; id < 368; id++) {
    Extended A;
    if (!A.read(f) || A.id != id || !f)
      throw runtime_error("Bad signature file");
    if (id < first || id > last)
      continue;
    count++;
    A.init();
    cout << id;
    for (int k : {8, 12, 13, 17, 23, 9, 15}) {
      cout << " " << A.stats[k];
      total[k] += A.stats[k];
    }
    cout << endl;
  }
  cout << "signatures " << count << ", charts " << total[8] << ", projected " << total[12] << ", assignments "
       << total[23] << ", survivors " << total[9] << endl;
  return total[9] == 0 ? 0 : 1;
}
