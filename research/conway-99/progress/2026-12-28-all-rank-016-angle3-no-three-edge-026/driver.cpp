// Append this driver to the adapted single-root verifier. Each bit chooses
// which of the two positive common vertices to complete first.
#ifdef NDEBUG
#error This verifier requires its assertions.
#endif

int main() {
    using namespace std;
    ad::dp = 8;
    ad::lim = 60000;
    unsigned long long verified = 0, sleeves = 0, extensions = 0;
    int r;
    while (cin >> r) {
        assert(r == 0 || r == 1);
        sl::A b(29);
        for (auto &v : b) {
            if (!(cin >> v) || v >= sl::bit(29)) return 2;
        }
        for (int i = 0; i < 29; ++i) {
            assert(!(b[i] & sl::bit(i)) && sl::pc(b[i]) <= 14);
            for (int j = 0; j < i; ++j)
                assert(((b[i] >> j) & 1) == ((b[j] >> i) & 1));
        }
        assert(sl::valid(b) && sl::pc(b[r]) == 7 && (b[r] & 7) == 4);
        auto cols = sl::core_bank(b);
        auto candidates = sl::sleeves(b, cols, r);
        for (auto &s : candidates) {
            ++sleeves;
            int cost, survived;
            if (!ag::test(b, {s}, r, cols, cost, survived)) {
                cerr << "OPEN on board " << (verified + 1) << "\n";
                return 1;
            }
            extensions += cost;
        }
        ++verified;
    }
    if (!cin.eof()) return 2;
    cout << verified << " " << sleeves << " " << extensions << "\n";
}
