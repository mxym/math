// No 22 four-independent projective columns over F4 in dimension six.
// g++ -O3 -std=c++17 verify.cpp -o verify; ./verify
#ifdef NDEBUG
#error "Assertions are required"
#endif
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <vector>
using namespace std;

using U=uint64_t;
using Section=vector<int>;
int sc[4][4096], ray[4096], rep[1365];
const Section frame={1,4,16,64,85,256};

// Two low bits per coordinate. Field element 2 is w with w^2=w+1.
void init() {
    for (int x=0; x<4096; ++x) {
        sc[1][x]=x;
        sc[2][x]=((x&0x555)<<1)^((x&0xaaa)>>1)^(x&0xaaa);
        sc[3][x]=x^sc[2][x];
    }
    fill(ray,ray+4096,-1);
    int n=0;
    for (int x=1; x<4096; ++x) if (ray[x]<0) {
        rep[n]=x;
        for (int k=1; k<=3; ++k) {
            int y=sc[k][x];
            assert(y && ray[y]<0);
            ray[y]=n;
        }
        ++n;
    }
    assert(n==1365 && rep[340]==511 && rep[341]==1024);
    for (int x=0; x<1024; ++x) assert(ray[x+1024]==341+x);
}
int normal(int x) { assert(x>0 && x<4096); return rep[ray[x]]; }

int rank_of(const vector<int>& columns) {
    int a[6]={}, n=0;
    for (int x:columns) for (int j=5; j>=0; --j) {
        int b=(x>>(2*j))&3;
        if (!b) continue;
        if (a[j]) x^=sc[b][a[j]];
        else {
            a[j]=sc[b==1?1:5-b][x];
            assert(((a[j]>>(2*j))&3)==1);
            ++n;
            break;
        }
    }
    return n;
}

// Independent literal pair-sum test on the union of triples.
void actual(const vector<int>& columns) {
    vector<int> v;
    for (int x:columns) for (int k=1; k<=3; ++k) v.push_back(sc[k][x]);
    array<bool,4096> used{};
    for (int i=0; i<int(v.size()); ++i) for (int j=0; j<i; ++j) {
        int s=v[i]^v[j];
        assert(s && !used[s]);
        used[s]=true;
    }
}

void positive() {
    // Powers of X reduced by X^6 + w^2 X^5 + X^4 + w^2 X^2 + X + w^2.
    vector<int> h;
    int x=1;
    for (int i=0; i<21; ++i) {
        h.push_back(x);
        x=((x<<2)&4095)^sc[x>>10][3383];
    }
    assert(x==2 && rank_of(h)==6);
    actual(h);
    for (int i=0; i<21; ++i) for (int j=0; j<i; ++j)
    for (int k=0; k<j; ++k) for (int l=0; l<k; ++l)
        assert(rank_of({h[i],h[j],h[k],h[l]})==4);
    printf("LOWER [21,15,>=5] columns");
    for (int y:h) printf(" %d",y);
    puts("");
    for (int n:{22,23}) {
        vector<int> v;
        for (int i=0; i<n; ++i) {
            int a=i&3, b=(i>>2)&3;
            v.push_back(1|(a<<2)|(b<<4)|(sc[a][a]<<6)|(sc[b][b]<<8)|((i>>4)<<10));
        }
        assert(rank_of(v)==6);
        for (int i=0; i<n; ++i) for (int j=0; j<i; ++j) for (int k=0; k<j; ++k)
            assert(rank_of({v[i],v[j],v[k]})==3);
        assert((v[0]^v[1]^v[16]^v[17])==0);
        printf("LOWER [%d,%d,4] OK\n",n,n-6);
    }
}

// For a projective set, store its points and the other three rays on each secant.
// All labels must be distinct, equivalently all sets of at most four columns independent.
using Inside=bitset<341>;
bool add(const Section& h,int x,Inside& d) {
    if (d[ray[x]]) return false;
    d.set(ray[x]);
    for (int y:h) for (int k=1; k<=3; ++k) {
        int j=ray[x^sc[k][y]];
        if (d[j]) return false;
        d.set(j);
    }
    return true;
}
struct Map {
    array<int,10> image;
    int apply(int x) const {
        int y=0;
        for (; x; x&=x-1) y^=image[__builtin_ctz(x)];
        return y;
    }
};
struct Atlas {
    Section h;
    vector<Map> stabilizers;
    int marked;
};
vector<Atlas> atlas;
map<Section,int> owner;
int marked_count[13]={};

// From a seed, explicitly produce images with a distinguished circuit of five
// and a distinguished sixth point. Do not discard a chart by numerical invariants.
void create(const Section& h) {
    const int id=atlas.size(), n=h.size(), initial=owner.size();
    atlas.push_back({h,{},0});
    actual(h);
    for (int S=0; S<(1<<n); ++S) if (__builtin_popcount(S)==5) {
        int a[5],r=0;
        for (int i=0; i<n; ++i) if (S>>i&1) a[r++]=h[i];
        int coeff=0;
        for (int c=1; c<256; ++c) {
            int v=0;
            for (int j=0; j<4; ++j) v^=sc[(c>>(2*j))&3][a[j]];
            if (v==a[4]) { assert(!coeff); coeff=c; }
        }
        if (!coeff) continue;
        int basis[5];
        for (int i=0; i<4; ++i) {
            int c=(coeff>>(2*i))&3;
            assert(c);
            basis[i]=sc[c][a[i]];
        }
        for (int X=0; X<n; ++X) if (!(S>>X&1)) {
            basis[4]=h[X];
            int inverse[1024];
            fill(inverse,inverse+1024,-1);
            for (int x=0; x<1024; ++x) {
                int v=0;
                for (int i=0; i<5; ++i) v^=sc[(x>>(2*i))&3][basis[i]];
                assert(inverse[v]<0);
                inverse[v]=x;
            }
            array<int,5> perm={1,4,16,64,85};
            do {
                for (int conj=0; conj<2; ++conj) for (int c=1; c<=3; ++c) {
                    auto change=[&](int x) {
                        int y=inverse[x], v=sc[c][y&768];
                        for (int j=0; j<4; ++j) v^=sc[(y>>(2*j))&3][perm[j]];
                        if (conj) v^=(v&0xaaa)>>1;
                        return v;
                    };
                    Section w;
                    for (int x:h) w.push_back(normal(change(x)));
                    sort(w.begin(),w.end());
                    assert(equal(frame.begin(),frame.end(),w.begin()));
                    assert(adjacent_find(w.begin(),w.end())==w.end());
                    auto it=owner.emplace(w,id);
                    assert(it.first->second==id);
                    if (w!=h) continue;
                    Map g;
                    for (int j=0; j<10; ++j) g.image[j]=change(1<<j);
                    bitset<1024> tested;
                    for (int x=0; x<1024; ++x) {
                        int y=g.apply(x);
                        assert(y==change(x) && !tested[y]);
                        tested.set(y);
                        assert(g.apply(sc[2][x])==sc[conj?3:2][y]);
                    }
                    atlas.back().stabilizers.push_back(g);
                }
            } while (next_permutation(perm.begin(),perm.end()));
        }
    }
    assert(owner.count(h) && !atlas.back().stabilizers.empty());
    atlas.back().marked=int(owner.size())-initial;
}

void sections(Section& h,const Inside& d) {
    if (h.size()>=9) {
        assert(h.size()<12);
        ++marked_count[h.size()];
        if (!owner.count(h)) create(h);
    }
    for (int x=h.back()+1; x<512; ++x) {
        Inside z=d;
        if (!add(h,x,z)) continue;
        h.push_back(x);
        sections(h,z);
        h.pop_back();
    }
}

void make_atlas() {
    Inside d;
    Section h;
    for (int x:frame) {
        assert(add(h,x,d));
        h.push_back(x);
    }
    sections(h,d);
    int total=0;
    for (int i=9; i<=11; ++i) {
        printf("SECTIONS m=%d marked=%d\n",i,marked_count[i]);
        total+=marked_count[i];
    }
    assert(total==int(owner.size()) && atlas.size()==9);
    for (int i=0; i<int(atlas.size()); ++i) {
        const auto& g=atlas[i];
        printf("CHART %d images=%d sym=%zu reps",i,g.marked,g.stabilizers.size());
        for (int v:g.h) printf(" %d",v);
        puts("");
    }
    fflush(stdout);
}

// Atlas charts are now fixed. For each one rank the 341 possible directions
// by actual symmetry classes of pair differences, throwing away covered ones.
int rank_dir[341], floor_rank;
vector<vector<int>> direction_classes(const Atlas& chart,const Inside& d) {
    vector<vector<int>> groups;
    fill(rank_dir,rank_dir+341,-1);
    for (int i=0; i<341; ++i) if (!d[i]) {
        set<int> images;
        for (const auto& a:chart.stabilizers) images.insert(ray[a.apply(rep[i])]);
        assert(images.count(i));
        groups.emplace_back(images.begin(),images.end());
    }
    sort(groups.begin(),groups.end());
    groups.erase(unique(groups.begin(),groups.end()),groups.end());
    sort(groups.begin(),groups.end(),[](const auto& x,const auto& y) {
        return x.size()!=y.size() ? x.size()>y.size() : x<y;
    });
    for (int i=0; i<int(groups.size()); ++i) for (int j:groups[i]) {
        assert(rank_dir[j]<0 && !d[j]);
        rank_dir[j]=i;
    }
    for (int i=0; i<341; ++i) if (!d[i]) {
        int rank=rank_dir[i];
        assert(rank>=0);
        bool seen=false;
        for (const auto& a:chart.stabilizers) {
            int j=ray[a.apply(rep[i])];
            assert(rank_dir[j]==rank);
            if (j==groups[rank].front()) seen=true;
        }
        assert(seen);
    }
    return groups;
}

// Each bit represents one of 1,365 projective points: a chosen ray or one
// of the three further rays on a secant between two chosen ones.
struct Mask {
    U a[22]={};
    bool has(int i) const { return a[i>>6]>>(i&63)&1; }
    bool put(int i) {
        U& w=a[i>>6];
        U bit=U(1)<<(i&63);
        if (w&bit) return false;
        w|=bit;
        return true;
    }
    void join(const Mask& other) {
        for (int i=0; i<22; ++i) a[i]|=other.a[i];
    }
    bool overlap(const Mask& other) const {
        for (int i=0; i<22; ++i) if (a[i]&other.a[i]) return true;
        return false;
    }
};
struct Item { int x; Mask extra; };
using Pool=vector<Item>;

Item start(const Section& h,int x) {
    Item t{x,{}};
    assert(t.extra.put(341+x));
    for (int y:h) for (int k=1; k<=3; ++k)
        assert(t.extra.put(341+(x^sc[k][y])));
    return t;
}
bool extend(Item& r,const Item& q,const Mask& used) {
    int delta=r.x^q.x;
    int col=ray[delta];
    if (rank_dir[col]<floor_rank || r.extra.overlap(q.extra)) return false;
    int a=r.x^sc[2][delta], b=q.x^sc[2][delta];
    for (int j:{col,341+a,341+b})
        if (used.has(j) || q.extra.has(j) || !r.extra.put(j)) return false;
    return true;
}
long long visits[24];
int target;
int outside[24];
void search(const Pool& v,const Mask& used,int depth) {
    ++visits[depth];
    if (depth==target) {
        fprintf(stderr,"Unexpected completion:");
        for (int i=0; i<target; ++i) fprintf(stderr," %d",outside[i]);
        abort();
    }
    int need=target-depth;
    if (int(v.size())<need) return;
    Pool next;
    next.reserve(v.size());
    for (int i=0; i+need<=int(v.size()); ++i) {
        const auto& q=v[i];
        Mask w=used;
        w.join(q.extra);
        outside[depth]=q.x;
        next.clear();
        for (int j=i+1; j<int(v.size()); ++j) {
            Item t=v[j];
            if (extend(t,q,used)) next.push_back(t);
        }
        search(next,w,depth+1);
    }
}
void complete(int id) {
    const Atlas& chart=atlas[id];
    const Section& H=chart.h;
    int m=H.size();
    target=22-m;
    Inside d;
    Section prefix;
    for (int x:H) {
        assert(add(prefix,x,d));
        prefix.push_back(x);
    }
    assert(int(d.count())==m+3*m*(m-1)/2);
    auto groups=direction_classes(chart,d);
    Mask inside;
    for (int i=0; i<341; ++i) if (d[i]) inside.put(i);
    Item zero=start(H,0);
    Mask used=inside;
    used.join(zero.extra);
    floor_rank=0;
    Pool v;
    for (int x=1; x<1024; ++x) if (!d[ray[x]]) {
        Item t=start(H,x);
        assert(extend(t,zero,inside));
        v.push_back(t);
    }
    assert(v.size()==3*(341-d.count()));
    fill(visits,visits+24,0);
    for (floor_rank=0; floor_rank<int(groups.size()); ++floor_rank) {
        int pivot=rep[groups[floor_rank].front()];
        auto it=find_if(v.begin(),v.end(),[&](const Item& q){return q.x==pivot;});
        assert(it!=v.end());
        Mask w=used;
        w.join(it->extra);
        outside[0]=0;
        outside[1]=pivot;
        Pool rest;
        for (auto t:v)
            if (t.x!=pivot && rank_dir[ray[t.x]]>=floor_rank && extend(t,*it,used))
                rest.push_back(t);
        search(rest,w,2);
    }
    printf("DONE chart=%d m=%d target=%d pivots=%zu visits_from_2",id,m,target,groups.size());
    for (int i=2; i<=target; ++i) printf(" %lld",visits[i]);
    puts("");
    fflush(stdout);
}
extern "C" int run(int selected) {
    init();
    positive();
    make_atlas();
    assert(-1<=selected && selected<9);
    if (selected>=0) complete(selected);
    else {
        for (int k:{3,1,2,4,6,8,7,5,0}) complete(k);
        puts("COMPLETE charts=9 length=22 hits=0");
    }
    fflush(stdout);
    return 0;
}
int main(int argc,char** argv) {
    assert(argc==1 || argc==2);
    return run(argc==1?-1:atoi(argv[1]));
}
