#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
namespace core422 {
using Word = uint64_t;
int pop(Word w) { return __builtin_popcountll(w); }
int low(Word w) { return __builtin_ctzll(w); }
inline void ensure(bool b) {
    if (!b)
        throw logic_error("failed check");
}
using Options = bitset<330>;
int values[330];
Options legal[3][330], same[11], containing[11];
void init() {
    int n = 0;
    for (int v = 0; v < 2048; ++v)
        if (pop(v) == 4)
            values[n++] = v;
    ensure(n == 330);
    for (int i = 0; i < 330; ++i) {
        for (int j = 0; j < 330; ++j)
            for (int q = pop(values[i] & values[j]); q <= 2; ++q)
                legal[q][i].set(j);
        for (int j = 0; j < 11; ++j) {
            if (!((values[i] >> j) & 1) && ((values[i] >> (j + 1)) & 1))
                same[j].set(i);
            if (values[i] >> j & 1)
                containing[j].set(i);
        }
    }
}
struct Gen {
    virtual ~Gen() = default;

    int id, col[8], h[8], row[8]{};
    int action[32][256]{}, size;
    int overlap[8][8]{};
    int X[11]{}, A[11]{}, deg[11]{}, ix[11][11]{};
    long long table = 0, kept = 0, graphs = 0, visits = 0;
    Options ok[9][8];
    Word base[35]{};
    bool load() {
        if (!(cin >> id >> size))
            return false;
        ensure(size >= 1 && size <= 32);
        for (int &v : col)
            cin >> v;
        for (int &v : h)
            cin >> v;
        for (int c = 0; c < size; ++c) {
            for (int i = 0; i < 8; ++i) {
                int j;
                cin >> j;
                for (int k = 0; k < 256; ++k)
                    if ((k >> i) & 1)
                        action[c][k] |= 1 << j;
            }
        }
        ensure(bool(cin));
        for (int i = 0; i < 8; ++i)
            for (int j = 0; j < 8; ++j)
                overlap[i][j] = (i == j ? 0 : pop(h[i] & h[j]));
        for (int i = 0; i < 16; ++i) {
            int w = i < 8 ? col[i] : h[i - 8];
            base[i + 8] = w;
            for (; w; w &= w - 1)
                base[low(w)] |= 1ULL << (8 + i);
        }
        return true;
    }
    void go() {
        for (int i = 0; i < 8; ++i)
            ok[0][i].set();
        select(0, 0, 0, 1023);
    }
    void select(int k, int used, int twice, int ties) {
        ++visits;
        if (k == 8) {
            place();
            return;
        }
        Options pool = ok[k][k];
        for (int s = ties; s; s &= s - 1)
            pool &= ~same[low(s)];
        if (k == 7)
            for (int s = (~twice) & 2047; s; s &= s - 1)
                pool &= containing[low(s)];
        for (int l = 0; l < 330; ++l)
            if (pool[l]) {
                int mask = values[l];
                bool good = true;
                for (int j = 0; j < k; ++j) {
                    int v = mask & row[j];
                    if (pop(v) == 2) {
                        // A pair of columns may occur in at most two rows.
                        for (int t = 0; t < j; ++t)
                            if ((row[t] & v) == v) {
                                good = false;
                                break;
                            }
                        if (!good)
                            break;
                    }
                }
                if (!good)
                    continue;
                int u = used | mask, v = twice | (used & mask);
                if (22 - pop(u) - pop(v) > 4 * (7 - k) || (k == 6 && u != 2047))
                    continue;
                for (int s = mask; s; s &= s - 1) {
                    int j = low(s);
                    if (pop(X[j]) == 5) {
                        good = false;
                        break;
                    }
                }
                if (!good)
                    continue;
                for (int j = k + 1; j < 8; ++j) {
                    ok[k + 1][j] = ok[k][j] & legal[2 - overlap[k][j]][l];
                    if (ok[k + 1][j].none()) {
                        good = false;
                        break;
                    }
                }
                if (!good)
                    continue;
                for (int t = mask; t; t &= t - 1)
                    X[low(t)] |= 1 << k;
                row[k] = mask;
                select(k + 1, u, v, ties & ~(mask ^ (mask >> 1)));
                for (int t = mask; t; t &= t - 1)
                    X[low(t)] ^= 1 << k;
            }
    }
    void place() {
        ++table;
        auto image = [&](int c) {
            array<int, 11> b{};
            for (int i = 0; i < 11; ++i)
                b[i] = action[c][X[i]];
            sort(b.begin(), b.end());
            return b;
        };
        auto b = image(0);
        for (int c = 1; c < size; ++c)
            if (image(c) < b)
                return;
        ++kept;
        for (int i = 0; i < 11; ++i) {
            deg[i] = pop(X[i]) - 2;
            ensure(deg[i] >= 0 && deg[i] <= 3);
            for (int j = 0; j < 11; ++j)
                ix[i][j] = pop(X[i] & X[j]);
            base[24 + i] = Word(X[i]) << 16;
        }
        for (int i = 0; i < 8; ++i)
            base[16 + i] = h[i] | (Word(row[i]) << 24);
        edges(0, 1);
    }
    void edges(int i, int start) {
        while (i < 11 && deg[i] == 0)
            start = (++i) + 1;
        if (i >= 11) {
            for (int x = 0; x < 11; ++x) {
                for (int t = A[x]; t; t &= t - 1) {
                    int y = low(t);
                    for (int s = t & (t - 1); s; s &= s - 1) {
                        int z = low(s);
                        if (ix[y][z] + pop(A[y] & A[z]) + (A[y] >> z & 1) > 2)
                            return;
                    }
                }
                if (pop(A[x]) >= 2)
                    for (int j = 0; j < 8; ++j)
                        if (pop(row[j] & A[x]) + (X[x] >> j & 1) > 2)
                            return;
            }
            ++graphs;
            act();
            return;
        }
        for (int j = start; j < 11; ++j) {
            if (!deg[j] || ix[i][j] > 1)
                continue;
            --deg[i];
            --deg[j];
            A[i] |= 1 << j;
            A[j] |= 1 << i;
            edges(i, j + 1);
            ++deg[i];
            ++deg[j];
            A[i] ^= 1 << j;
            A[j] ^= 1 << i;
        }
    }
    void matrix(Word *v) const {
        copy_n(base, 35, v);
        for (int i = 0; i < 11; ++i)
            v[24 + i] |= Word(A[i]) << 24;
    }
    virtual void act() = 0;
};
} // namespace core422

