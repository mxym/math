// Binary Sidon sets in dimension 12: order five with a positive-dimensional fixed space.
// Compile with g++ -O3 -std=c++17 verify.cpp -o verify; ./verify
#ifdef NDEBUG
#error "Assertions are required for verification"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <map>
#include <set>
#include <utility>
#include <vector>
using namespace std;

using U = uint64_t;
using Mask = array<U,16>;      // One 51-bit sum mask for each fixed label.
using Label = array<int,8>;    // Multiplicities on an affine 3-flat.
using Support = array<int,12>; // Sorted orbit IDs of a 60-point core.
using Model = array<pair<int,int>,12>; // (moving vector, fixed label).

int F[16][16], scale[16][256], rho[15], oid[256];
array<int,5> points[51];
U inner[51], between[51][51];
int moving[12], label[12];

bool sidon(const vector<int>& p) {
    array<bool,4096> seen{};
    for (int i=0; i<int(p.size()); ++i) for (int j=0; j<i; ++j) {
        int x=p[i]^p[j];
        if (!x || seen[x]) return false;
        seen[x]=true;
    }
    return true;
}

void initialize() {
    // F16 = F2[rho], rho^4 = rho+1.  Moving vectors (x,y) encoded by x+16y.
    for (int x=0; x<16; ++x) for (int y=0; y<16; ++y) {
        int t=0, p=x;
        for (int r=y; r; r>>=1) {
            if (r&1) t^=p;
            p<<=1;
            if (p&16) p^=19;
        }
        F[x][y]=t;
    }
    for (int x=0; x<16; ++x) for (int y=0; y<256; ++y)
        scale[x][y]=F[x][y&15] | (F[x][y>>4]<<4);
    for (int x=1,i=0; i<15; ++i,x=F[x][2]) rho[i]=x;
    assert(set<int>(rho,rho+15).size()==15 && F[rho[14]][2]==1);
    fill(oid,oid+256,-1);
    for (int r=0; r<17; ++r) for (int j=0; j<3; ++j) {
        int v=(r==0?1:16+(r-1)), id=3*r+j;
        for (int k=0; k<5; ++k) {
            int x=scale[rho[j+3*k]][v];
            assert(x && oid[x]==-1);
            oid[x]=id;
            points[id][k]=x;
        }
    }

    // Use all literal pairs, then check each used label accounts for a whole orbit.
    for (int i=0; i<51; ++i) for (int j=0; j<=i; ++j) {
        if (i!=j && i/3==j/3) continue; // Overlapping inner masks, checked below.
        array<bool,256> seen{};
        U mask=0;
        for (int x:points[i]) for (int y:points[j]) {
            if (i==j && x>=y) continue;
            assert((x^y) && !seen[x^y]);
            seen[x^y]=true;
            mask|=U(1)<<oid[x^y];
        }
        for (int x=1; x<256; ++x) assert(bool(mask>>oid[x]&1)==seen[x]);
        assert(__builtin_popcountll(mask)==(i==j?2:5));
        if (i==j) inner[i]=mask;
        else between[i][j]=between[j][i]=mask;
    }
    for (int i=0; i<51; ++i) for (int j=0; j<51; ++j)
        assert(bool(inner[i]&inner[j])==(i/3==j/3));
}

// A positive control for fixed dimension eight: a 17-element norm circle plus 0,
// and one moving orbit in a complementary four-space. Here pack fixed part low.
int mul256(int a,int b) {
    int x=0;
    for (; b; b>>=1) {
        if (b&1) x^=a;
        a<<=1;
        if (a&256) a^=0x11b;
    }
    return x;
}
void fixed8() {
    vector<int> p={0};
    for (int x=1; x<256; ++x) {
        int y=1;
        for (int i=0; i<17; ++i) y=mul256(y,x);
        if (y==1) p.push_back(x);
    }
    assert(p.size()==18);
    for (int x:points[0]) p.push_back(x<<8);
    assert(p.size()==23 && sidon(p));
    puts("FIXED8 witness=23 OK");
}

// Generate all 8-label multiplicity vectors and quotient only by AGL(3,2).
vector<Label> group;
set<Label> patterns;
void make_pattern(Label& x, int i, int remaining, int twins) {
    if (twins>5) return;
    if (i==8) {
        if (remaining) return;
        Label best=x;
        for (const Label& p:group) {
            Label y;
            for (int j=0; j<8; ++j) y[j]=x[p[j]];
            best=min(best,y);
        }
        patterns.insert(best);
        return;
    }
    for (int k=0; k<=remaining; ++k) {
        x[i]=k;
        make_pattern(x,i+1,remaining-k,twins+k*(k-1)/2);
    }
}
void make_patterns() {
    for (int a=1; a<8; ++a) for (int b=1; b<8; ++b) if (a!=b)
    for (int c=1; c<8; ++c) if (c!=a && c!=b && c!=(a^b))
    for (int d=0; d<8; ++d) {
        Label x;
        for (int t=0; t<8; ++t)
            x[t]=d ^ (t&1?a:0) ^ (t&2?b:0) ^ (t&4?c:0);
        group.push_back(x);
    }
    assert(group.size()==1344);
    Label x{};
    make_pattern(x,0,8,0);
    assert(patterns.size()==14);
}

// A 60-point core is given by 12 pairs (orbit representative, fixed label).
const Model seeds[2]={
    {{{1,3},{16,3},{17,5},{72,5},{19,6},{31,6},{67,7},{25,7},{23,8},{74,11},{41,14},{30,10}}},
    {{{1,0},{16,1},{17,2},{72,3},{44,4},{77,5},{78,6},{37,7},{23,8},{33,14},{41,11},{45,12}}}
};
const array<int,4> fixed_sets[2]={{{8,10,11,14}},{{9,10,13,15}}};

vector<int> expand(const Model& m) {
    vector<int> p;
    for (auto [x,h]:m) for (int y:points[oid[x]]) p.push_back(y|(h<<8));
    return p;
}
int max_walsh(const vector<int>& p) {
    int best=0;
    for (int u=1; u<4096; ++u) {
        int v=0;
        for (int x:p) v+=1-2*__builtin_parity(x&u);
        best=max(best,max(v,-v));
    }
    return best;
}

// Exact list of all addable binary points. No symmetry requirement on them.
array<int,4> check_core(const vector<int>& p) {
    assert(p.size()==60 && sidon(p));
    array<bool,4096> blocked{};
    for (int x:p) blocked[x]=true;
    for (int i=0; i<60; ++i) for (int j=0; j<i; ++j) for (int k=0; k<j; ++k)
        blocked[p[i]^p[j]^p[k]]=true;
    array<int,4> add{};
    int c=0;
    vector<int> full=p;
    for (int x=0; x<4096; ++x) if (!blocked[x]) {
        assert((x&255)==0 && c<4);
        add[c++]=x>>8;
        full.push_back(x);
    }
    assert(c==4 && sidon(full));
    return add;
}

int det(int a,int b) { return F[a&15][b>>4]^F[b&15][a>>4]; }
int inv(int a) {
    for (int k=1; k<16; ++k) if (F[a][k]==1) return k;
    assert(false);
    return -1;
}
int frob(int x,int t) {
    for (int i=0; i<t; ++i) x=F[x&15][x&15] | (F[x>>4][x>>4]<<4);
    return x;
}
struct Chart {
    int type,t,u,v,d,e;
    int apply(int x) const {
        x=frob(x,t);
        return F[det(x,v)][d] | (F[det(u,x)][e]<<4);
    }
};
map<Support,vector<Chart>> images;
void make_charts() {
    for (int r=0; r<2; ++r) {
        auto p=expand(seeds[r]);
        assert(check_core(p)==fixed_sets[r]);
        int w=max_walsh(p);
        for (int x:fixed_sets[r]) p.push_back(x<<8);
        int w2=max_walsh(p);
        assert(w==(r?20:30) && w2==(r?16:32));
        printf("MODEL %c max_abs_nonprincipal_Walsh_60=%d at_64=%d\n",'A'+r,w,w2);
        for (int t=0; t<4; ++t) for (int i=0; i<12; ++i)
        for (int j=0; j<12; ++j) if (i!=j) for (int k=0; k<12; ++k) if (k!=i && k!=j) {
            int u=frob(seeds[r][i].first,t),v=frob(seeds[r][j].first,t);
            int w0=frob(seeds[r][k].first,t);
            int d=inv(det(u,v)),e=F[d][F[det(w0,v)][inv(det(u,w0))]];
            assert(d && e);
            Chart a{r,t,u,v,d,e};
            Support b;
            for (int l=0; l<12; ++l) b[l]=oid[a.apply(seeds[r][l].first)];
            assert(b[i]==0 && b[j]/3==1 && b[k]/3==2);
            sort(b.begin(),b.end());
            assert(adjacent_find(b.begin(),b.end())==b.end());
            images[b].push_back(a);
        }
    }
}

// Fit an invertible affine map on fixed labels and check the image on literal
// points, not just on unordered orbit IDs or on a Walsh spectrum.
bool matches(const Chart& a, const array<int,51>& target,
             const vector<int>& p, const array<int,4>& extra) {
    const Model& m=seeds[a.type];
    int b=m[0].second,c=target[oid[a.apply(m[0].first)]];
    array<int,16> lin;
    lin.fill(-1);
    lin[0]=0;
    for (auto [x,h]:m) {
        int y=h^b,z=target[oid[a.apply(x)]]^c;
        if (lin[y]>=0) {
            if (lin[y]!=z) return false;
        } else {
            auto old=lin;
            for (int v=0; v<16; ++v) if (old[v]>=0) lin[v^y]=old[v]^z;
        }
    }
    if (find(lin.begin(),lin.end(),-1)!=lin.end()) return false;
    if (set<int>(lin.begin(),lin.end()).size()!=16) return false;
    for (int i=0; i<16; ++i) for (int j=0; j<16; ++j)
        assert((lin[i]^lin[j])==lin[i^j]);
    vector<int> image;
    for (int x:expand(m)) image.push_back(a.apply(x&255) | ((c^lin[(x>>8)^b])<<8));
    sort(image.begin(),image.end());
    assert(image==p);
    array<int,4> e=fixed_sets[a.type];
    for (int& x:e) x=c^lin[x^b];
    sort(e.begin(),e.end());
    assert(e==extra);
    return true;
}

long long models[2], visits[13], inside;
void leaf() {
    Model m;
    Support s;
    array<int,51> target;
    target.fill(-1);
    for (int i=0; i<12; ++i) {
        s[i]=moving[i];
        m[i]={points[moving[i]][0],label[i]};
        target[moving[i]]=label[i];
    }
    sort(s.begin(),s.end());
    auto p=expand(m);
    sort(p.begin(),p.end());
    auto add=check_core(p);
    for (const Chart& a:images.at(s)) if (matches(a,target,p,add)) {
        ++models[a.type];
        return;
    }
    assert(false);
}

// Add (orbit x, fixed label y) to a prefix. The caller discards the whole
// tentative mask on any failure. Each bit is a full orbit of actual sums.
bool put(int depth,int x,int y,Mask& d) {
    if (d[0]&inner[x]) return false;
    d[0]|=inner[x];
    for (int i=0; i<depth; ++i) {
        U p=between[x][moving[i]];
        assert(p);
        U& bank=d[y^label[i]];
        if (p&bank) return false;
        bank|=p;
    }
    return true;
}
struct Candidate { int x,y; Mask occupied; };
using Pool=vector<Candidate>;

// Each candidate carries the whole sum mask after its prospective insertion.
void finish(int depth,const Pool& pool) {
    ++visits[depth];
    if (depth==12) { leaf(); return; }
    int need=12-depth;
    if (int(pool.size())<need) return;
    Pool rest;
    rest.reserve(pool.size());
    for (int i=0; i+need<=int(pool.size()); ++i) {
        const auto& q=pool[i];
        moving[depth]=q.x;
        label[depth]=q.y;
        rest.clear();
        for (int j=i+1; j<int(pool.size()); ++j) {
            const auto& r=pool[j];
            Mask d=q.occupied;
            if (put(depth+1,r.x,r.y,d)) rest.push_back({r.x,r.y,d});
        }
        finish(depth+1,rest);
    }
}
Pool candidates(int depth,const Mask& d,int labels) {
    Pool rest;
    for (int x=0; x<51; ++x) if (!(d[0]&inner[x])) for (int y=0; y<labels; ++y) {
        Mask u=d;
        if (put(depth,x,y,u)) rest.push_back({x,y,u});
    }
    return rest;
}

void complete_bank(const Mask& d) {
    // First allow all four other labels to be inside the chosen H.
    auto p=candidates(8,d,8);
    if (!p.empty()) {
        ++inside;
        finish(8,p);
    }
    // Otherwise mark one outside H, normalize its fixed label to 8,
    // and impose no restriction on the remaining three labels.
    for (int i=0; i<51; ++i) {
        Mask u=d;
        if (!put(8,i,8,u)) continue;
        moving[8]=i;
        label[8]=8;
        finish(9,candidates(9,u,16));
    }
}
long long banks;
void enumerate(const Mask& d,int depth) {
    if (depth==8) {
        ++banks;
        complete_bank(d);
        return;
    }
    // Normalize first three distinct rays to (1,0),(0,1),(1,1).
    // Normalize the phase of the first to 0, and test all others.
    int lo=depth<3 ? 3*depth : 0;
    int hi=depth==0 ? 1 : depth<3 ? lo+3 : 51;
    // Order only consecutive identical labels among positions 4 through 8.
    if (depth>3 && label[depth]==label[depth-1]) lo=moving[depth-1]+1;
    for (int i=lo; i<hi; ++i) {
        Mask u=d;
        if (!put(depth,i,label[depth],u)) continue;
        moving[depth]=i;
        enumerate(u,depth+1);
    }
}

extern "C" int run() {
    initialize();
    fixed8();
    make_patterns();
    make_charts();
    long long sum=0;
    for (const Label& t:patterns) {
        int n=0;
        for (int k=8; k>=1; --k) for (int y=0; y<8; ++y)
            if (t[y]==k) for (int j=0; j<k; ++j) label[n++]=y;
        assert(n==8);
        banks=inside=0;
        fill(visits,visits+13,0);
        enumerate({},0);
        sum+=banks;
        printf("pattern=");
        for (int x:t) printf("%d",x);
        printf(" banks=%lld inside_candidates=%lld visits_8_to_12=",banks,inside);
        for (int i=8; i<=12; ++i) printf("%s%lld",i==8?"":",",visits[i]);
        puts("");
        fflush(stdout);
    }
    assert(models[0]==2112 && models[1]==5376);
    printf("COMPLETE patterns=%zu banks=%lld leaves=%lld A=%lld B=%lld addable=4 jointly_Sidon=64\n",
           patterns.size(),sum,models[0]+models[1],models[0],models[1]);
    fflush(stdout);
    return 0;
}

int main() { return run(); }
