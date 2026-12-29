#include <array>
#include <vector>
#include <set>
#include <iostream>
#include <algorithm>
#include <map>
using namespace std;
using T=array<int,27>;
T sumv{};int vals[]={10,6,6,7,6,9,7,9,6,7,0,15};vector<T>d;set<T> st;long good,total;
int dot(int x,int y){int s=0;for(int j=0;j<3;++j){s+=(x%3)*(y%3);x/=3;y/=3;}return s%3;}
void go(int i,bool mono){if(i==13){++total;T n{};for(int v=0;v<27;++v){int a=sumv[v]-88;if(a<0||a%9)return;n[v]=a/9;}st.insert(n);++good;return;}int lo=mono&&i==0?3:0,hi=mono&&i==0?4:3;for(int k=lo;k<hi;++k){for(int v=0;v<27;++v)sumv[v]+=vals[k*3+d[i][v]];go(i+1,mono);for(int v=0;v<27;++v)sumv[v]-=vals[k*3+d[i][v]];}}
int lin(int a,int b,int c,int x){return dot(a,x)+3*dot(b,x)+9*dot(c,x);}
int main(){for(int i=1;i<27;++i){int j=i;while(j%3==0)j/=3;if(j%3!=1)continue;T t{};for(int v=0;v<27;++v)t[v]=dot(i,v);d.push_back(t);}
 vector<T>maps;for(int i=0;i<27;i++)for(int j=0;j<27;j++)for(int k=0;k<27;k++){T p{},seen{};for(int x=0;x<27;x++)seen[p[x]=lin(i,j,k,x)]++;if(*min_element(seen.begin(),seen.end())==1)maps.push_back(p);}if(maps.size()!=11232)return 1;
 for(bool m:{false,true}){total=good=0;go(0,m);cout<<"mode "<<m<<" total "<<total<<" nonnegative "<<good<<" unique "<<st.size()<<"\n";while(st.size()){T x=*st.begin();int orbit=0;for(auto&p:maps){T y{};for(int j=0;j<27;++j)y[j]=x[p[j]];orbit+=st.erase(y);}cout<<"rep "<<m<<" "<<orbit;for(int u:x)cout<<' '<<u;cout<<"\n";}}}

