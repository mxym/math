#if defined(__aarch64__) && !defined(SCALAR) && defined(__ARM_NEON) &&                                 \
    __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__
#define C99_VECTOR
#include <arm_neon.h>
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <stdexcept>
#include <utility>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <numeric>
#include <unordered_set>
#include <vector>
#include <type_traits>
#include <cstdlib>
using namespace std;
using u64 = uint64_t;

inline int md(int x) {
    int t = x % 7;
    return t < 0 ? t + 7 : t;
}
const int inv7[7] = {0, 1, 4, 5, 2, 3, 6};
constexpr int yy[10] = {2, 2, 4, 4, 6, 6, 1, 3, 5, 7}, mate[10] = {5, 2, 1, 4, 3, 0, -1, -1, -1, -1};
constexpr int nn = 8; // N label 2 (7+2-1)
inline u64 bit(int i) { return 1ULL << i; }

inline int pc(u64 a) { return __builtin_popcountll(a); }
vector<pair<int, int>> edges;
int ei[10][10], deg_[10];
unordered_set<u64> been;
vector<u64> reps;
vector<array<int, 39>> maps_;
int lab = 0;
void alld(int v, u64 m) {
    if (v == 10) {
        lab++;
        if (been.count(m))
            return;
        u64 mn = m;
        for (auto &s : maps_) {
            u64 w = 0;
            for (u64 k = m; k; k &= k - 1)
                w |= bit(s[__builtin_ctzll(k)]);
            been.insert(w);
            mn = min(mn, w);
        }
        reps.push_back(mn);
        return;
    }
    auto sub = [&](auto &&self, int g, int d, u64 cur) -> void {
        if (!d) {
            alld(v + 1, cur);
            return;
        }
        for (int j = g; j <= 10 - d; j++)
            if (ei[v][j] >= 0 && deg_[j] < 3) {
                deg_[j]++;
                self(self, j + 1, d - 1, cur | bit(ei[v][j]));
                deg_[j]--;
            }
    };
    sub(sub, v + 1, 3 - deg_[v], m);
}
void catalog() {
    memset(ei, -1, sizeof(ei));
    for (int i = 0; i < 10; i++)
        for (int j = i + 1; j < 10; j++)
            if (yy[i] != yy[j] && mate[i] != j) {
                ei[i][j] = ei[j][i] = edges.size();
                edges.emplace_back(i, j);
            }
    for (int a : {1, 3, 5, 7})
        for (int b : {2, 4, 6})
            for (int c : {2, 4, 6})
                if (c != b && b == 2) {
                    int f[8];
                    for (int i = 0; i < 8; i++)
                        f[i] = ((i & 1) ? a : 0) ^ ((i & 2) ? b : 0) ^ ((i & 4) ? c : 0);
                    int perm[10];
                    for (int i = 0; i < 10; i++) {
                        int j = 0;
                        for (; j < 10; j++)
                            if (yy[j] == f[yy[i]] && (i >= 6 || yy[mate[j]] == f[yy[mate[i]]]))
                                break;
                        assert(j < 10);
                        perm[i] = j;
                    }
                    array<int, 39> u;
                    for (int i = 0; i < 39; i++)
                        u[i] = ei[perm[edges[i].first]][perm[edges[i].second]];
                    maps_.push_back(u);
                }
    assert(edges.size() == 39 && maps_.size() == 8);
    alld(0, 0);
    sort(reps.begin(), reps.end());
    assert(lab == 800427);
    cerr << "Catalogue size " << reps.size() << "\n";
}

struct Base {
    u64 adj[40]{};
    void add(int i, int j) {
        adj[i] |= bit(j);
        adj[j] |= bit(i);
    }
    void init(u64 desc) {
        for (int i = 1; i < 8; i++)
            for (int j = 1; j < 8; j++)
                if (pc(i & j) & 1)
                    add(i - 1, 6 + j);
        for (int y = 0; y < 10; y++) {
            add(0, 29 + y);
            add(6 + yy[y], 29 + y);
            if (mate[y] > y)
                add(29 + y, 29 + mate[y]);
        }
        int z = 14;
        for (int n = 0; n < 39; n++)
            if (desc & bit(n)) {
                add(z, 29 + edges[n].first);
                add(z, 29 + edges[n].second);
                z++;
            }
        assert(z == 29);
    }

    int r = 0, b[40], ord[40], k = 0, M[40][40]{}, R[40][40]{}, rel[40][40]{}, disc = 1, dr;
    void prepare(u64 desc) {
        init(desc);
        for (int i = 0; i < 39; i++) {
            for (int j = 0; j < 39; j++)
                if (i != j)
                    M[i][j] = 4 - ((adj[i] >> j) & 1);
        }
        for(int i=0;i<39;i++)M[39][i]=M[i][39]=(i==0||i==nn)?0:6;
        M[39][39]=4;
        int N=40;
        int X[40][80]{};

        for (int i = 0; i < N; i++) {
            copy(M[i], M[i] + N, X[i]);
            X[i][N + i] = 1;
        }
        for (int j = 0; j < N; j++) {
            int u = r;
            while (u < N && !X[u][j])
                u++;
            if (u == N) {
                ord[k++] = j;
                continue;
            }
            swap(X[u], X[r]);
            b[r] = j;
            int d = inv7[X[r][j]];
            for (int i = 0; i < 2 * N; i++)
                X[r][i] = X[r][i] * d % 7;
            for (int a = 0; a < N; a++)
                if (a != r && X[a][j]) {
                    int z = 7 - X[a][j];
                    for (int i = 0; i < 2 * N; i++)
                        X[a][i] = (X[a][i] + z * X[r][i]) % 7;
                }
            r++;
        }
        assert(r + k == N);
        for (int i = 0; i < r; i++)
            for (int j = 0; j < 2 * r; j++)
                X[i][j] = j < r ? M[b[i]][b[j]] : j == i + r;
        for (int j = 0; j < r; j++) {
            int u = j;
            while (u < r && !X[u][j])
                u++;
            assert(u < r);
            if (u != j)
                disc = 7 - disc, swap(X[u], X[j]);
            int a = X[j][j];
            disc = disc * a % 7;
            for (int i = 0; i < 2 * r; i++)
                X[j][i] = X[j][i] * inv7[a] % 7;
            for (int v = 0; v < r; v++)
                if (v != j && X[v][j]) {
                    int h = 7 - X[v][j];
                    for (int i = 0; i < 2 * r; i++)
                        X[v][i] = (X[v][i] + X[j][i] * h) % 7;
                }
        }
        for (int i = 0; i < r; i++)
            for (int j = 0; j < r; j++)
                R[b[i]][b[j]] = X[i][j + r];
        dr = (disc == 1 || disc == 2 || disc == 4 ? 1 : -1);
        for (int l = 0; l < k; l++) {
            int v = ord[l];
            rel[l][v] = 1;
            for (int i = 0; i < N; i++) {
                int x = 0;
                for (int j = 0; j < N; j++)
                    x += R[i][j] * M[j][v];
                rel[l][i] = md(rel[l][i] - x);
            }
        }
    }
};


int main(int argc,char**argv){
 catalog();assert(reps.size()==100258);int tag=0,h[45][2]{};
 bool doall=argc>1;int lo=doall?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):81142;
 for(u64 g:reps){int m=0;for(int k=0;k<39;k++)if(edges[k].second<6&&(g>>k&1))m++;if(m!=4&&m!=5)continue;
 if(tag>=lo&&tag<hi){if(doall){Base b;b.prepare(g);assert(b.r<=38);h[b.r][b.dr==1]++;cout<<tag<<" "<<g<<" "<<m<<" "<<b.r<<" "<<b.dr<<"\n";}else cout<<tag<<" "<<g<<" "<<m<<"\n";}tag++;}
 assert(tag==81142);if(doall)for(int r=0;r<=38;r++)if(h[r][0]+h[r][1])cerr<<"rank "<<r<<" negative "<<h[r][0]<<" positive "<<h[r][1]<<"\n";
}
