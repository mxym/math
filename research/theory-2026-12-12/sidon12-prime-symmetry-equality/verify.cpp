// Complete 13-orbit lifts in PG(2,16). No external catalogue or arc extension theorem.
// g++ -O3 -std=c++17 verify.cpp -o verify && ./verify
#ifdef NDEBUG
#error "Assertions are part of this verification."
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <set>
using namespace std;

constexpr int N=186;    // Four frame points and the 14*13 admissible other points.
int F[16][16], inv[16], divtab[16][16], coord[N][3], code[N], arc[13];
unsigned char det[N][N][N];
int scale[16][4096], rho[15];

int mul(int x,int y,int bits,int poly) {
    int t=0;
    while (y) {
        if (y&1) t^=x;
        x<<=1;
        if (x>>bits) x^=poly;
        y>>=1;
    }
    return t;
}
void init() {
    for (int x=0; x<16; ++x) for (int y=0; y<16; ++y) {
        F[x][y]=mul(x,y,4,19);
        if (F[x][y]==1) inv[x]=y;
    }
    for (int x=0; x<16; ++x) for (int y=1; y<16; ++y)
        divtab[x][y]=F[x][inv[y]];
    for (int i=0,t=1; i<15; ++i,t=F[t][2]) rho[i]=t;
    assert(set<int>(rho,rho+15).size()==15 && F[rho[14]][2]==1);
    for (int x=0; x<16; ++x) for (int y=0; y<4096; ++y)
        scale[x][y]=F[x][y&15] | (F[x][(y>>4)&15]<<4) | (F[x][y>>8]<<8);

    for (int i=0; i<3; ++i) coord[i][i]=coord[3][i]=1;
    for (int i=0; i<4; ++i) arc[i]=i;
    int n=4;
    for (int x=2; x<16; ++x) for (int y=2; y<16; ++y) if (x!=y) {
        coord[n][0]=1;
        coord[n][1]=x;
        coord[n][2]=y;
        code[n++]=16*x+y;
    }
    assert(n==N);
    for (int i=0; i<N; ++i) for (int j=0; j<N; ++j) {
        const auto& v=coord[i];
        const auto& w=coord[j];
        int b=F[v[1]][w[2]] ^ F[v[2]][w[1]];
        int c=F[v[2]][w[0]] ^ F[v[0]][w[2]];
        int d=F[v[0]][w[1]] ^ F[v[1]][w[0]];
        for (int x=0; x<N; ++x)
            det[i][j][x]=F[b][coord[x][0]] ^ F[c][coord[x][1]] ^ F[d][coord[x][2]];
    }
}

// A frame is an ordered triple of basis rays and a fourth ray made (1,1,1).
// For the remaining points, normalize first coordinate to 1 and sort codes.
bool canonical(int n) {
    int X[13],Y[13],values[13];
    for (int i=0; i<n; ++i) for (int j=0; j<n; ++j) if (j!=i)
    for (int k=0; k<n; ++k) if (k!=i && k!=j) {
        int b=0;
        for (int l=0; l<n; ++l) if (l!=i && l!=j && l!=k) {
            int d=det[arc[j]][arc[k]][arc[l]];
            assert(d);
            X[b]=divtab[det[arc[i]][arc[k]][arc[l]]][d];
            Y[b]=divtab[det[arc[i]][arc[j]][arc[l]]][d];
            assert(X[b] && Y[b]);
            ++b;
        }
        for (int s=0; s<b; ++s) {
            int c=0;
            bool tie=false;
            for (int t=0; t<b; ++t) if (t!=s) {
                int z=16*divtab[X[t]][X[s]]+divtab[Y[t]][Y[s]];
                if (z<code[arc[4]]) return false;
                tie|=(z==code[arc[4]]);
                values[c++]=z;
            }
            if (!tie) continue;
            sort(values,values+c);
            for (int t=1; t<c; ++t) {
                if (values[t]<code[arc[4+t]]) return false;
                if (values[t]>code[arc[4+t]]) break;
            }
        }
    }
    return true;
}

long long tested[14], representatives[14], lift_nodes[14];
int complete_arcs=0, successes=0;
int chosen[65];
bool occupied[4096];

// Field of order 4096: polynomial encoded by 4179.
// The chart sends rho to 1970, and the three standard axes to 1, 323, 3722.
int product(int x,int y) { return mul(x,y,12,4179); }
int power(int x,int n) {
    int t=1;
    while (n) {
        if (n&1) t=product(t,x);
        x=product(x,x);
        n>>=1;
    }
    return t;
}
void identify() {
    set<int> powers;
    for (int i=0,x=1; i<4095; ++i,x=product(x,2))
        assert(x && powers.insert(x).second);
    assert(power(1970,4)==(1970^1));
    int embed[16]={};
    for (int x=0; x<16; ++x) for (int j=0; j<4; ++j)
        if ((x>>j)&1) embed[x]^=power(1970,j);
    for (int x=0; x<16; ++x) for (int y=0; y<16; ++y) {
        assert((embed[x]^embed[y])==embed[x^y]);
        assert(product(embed[x],embed[y])==embed[F[x][y]]);
    }
    int image[4096];
    set<int> all,norm,actual;
    for (int v=0; v<4096; ++v) {
        image[v]=embed[v&15]^product(323,embed[(v>>4)&15])^product(3722,embed[v>>8]);
        assert(all.insert(image[v]).second);
        if (power(v,65)==1) norm.insert(v);
    }
    for (int i=0; i<65; ++i) actual.insert(image[chosen[i]]);
    assert(actual==norm && norm.size()==65);
    array<bool,4096> blocked{},seen{};
    for (int x:chosen) for (int y:chosen) for (int z:chosen) blocked[x^y^z]=true;
    for (int x=0; x<4096; ++x) assert(blocked[x]==(x!=0));
    for (int i=0; i<65; ++i) {
        assert(chosen[i] && !seen[chosen[i]]);
        seen[chosen[i]]=true; // pair with zero
        for (int j=0; j<i; ++j) {
            int d=chosen[i]^chosen[j];
            assert(d && !seen[d]);
            seen[d]=true;
        }
    }
    assert(count(seen.begin(),seen.end(),true)==2145);
    puts("MAP bijective=4096 norm_points=65 only_addition=0 pairs_at_66=2145");
}

// Enumerate every phase assignment up to one common scalar.
// Zero is NOT inserted; a priori an orbit lift need not admit zero.
void lift(int depth,bool complete) {
    ++lift_nodes[depth];
    if (depth==13) {
        ++successes;
        printf("LIFT complete=%d orbit_reps=",complete);
        for (int j=0; j<13; ++j) printf("%s%d",j?",":"",chosen[5*j]);
        puts("");
        identify();
        return;
    }
    const auto& v=coord[arc[depth]];
    int w=v[0]|(v[1]<<4)|(v[2]<<8);
    int start=5*depth;
    for (int j=0; j<(depth?3:1); ++j) {
        bool ok=true;
        int inserted[325],n=0;
        for (int k=0; k<5 && ok; ++k) {
            int z=scale[rho[j+3*k]][w];
            chosen[start+k]=z;
            for (int y=0; y<start+k; ++y) {
                int t=z^chosen[y];
                assert(t);
                if (occupied[t]) { ok=false; break; }
                occupied[t]=true;
                inserted[n++]=t;
            }
        }
        if (ok) lift(depth+1,complete);
        for (int i=0; i<n; ++i) occupied[inserted[i]]=false;
    }
}
bool addable(int n,int x) {
    for (int i=0; i<n; ++i) for (int j=0; j<i; ++j)
        if (!det[arc[i]][arc[j]][x]) return false;
    return true;
}
void search(int n) {
    ++tested[n];
    if (n>=5 && !canonical(n)) return;
    ++representatives[n];
    if (n==13) {
        bool complete=true;
        for (int x=4; x<N; ++x) if (addable(n,x)) complete=false;
        if (complete) {
            ++complete_arcs;
            printf("COMPLETE_ARC extra_codes=");
            for (int i=4; i<13; ++i) printf("%s%d",i==4?"":",",code[arc[i]]);
            puts("");
        }
        lift(0,complete);
        return;
    }
    for (int x=arc[n-1]+1; x<N; ++x) if (addable(n,x)) {
        arc[n]=x;
        search(n+1);
    }
}
extern "C" int run() {
    init();
    search(4);
    for (int i=4; i<=13; ++i)
        printf("k=%d tested=%lld PGL_classes=%lld\n",i,tested[i],representatives[i]);
    printf("LIFT_NODES");
    for (int i=0; i<=13; ++i) printf(" %lld",lift_nodes[i]);
    puts("");
    assert(representatives[13]==260 && complete_arcs==1 && lift_nodes[0]==260 && successes==1);
    puts("COMPLETE checked_arcs=260 complete_arcs=1 normalized_Sidon_lifts=1");
    fflush(stdout);
    return 0;
}
int main() { return run(); }
