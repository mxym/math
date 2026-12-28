#include <bits/stdc++.h>
using namespace std; using I=long long;
int main(int ac,char**av){
 string s=av[1],p=av[2];ifstream base(s+".in"),bin(s+".bin",ios::binary),dom(p),price(p+".price");int ng,nf; base>>ng>>nf; vector<int> sz(ng);for(int&x:sz)base>>x;
 vector<vector<int>> F(8,vector<int>(ng));for(int k=0;k<nf;k++){int q,t; base>>q>>t;for(int g=0,z;g<ng;g++){base>>z;if(t<8)F[t][g]=z;}}
 int group[60],pop[60];for(int i=0;i<60;i++){int x; base>>x>>pop[i]>>group[i];for(int j=0;j<2*ng;j++)base>>x;}
 vector<I> u(60+ng*ng+8);I cost=0;for(I&v:u){if(!(price>>v))return 10;if(abs(v)>100000000LL)return 11;}
 I unused;if(price>>unused)return 12;int ix=60;for(int i=0;i<60;i++)cost+=u[i]*pop[i];for(int i=0;i<ng;i++){ix+=i;for(int j=0;j<=i;j++)cost+=u[ix++]*(2*sz[i]*sz[j]+(i==j?12*sz[i]:0));}for(int k=0;k<8;k++)cost+=2*u[ix++];
 vector<set<int>> sel(60);string l;int id=0;while(getline(dom,l)){if(id>=60)return 13;istringstream r(l);int h;while(r>>h)sel[id].insert(h);if(sel[id++].empty())return 14;}if(id!=60)return 15;int ixp[60]={};I amin=LLONG_MAX,ct=0;unsigned char c;while(bin.read((char*)&c,1)){int v[42]={};unsigned char vs[42]={};if(!bin.read((char*)vs,ng))return 16;int h=ixp[c]++;if(!sel[c].erase(h))continue;int cg=group[c];for(int g=0;g<ng;g++)v[g]=vs[g];I a=u[c];ix=60;for(int i=0;i<ng;i++){for(int j=0;j<i;j++)a+=u[ix++]*(v[i]*(cg==j)-v[j]*(cg==i));for(int j=0;j<=i;j++)a+=u[ix++]*(v[i]*v[j]+(cg==i)*v[j]);}
 for(int k=0;k<8;k++){int sign=F[k][cg],t=0;if(sign!=1)for(int j=0;j<ng;j++)if(F[k][j]==(sign?-1:1))t+=v[j];a+=u[ix++]*t*(t-1)/2;}
 if(a<0)return 17;amin=min(amin,a);ct++;}
 for(auto&v:sel)if(!v.empty())return 18;if(cost>=0)return 19;cout<<p<<" "<<ct<<" "<<amin<<" "<<cost<<endl;
}
