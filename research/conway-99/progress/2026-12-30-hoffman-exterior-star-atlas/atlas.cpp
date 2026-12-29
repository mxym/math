#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using Perm=array<int,45>;
int ix[10][10];int goal[]={3,3,3,3,4,4,4,4,4,4};unordered_set<U>all;
void enumerate(int k,int t,int*deg,U mask){
 if(k==10){all.insert(mask);return;}if(deg[k]>goal[k])return;
 if(t==10){if(deg[k]==goal[k])enumerate(k+1,k+2,deg,mask);return;}
 if(deg[k]>goal[k]||deg[k]+10-t<goal[k])return;
 enumerate(k,t+1,deg,mask);
 if(deg[k]<goal[k]&&deg[t]<goal[t]&&!(k>=4&&k%2==0&&t==k+1)){deg[k]++;deg[t]++;enumerate(k,t+1,deg,mask|(U(1)<<ix[k][t]));deg[k]--;deg[t]--;}
}
int main(){
 int k=0;for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)ix[i][j]=ix[j][i]=k++;int deg[10]={};all.reserve(3600000);enumerate(0,1,deg,0);
 vector<U>keys(all.begin(),all.end());sort(keys.begin(),keys.end());cerr<<"labelled "<<keys.size()<<"\n";assert(keys.size()==3386147);
 vector<Perm>G;array<int,4>p{0,1,2,3};do{array<int,3>q{0,1,2};do{for(int flip=0;flip<8;flip++){int m[10];for(int i=0;i<4;i++)m[i]=p[i];for(int i=4;i<10;i++)m[i]=4+2*q[(i-4)/2]+((i%2)^((flip>>((i-4)/2))&1));Perm g;
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)g[ix[i][j]]=ix[m[i]][m[j]];G.push_back(g);}}while(next_permutation(q.begin(),q.end()));}while(next_permutation(p.begin(),p.end()));assert(G.size()==1152);
 long long s=0;int ct=0;map<int,int>hist;for(auto m:keys){if(!all.count(m))continue;set<U>orb;for(const auto&g:G){U v=0;for(U j=m;j;j&=j-1)v|=U(1)<<g[__builtin_ctzll(j)];orb.insert(v);}assert(*orb.begin()==m);for(U w:orb){int a=all.erase(w);assert(a);}int n=orb.size();s+=n;ct++;hist[n]++;cout<<m<<" "<<n<<"\n";}
 assert(s==keys.size()&&all.empty());cerr<<"orbits "<<ct<<" sum "<<s<<"\n";for(auto [z,n]:hist)cerr<<z<<":"<<n<<" ";cerr<<"\n";
}
