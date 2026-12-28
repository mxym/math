#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using U128=__uint128_t;using V=array<unsigned char,42>;U a[60],n[60];int ng,nf,sz[42],id[60],group[60],grpN[42];vector<V>pool[60];using D=array<vector<int>,60>;long long tests=0;int countLast;
bool good(int i,const V&x,int j,const V&y){
 ++tests;for(int e=0;e<=1;e++){if(i<59&&j<59&&((e?a[i]:n[i])>>j&1)==0&&((e?n[i]:a[i])>>j&1))continue;
  if(e>(int)x[group[j]]||e>(int)y[group[i]] ||x[group[j]]-e>sz[group[j]]-1-(group[i]==group[j])||y[group[i]]-e>sz[group[i]]-1-(group[i]==group[j]))continue;
  int l=0,h=0;for(int g=0;g<ng&&l<=2-e;g++){int p=x[g]-(group[j]==g)*e,q=y[g]-(group[i]==g)*e,s=sz[g]-(g==group[i])-(g==group[j]);l+=max(0,p+q-s);h+=min(p,q);}
  if(l<=2-e&&h>=2-e)return true;
 }return false;
}
bool ac(D&d,bool incAll=false){bool changed=true;while(changed){changed=false;for(int i=0;i<60;i++){vector<int>v;for(int k:d[i]){bool gd=true;
  // each actual outside member needs compatible partner of every named type; optional existence of outside at each named
  for(int j=0;j<60&&gd;j++)if(i!=j&&(j<59||incAll)){gd=false;for(int h:d[j])if(good(i,pool[i][k],j,pool[j][h])){gd=true;break;}}
  if(gd)v.push_back(k);}if(v.size()!=d[i].size()){d[i].swap(v);changed=true;if(d[i].empty())return false;}
 }}return true;}
int main(int acz,char**av){string s=av[1],pref=av[2];ifstream h("prop"+s),f(pref+".in"),z(pref+".bin",ios::binary);for(int k=0;k<59;k++)h>>a[k];for(int k=0;k<59;k++)h>>n[k];f>>ng>>nf;for(int g=0;g<ng;g++)f>>sz[g];int v;for(int t=0;t<nf*(2+ng);t++)f>>v;for(int i=0;i<60;i++){f>>v>>v>>group[i];for(int j=0;j<2*ng;j++)f>>v;}char c;D d;while(z.get(c)){V x={};z.read((char*)&x,ng);int i=(unsigned char)c;d[i].push_back(pool[i].size());pool[i].push_back(x);}
 bool ok=ac(d,!!(acz>3));cout<<ok<<" "<<tests;for(auto&g:d)cout<<" "<<g.size();cout<<endl;ofstream out(pref+".ac");for(int i=0;i<60;i++){for(int j:d[i])out<<j<<" ";out<<endl;}
}
