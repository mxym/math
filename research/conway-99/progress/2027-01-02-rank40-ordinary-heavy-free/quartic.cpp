#include <algorithm>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using V=vector<int>;using M=vector<V>;const int p=101;
int md(int x){x%=p;return x<0?x+p:x;}
int inv(int x){for(int i=1;i<p;i++)if(md(i*x)==1)return i;abort();}
V rref(M &a){
 const int n=a.at(0).size();V pivot;int h=0;
 for(int j=0;j<n;j++){
  int k=h;while(k<(int)a.size()&&a[k][j]==0)k++;
  if(k==(int)a.size())continue;
  swap(a[k],a[h]);int b=inv(a[h][j]);for(int t=j;t<n;t++)a[h][t]=md(b*a[h][t]);
  for(int i=0;i<(int)a.size();i++)if(i!=h&&a[i][j]){
   int f=a[i][j];for(int t=j;t<n;t++)a[i][t]=md(a[i][t]-f*a[h][t]);}
  pivot.push_back(j);h++;
 }
 a.resize(h);return pivot;
}
void monoms(int n,int k,int start,V &v,M &out){
 if(!k){out.push_back(v);return;}
 for(int j=start;j<n;j++){v.push_back(j);monoms(n,k-1,j,v,out);v.pop_back();}}
M mons(int n,int k){M out;V v;monoms(n,k,0,v,out);return out;}
int main(){
 int d=9;M x(25,V(d));for(auto&v:x)for(int&a:v){assert(bool(cin>>a));a=md(a);}
 M m=mons(d,2),Q(25,V(m.size()));for(int i=0;i<25;i++)for(int j=0;j<m.size();j++)Q[i][j]=md(x[i][m[j][0]]*x[i][m[j][1]]);
 V piv=rref(Q);assert(piv.size()==25);M rel;
 for(int j=0;j<m.size();j++)if(find(piv.begin(),piv.end(),j)==piv.end()){
  V v(m.size());v[j]=1;for(int i=0;i<piv.size();i++)v[piv[i]]=md(-Q[i][j]);rel.push_back(v);}
 cout<<"Hilbert 2: "<<piv.size();
 for(int k=3;k<=4;k++){
  M n=mons(d,k),next;map<V,int>idx;
  for(int i=0;i<n.size();i++)idx[n[i]]=i;
  for(int t=0;t<d;t++){
   V ids;for(auto s:m){s.push_back(t);sort(s.begin(),s.end());ids.push_back(idx.at(s));}
   for(auto&a:rel){V v(n.size());for(int j=0;j<a.size();j++)v[ids[j]]=a[j];next.push_back(v);}
  }
  rel.swap(next);auto piv=rref(rel);int h=n.size()-piv.size();
  cout<<", "<<k<<": "<<h;assert(h==(k==3?26:25));m.swap(n);
 }
 cout<<endl;
}
