// Both root lists are complete. An interrupted search never closes a board.
#ifdef NDEBUG
#error Assertions must be enabled.
#endif
#include "jump.hpp"
#include "schur.hpp"

namespace proof {
using sl::A;
using sl::Sleeve;
using sl::U;
using std::vector;
unsigned long long neighborhoods = 0, tried = 0, fallback = 0, retries = 0;

struct Plan {
  int r;
  vector<Sleeve> list;
  size_t next = 0;
  Plan(const A &b, const A &cols, int root) : r(root), list(sl::sleeves(b, cols, r)) {}
  bool close(const A &b, const A &cols, int budget) {
    if (next == list.size())
      return true;
    pre::Projection pr(b);
    pr.prepare(cols, r);
    for (; next < list.size(); ++next) {
      const auto &s = list[next];
      ++neighborhoods;
      if (pr.bad(s))
        continue;
      fast::Match f, g;
      if (!fast::extend(s, f, g))
        continue;
      gr::Grid grid(b, s, r, cols, f, g);
      bool empty = false;
      for (auto &cell : grid.cur)
        if (cell.empty()) {
          empty = true;
          break;
        }
      if (empty)
        continue;
      gr::Spec gram(grid.B);
      if (gram.neg)
        continue;
      for (auto &cell : grid.cur) {
        cell.erase(std::remove_if(cell.begin(), cell.end(), [&](U w) { return !gram.allowed(w); }),
                   cell.end());
        if (cell.empty()) {
          empty = true;
          break;
        }
      }
      if (empty || !grid.viable(grid.cur, false))
        continue;
      ad::DS options(grid.cur.begin(), grid.cur.end());
      try {
        jump::State state(gram, 10, budget);
        bool closed = state.close(grid.B, options);
        tried += state.used;
        if (!closed)
          return false;
      } catch (const jump::Decline &) {
        ++fallback;
        ad::dp = 8;
        ad::lim = budget;
        ad::lost = false;
        ad::used = 0;
        ad::path.clear();
        ad::rec(grid.B, options, 0);
        tried += ad::used;
        if (ad::lost)
          return false;
      }
    }
    return true;
  }
};

bool check(const A &b) {
  auto cols = fast::core(b);
  int other = (b[1] & 4) ? 1 : 2;
  assert(sl::pc(b[0]) == 7 && sl::pc(b[other]) == 7);
  Plan a(b, cols, 0), c(b, cols, other);
  Plan *p = &a, *q = &c;
  if (p->list.size() > q->list.size())
    std::swap(p, q);
  for (int budget : {3000, 200000}) {
    for (auto root : {p, q}) {
      if (root->close(b, cols, budget))
        return true;
      ++retries;
    }
  }
  return false;
}
} // namespace proof
int main() {
  using namespace std;
  ios_base::sync_with_stdio(false);
  cin.tie(nullptr);
  int id = 0, open = 0;
  sl::A b(29);
  while (cin >> b[0]) {
    ++id;
    for (int i = 1; i < 29; i++)
      if (!(cin >> b[i]))
        return 2;
    assert(sl::valid(b));
    for (int i = 0; i < 29; i++) {
      assert(b[i] < sl::bit(29) && !(b[i] & sl::bit(i)) && sl::pc(b[i]) <= 14);
      for (int j = 0; j < i; j++)
        assert(((b[i] >> j) & 1) == ((b[j] >> i) & 1));
    }
    if (!proof::check(b)) {
      cerr << "OPEN " << id << endl;
      open++;
    }
  }
  if (!cin.eof())
    return 2;
  cout << id << " " << proof::neighborhoods << " " << proof::tried << " " << proof::fallback << " "
       << proof::retries << endl;
  return open ? 1 : 0;
}
