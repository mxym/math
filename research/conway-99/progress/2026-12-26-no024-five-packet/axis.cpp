#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using V=array<int,8>;
int main(){
    const V R{53,77,83,106,154,166,169,212};V C{};
    for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(R[i]>>j&1)C[j]|=1<<i;
    struct Labels{array<int,6> h{},x{};};
    vector<Labels> masks;
    V v{0,0,1,1,2,3,4,5};
    do {
        Labels a;int t=0;
        for(int c=0;c<4;c++)for(int d=c+1;d<4;d++,t++)
            for(int i=0;i<8;i++){
                int z=v[i],k=z%4;bool ex=(k==c||k==d);
                if(ex==(z>=4))a.h[t]|=1<<i;
            }
        for(int i=0;i<8;i++)a.x[v[i]]|=1<<i;masks.push_back(a);
    }while(next_permutation(v.begin(),v.end()));
    assert(masks.size()==10080);
    bool OK[256][256]{};
    for(int a=0;a<256;a++)if(__builtin_popcount((unsigned)a)==4)
    for(int b=0;b<256;b++)if(__builtin_popcount((unsigned)b)==4){
        int e=0,d=0;
        for(int i=0;i<8;i++){
            if(a>>i&1){int s=__builtin_popcount((unsigned)(R[i]&b));e+=s;d=max(d,s);}
            if(b>>i&1)d=max(d,__builtin_popcount((unsigned)(C[i]&a)));
        }OK[a][b]=e>=11&&e<=12&&d<=3;
    }
    uint64_t tried=0,kept=0;
    for(const auto&x:masks)for(const auto&y:masks){
        tried++;bool good=true;for(int t=0;t<6;t++)if(!OK[x.h[t]][y.h[t]]){good=false;break;}
        if(!good)continue;kept++;
        for(int n:x.x)cout<<n<<" ";cout<<"/ ";for(int n:y.x)cout<<n<<" ";cout<<"\n";
    }
    assert(tried==101606400&&kept==16);
    cerr<<"PASS "<<tried<<" complete shore assignments; "<<kept<<" tight on all six halves\n";
}
