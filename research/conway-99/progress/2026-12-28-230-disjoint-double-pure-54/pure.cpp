#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int pc(U u){return __builtin_popcountll(u);}int b(U u,int i){return (u>>i)&1;}U bit(int i){return 1ULL<<i;}
struct G{int n,r[4][16];U d[4],A[64],F[64];};
vector<int>P0;
bool one(G&g,vector<vector<U>>&ans){int n=g.n;auto &A=g.A,&F=g.F;auto &dm=g.d;assert(n==54);for(int p=0;p<4;p++)assert(pc(A[p])==14);U WW[4][113];int ff[4][64]={};for(int j=0;j<4;j++){for(int k=0;k<16;k++)ff[j][g.r[j][k]]=(k<8)?1:-1;for(int t=0;t<113;t++){U h=0;for(int i=0;i<16;i++)if(P0[t]>>i&1)h|=bit(g.r[j][i]);WW[j][t]=h;}}
 int w[64];U neg=0;for(int i=0;i<n;i++){w[i]=3*(i<2)-pc(A[i]&3)-ff[0][i]-ff[2][i];if(w[i]<0)neg|=bit(i);}assert(pc(neg)==26);
 ans.assign(n,{});
 for(int s=0;s<n;s++){
 U on=A[s],no=F[s]&~on;
 U ban[64]={};for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(pc(A[i]&A[j]&~bit(s))>=2-b(A[i],j)){ban[i]|=bit(j);ban[j]|=bit(i);}
 auto safe=[&](U h){if(pc(h)>14)return false;U z=h;while(z){int t=__builtin_ctzll(z);z&=z-1;if(ban[t]&z)return false;}for(int i=0;i<n;i++)if(i!=s&&pc(h&A[i])>2-b(h,i))return false;return true;};
 vector<U>d[4];array<int,4>ord{0,1,2,3};for(int j=0;j<4;j++){if(b(dm[j],s))d[j]={on&dm[j]};else for(U h:WW[j])if(!(h&no)&&(h&on)==(dm[j]&on)&&safe(h|on))d[j].push_back(h);}
 sort(ord.begin(),ord.end(),[&](int i,int j){return d[i].size()<d[j].size();});
 function<void(int,U,U)>go=[&](int a,U h,U cov){
 if(a==4){for(int p=0;p<4;p++)if(pc(h&A[p])!=(p==s?14:2-b(h,p)))return;
 if(pc(h&neg)!=4+4*w[s]+pc(h&15))return;ans[s].push_back(h);return;}
 int j=ord[a];U meet=cov&dm[j];for(U y:d[j])if(!((y^h)&meet)&&safe(y|h))go(a+1,y|h,cov|dm[j]);};go(0,on,F[s]);if(ans[s].empty())return false;}
 return true;}

bool ac(vector<vector<U>>&a){int n=a.size();bool ch=1;while(ch){ch=0;
 for(int s=0;s<n;s++)for(int t=0;t<n;t++)if(s!=t){auto &v=a[s];auto&j=a[t];int k=0;
 for(U h:v){int e=b(h,t);if(any_of(j.begin(),j.end(),[&](U z){return b(z,s)==e&&pc(h&z)<=2-e;}))v[k++]=h;}
 if(!k)return 0;if(k<v.size()){ch=1;v.resize(k);}}
 }return 1;}
int main(int argc,char**argv){assert(argc==3);ifstream d(argv[1],ios::binary),fw(argv[2]);int k;fw>>k;assert(k==113);P0.resize(k);for(int&i:P0)fw>>i;
 int idx=0,ct=0,first=0;while(1){G g{};int b;d.read((char*)&b,4);if(!d)break;d.read((char*)&g.n,4);assert(g.n==54&&b==54);d.read((char*)g.r,256);d.read((char*)g.d,32);d.read((char*)g.A,g.n*8);d.read((char*)g.F,g.n*8);assert(d.good());vector<vector<U>>a;if(one(g,a)){first++;if(ac(a)){ct++;cout<<idx;for(auto&v:a)cout<<" "<<v.size();cout<<endl;}}idx++;}
 cerr<<"Q0/Q0 "<<idx<<" -> "<<first<<" -> "<<ct<<endl;assert(idx==256&&first==64&&ct==0);}
