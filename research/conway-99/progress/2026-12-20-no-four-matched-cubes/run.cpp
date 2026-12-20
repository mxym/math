#include "terminal.hpp"
int main(int argc, char **argv) {
    if (argc > 3)
        throw logic_error("expected optional first and last classes");
    int lo = argc >= 2 ? stoi(argv[1]) : 0, hi = argc >= 3 ? stoi(argv[2]) : 27;
    if (!(lo >= 0 && lo <= hi && hi < 28))
        throw logic_error("class range");
    matchings();
    long long open = 0;
    for (int j = 0; j < 28; ++j) {
        End s;
        s.load(j);
        if (j < lo || j > hi)
            continue;
        s.go(0, flag(s.n) - 1, 0);
        cout << j << " " << s.n << " " << s.covers << " " << s.fixed << " " << s.optional << " "
             << s.kept;
        s.show();
        cout << " " << s.bad << " " << s.shortage << " " << s.proposals << " " << s.extended << endl;
        open += s.live;
    }
    return open ? 1 : 0;
}
