#include <bits/stdc++.h>
using namespace std;using U=unsigned __int128;using U64=uint64_t;int pc(U x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}int ix(U x){return (U64)x?__builtin_ctzll((U64)x):64+__builtin_ctzll((U64)(x>>64));}U bit(int i){return U(1)<<i;}const U ALL=bit(99)-1;
using V=array<unsigned char,42>;vector<V>opts[60];using A=array<U,99>;int ng,nf,sz[42],group[99];U root,sets[42],pos[10],neg[10];int roots[]={0,1,2,3,8,9};A aa,nn;int stop=0,rounds=0;bool ch;struct Fail{};
struct B{A a,n;int choice[13],nd=8;void fix(int i,U sites,bool one){if(!sites)return;U X=sites&~(one?a[i]:n[i]);if(X&(one?n[i]:a[i]))throw Fail{};if(!X)return;
 ch=true;(one?a[i]:n[i])|=X;for(U s=X;s;s&=s-1)(one?a[ix(s)]:n[ix(s)])|=bit(i);}
 void bound(int i,U set,int l,int h){int y=pc(a[i]&set);U free=set&~(a[i]|n[i]);int k=pc(free);if(y>h||y+k<l)throw Fail{};if(y==h)fix(i,free,0);else if(y+k==l)fix(i,free,1);}
 void rho(int i,int k){int q=k<8;int w=!!(pos[k]&bit(i))-!!(neg[k]&bit(i));int d=-4*w-2*q;int pl=pc(a[i]&pos[k]),pu=pc(pos[k]&~n[i]),nl=pc(a[i]&neg[k]),nu=pc(neg[k]&~n[i]);if(q)pu=min(pu,w==1?1:w==-1?4:2);if(!q&&w==1)pu=0;if(!q&&w==-1)nu=0;bound(i,pos[k],max(pl,nl+d),min(pu,nu+d));bound(i,neg[k],max(nl,pl-d),min(nu,pu-d));}
 bool run(bool again){if(!again){a=aa;n=nn;}
 try{for(int loops=0;loops<100;loops++){ch=false;rounds++;
 for(int k=0;k<nd;k++){int i=k<8?51+k:k<12?k-4:10;auto&z=opts[i][choice[k]];for(int g=0;g<ng;g++)bound(i,sets[g],z[g],z[g]);}
 for(int i=0;i<99;i++){bound(i,ALL,14,14);for(int k=0;k<10;k++)rho(i,k);}
 for(int k=0;k<8;k++){int extra=0;for(int i=0;i<99;i++)if(!(pos[k]&bit(i))){int v=pc(a[i]&((neg[k]&bit(i))?neg[k]:pos[k]));extra+=v*(v-1)/2;}if(extra>2)throw Fail{};
 if(extra==2)for(int i=0;i<99;i++)if(!(pos[k]&bit(i))){U t=(neg[k]&bit(i))?neg[k]:pos[k];int v=pc(a[i]&t);bound(i,t,0,max(1,v));}}
 for(int i=0;i<99;i++)for(int j=0;j<i;j++){
 int c=pc(a[i]&a[j]);if(c>2)throw Fail{};if(c==2)fix(i,bit(j),0);int max0=2-int(!!(a[i]&bit(j)));
 if(c>max0)throw Fail{};if(c==max0){fix(i,a[j]&~a[i],0);fix(j,a[i]&~a[j],0);}
 if(root&bit(i))bound(j,a[i],max0,max0);if(root&bit(j))bound(i,a[j],max0,max0);
 }
 if(!ch)return true;}throw runtime_error("iterations");}catch(Fail&f){return false;}}
};
vector<int> Dom[60];int extra;long long candidates[6]={},goodX[6]={};ofstream *outX;void rhs(B&g,int i){if(i==extra){for(int k=0;k<g.nd;k++)outX->put((char)g.choice[k]);return;}
 int v=i<4?4+i:10;for(int q:Dom[v]){B t=g;t.choice[t.nd++]=q;candidates[i]++;if(t.run(true)){goodX[i]++;rhs(t,i+1);}}}
int main(int ac,char**av){string s=av[1],p=av[2];ifstream pr("prop"+s),z(p+".in"),b(p+".bin",ios::binary),sel(av[3],ios::binary),src("board"+s);ofstream all(av[4],ios::binary);
 for(int i=0;i<59;i++){U64 y;pr>>y;aa[i]=y;}for(int i=0;i<59;i++){U64 y;pr>>y;nn[i]=y;}for(int r:roots){root|=bit(r);nn[r]|=ALL^((bit(59))-1);}for(int i=59;i<99;i++)nn[i]=root|bit(i);
 string line;for(int i=0;i<3;i++)getline(src,line);for(int t=0;t<10;t++)for(int i=0;i<59;i++){int h;src>>h;if(h==1)pos[t]|=bit(i);if(h==-1)neg[t]|=bit(i);}z>>ng>>nf;int t;for(int g=0;g<ng;g++)z>>sz[g];for(int k=0;k<nf*(2+ng);k++)z>>t;for(int i=0;i<60;i++){z>>t>>t>>group[i];for(int j=0;j<2*ng;j++)z>>t;}for(int i=60;i<99;i++)group[i]=group[59];for(int i=0;i<99;i++)sets[group[i]]|=bit(i);char c;while(b.get(c)){V x={};b.read((char*)&x,ng);opts[(int)c].push_back(x);}ifstream domain(p+".ac");for(int i=0;i<60;i++){getline(domain,line);istringstream ss(line);int v;while(ss>>v)Dom[i].push_back(v);}extra=ac>5?atoi(av[5]):4;outX=&all;
 int tot=0,good=0;array<char,8> o;while(sel.read(o.data(),8)){B g;for(int k=0;k<8;k++)g.choice[k]=(unsigned char)o[k];tot++;if(g.run(false)){good++;rhs(g,0);if(good%10==0){cerr<<good<<" seeds ";for(int i=0;i<extra;i++)cerr<<candidates[i]<<"/"<<goodX[i]<<" ";cerr<<endl;}}if(tot%1000==0)cerr<<tot<<"/"<<good<<" "<<rounds<<endl;}cout<<"total "<<tot<<" survive "<<good<<" loops "<<rounds<<endl;for(int i=0;i<extra;i++)cout<<candidates[i]<<"/"<<goodX[i]<<" ";cout<<endl;}
