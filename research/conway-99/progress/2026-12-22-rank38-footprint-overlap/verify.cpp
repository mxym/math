#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>

using V=std::array<int,6>;
using Bits=std::array<uint64_t,40>;
int mod(int x) { x%=7; return x<0?x+7:x; }
// Hyperbolic planes twice, plus the anisotropic plane z^2-3w^2.
int dot(V a,V b) {
    return mod(4*(a[0]*b[1]+a[1]*b[0]+a[2]*b[3]+a[3]*b[2])
                +a[4]*b[4]-3*a[5]*b[5]);
}
bool square(int x) { return x==1 || x==2 || x==4; }
bool split(V a,V b) {
    int ab=dot(a,b); return square(mod(ab*ab-dot(a,a)*dot(b,b)));
}
struct Search {
    int words,best=0;
    uint64_t visits=0;
    std::vector<Bits> edges;
    bool nonempty(const Bits& s) const {
        for(int i=0;i<words;++i) if(s[i])return true;
        return false;
    }
    int pick(const Bits& s) const {
        for(int i=0;i<words;++i) if(s[i])return 64*i+__builtin_ctzll(s[i]);
        assert(false); return -1;
    }
    static void put(Bits& s,int a) {s[a/64]|=uint64_t(1)<<(a%64);}
    static void erase(Bits& s,int a) {s[a/64]&=~(uint64_t(1)<<(a%64));}
    // Partition into independent color classes. Before branching on the
    // reverse order, the color number bounds clique size of the prefix.
    void dfs(Bits candidates,int size) {
        ++visits;
        if(!nonempty(candidates)){best=std::max(best,size);return;}
        std::vector<std::pair<int,int>> order;
        Bits todo=candidates; int color=0;
        while(nonempty(todo)) {
            ++color;
            Bits avail=todo;
            while(nonempty(avail)) {
                int a=pick(avail);
                order.emplace_back(a,color);
                erase(avail,a);
                erase(todo,a);
                for(int i=0;i<words;++i)avail[i]&=~edges[a][i];
            }
        }
        for(auto i=order.rbegin();i!=order.rend();++i) {
            auto [a,c]=*i;
            if(size+c<=best)return;
            Bits next{};
            for(int j=0;j<words;++j)next[j]=candidates[j]&edges[a][j];
            dfs(next,size+1);
            erase(candidates,a);
        }
    }
    explicit Search(const std::vector<V>& W) {
        int n=W.size();
        words=(n+63)/64;assert(words<=40);
        // Stable degree ordering matches lexicographic input enumeration.
        std::vector<int> degree(n),idx(n);
        std::iota(idx.begin(),idx.end(),0);
        for(int i=0;i<n;++i) for(int j=0;j<n;++j) degree[i]+=split(W[i],W[j]);
        std::stable_sort(idx.begin(),idx.end(),[&](int a,int b){return degree[a]>degree[b];});
        edges.resize(n);
        Bits everything{};
        for(int i=0;i<n;++i) {
            put(everything,i);
            for(int j=0;j<n;++j)if(split(W[idx[i]],W[idx[j]]))put(edges[i],j);
        }
        dfs(everything,0);
    }
};
int main() {
    std::vector<V> universe;
    for(int k=1;k<117649;++k) {
        int j=k;
        V v{};
        for(int i=5;i>=0;--i){v[i]=j%7;j/=7;}
        int first=*std::find_if(v.begin(),v.end(),[](int a){return a!=0;});
        if(first<=3&&(dot(v,v)==1||dot(v,v)==3))universe.push_back(v);
    }
    assert(universe.size()==16856);
    // Norm-normalized projective representative, unique modulo sign.
    // For each pair the prescribed Gram matrix determines an isometry orbit
    // by Witt extension, allowing one representative of each sign class.
    for(auto [a,b,h,vertices,cap]:
        {std::tuple<int,int,int,int,int>{1,1,3,651,8},
         {3,3,2,651,8},{1,3,0,1904,10},{1,3,2,1904,10}}) {
        auto v=*std::find_if(universe.begin(),universe.end(),[&](V x){return dot(x,x)==a;});
        auto w=*std::find_if(universe.begin(),universe.end(),[&](V x){
            auto p=dot(v,x);return dot(x,x)==b&&(p==h||p==mod(-h));});
        assert(split(v,w));
        std::vector<V> points;
        for(auto x:universe)if((a!=b||dot(x,x)==a)&&split(v,x)&&split(w,x))points.push_back(x);
        assert(int(points.size())==vertices);
        Search s(points);
        std::cout<<a<<' '<<b<<' '<<h<<": "<<vertices<<" vertices, maximum "<<s.best
                 <<", "<<s.visits<<" nodes"<<std::endl;
        assert(s.best==cap);
    }
    // 20 directions, conflict-forest bound for all types and for one type.
    assert((66*(17200-20*400+8*(20-12))+799)/800*2==1530);
    assert((66*(17200-20*400+8*(20-10))+799)/800*2==1532);
}
