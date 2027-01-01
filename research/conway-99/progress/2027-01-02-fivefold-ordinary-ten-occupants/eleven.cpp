// Rank 38: can six more ordinary axes accompany the five on a square?
// Zhang, Yongxian. C++17. No solver or external table.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
struct Row {
    array<int,5> dot{};
    int sum=0, z=0, tips=0;
};
int inner(const Row& a,const Row& b) {
    int s = 4*a.sum*b.sum + a.z*b.z;
    for(int i=0;i<5;++i) s+=3*a.dot[i]*b.dot[i];
    return s%7;
}
vector<Row> rows;
int table[1480][1480];
map<pair<int,int>,int> tally;
array<int,6> pick;
void finish() {
    int loss[11]={}, total=0;
    auto charge = [&](int i,int j,int w) {
        if(w==4) return;
        assert(0<=w && w<=2);
        total+=2-w; loss[i]+=2-w; loss[j]+=2-w;
    };
    for(int i=0;i<6;++i) {
        for(int j=0;j<5;++j) charge(5+i,j,rows[pick[i]].dot[j]);
        for(int j=0;j<i;++j) charge(5+i,5+j,table[pick[i]][pick[j]]);
    }
    ++tally[{total,*max_element(loss,loss+11)}];
}
void choose(int depth, const vector<int>& available) {
    if(depth==6) { finish(); return; }
    int n=available.size();
    for(int i=0;i+6-depth<=n;++i) {
        int a=available[i]; pick[depth]=a;
        vector<int> next;
        for(int j=i+1;j<n;++j)
            if(table[a][available[j]]>=0) next.push_back(available[j]);
        choose(depth+1,next);
    }
}
int main() {
    // 0,1,2 specify exact disjoint-label products. 3,4 select either wing.
    for(int code=0;code<3125;++code) {
        Row r;
        int v=code, hits=0;
        for(int i=0;i<5;++i,v/=5) {
            int a=v%5;
            if(a>=3) { ++hits; r.tips|=1<<(2*i+a-3); a=4; }
            r.sum+=a; r.dot[i]=a;
        }
        if(hits==2) r.tips|=1<<10;
        else if(hits!=3) continue;
        for(r.z=0;r.z<7;++r.z) if(inner(r,r)==2) rows.push_back(r);
    }
    assert(rows.size()==1480);
    for(int i=0;i<1480;++i) for(int j=0;j<1480;++j) {
        int n=__builtin_popcount(unsigned(rows[i].tips & rows[j].tips));
        int w=inner(rows[i],rows[j]);
        table[i][j]=((n==0 && w<=2)||(n==1 && w==4))?w:-1;
    }
    for(int i=0;i<1480;++i) {
        auto& r=rows[i];
        if(r.z>3 || (r.tips & 682) || !is_sorted(r.dot.begin(),r.dot.end())) continue;
        vector<int> next;
        for(int j=0;j<1480;++j) if(table[i][j]>=0) next.push_back(j);
        pick[0]=i;
        choose(1,next);
    }
    int total=0, large=0, possible=0;
    for(auto &kv:tally) {
        auto [lost,peak]=kv.first;
        total+=kv.second;
        if(lost>=16) {
            large+=kv.second;
            if(peak<=8) possible+=kv.second;
            cout<<lost<<" "<<peak<<" "<<kv.second<<"\n";
        }
    }
    cout<<"total "<<total<<" large "<<large<<" possible "<<possible<<"\n";
    return possible!=0;
}

