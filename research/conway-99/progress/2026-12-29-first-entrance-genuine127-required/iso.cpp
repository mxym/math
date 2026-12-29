#include <bits/stdc++.h>
using namespace std;using L=uint64_t;
struct Perm{int z[36];bool flip;};vector<Perm> perms;int pm[6][3];
L tr(L u,const Perm&p){L v=0;for(;u;u&=u-1)v|=1ull<<p.z[__builtin_ctzll(u)];return v;}
void init(){array<int,3>a={0,1,2};int k=0;do{copy(a.begin(),a.end(),pm[k++]);}while(next_permutation(a.begin(),a.end()));
 for(int f=0;f<2;f++)for(int t=0;t<2;t++)for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int c=0;c<2;c++)for(int d=0;d<2;d++){Perm g;g.flip=f;for(int z=0;z<36;z++){int x=z/6,y=z%6;x=3*((x/3)^c)+pm[a][x%3];y=3*((y/3)^d)+pm[b][y%3];g.z[z]=t?6*y+x:6*x+y;}perms.push_back(g);}}
struct Data{int ul[12],v[12],lm[36]{},rm[36]{},lr[36]{},rl[36]{};L u,vv;Data(L uu,L v0,int a,int b):u(uu),vv(v0){
 vector<int> U[4],V[4];for(int i=0;i<36;i++){int z=(i/6/3)*2+(i%6/3);if(u>>i&1)U[z].push_back(i);if(vv>>i&1)V[z].push_back(i);}
 for(int h=0;h<2;h++){int p[4],w=h?b:a;for(int j=3;j>=0;j--){p[j]=w%6;w/=6;}int l[6],r[6];for(int x=0;x<6;x++){int c=x<3?h:3-h;l[x]=U[c][x%3];r[x]=V[c][x%3];ul[6*h+x]=l[x];v[6*h+x]=r[x];}
 for(int x=0;x<3;x++){int y=3+pm[p[0]][x];lm[l[x]]=l[y];lm[l[y]]=l[x];y=3+pm[p[1]][x];rm[r[x]]=r[y];rm[r[y]]=r[x];
 y=3+pm[p[2]][x];lr[l[x]]=r[y];rl[r[y]]=l[x];y=pm[p[3]][x];lr[l[3+x]]=r[y];rl[r[y]]=l[3+x];}}
 }
 string sig(const Perm&p,L umin,L vmin){char lm0[36]{},rm0[36]{},c0[36]{};for(int h=0;h<12;h++){int i=ul[h],j=v[h];if(p.flip){
 lm0[p.z[j]]=p.z[rm[j]];rm0[p.z[i]]=p.z[lm[i]];c0[p.z[j]]=p.z[rl[j]];}else{
 lm0[p.z[i]]=p.z[lm[i]];rm0[p.z[j]]=p.z[rm[j]];c0[p.z[i]]=p.z[lr[i]];}}
 string k;for(int i=0;i<5;i++)k+=char(umin>>(i*8));for(int i=0;i<5;i++)k+=char(vmin>>(i*8));
 for(L z=umin;z;z&=z-1){int i=__builtin_ctzll(z);k+=lm0[i];k+=c0[i];}for(L z=vmin;z;z&=z-1)k+=rm0[__builtin_ctzll(z)];assert(k.size()==46);return k;}
};
int main(){init();L u,v,ul=-1,vl=-1;int id,a,b,ct=0;map<pair<L,L>,vector<int>> cache;unordered_map<string,pair<int,int>> cls;pair<L,L> best;vector<int> act;
 while(cin>>id>>u>>v>>a>>b){if(u!=ul||v!=vl){ul=u;vl=v;act.clear();best={-1ull,-1ull};for(int i=0;i<perms.size();i++){auto&p=perms[i];pair<L,L> val={tr(p.flip?v:u,p),tr(p.flip?u:v,p)};
 if(val<best){act.clear();best=val;}if(val==best)act.push_back(i);}}Data data(u,v,a,b);string key;int ip=-1;
 for(int i:act){auto s=data.sig(perms[i],best.first,best.second);if(ip<0||s<key){ip=i;key=move(s);}}
 auto it=cls.emplace(key,make_pair(ct,ip)).first;cout<<it->second.first<<" "<<it->second.second<<" "<<ip<<"\n";ct++;}cerr<<ct<<" -> "<<cls.size()<<"\n";}
