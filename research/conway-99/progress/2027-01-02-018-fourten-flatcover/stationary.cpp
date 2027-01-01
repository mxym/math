#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;using U=uint64_t;using Z=int64_t;int pc(U m){return __builtin_popcountll(m);}U bit(int x){return U(1)<<x;}int ct(U x){return __builtin_ctzll(x);}
struct Proof{vector<pair<Z,Z>> p;vector<pair<U,Proof>> dead;};
Proof read(){int n,m;cin>>n>>m;assert(cin&&n>0&&m>=0);Proof q;for(int i=0;i<n;i++){Z a,b;cin>>a>>b;assert(b&&abs(b)<100000000LL);q.p.push_back({a,b});}for(int i=0;i<m;i++){U v;cin>>v;q.dead.push_back({v,read()});}return q;}
long long roots=0,nodes=0,columns=0,terms=0;U PP,MM,YY,ZZ;
int need(const vector<U>&B,U m){if(!m)return 99-B.size();int i=ct(m);m^=bit(i);if(!m)return 14-pc(B[i]);int j=ct(m);assert(m==bit(j));return 2-int(B[i]>>j&1)-pc(B[i]&B[j]);}
void eval(const vector<U>&B,const vector<U>&pre,const Proof &f){int n=B.size();assert(n>=26&&n<63);U all=bit(n)-1,high=0;int tri=0;U clash[64]={};
for(int i=0;i<n;i++){assert(!(B[i]>>i&1)&&!(B[i]&~all)&&need(B,bit(i))>=0);if(!((PP|MM)>>i&1)&&pc(B[i]&PP)==2)high|=bit(i);if(!((YY|ZZ)>>i&1)&&pc(B[i]&YY)==3)tri++;for(int j=0;j<i;j++){assert((B[i]>>j&1)==(B[j]>>i&1));int r=need(B,bit(i)|bit(j));assert(r>=0);if(!r){clash[i]|=bit(j);clash[j]|=bit(i);}}}assert(tri<=1);
vector<U>vs;
for(U v:pre){int s=pc(v&PP),b=pc(v&YY);if(s!=pc(v&MM)||s>2||b!=pc(v&ZZ)||b>3||(s==2&&(v&high))||(b==3&&tri))continue;bool ok=true;for(int i=0;i<n;i++)if(pc(v&B[i])+int(v>>i&1)>2||((v>>i&1)&&(v&clash[i]))){ok=false;break;}if(ok)vs.push_back(v);}
for(auto& z:f.dead){U v=z.first;auto it=find(vs.begin(),vs.end(),v);assert(it!=vs.end());vector<U>C=B;for(int i=0;i<n;i++)if(v>>i&1)C[i]|=bit(n);C.push_back(v);vector<U>ex;ex.reserve(2*vs.size());for(U a:vs){ex.push_back(a);ex.push_back(a|bit(n));}eval(C,ex,z.second);vs.erase(it);}
Z target=0;for(auto [m,c]:f.p){if(m==-1){assert(c>0);target+=(1-tri)*c;}else{assert(m>=0&&!(U(m)&~all));if(pc(m)==3){assert(c>0);target+=c;}else{assert(pc(m)<=2);target+=c*need(B,m);}}}assert(target<0);for(U v:vs){Z value=0;for(auto [m,c]:f.p)if(m==-1?pc(v&YY)==3:(v&U(m))==U(m))value+=c;assert(value>=0);}terms+=f.p.size();nodes++;columns+=vs.size();}
int main(){int N;cin>>N;assert(N>0);for(int i=0;i<N;i++){U h;int k;cin>>h>>k;assert(k>0);vector<U>pre;for(int j=0;j<k;j++){U v;cin>>v;assert(v<(1<<18));for(int t=0;t<256;t++)pre.push_back(v|(U(t)<<18));}vector<U>B(26);for(U&a:B)cin>>a;PP=(h&511)|(15ULL<<18);MM=(h&(511<<9))|(15ULL<<22);YY=(511^(h&511))|(15ULL<<22);ZZ=((511<<9)^(h&(511<<9)))|(15ULL<<18);auto f=read();eval(B,pre,f);roots++;}assert(cin);cout<<"EXACT "<<roots<<" "<<nodes<<" "<<terms<<" "<<columns<<"\n";}
