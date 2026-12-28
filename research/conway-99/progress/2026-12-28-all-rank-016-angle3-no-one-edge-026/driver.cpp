// Each input board is a complete two-deck join, followed only by this test.
// An interruption or any unclosed branch causes failure.
#ifdef NDEBUG
#error Assertions must be enabled.
#endif
#include <fstream>
#include "schur.hpp"
namespace proof {
using sl::A;
using sl::U;
unsigned long long roots = 0, extensions = 0;

bool close(const A &b, const std::vector<sl::Sleeve> &tries, int r, const A &cols) {
  if (tries.empty())
    return true;
  pre::Projection pre(b);
  pre.prepare(cols, r);
  for (const auto &s : tries) {
    ++roots;
    if (pre.bad(s))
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
    ad::lost = false;
    ad::used = 0;
    ad::path.clear();
    ad::rec(grid.B, options, 0);
    extensions += ad::used;
    if (ad::lost)
      return false;
  }
  return true;
}
} // namespace proof
int main(int argc, char **argv) {
  using namespace std;
  if (argc != 2)
    return 2;
  ifstream routes(argv[1]);
  assert(routes);
  set<int> flip;
  int at;
  while (routes >> at)
    assert(at > 0 && flip.insert(at).second);
  assert(routes.eof());
  int id = 0;
  ad::dp = 8;
  ad::lim = 60000;
  sl::A b(29);
  while (cin >> b[0]) {
    ++id;
    for (int j = 1; j < 29; j++)
      if (!(cin >> b[j]))
        return 2;
    assert(sl::valid(b));
    for (int i = 0; i < 29; i++) {
      assert(b[i] < sl::bit(29) && !(b[i] & sl::bit(i)) && sl::pc(b[i]) <= 14);
      for (int j = 0; j < i; j++)
        assert(((b[i] >> j) & 1) == ((b[j] >> i) & 1));
    }
    const auto cols = fast::core(b);
    int other = (b[1] & 4) ? 1 : 2;
    assert(sl::pc(b[0]) == 7 && sl::pc(b[other]) == 7);
    auto s = sl::sleeves(b, cols, 0), t = sl::sleeves(b, cols, other);
    bool useOther = (s.size() > t.size()) != bool(flip.erase(id));
    if (!proof::close(b, useOther ? t : s, useOther ? other : 0, cols)) {
      cerr << "OPEN on board " << id << "\n";
      return 1;
    }
  }
  if (!cin.eof() || !flip.empty())
    return 2;
  cout << id << " " << proof::roots << " " << proof::extensions << "\n";
}
