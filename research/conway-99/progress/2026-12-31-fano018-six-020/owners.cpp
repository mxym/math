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
struct Card{u z[20],mark;u out[6];u core6[6];};
int main(int ac,char**av){
 ifstream ff("fn6tags.bin",ios::binary),ss(av[1]);ofstream of(av[2],ios::binary);map<Key,int> dct;map<Key,shared_ptr<Can>> cache;int a,b,ct=0;long long tout=0;while(ss>>a>>b){
 ff.seekg((long long)a*108);G g;ff.read((char*)g.data(),108);u tag=g[0];vector<int> zs,os;auto add=[&](u w,vector<int>&v){for(;w;w&=w-1)v.push_back(ix(w));};add((127^tag)&127,zs);add(63<<20,zs);add(((127<<7)^tag)&(127<<7),zs);add(63<<14,zs);add(tag,os);
 Key G20{};array<u,6>wm{},wi{};for(int i=0;i<20;i++)for(int j=0;j<20;j++)if(g[1+zs[i]]&(1u<<zs[j]))G20[i]|=1u<<j;
 for(int i=0;i<6;i++){for(int j=0;j<20;j++)if(g[1+os[i]]&(1u<<zs[j]))wm[i]|=1u<<j;for(int j=0;j<6;j++)if(g[1+os[i]]&(1u<<os[j]))wi[i]|=1u<<j;}
 auto[it,ins]=cache.try_emplace(G20);if(ins)it->second=make_shared<Can>(G20);auto&c=*it->second;auto[dt,addk]=dct.try_emplace(c.k,dct.size());int ident=dt->second;u mn;
 for(auto&m:c.maps){u mk=mapped(15|(15u<<10),m);u out[6],core6[6];bool flip=m[0]>=10;for(int i=0;i<6;i++){int ii=flip?(i+3)%6:i;out[ii]=mapped(wm[i],m);core6[ii]=flip?(wi[i]>>3)|((wi[i]&7)<<3):wi[i];}
  of.write((char*)&ident,4);of.write((char*)&a,4);of.write((char*)&mk,4);of.write((char*)out,24);of.write((char*)core6,24);tout++;}
 ct++;}ofstream keyf(string(av[2])+".keys",ios::binary);vector<Key> ks(dct.size());for(auto&[k,i]:dct)ks[i]=k;for(auto&k:ks)keyf.write((char*)k.data(),80);
 cerr<<ct<<" anchor graphs "<<cache.size()<<" exact labelled charts, "<<dct.size()<<" actual 20-core types / "<<tout<<" maps\n";
}
