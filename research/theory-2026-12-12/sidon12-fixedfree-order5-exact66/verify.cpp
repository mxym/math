// Exhaustion for a collinear F16-support triple in a binary C5-invariant Sidon set.
// Build: g++ -O3 -std=c++17 verify.cpp -o verify; ./verify 1; ./verify 2
#ifdef NDEBUG
#error "Assertions are part of this verification."
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#include <set>
#include <vector>
using namespace std;

constexpr int Q = 4096, M = 819;
int field[16][16], scale[16][Q], power_rho[15];
int pt[3][256], orbit[Q], phase[M], selected[16];
array<int,5> points[M], between[M][M];
array<int,2> within[M];

int coset(int z) {
    for (int i=0; i<15; ++i) if (power_rho[i] == z) return i%3;
    assert(!z);
    return -1;
}

void initialize() {
    // rho is the residue of X mod X^4+X+1. Least significant nibble first.
    for (int a=0; a<16; ++a) for (int b=0; b<16; ++b) {
        int t=0, p=a;
        for (int r=b; r; r>>=1) {
            if (r&1) t ^= p;
            p <<= 1;
            if (p&16) p ^= 19;
        }
        field[a][b]=t;
    }
    for (int a=0; a<16; ++a) for (int y=0; y<Q; ++y)
        scale[a][y] = field[a][y&15] | (field[a][(y>>4)&15]<<4) | (field[a][y>>8]<<8);
    for (int a=1,i=0; i<15; ++i,a=field[a][2]) power_rho[i]=a;
    assert(set<int>(power_rho,power_rho+15).size()==15);
    assert(field[power_rho[14]][2]==1);
    fill(orbit,orbit+Q,-1);
    int n=0;
    for (int x=1; x<Q; ++x) if (orbit[x]<0) {
        assert(n<M);
        for (int j=0; j<5; ++j) {
            int y=scale[power_rho[3*j]][x];
            assert(orbit[y]<0);
            orbit[y]=n;
            points[n][j]=y;
        }
        phase[n++]=coset(x>>8);
    }
    assert(n==M);
    for (int i=0; i<M; ++i) {
        set<int> sums;
        for (int j=0; j<5; ++j) for (int k=0; k<j; ++k)
            sums.insert(orbit[points[i][j]^points[i][k]]);
        assert(sums.size()==2);
        within[i]={*sums.begin(),*sums.rbegin()};
        for (int j=0; j<i; ++j) for (int k=0; k<5; ++k)
            between[i][j][k]=between[j][i][k]=orbit[points[i][0]^points[j][k]];
    }
    set<int> outside;
    for (int j=0; j<3; ++j) for (int x=0; x<256; ++x) {
        pt[j][x]=orbit[(power_rho[j]<<8)|x];
        assert(phase[pt[j][x]]==j);
        outside.insert(pt[j][x]);
    }
    assert(outside.size()==768);
}

// Direct check independent of the masks below. Includes optional fixed point.
bool actual(const vector<int>& ids, bool zero=false) {
    array<bool,Q> used{};
    vector<int> p;
    if (zero) p.push_back(0);
    for (int i:ids) for (int x:points[i]) p.push_back(x);
    for (int i=0; i<(int)p.size(); ++i) for (int j=0; j<i; ++j) {
        int x=p[i]^p[j];
        if (!x || used[x]) return false;
        used[x]=true;
    }
    return true;
}

void check(int type) {
    set<int> valid;
    for (int a=0; a<3; ++a) for (int b=0; b<3; ++b)
        if (actual({orbit[1],orbit[scale[power_rho[a]][16]],orbit[scale[power_rho[b]][17]]}))
            valid.insert(10*a+b);
    assert((valid==set<int>{0,12,21}));

    // 11 orbits plus zero: the first 3 are collinear in PG(2,16).
    vector<int> witness;
    for (int x:{1,32,68,256,274,295,517,583,1068,1169,1194}) witness.push_back(orbit[x]);
    assert(actual(witness,true));
    assert(!actual({orbit[1],orbit[16],orbit[17]},true));

    selected[0]=orbit[1];
    selected[1]=orbit[type==1?16:32];
    selected[2]=orbit[type==1?17:68];
    selected[3]=pt[0][0];
    assert(actual({selected[0],selected[1],selected[2],selected[3]}));
    int inside=0;
    for (int i=0; i<M; ++i) if (phase[i]<0) {
        ++inside;
        if (i==selected[0] || i==selected[1] || i==selected[2]) continue;
        assert(!actual({selected[0],selected[1],selected[2],i}));
    }
    assert(inside==51);

    // Check each compressed sum list as a multiset against all physical sums.
    for (int i=0; i<M; ++i) {
        array<int,10> direct{}, expanded{};
        int k=0;
        for (int a=0; a<5; ++a) for (int b=0; b<a; ++b)
            direct[k++]=points[i][a]^points[i][b];
        k=0;
        for (int id:within[i]) for (int x:points[id]) expanded[k++]=x;
        sort(direct.begin(),direct.end());
        sort(expanded.begin(),expanded.end());
        assert(direct==expanded);
        for (int j=0; j<i; ++j) {
            array<int,25> d{},e{};
            k=0;
            for (int x:points[i]) for (int y:points[j]) d[k++]=x^y;
            k=0;
            for (int id:between[i][j]) for (int y:points[id]) e[k++]=y;
            sort(d.begin(),d.end());
            sort(e.begin(),e.end());
            assert(d==e);
        }
    }
    puts("CHECK phases=00,12,21 plane=51 fourth=0 witness=56 pairs=1540 cross_tables=334971 OK");
}

struct Mask {
    unsigned long long a[13]={};
    bool insert(int i) {
        auto& e=a[i>>6];
        auto m=1ULL<<(i&63);
        if (e&m) return false;
        e|=m;
        return true;
    }
    bool has(int i) const { return a[i>>6]>>(i&63)&1; }
    bool overlap(const Mask& other) const {
        for (int i=0; i<13; ++i) if (a[i]&other.a[i]) return true;
        return false;
    }
    void add(const Mask& other) {
        for (int i=0; i<13; ++i) a[i]|=other.a[i];
    }
};

// Item.extra = every new sum orbit brought in by id, relative to current selection.
struct Item { int id; Mask extra; };
using Pool=vector<Item>;
bool prepare(Item& r, const Mask& occupied, int depth) {
    for (int d:within[r.id]) if (occupied.has(d) || !r.extra.insert(d)) return false;
    for (int i=0; i<depth; ++i) for (int d:between[selected[i]][r.id])
        if (occupied.has(d) || !r.extra.insert(d)) return false;
    return true;
}
bool extend(Item& r, const Item& q, const Mask& occupied) {
    if (r.extra.overlap(q.extra)) return false;
    for (int d:between[r.id][q.id])
        if (occupied.has(d) || q.extra.has(d) || !r.extra.insert(d)) return false;
    return true;
}

int count_phase[3], m;
long long roots, initial_pool;
array<long long,13> visits;

// Fill remaining positions from both non-leading phases, without ordering their sizes.
void finish(const Pool& pool, int depth, const Mask& occupied) {
    ++visits[depth];
    if (depth==12) {
        assert(actual(vector<int>(selected,selected+12)));
        fprintf(stderr,"Unexpected 12-orbit witness\n");
        abort();
    }
    int need=12-depth;
    if ((int)pool.size()<need) return;
    int avail[3]={};
    for (const auto& r:pool) ++avail[phase[r.id]];
    if (min(m-count_phase[1],avail[1])+min(m-count_phase[2],avail[2])<need) return;
    Pool next;
    next.reserve(pool.size());
    for (int i=0; i+need<=(int)pool.size(); ++i) {
        const auto& q=pool[i];
        int z=phase[q.id];
        if (count_phase[z]>=m) continue;
        selected[depth]=q.id;
        ++count_phase[z];
        Mask u=occupied;
        u.add(q.extra);
        next.clear();
        for (int j=i+1; j<(int)pool.size(); ++j) {
            if (count_phase[phase[pool[j].id]]==m) continue;
            Item r=pool[j];
            if (extend(r,q,occupied)) next.push_back(r);
        }
        finish(next,depth+1,u);
        --count_phase[z];
    }
}

// Enumerate all leading-phase banks containing the normalized point (0,0,1).
// Deliberately no isomorphism pruning.
void leading(const Pool& pool, int size, const Mask& occupied) {
    if (size==m) {
        ++roots;
        assert(m<8);  // A separate m=8 run proves that no such bank exists.
        Pool rest;
        int depth=3+m;
        for (int j=1; j<=2; ++j) for (int x=0; x<256; ++x) {
            Item r{pt[j][x],{}};
            if (prepare(r,occupied,depth)) rest.push_back(r);
        }
        initial_pool+=rest.size();
        finish(rest,depth,occupied);
        return;
    }
    Pool next;
    next.reserve(pool.size());
    for (int i=0; i+m-size<=(int)pool.size(); ++i) {
        selected[3+size]=pool[i].id;
        Mask u=occupied;
        u.add(pool[i].extra);
        next.clear();
        for (int j=i+1; j<(int)pool.size(); ++j) {
            Item r=pool[j];
            if (extend(r,pool[i],occupied)) next.push_back(r);
        }
        leading(next,size+1,u);
    }
}

extern "C" int run(int type) {
    assert(type==1 || type==2);
    initialize();
    check(type);
    Mask base;
    for (int i=0; i<4; ++i) {
        Item r{selected[i],{}};
        assert(prepare(r,base,i));
        base.add(r.extra);
    }
    Pool bank;
    for (int i=1; i<256; ++i) {
        Item t{pt[0][i],{}};
        if (prepare(t,base,4)) bank.push_back(t);
    }
    for (m=3; m<=8; ++m) {
        roots=initial_pool=0;
        visits.fill(0);
        memset(count_phase,0,sizeof count_phase);
        leading(bank,1,base);
        printf("type=%d m=%d roots=%lld pool=%lld nodes=%lld depths_6_to_12=",type,m,
               roots,initial_pool,accumulate(visits.begin(),visits.end(),0LL));
        for (int i=6; i<=12; ++i) printf("%s%lld",i==6?"":",",visits[i]);
        puts("");
        fflush(stdout);
    }
    printf("COMPLETE type=%d target_orbits=12 hits=0\n",type);
    fflush(stdout);
    return 0;
}

int main(int argc,char** argv) {
    assert(argc==2);
    return run(atoi(argv[1]));
}
