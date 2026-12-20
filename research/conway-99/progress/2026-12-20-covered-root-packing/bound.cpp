// Check higher integer bounds on h at a covered vertex. C++17.
// The input is prepared from three tables by check.py. No solver is needed.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

using namespace std;
using Z = int64_t;
using Row = array<int, 21>;
using Edge = pair<int, int>;

void require(bool p) {
    if (!p) throw runtime_error("invalid input or failed inequality");
}

int index_of(int i, int j) { // lexicographic order of the 21 cells
    return i * (13 - i) / 2 + j - i - 1;
}

int main() {
    int mask[21];
    for (int i = 0; i < 7; ++i) for (int j = i+1; j < 7; ++j)
        mask[index_of(i,j)] = (1<<i) | (1<<j);
    vector<Edge> tests;
    for (int j = 0; j < 21; ++j) for (int i = 0; i < j; ++i)
        if (!(mask[i] & mask[j])) tests.emplace_back(i,j);
    require(tests.size() == 105);

    int num = 0, cat[4] = {};
    Z code, scale;
    while (cin >> code) {
        require(bool(cin >> scale) && 0 < scale && scale <= 100000);
        ++num;
        // A dirty arc has two distinct endpoints in the split graph.
        // Use triangular order to choose the forest. This is also the
        // ordering of the chord coordinates in the stored multipliers.
        Row tail, head;
        tail.fill(-1);
        head.fill(-1);
        int clean[7] = {}, cc[14];
        iota(cc, cc+14, 0);
        vector<int> tree[14], chord;
        for (int j = 1; j < 7; ++j) for (int i = 0; i < j; ++i) {
            int e = index_of(i,j), s = (code >> (j*(j-1)+2*i)) & 3;
            require(s != 3);
            if (!s) {
                clean[i] |= 1<<j;
                clean[j] |= 1<<i;
                continue;
            }
            int a = tail[e] = s == 1 ? i : j;
            int b = head[e] = 7 + (s == 1 ? j : i);
            if (cc[a] == cc[b]) chord.push_back(e);
            else {
                int remove = cc[b];
                for (int &v : cc) if (v == remove) v = cc[a];
                tree[a].push_back(e);
                tree[b].push_back(e);
            }
        }
        // 0 = forbidden clique, 1 = isolated clean triangle component,
        // 2 = other triangle present, 3 = triangle-free.
        int kind = 3;
        for (int i = 0; i < 7; ++i) for (int j = 0; j < i; ++j)
            for (int l = 0; l < j; ++l) {
                int t = (1<<i) | (1<<j) | (1<<l);
                if ((clean[i] & t) != (t ^ (1<<i)) || !(clean[j] & (1<<l))) continue;
                kind = min(kind, 2);
                if ((clean[i] | clean[j] | clean[l]) == t) kind = min(kind, 1);
                if (clean[i] & clean[j] & clean[l]) kind = 0;
            }
        ++cat[kind];
        const int k = int(chord.size()), r = 21-k;
        require(1 <= k && k <= 10);
        vector<int> rest;
        for (int e = 0; e < 21; ++e)
            if (find(chord.begin(), chord.end(), e) == chord.end()) rest.push_back(e);
        vector<Z> mu(21*k), alpha(105);
        for (Z &x : mu) require(bool(cin >> x) && -102400000 <= x && x <= 102400000);
        for (Z &x : alpha) require(bool(cin >> x) && 0 <= x && x <= scale);
        if (!kind) continue;

        // Complete the chord unit vectors by eliminating forest leaves.
        // The coefficient sum at every split vertex has to be zero.
        Row F[21] = {};
        for (int i = 0; i < k; ++i) F[chord[i]][i] = 1;
        bool done[21] = {};
        for (int v = 0; v < 14; ++v) {
            int left = 0, edge = -1;
            for (int e : tree[v]) if (!done[e]) { ++left; edge = e; }
            if (left != 1) continue;
            for (int e = 0; e < 21; ++e) if (e != edge && (tail[e] == v || head[e] == v))
                for (int i = 0; i < k; ++i) F[edge][i] -= F[e][i];
            done[edge] = true;
            v = -1;
        }
        for (int v = 0; v < 14; ++v) {
            for (int e : tree[v]) require(done[e]);
            for (int i = 0; i < k; ++i) {
                int total = 0;
                for (int e = 0; e < 21; ++e) if (tail[e] == v || head[e] == v) {
                    require(-1 <= F[e][i] && F[e][i] <= 1);
                    total += F[e][i];
                }
                require(total == 0);
            }
        }

        // Linear coefficients of the mean equations and the linear part
        // of the Gram equations for each possible site cell h.
        Z lin[21][10] = {};
        for (int a = 0; a < k; ++a) {
            for (int j = 0; j < r; ++j) {
                int e = rest[j];
                lin[e][a] += mu[a*r+j];
                for (int i = 0; i < k; ++i) lin[chord[i]][a] -= mu[a*r+j] * F[e][i];
            }
            for (int i = 0; i < k; ++i)
                lin[chord[i]][a] += 7 * mu[k*r+i*k+a];
        }
        const Z inf = Z(1) << 55;
        Z least[21];
        fill(least, least+21, inf);
        int limit = 1;
        for (int i = 0; i < k; ++i) limit *= 3;
        for (int word = 0; word < limit; ++word) {
            int u = word;
            Row t{}, w{};
            for (int i = 0; i < k; ++i) { t[i] = u%3-1; u /= 3; }
            bool ok = true;
            for (int e = 0; e < 21; ++e) {
                w[e] = inner_product(t.begin(), t.begin()+k, F[e].begin(), 0);
                if (w[e] < -1 || w[e] > 1) { ok = false; break; }
            }
            if (!ok) continue;
            Z quad = 0;
            for (int i = 0; i < k; ++i) for (int j = 0; j < k; ++j)
                quad += mu[k*r+i*k+j] * t[i] * t[j];
            for (int h = 0; h < 21; ++h) {
                if (w[h] != -(tail[h] >= 0)) continue;
                Row deg{}, mate{};
                bool compatible = true;
                for (int e = 0; e < 21; ++e) {
                    bool meet = mask[h] & mask[e];
                    if (e != h && meet && w[e]) {
                        if (w[e] < 0 || (head[e] != head[h] && tail[e] != tail[h])) {
                            compatible = false;
                            break;
                        }
                    }
                    deg[e] = 2*(e == h) + !meet + w[e];
                    mate[e] = 2*(e == h) + (head[e] == head[h] ? w[e] : 0);
                }
                if (!compatible) continue;
                Z value = -quad - inner_product(t.begin(), t.begin()+k, lin[h], Z(0));
                for (int i = 0; i < 105; ++i) if (alpha[i]) {
                    auto [a,b] = tests[i];
                    value -= alpha[i] * (((h == a) + mate[a])*deg[b] + mate[b]*deg[a]);
                }
                least[h] = min(least[h], value);
            }
        }
        Z lower = 16 * accumulate(alpha.begin(), alpha.end(), Z(0));
        for (Z x : least) { require(x != inf); lower += 4*x; }
        const int target[4] = {0,2,7,13};
        if (lower <= scale*(target[kind]-1)) {
            cerr << "chart " << code << ", numerator " << lower << ", scale " << scale << '\n';
            throw runtime_error("insufficient lower bound");
        }
    }
    require(cin.eof() && num == 11153);
    cout << "Charts in the two original tables: " << num << '\n';
    for (int i = 0; i < 4; ++i) cout << "Class " << i << ": " << cat[i] << '\n';
    cout << "Covered-centre lower bounds 2, 7, 13 verified.\n";
}
