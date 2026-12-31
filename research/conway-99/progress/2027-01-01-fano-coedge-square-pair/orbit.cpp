#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;using U=uint64_t;using V=vector<U>;
int ct(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}
struct Can{
 V m; int n; string best; vector<int>tb;
 void rec(V part){
 while(true){V np;bool changed=false;
 for(U c:part){if(!(c&(c-1))){np.push_back(c);continue;}
 map<string,U>groups;for(U x=c;x;x&=x-1){int v=low(x);string key;for(auto mask:part)key+=char(ct(m[v]&mask));groups[key]|=U(1)<<v;}for(auto & kv:groups)np.push_back(kv.second);if(groups.size()>1)changed=true;}part=move(np);if(!changed)break;}
 int bz=-1;for(int i=0;i<int(part.size());i++)if(ct(part[i])>1&&(bz<0||ct(part[i])<ct(part[bz])))bz=i;
 if(bz>=0){U c=part[bz];for(U t=c;t;t&=t-1){U u=t&-t;V z=part;z[bz]=u;z.insert(z.begin()+bz+1,c^u);rec(move(z));}return;}
 string code;for(auto c:part)code+=char(tb[low(c)]);int pad=0,val=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++){val=val*2+!!(m[low(part[i])]&part[j]);if(++pad==7){code+=char(val);pad=val=0;}}if(pad)code+=char(val);if(best.empty()||code<best)best=move(code);
 }
 string get(V x,vector<int>const&T,int j){m=move(x);n=m.size();best.clear();tb.resize(n);
 for(int perm=0;perm<2;perm++)for(int flip=0;flip<2;flip++){map<int,U>g;int pi[3]={0,1,2};if(perm&&j==1)swap(pi[0],pi[1]);if(perm&&j==2)swap(pi[1],pi[2]);for(int i=0;i<n;i++){
 int t=0;for(int h=0;h<3;h++){int k=T[i]>>(2*pi[h])&3;if(flip&&k<2)k^=1;t|=k<<(2*h);}g[t]|=U(1)<<i;tb[i]=t;}V p;for(auto &kv:g)p.push_back(kv.second);rec(move(p));}return best;}
};
int main(int ac,char**av){int j=atoi(av[1]);ifstream h("host"+to_string(j)+".dat"),m("complete"+to_string(j)+".rows");vector<vector<int>>tt;string st;int end=ac>2?atoi(av[2]):100000000;while(getline(h,st)){istringstream r(st);int rid,n;r>>rid>>n;getline(h,st);istringstream sr(st);vector<int>a(n);for(auto&x:a)sr>>x;tt.push_back(a);for(int i=0;i<n-23;i++)getline(h,st);}
 unordered_set<string>seen;int i=0,ns=0,un=0;Can can;while(getline(m,st)){if(st.empty())continue;if(st[0]=='S'){ns++;istringstream r(st.substr(2));int a,b,s;r>>a>>b>>s;if(s)un++;continue;}istringstream in(st.substr(2));int id;in>>id;V M(tt[id].size());for(auto&x:M)in>>x;
 auto k=can.get(M,tt[id],j);if(seen.insert(k).second)cout<<st<<"\n";if(++i%20000==0)cerr<<i<<" "<<seen.size()<<"\n";if(i==end)break;}
 cerr<<"DONE "<<i<<" "<<seen.size()<<" "<<ns<<" "<<un<<endl;
}
