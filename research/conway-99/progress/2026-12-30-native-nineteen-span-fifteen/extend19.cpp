#include <bits/stdc++.h>
using namespace std;constexpr int K=4,Q=16;
using B=array<unsigned char,Q>;using C=array<unsigned char,2*Q>;
struct Info{int id;vector<short> trans;};struct Hash{size_t operator()(const B &b)const{size_t h=0;for(auto x:b)h=h*37+x;return h;}};
vector<B>src,gl;unordered_map<B,Info,Hash>names;set<C>seen;long long count0,count1,eligible;
void glrec(B b,int s){assert(s==1||s==2||s==4||s==8||s==16);if(s>=Q){gl.push_back(b);return;}if(2*s>Q)abort();int used=0;for(int i=0;i<s;i++)used|=1<<b[i];for(int j=1;j<Q;j++)if(!(used>>j&1)){for(int i=0;i<s;i++)b.at(i+s)=b[i]^j;glrec(b,s*2);}}
void extensions(int cl,B &a,int ix){auto&src0=src[ix];if(cl<Q){for(int j=0;j<=src0[cl];j++){a[cl]=j;extensions(cl+1,a,ix);}return;}
 for(int s=1;s<Q;s++){for(int j=0;j<Q;j++){int x=__builtin_parity(j&s)?src0[j]-a[j]:a[j];if(x==a[j])continue;if(x<a[j])return;break;}}count0++;
 C raw{};for(int j=0;j<Q;j++){raw[j]=src0[j]-a[j];raw[j+Q]=a[j];}raw[Q]++;
 int low=INT_MAX;vector<pair<int,Info*>> sh;vector<int> ids;
 for(int p=1;p<Q*2;p++)if(raw[p]){int bit=p&-p;B q{};for(int x=0;x<2*Q;x++){int y=(x&bit)?x^p:x;int v=(y&(bit-1))|((y>>1)&~(bit-1));q[v]+=raw[x];}q[0]--;auto it=names.find(q);if(it==names.end())return;low=min(low,it->second.id);sh.emplace_back(p,&it->second);ids.push_back(it->second.id);}
 count1++;if(low!=ix)return;eligible++;C best;best.fill(255);
 for(auto [p,it]:sh)if(it->id==ix){int bit=p&-p;
 for(auto t:it->trans){B &perm=gl[t],lo{},hi{};
 for(int i=0;i<Q;i++){int v=perm[i],y=(v&(bit-1))|((v&~(bit-1))<<1);lo[i]=raw[y];hi[i]=raw[y^p];}
 for(int s=0;s<Q;s++){C x;bool worse=false;for(int i=0;i<Q;i++){bool rev=__builtin_parity(i&s);x[i]=rev?hi[i]:lo[i];x[i+Q]=rev?lo[i]:hi[i];}if(x<best)best=x;}
 }}
 if(seen.insert(best).second){sort(ids.begin(),ids.end());ids.erase(unique(ids.begin(),ids.end()),ids.end());for(int t:best)cout<<char('a'+t);for(int i:ids){cout<<' ';for(int t:src[i])cout<<char('a'+t);}cout<<'\n';}}
int main(int ac,char**av){assert(ac==2);B b{};glrec(b,1);assert(gl.size()==20160);ifstream f(av[1]);string x;
 while(getline(f,x)){if(!x.size())continue;B b{};for(int j=0;j<Q;j++)b[j]=x[j]-'a';src.push_back(b);}
 sort(src.begin(),src.end());
 for(int ix=0;ix<src.size();ix++){auto &b=src[ix];for(int j=0;j<gl.size();j++){B x{};for(int k=0;k<Q;k++)x[gl[j][k]]=b[k];auto it=names.emplace(x,Info{ix,{}}).first;assert(it->second.id==ix);it->second.trans.push_back(j);}}
 cerr<<"patterns "<<src.size()<<" labeled "<<names.size()<<'\n';for(int i=0;i<src.size();i++){B a{};extensions(0,a,i);}cerr<<"raw "<<count0<<" allshort "<<count1<<" qualified "<<eligible<<" classes "<<seen.size()<<'\n';}

