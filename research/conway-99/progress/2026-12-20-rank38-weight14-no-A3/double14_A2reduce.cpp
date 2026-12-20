#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using P=array<int,7>;using G=array<int,7>;using X=pair<int,int>;int gg[14]{};
struct Canon{int key;vector<P>ord;};
Canon canon(const G&g,int s){
 P v{};iota(v.begin(),v.end(),0);Canon h;h.key=INT_MAX;
 do{do{int mask=0,jj=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)mask|=((g[v[i]]>>v[j])&1)<<jj++;
 if(mask<h.key)h.key=mask,h.ord.clear();if(mask==h.key)h.ord.push_back(v);}while(next_permutation(v.begin()+s,v.end()));}while(next_permutation(v.begin(),v.begin()+s));
 h.key+=s<<21;return h;
}
G unpack(int key){G g{};int k=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++,k++)if(key>>k&1)g[i]|=1<<j,g[j]|=1<<i;return g;}
map<X,set<U>> ctr;map<int,pair<int,P>> flipT;
U link(const P&a,const P&b){U x=0;for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(gg[a[i]]>>b[j]&1)x|=1ull<<(7*i+j);return x;}
struct Item{int a,b;U m;int mask;};
vector<Item> items;

U transform(U m,const P&a,const P&b){U out=0;for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(m>>(7*a[i]+b[j])&1)out|=1ull<<(7*i+j);return out;}
map<int,vector<P>> au;
int main(int argc,char**av){
 int start=argc>1?atoi(av[1]):0,stop=argc>2?atoi(av[2]):20000;
 int ee[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}};for(auto &q:ee)for(int h:{0,7})gg[h+q[0]]|=1<<(h+q[1]),gg[h+q[1]]|=1<<(h+q[0]);gg[0]|=1<<7;gg[7]|=1;
 vector<P> aut;P pp{};iota(pp.begin(),pp.end(),0);do{bool good=true;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)if(((gg[i]>>j)&1)!=((gg[pp[i]]>>pp[j])&1))good=false;if(good)aut.push_back(pp);}while(next_permutation(pp.begin(),pp.end()));set<int> seen;map<int,Canon> cache;
 for(int m=0;m<16384;m++)if(__builtin_popcount((unsigned)m)==7){P old[2];int n[2]={},s[2]={};
 for(int j=0;j<14;j++){int v=((m>>j)&1)?0:1;old[v][n[v]++]=j;s[v]+=(j<7);}
 Canon can[2];for(int t=0;t<2;t++){G g{};for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(gg[old[t][i]]>>old[t][j]&1)g[i]|=1<<j;can[t]=canon(g,s[t]);for(auto &p:can[t].ord)for(int&v:p)v=old[t][v];}
 auto&a=can[0];auto&b=can[1];auto &T=ctr[{a.key,b.key}];
 bool fresh=!seen.count(m);
 if(fresh){items.push_back({a.key,b.key,link(a.ord[0],b.ord[0]),m});for(auto&l:aut)for(auto&r:aut){int w=0;for(int a=0;a<7;a++){if(m>>a&1)w|=1<<l[a];if(m>>(7+a)&1)w|=1<<(7+r[a]);}seen.insert(w);}}
 // Only one representative per sign-preserving relabeling of the whole 14 graph.
 if(fresh)for(auto &o:a.ord)for(auto &p:b.ord)T.insert(link(o,p));
 }
 set<int>types;for(auto&r:items){types.insert(r.a);types.insert(r.b);}
 for(int t:types){G g=unpack(t);int s=t>>21;P p{};for(int j=0;j<7;j++)p[j]=(j+s)%7;G h{};for(int j=0;j<7;j++)for(int k=0;k<7;k++)if(g[p[j]]>>p[k]&1)h[j]|=1<<k;auto f=canon(h,7-s);P z=f.ord[0];for(int&i:z)i=p[i];flipT[t]={f.key,z};}
 for(int k:types)au[k]=canon(unpack(k),k>>21).ord;long long tot=0,top=0,pc=0;for(auto&it:ctr){tot+=it.second.size();top=max(top,(long long)it.second.size());}cerr<<"templates "<<items.size()<<" types "<<types.size()<<" matrix-pairs "<<ctr.size()<<" actual "<<tot<<" max "<<top<<endl;
 for(int ix=start;ix<min(stop,(int)items.size());ix++){
 auto r=items[ix];int G0[21]{};auto pos=[&](int l,int u,int v){G0[u]|=1<<v;G0[v]|=1<<u;};
 auto addblock=[&](int offset,G W){for(int j=0;j<7;j++)G0[offset+j]|=W[j]<<offset;};
 auto addm=[&](int a,int b,U m){for(;m;m&=m-1){int h=__builtin_ctzll(m);pos(0,a+h/7,b+h%7);}};
 addblock(0,unpack(r.a));addblock(7,unpack(r.b));addm(0,7,r.m);long long combos=0,passed=0;int nearmin=99;map<int,int> cts;std::vector<pair<P,P>> fix;for(auto &p:au[r.a])for(auto &q:au[r.b])if(transform(r.m,p,q)==r.m)fix.push_back({p,q});set<tuple<int,U,U>> seen2;int allok=0;
 for(auto&[key,cs]:ctr){if(key.first!=r.a)continue;auto f=flipT[key.second];auto fit=ctr.find({r.b,f.first});if(fit==ctr.end())continue;int gc[21];memcpy(gc,G0,sizeof gc);addblock(14,unpack(key.second));
 for(U ac:cs){int gr[21];memcpy(gr,G0,sizeof gr);addm(0,14,ac);for(U bc:fit->second){combos++;int g[21];copy(G0,G0+21,g);for(U m=bc;m;m&=m-1){int a=__builtin_ctzll(m),j=7+a/7,k=14+f.second[a%7];g[j]|=1<<k;g[k]|=1<<j;}
 bool ok=true;for(int j=0;j<21&&ok;j++)for(int k=j+1;k<21;k++)if(((g[j]>>k)&1)+__builtin_popcount((unsigned)(g[j]&g[k]))>2){ok=false;break;}if(!ok)continue;int sz[]={r.a>>21,r.b>>21,key.second>>21};
 for(int q=0;q<3;q++)for(int j=0;j<7;j++){
 int v=7*q+j;int s[3]={},n[3]={};
 for(int k=0;k<21;k++)if((g[v]>>k)&1){s[k/7]+=(k%7<sz[k/7])?1:-1;n[k/7]++;}
 // Pair AB: signs as shown; AC likewise; BC has opposite sign for C.
 if(s[0]+s[1] != (q==2?0:3*(j<sz[q]?1:-1)) || s[0]+s[2] != (q==1?0:3*(j<sz[q]?1:-1)) || s[1]-s[2] != (q==0?0:3*(q==1?1:-1)*(j<sz[q]?1:-1)))ok=false;
 if(n[(q+1)%3]+n[(q+2)%3]>4)ok=false;}
 if(!ok)continue;allok++;
 U phys=0;for(int j=0;j<7;j++)for(int k=0;k<7;k++)if((g[7+j]>>(14+k))&1)phys|=1ull<<(7*j+k);
 pair<U,U> tt={ac,phys};if(seen2.count({key.second,ac,phys}))continue;
 for(auto &h:fix)for(auto &rC:au[key.second])seen2.insert({key.second,transform(ac,h.first,rC),transform(phys,h.second,rC)});
 passed++;cout<<"canonical "<<ix<<" "<<sz[0]<<" "<<sz[1]<<" "<<sz[2];for(int w:g)cout<<" "<<w;cout<<endl;}
 memcpy(G0,gr,sizeof gr);}memcpy(G0,gc,sizeof gc);}
 cout<<"row "<<ix<<" "<<r.mask<<" "<<(r.a>>21)<<" "<<combos<<" "<<allok<<" "<<passed<<endl;pc+=passed;
 }cerr<<"passed "<<pc<<endl;
}
