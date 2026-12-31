// The full-label graph on the twelve active tips. Use C++17 with assertions.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
constexpr int n=12, all=(1<<n)-1;
int pc(int b){return __builtin_popcount(unsigned(b));}
int first(int b){assert(b);return __builtin_ctz(unsigned(b));}
int bit(int i){return 1<<i;}
struct Type { int d,r,u,two,four,five; int centers()const{return r-u;} };
struct Counts {long long profiles=0,eligible=0,low_stars=0,graphs=0,open=0;};
struct Search {
    array<Type,n> a;
    array<int,n> N{},forced{},lower{},upper{};
    Counts& c;
    int low=0;
    const vector<int>& sets;
    // There is at most one exceptional edge, and its two ends have been marked.
    int demand(int i,int j)const {
        if(a[i].two&&a[j].two)return 2;
        if(a[i].five&&a[j].five)return 5;
        return 3; // lower bound only; may be a four
    }
    bool room(int i,int j,int v)const {
        return a[i].d>v && a[j].d>v && a[i].d+a[j].d>=3*v+2
               && a[i].centers()+a[j].centers()>=v;
    }
    void finish(){
        ++c.graphs;
        for(int i=0;i<n;i++){
            int twice=0;
            for(int h=N[i];h;h&=h-1)twice+=pc(N[first(h)]&N[i]);
            assert(pc(N[i])==a[i].d && twice%2==0);
            int e=twice/2;
            if(e<2*a[i].r-a[i].u ||
               a[i].d*(a[i].d-1)/2-e<a[i].centers())return;
        }
        ++c.open;
    }
    // Decide all higher-index neighbors, never changing an earlier row.
    void fill(int i){
        if(i==n){finish();return;}
        int available=all^((1<<(i+1))-1),need=forced[i]&available;
        int left=a[i].d-pc(N[i]);
        if(left<0)return;
        for(int h=available;h;h&=h-1){
            int j=first(h),rest=a[j].d-pc(N[j]);
            if(rest<0)return;
            if(rest==0 || !room(i,j,demand(i,j)))available^=bit(j);
            if(rest>=n-1-i)need|=bit(j);
        }
        if((need&available)!=need || left<pc(need) || pc(available)<left)return;
        int free=available^need;
        for(int h=free;;h=(h-1)&free){
            int next=need|h;
            if(pc(next)==left){
                bool ok=true;
                for(int L=N[i];L;L&=L-1){
                    int j=first(L),v=demand(i,j),common=pc(N[j]&(N[i]|next));
                    if(common<v || common>a[i].d+a[j].d-2-2*v){ok=false;break;}
                }
                if(ok){
                    for(int L=next;L;L&=L-1)N[first(L)]|=bit(i);
                    N[i]|=next;fill(i+1);N[i]^=next;
                    for(int L=next;L;L&=L-1)N[first(L)]^=bit(i);
                }
            }
            if(!h)break;
        }
    }
    // The degree-four rows are identical types. Order their neighborhoods as masks.
    void low_rows(int i,int previous){
        if(i==low){
            for(int j=low;j<n;j++)
                if(pc(N[j])<lower[j] || pc(N[j])>upper[j] || pc(N[j]|forced[j])>a[j].d)return;
            ++c.low_stars;fill(low);return;
        }
        int available=0,need=0;
        for(int j=low;j<n;j++){
            int b=pc(N[j]);
            if(b+low-i-1<lower[j])need|=bit(j);
            if(b<upper[j])available|=bit(j);
        }
        if((available&need)!=need || pc(need)>4)return;
        for(int g:sets)if(g>=previous && (available&g)==g && (need&g)==need){
            auto save=forced;
            bool ok=true;
            for(int h=g;h;h&=h-1){
                int j=first(h);
                forced[j]|=g^bit(j);N[j]|=bit(i);
                if(pc(N[j]|forced[j])>a[j].d)ok=false;
            }
            N[i]=g;if(ok)low_rows(i+1,g);N[i]=0;
            for(int h=g;h;h&=h-1)N[first(h)]^=bit(i);
            forced=save;
        }
    }
    void run(){
        ++c.profiles;
        while(low<n&&a[low].d==4){
            assert(a[low].r==6&&a[low].u==6&&a[low].two+a[low].four+a[low].five==0);
            ++low;
        }
        for(int i=0;i<n;i++){
            int possible=0,fours=0;
            for(int j=0;j<n;j++)if(i!=j){
                int v=demand(i,j);
                if(v!=3){
                    if(!room(i,j,v))return;
                    forced[i]|=bit(j);
                }
                possible+=room(i,j,v);
                if(a[j].four && v==3 && room(i,j,4))++fours;
            }
            if(fours<a[i].four || possible<a[i].d)return;
        }
        ++c.eligible;
        for(int j=low;j<n;j++){
            int d=a[j].d,m=a[j].centers();
            lower[j]=max(0,d-(11-low));
            int cap=min({d-3,d-a[j].four-a[j].two-a[j].five,low,2*m/3});
            if(d<7)cap=0;
            while(cap>0 && 3*cap-cap*(cap-1)/2>m)--cap;
            upper[j]=cap;
            if(cap<lower[j])return;
        }
        low_rows(0,0);
    }
    Search(Counts& counter,const vector<int>& four):c(counter),sets(four){}
};
int main(){
    vector<int>sets;
    for(int b=0;b<=all;b++)if(pc(b)==4)sets.push_back(b);
    int size;
    for(int run=0;run<3;run++){
        Counts c;
        assert(cin>>size);
        for(int k=0;k<size;k++){
            Search s(c,sets);
            for(auto& t:s.a)assert(cin>>t.d>>t.r>>t.u>>t.two>>t.four>>t.five);
            s.run();
        }
        cout<<c.profiles<<" "<<c.eligible<<" "<<c.low_stars<<" "<<c.graphs<<" "<<c.open<<endl;
        assert(c.open==0);
    }
    string token;assert(!(cin>>token));
}
