#include <bits/stdc++.h>
using namespace std;using u=uint32_t;using G=array<u,27>;int pc(u x){return __builtin_popcount(x);}int ix(u x){return __builtin_ctz(x);}using Key=array<u,20>;struct Can{Key g,k;vector<array<char,20>> maps;
 void rec(vector<u> part){
   while(1){vector<u>next;bool changed=false;for(u m:part){if(!(m&(m-1))){next.push_back(m);continue;}map<array<char,20>,u> spl;for(u a=m;a;a&=a-1){int v=ix(a);array<char,20>s{};for(int i=0;i<(int)part.size();i++)s[i]=pc(g[v]&part[i]);spl[s]|=1u<<v;}changed|=spl.size()>1;for(auto &it:spl)next.push_back(it.second);}if(!changed)break;part=next;}
   int at=-1;for(int i=0;i<(int)part.size();i++)if(pc(part[i])>1&&(at<0||pc(part[i])<pc(part[at])))at=i;
   if(at<0){Key w{};array<char,20>lab{};for(int i=0;i<20;i++){lab[ix(part[i])]=i;for(int j=0;j<20;j++)if(g[ix(part[i])]&part[j])w[i]|=1u<<j;}if(w<k){k=w;maps.clear();}if(w==k)maps.push_back(lab);return;}
   for(u b=part[at];b;b&=b-1){auto nxt=part;u n=b&-b;nxt[at]^=n;nxt.insert(nxt.begin()+at,n);rec(nxt);}
 }
 Can(Key gg):g(gg){k.fill(~0u);u p=1023,n=1023<<10;rec({p,n});rec({n,p});}
};
u mapped(u w, const array<char,20>&m){u s=0;for(;w;w&=w-1)s|=1u<<m[ix(w)];return s;}

int main(){ifstream f("fn6roles.bin.keys",ios::binary);map<Key,int>cs;Key zz;while(f.read((char*)zz.data(),80)){int i=cs.size();cs[zz]=i;}int t=0;array<u,24>G;long long CNT[4]={};set<array<u,6>>saved;
 while(cin>>t){for(u&x:G)cin>>x;CNT[0]++;vector<int>v;for(auto k:{4,19,9,14})for(int a=0;a<5;a++)v.push_back(k+a);Key H{};u X[4]{};for(int i=0;i<20;i++){for(int j=0;j<20;j++)if(G[v[i]]>>v[j]&1)H[i]|=1<<j;for(int j=0;j<4;j++)if(G[j]>>v[i]&1)X[j]|=1<<i;}Can c(H);auto it=cs.find(c.k);if(it==cs.end())continue;CNT[1]++;for(auto&m:c.maps){bool fl=m[0]>=10;array<u,6>a{};a[0]=it->second;a[1]=mapped(31|(31<<10),m);for(int j=0;j<4;j++)a[2+(fl?(j+2)%4:j)]=mapped(X[j],m);saved.insert(a);CNT[2]++;}
 }for(auto a:saved){for(u x:a)cout<<x<<" ";cout<<"\n";}cerr<<"ff "<<CNT[0]<<" match "<<CNT[1]<<" maps "<<CNT[2]<<" roles "<<saved.size()<<endl;
}
