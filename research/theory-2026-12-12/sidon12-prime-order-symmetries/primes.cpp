// Binary Sidon sets in dimension twelve with a prime-order affine symmetry, p >= 7.
// g++ -O3 -std=c++17 primes.cpp -o primes && ./primes
#ifdef NDEBUG
#error "Assertions are part of the proof."
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <initializer_list>
#include <set>
#include <utility>
#include <vector>
using namespace std;
using U=uint64_t;

bool sidon(const vector<int>& p) {
    array<bool,4096> used{};
    for (int i=0; i<int(p.size()); ++i) for (int j=0; j<i; ++j) {
        int x=p[i]^p[j];
        if (!x || used[x]) return false;
        used[x]=true;
    }
    return true;
}
int mul(int a,int b,int bits,int poly) {
    int t=0;
    for (; b; b>>=1) {
        if (b&1) t^=a;
        a<<=1;
        if (a>>bits) a^=poly;
    }
    return t;
}
int power(int a,int exponent,int bits,int poly) {
    int t=1;
    while (exponent>0) {
        if (exponent&1) t=mul(a,t,bits,poly);
        a=mul(a,a,bits,poly);
        exponent>>=1;
    }
    return t;
}

// Verify all nonzero residues are powers of X for a primitive field chart.
void primitive(int bits,int poly) {
    int x=1;
    set<int> seen;
    for (int i=0; i<(1<<bits)-1; ++i) {
        assert(x && seen.insert(x).second);
        x=mul(x,2,bits,poly);
    }
    assert(x==1);
}

void small_cases() {
    // Prime 17: fixed label occupies the high four bits.
    vector<int> p;
    for (int y:{0,1,2,4,8,15}) p.push_back(y<<8);
    primitive(8,0x11d);
    for (int x=1; x<256; ++x) if (power(x,17,8,0x11d)==1) p.push_back(x);
    assert(p.size()==23 && sidon(p));

    // Prime 31: the quotient by Frobenius on exponents has six classes.
    primitive(5,37);
    set<int> exponents;
    int trials=0;
    for (int e:{1,3,5,7,11,15}) {
        for (int r=0; r<5; ++r) exponents.insert((e<<r)%31);
        if (e==1) continue;
        vector<int> a;
        for (int x=1; x<32; ++x) a.push_back(x|(power(x,e,5,37)<<5));
        auto witness=a;
        for (int label:{0,1,2}) witness.push_back(label<<10);
        assert(witness.size()==34 && sidon(witness));
        for (int b=1; b<32; ++b) {
            auto q=a;
            for (int x=1; x<32; ++x)
                q.push_back(1024|x|(mul(b,power(x,e,5,37),5,37)<<5));
            assert(!sidon(q));
            ++trials;
        }
    }
    assert(exponents.size()==30 && trials==155);
    for (auto q: {vector<int>{0,1,2,4},vector<int>{0,1},vector<int>{0,1,2,4,8,16,31}})
        assert(sidon(q));
    puts("DIRECT p17=23 p31=34 two_orbit_tests=155 p73=4 p89=2 p127=7");
}

int p,bits,order,moving_size,fixed_size,poly,lambda,kind;
int orbit[4096],pts[600][23],internal[600][12],cross_sum[600][600][23];
// For the p=7 actions the first block consists of k consecutive F8 coordinates,
// and the remaining coordinates carry the inverse generator.
int act(int x) {
    if (p!=7) return mul(x,lambda,bits,poly);
    int y=0;
    for (int j=0; j<bits; j+=3) {
        int c=j<(kind==2?6:3)?2:5;
        y|=mul((x>>j)&7,c,3,11)<<j;
    }
    return y;
}
void init(int type) {
    kind=type;
    p=type<=3?7:type;
    bits=type==3?9:p==11?10:p==23?11:12;
    moving_size=1<<bits;
    fixed_size=4096/moving_size;
    order=(moving_size-1)/p; // Number of moving orbits before fixed labels.
    assert(order*p==moving_size-1 && order<=600 && order*fixed_size<=640);
    if (p==7) {
        primitive(3,11);
        assert(mul(2,5,3,11)==1);
    } else {
        poly=p==11?1033:p==13?4179:2053;
        primitive(bits,poly);
        lambda=power(2,order,bits,poly);
    }
    fill(orbit,orbit+moving_size,-1);
    int n=0;
    for (int x=1; x<moving_size; ++x) if (orbit[x]<0) {
        int y=x;
        assert(n<order);
        for (int j=0; j<p; ++j) {
            assert(orbit[y]<0);
            orbit[y]=n;
            pts[n][j]=y;
            y=act(y);
        }
        assert(y==x);
        ++n;
    }
    assert(n==order);
    for (int i=0; i<n; ++i) {
        for (int j=0; j<(p-1)/2; ++j)
            internal[i][j]=orbit[pts[i][0]^pts[i][j+1]];
        for (int j=0; j<n; ++j) if (i!=j)
            for (int k=0; k<p; ++k)
                cross_sum[i][j][k]=orbit[pts[i][0]^pts[j][k]];
    }
}

// One bit per full orbit of nonzero-moving-part pair sums, indexed by its
// fixed label and its actual moving orbit (not by a projective ray).
struct Mask {
    U a[10]={};
    bool has(int i) const { return a[i>>6]>>(i&63)&1; }
    bool insert(int i) {
        U& w=a[i>>6];
        U b=U(1)<<(i&63);
        if (w&b) return false;
        w|=b;
        return true;
    }
    bool overlap(const Mask& v) const {
        for (int i=0; i<10; ++i) if (a[i]&v.a[i]) return true;
        return false;
    }
    void add(const Mask& v) {
        for (int i=0; i<10; ++i) a[i]|=v.a[i];
    }
};
struct Candidate { int id,label; Mask extra; };
using Pool=vector<Candidate>;
Candidate chosen[16];
bool prepare(Candidate& t,int depth,const Mask& used) {
    for (int j=0; j<(p-1)/2; ++j) {
        int z=internal[t.id][j];
        if (used.has(z) || !t.extra.insert(z)) return false;
    }
    for (int j=0; j<depth; ++j) {
        const auto& v=chosen[j];
        if (t.id==v.id) return false;
        int offset=(t.label^v.label)*order;
        for (int k=0; k<p; ++k) {
            int z=cross_sum[t.id][v.id][k]+offset;
            if (used.has(z) || !t.extra.insert(z)) return false;
        }
    }
    return true;
}
bool extend(Candidate& r,const Candidate& t,const Mask& used) {
    if (r.id==t.id || r.extra.overlap(t.extra)) return false;
    int offset=(r.label^t.label)*order;
    for (int k=0; k<p; ++k) {
        int z=cross_sum[r.id][t.id][k]+offset;
        if (used.has(z) || t.extra.has(z) || !r.extra.insert(z)) return false;
    }
    return true;
}

// Every accepted 13-orbit case must be the 65-element subgroup literally,
// and the only point that can be added to this core is the fixed point.
void norm_check() {
    vector<int> points;
    for (int j=0; j<5; ++j) {
        assert(chosen[j].label==0);
        for (int k=0; k<13; ++k) {
            int x=pts[chosen[j].id][k];
            assert(power(x,65,12,poly)==1);
            points.push_back(x);
        }
    }
    assert(points.size()==65 && sidon(points));
    array<bool,4096> blocked{};
    for (int x:points) for (int y:points) for (int z:points) blocked[x^y^z]=true;
    for (int x=0; x<4096; ++x) assert(blocked[x]==(x!=0));
    points.push_back(0);
    assert(sidon(points));
}

long long visited[16];
int target;
void dfs(const Pool& v,int depth,const Mask& used) {
    ++visited[depth];
    if (depth==target) {
        assert(p==13 && target==5);
        norm_check();
        return;
    }
    int need=target-depth;
    if (int(v.size())<need) return;
    Pool next;
    next.reserve(v.size());
    for (int i=0; i+need<=int(v.size()); ++i) {
        const auto& q=v[i];
        chosen[depth]=q;
        Mask u=used;
        u.add(q.extra);
        next.clear();
        for (int j=i+1; j<int(v.size()); ++j) {
            Candidate r=v[j];
            if (extend(r,q,used)) next.push_back(r);
        }
        dfs(next,depth+1,u);
    }
}

void search(int count,initializer_list<pair<int,int>> anchors) {
    target=count;
    int d=0;
    Mask m;
    for (auto [x,h]:anchors) {
        Candidate t{orbit[x],h,{}};
        assert(prepare(t,d,m));
        chosen[d++]=t;
        m.add(t.extra);
    }
    Pool v;
    for (int i=0; i<order; ++i) for (int h=0; h<fixed_size; ++h) {
        Candidate t{i,h,{}};
        if (prepare(t,d,m)) v.push_back(t);
    }
    fill(visited,visited+16,0);
    dfs(v,d,m);
    assert(visited[target]==(p==13?1:0));
    printf("type=%d p=%d target=%d anchors=",kind,p,count);
    for (auto [x,h]:anchors) printf("(%d,%d)",x,h);
    printf(" pool=%zu nodes=",v.size());
    for (int i=d; i<=count; ++i) printf("%s%lld",i==d?"":",",visited[i]);
    puts("");
    fflush(stdout);
}

void positive(int size,initializer_list<pair<int,int>> reps,initializer_list<int> fixed) {
    vector<int> v;
    for (auto [x,h]:reps) {
        assert(x>0 && x<moving_size && 0<=h && h<fixed_size);
        for (int i=0; i<p; ++i) v.push_back(pts[orbit[x]][i]|(h<<bits));
    }
    for (int h:fixed) {
        assert(0<=h && h<fixed_size);
        v.push_back(h<<bits);
    }
    assert(int(v.size())==size && sidon(v));
    printf("WITNESS p=%d size=%d all_pairs_OK\n",p,size);
}

extern "C" int run() {
    small_cases();
    init(11);
    positive(58,{{1,0},{2,0},{38,1},{73,2},{209,3}},{0,1,2});
    search(6,{{1,0}});
    init(13);
    search(5,{{1,0}});
    puts("NORM p=13 normalized_cores=1 unique_addition=0 size=66");
    init(23);
    positive(48,{{1,0},{6,1}},{0,1});
    search(3,{{1,0}});
    init(1); // p=7, (1,3) over F8
    search(10,{{9,0},{65,0},{513,0}});
    init(3); // p=7, (1,2) and 3 fixed binary dimensions
    search(9,{{9,0},{65,0}});
    search(9,{{9,0},{65,1}});
    init(2); // p=7, (2,2)
    positive(64,{{65,0},{520,0},{72,0},{522,0},{582,0},{590,0},{755,0},{796,0},{805,0}},{0});
    search(10,{{65,0},{520,0}});
    puts("COMPLETE p7=64 p11=58 p13=66 p17=23 p23=48 p31=34 p73=4 p89=2 p127=7");
    fflush(stdout);
    return 0;
}

int main() { return run(); }
