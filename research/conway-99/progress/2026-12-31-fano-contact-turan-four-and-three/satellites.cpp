// C++17, GCC or Clang with unsigned 128-bit integers.
// Explore only the possible extra vertices with three hits on a fixed 4-clique.
#include <cassert>
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Use assertions
#endif
using Bits=__uint128_t;
using namespace std;
struct Site { int slot,d,x,y; };
int inner(Site a,Site b){
    auto [i,d,x,y]=a;
    auto [j,e,p,q]=b;
    int pq=32+4*d+4*e+(i==j)*(d-4)*(e-4);
    return (5*pq+3*(12+d)*(12+e)+x*p+y*q)%7;
}
int pop(Bits v){return __builtin_popcountll(v)+__builtin_popcountll(v>>64);}
int first(Bits v){
    assert(v);
    return uint64_t(v) ? __builtin_ctzll(v) : 64+__builtin_ctzll(v>>64);
}
Bits allow[100],edge[100];
uint64_t visited[101];
int most[101];
void visit(int t,Bits rest,Bits chosen,int edges){
    ++visited[t];most[t]=max(most[t],edges);
    assert(t<=20 && (t<3 || edges<=3*t-6));
    while(rest){
        int i=first(rest);Bits bit=Bits(1)<<i;
        rest^=bit;
        visit(t+1,rest&allow[i],chosen|bit,edges+pop(edge[i]&chosen));
    }
}
int main(){
    vector<Site> V;
    for(int i=0;i<4;i++) for(int d:{-2,-1,1,2})
    for(int x=0;x<7;x++)for(int y=0;y<7;y++){
        Site z={i,d,x,y}; if(!inner(z,z))V.push_back(z);
    }
    assert(V.size()==100);
    for(int i=0;i<100;i++)for(int j=0;j<100;j++){
        int a=inner(V[i],V[j]);
        if(a==0||a==3||(a==4 && V[i].slot==V[j].slot))continue;
        allow[i]|=Bits(1)<<j;
        if(a==4)edge[i]|=Bits(1)<<j;
    }
    visit(0,(Bits(1)<<100)-1,0,0);
    constexpr uint64_t expected[]={1,100,3318,48788,359969,1451200,3510064,5737656,7056424,6935104,5631520,3886688,2312024,1175872,500496,173984,48136,10240,1584,160,8};
    uint64_t total=0;
    for(int i=0;i<=20;i++){
        assert(visited[i]==expected[i]);total+=visited[i];
        cout<<i<<" "<<visited[i]<<" "<<most[i]<<"\n";
    }
    cout<<"PASS: "<<total<<" compatible subsets, maximum size 20; edges <= 3t-6 for t>=3\n";
}
