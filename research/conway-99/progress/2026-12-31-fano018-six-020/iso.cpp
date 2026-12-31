#include <bits/stdc++.h>
using namespace std;using u=uint32_t;using K=array<unsigned short,19>;using G=array<u,27>;
int dot(int x,int y){return __builtin_popcount(x&y)%2;}
vector<array<int,15>> gr;
struct Data{int mn=1<<24;vector<int> ids;};
map<int,Data> cached;
int tagmap(int t,const array<int,15>&g){int z=0;for(int i=0;i<14;i++)if(t>>i&1)z|=1<<g[i];return z;}
void init(){for(int a=1;a<8;a++)for(int b=1;b<8;b++)for(int c=1;c<8;c++){if(a==b||a==c||b==c||(a^b)==c)continue;int xx[8]={0,a,b,a^b,c,a^c,b^c,a^b^c};
 for(int sw=0;sw<2;sw++){array<int,15> m{};m[14]=sw;
  for(int i=1;i<8;i++){m[i-1]=7*sw+xx[i]-1;for(int y=1;y<8;y++)if(dot(i,1)==dot(y,xx[1])&&dot(i,2)==dot(y,xx[2])&&dot(i,4)==dot(y,xx[4]))m[7+i-1]=7*(1-sw)+y-1;}gr.push_back(m);}}assert(gr.size()==336);}
vector<array<int,6>> orders(int start,const G&G,const array<int,15>&M,array<int,12>&colors,int at){
 array<int,6> p{0,1,2,3,4,5};vector<array<int,6>> out;
 for(int i=0;i<6;i++)colors[at+i]=tagmap(G[1+start+i]&16383,M);
 sort(p.begin(),p.end(),[&](int i,int j){return make_pair(colors[at+i],i)<make_pair(colors[at+j],j);});
 vector<pair<int,int>> ties;for(int i=0;i<6;){int j=i+1;while(j<6&&colors[at+p[j]]==colors[at+p[i]])j++;if(j>i+1)ties.emplace_back(i,j);i=j;}
 function<void(int)> walk=[&](int i){if(i==(int)ties.size()){out.push_back(p);return;}auto[x,y]=ties[i];do{walk(i+1);}while(next_permutation(p.begin()+x,p.begin()+y));};
 walk(0);return out;
}
K canon(const G&g){int tag=g[0];auto it=cached.find(tag);if(it==cached.end()){Data dd;for(int i=0;i<(int)gr.size();i++){int v=tagmap(tag,gr[i]);if(v<dd.mn){dd.mn=v;dd.ids.clear();}if(v==dd.mn)dd.ids.push_back(i);}it=cached.emplace(tag,dd).first;}
 K best;best.fill(65535);for(int i:it->second.ids){auto&M=gr[i];int base=14+M[14]*6,base2=34-base;array<int,12> colors{};
 auto pos=orders(base,g,M,colors,0),neg=orders(base2,g,M,colors,6);for(auto&p:pos)for(auto&n:neg){K a;a[0]=it->second.mn;
 for(int j=0;j<6;j++){a[1+j]=colors[p[j]];a[7+j]=colors[6+n[j]];int row=0;for(int k=0;k<6;k++)if((g[1+base+p[j]]>>(base2+n[k]))&1)row|=1<<k;a[13+j]=row;}best=min(best,a);}}
 return best;}
int main(int ac,char**av){init();ifstream f(av[1],ios::binary);G g;map<K,pair<int,int>>unique;int n=0;
 while(f.read((char*)g.data(),sizeof(g))){K k=canon(g);auto [it,b]=unique.try_emplace(k,make_pair(n,0));it->second.second++;n++;}
 vector<pair<int,int>> v;for(auto&p:unique)v.push_back(p.second);sort(v.begin(),v.end());for(auto[i,c]:v)cout<<i<<" "<<c<<"\n";cerr<<n<<" -> "<<unique.size()<<"\n";}
