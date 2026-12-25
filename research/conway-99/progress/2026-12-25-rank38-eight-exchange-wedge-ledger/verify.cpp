#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cstdlib>
#include <cassert>
#include <utility>
using namespace std;
using V=array<int,6>;using LL=unsigned long long;
int dp(V a,V b){int t=0;for(int j=0;j<6;j++)t+=a[j]*b[j];return t%7;}
struct Mask{LL w[7]={};bool has(int i)const{return (w[i/64]>>(i%64))&1;}bool any()const{for(auto x:w)if(x)return true;return false;}int first()const{for(int j=0;j<7;j++)if(w[j])return 64*j+__builtin_ctzll(w[j]);return -1;}void add(int i){w[i/64]|=1ULL<<(i%64);}void del(int i){w[i/64]&=~(1ULL<<(i%64));}Mask operator&(const Mask&o)const{Mask r;for(int j=0;j<7;j++)r.w[j]=w[j]&o.w[j];return r;}void sub(const Mask&o){for(int j=0;j<7;j++)w[j]&=~o.w[j];}int count()const{int n=0;for(auto x:w)n+=__builtin_popcountll(x);return n;}};
vector<Mask> nbr,red;int sel[448];
int best=0, r;long long nodes=0;int goal=0;
void solve(Mask p,int n){++nodes;if(n>best){best=n;if(n>=goal){std::abort();}}if(!p.any())return;int v[448],c[448],end=0,color=0;Mask q=p;while(q.any()){Mask z=q;++color;while(z.any()){int i=z.first();v[end]=i;c[end++]=color;q.del(i);z.del(i);z.sub(nbr[i]);}}while(end){end--;if(n+c[end]<=best)return;int i=v[end];Mask q=p&nbr[i];for(int t=0;t<n;t++)if(red[i].has(sel[t]))q.sub(red[i]&red[sel[t]]);sel[n]=i;solve(q,n+1);p.del(i);}}
void chart(int radius,bool n9,bool n10,int upper){r=radius;best=0;nodes=0;goal=500; nbr.clear();red.clear();V a={1,1,0,0,0,0};vector<V> points;for(int i=0;i<117649;i++){int t=i;V v;for(int j=0;j<6;j++){v[j]=t%7;t/=7;}if(dp(v,v)==2)points.push_back(v);}
 V c;bool have=false;for(auto x:points)if(dp(a,x)==(r+2)%7 && x!=a && x!=V{6,6,0,0,0,0}){c=x;have=true;break;}assert(have);vector<V>b;for(auto x:points)if(dp(x,a)==3 && dp(x,c)==3)b.push_back(x);int m=b.size();cerr<<"r "<<r<<" vertices "<<m<<endl;assert(m<=448);nbr.resize(m);red.resize(m);for(int i=0;i<m;i++) for(int j=0;j<i;j++){int dot=dp(b[i],b[j]);bool ok=false;for(int s=9;s<=min(13,23-r);s++)if((!n9||(s!=9&&r+s!=23))&&(!n10||(s!=10&&r+s!=22))&&dot==(s+2)%7)ok=true;if(dot==4){red[i].add(j);red[j].add(i);}if(ok){nbr[i].add(j);nbr[j].add(i);}}
 // Witt extension: all nonradical nonzero vectors with same Gram of a,c,b form one orbit under stabilizer of ordered a,c. The exceptional dependent b has no neighbors here.
 int fix=max_element(nbr.begin(),nbr.end(),[](const Mask&A,const Mask&B){return A.count()<B.count();})-nbr.begin();cerr<<"fix degree "<<nbr[fix].count()<<endl;sel[0]=fix;solve(nbr[fix],1); assert(best==upper);cout<<"radius "<<r<<" no018 "<<n9<<" no020 "<<n10<<" maximum "<<best<<" nodes "<<nodes<<endl;
}

int main(){
#ifdef NDEBUG
#error assertions_required
#endif
 for(auto [r,v]:vector<pair<int,int>>{{9,24},{10,22},{11,12},{12,8},{13,5}}) chart(r,false,false,v);
 for(auto [r,v]:vector<pair<int,int>>{{10,9},{11,6},{12,4},{13,1}}) chart(r,true,false,v);
 cout<<"PASS exact colored fiber charts"<<endl;
}
