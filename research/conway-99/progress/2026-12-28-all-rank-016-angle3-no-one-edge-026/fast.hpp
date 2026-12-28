#include <bitset>
namespace fast {
using namespace std;
using sl::A;
using sl::bit;
using sl::low;
using sl::pc;
using sl::U;
static constexpr int N = 1820;
using Word = bitset<N>;
struct Family {
  U P, M, S;
  A w;
  // F positions already in 0..15; G has 3 common positions, local indices 3..15 shifted by 13.
  int key(U v) const { return P == bn::FP ? v & S : (v & 7) | ((v & S) >> 13 & ~7ULL); }
  unsigned char idx[65536];
  Word cap[129][3];
  int id(U v) const {
    int i = idx[key(v)];
    assert(i < 129 && w[i] == (v & S));
    return i;
  }
  int h(U v) const { return pc(v & P); }
  void init(const A &b, U p, U m) {
    P = p;
    M = m;
    S = P | M;
    bn::B42 B{};
    copy(b.begin(), b.end(), B.begin());
    w = bn::cells(B, p, m);
    fill(idx, idx + 65536, 255);
    for (int i = 0; i < 129; i++) {
      idx[key(w[i])] = i;
      for (Word &d : cap[i])
        d.reset();
    }
    int v[] = {0, 1, 2, 3, 4, 5, 6, 7};
    int k = 0;
    int ok[8][8];
    int supply[65], deb[8][8][4];
    for (int i = 1; i <= 64; i++)
      supply[i] = 2 - bool(b[low(w[i])] & w[i]);
    for (int i = 0; i < 8; i++)
      for (int j = 0; j < 8; j++) {
        U a = w[65 + i * 8 + j];
        bool yes = true;
        for (U z = S; z; z &= z - 1) {
          int l = low(z);
          if (pc(b[l] & S & a) > 2 - int(a >> l & 1))
            yes = false;
        }
        ok[i][j] = yes;
        int r = 0;
        for (U x = a & P; x; x &= x - 1)
          for (U y = a & M; y; y &= y - 1)
            deb[i][j][r++] = id((x & -x) | (y & -y));
      }
    do {
      bool good = true;
      for (int i = 0; i < 8; i++)
        if (!ok[i][v[i]]) {
          good = false;
          break;
        }
      if (!good)
        continue;
      int need[65];
      copy(supply + 1, supply + 65, need + 1);
      for (int i = 0; i < 8; i++)
        for (int u : deb[i][v[i]])
          if (--need[u] < 0)
            good = false;
      if (!good)
        continue;
      for (int i = 1; i <= 64; i++)
        for (int j = 1; j <= need[i]; j++)
          cap[i][j].set(k);
      for (int i = 0; i < 8; i++)
        cap[65 + i * 8 + v[i]][1].set(k);
      k++;
    } while (next_permutation(v, v + 8));
    assert(k == N);
  }
};
struct Match {
  const Family *F;
  unsigned char used[129]{};
  U H = 0, Z = 0;
  Word free;
  Match() {}
  void reset(Family &f) {
    F = &f;
    fill(used, used + 129, 0);
    H = Z = 0;
    free.set();
  }
  bool add(U v, int vertex) {
    int i = F->id(v);
    if (i == 0) {
      Z |= bit(vertex);
      return true;
    }
    if (i > 64) {
      if (v & H)
        return false;
      H |= bit(vertex);
    }
    if (used[i] >= 2)
      return false;
    free &= F->cap[i][++used[i]];
    return free.any();
  }
  bool fit(U v) const {
    int i = F->id(v);
    return !i || ((i <= 64 || !(v & H)) && used[i] < 2 && (free & F->cap[i][used[i] + 1]).any());
  }
  bool full(const A &B) {
    for (int j = 0; j < B.size(); j++)
      if (!(F->S & bit(j)) && !add(B[j], j))
        return false;
    return true;
  }
};
Family frame[2];
Match start[2];
A core(const A &b) {
  static A old;
  U block[29]{};
  for (int i = 0; i < 29; i++)
    for (int j = 0; j < 29; j++)
      if (0 == (i == j ? 14 - pc(b[i]) : 2 - int(b[i] >> j & 1) - pc(b[i] & b[j])))
        block[i] |= bit(j);
  for (int s = 0; s < 2; s++) {
    U p = s ? bn::GP : bn::FP, m = s ? bn::GM : bn::FM;
    bool different = old.empty();
    if (!different)
      for (U a = p | m; a; a &= a - 1)
        if ((b[low(a)] ^ old[low(a)]) & (p | m)) {
          different = true;
          break;
        }
    if (different)
      frame[s].init(b, p, m);
  }
  old = b;
  A avail[2][8], out;
  for (int s = 0; s < 2; s++) {
    Match &v = start[s];
    Family &f = frame[s];
    v.reset(f);
    if (!v.full(b))
      return {};
    for (U z : f.w)
      if (v.fit(z)) {
        bool ok = true;
        for (U a = z; a; a &= a - 1)
          if (block[low(a)] & z) {
            ok = false;
            break;
          }
        if (ok)
          avail[s][z & 7].push_back(z);
      }
  }
  for (int k = 0; k < 8; k++)
    for (U x : avail[0][k]) {
      U kill = 0, any = 0, two = 0;
      for (U a = x; a; a &= a - 1) {
        U u = b[low(a)];
        kill |= block[low(a)];
        two |= any & u;
        any |= u;
      }
      if (pc(x & bn::FP) == 2)
        kill |= start[0].H;
      for (U y : avail[1][k]) {
        if ((y & kill) || (pc(y & bn::GP) == 2 && (x & start[1].H)))
          continue;
        U z = x | y;
        bool yes = true;
        U a1 = any, a2 = two;
        for (U a = y & ~x; a; a &= a - 1) {
          U u = b[low(a)];
          if (a2 & u) {
            yes = false;
            break;
          }
          a2 |= a1 & u;
          a1 |= u;
        }
        if (!yes || (a2 & z))
          continue;
        // Verify the whole codegree test, including triples already in x.
        for (int j = 0; j < 29; j++)
          if (pc(z & b[j]) > 2 - int(z >> j & 1)) {
            yes = false;
            break;
          }
        if (yes)
          out.push_back(z);
      }
    }
  return out;
}
bool extend(const sl::Sleeve &s, Match &t, Match &v) {
  t = start[0];
  v = start[1];
  for (int i = 0; i < 7; i++) {
    U z = s.z[i] | s.links[i];
    if (!t.add(z, 29 + i) || !v.add(z, 29 + i))
      return false;
  }
  return true;
}
} // namespace fast
