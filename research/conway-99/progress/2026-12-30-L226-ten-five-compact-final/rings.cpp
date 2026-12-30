#include <bits/stdc++.h>
using namespace std;using U=unsigned;int ct(U a){return __builtin_popcount(a);}U B(int i){return 1U<<i;}int pop(U&a){int i=__builtin_ctz(a);a&=a-1;return i;}
int main(int ac,char**av){
 int es=atoi(av[1]),wm=0;if(ac==3)wm=atoi(av[2]);int c[10],m[10],d;U pos=0;for(int i=0;i<10;i++){cin>>c[i]>>m[i];if(!m[i])pos|=B(i);}assert(ct(pos)==5);U A0[18]{};auto edge=[&](int i,int j){A0[i]|=B(j);A0[j]|=B(i);};for(int i=0;i<4;i++){int j=(i+1)%4;edge(10+i,10+j);edge(10+i,14+i);edge(10+j,14+i);}for(int i=0;i<10;i++)if(c[i]>=0)edge(i,10+c[i]);
 set<vector<int>> used;int raw=0,coderes=0,flow=0;vector<vector<int>> layouts=es==4?vector<vector<int>>{{4}}:vector<vector<int>>{{8},{3,5},{4,4}};
 for(U mask=0;mask<1024;mask++)if(ct(mask)==es&&(!wm||mask==wm)){
 int p=ct(pos&mask);if(es==8&&(p<3||p>4)||es==4&&p>3)continue;vector<int>v;for(int i=0;i<10;i++)if(mask&B(i))v.push_back(i);
 for(auto L:layouts){sort(v.begin(),v.end());do{int idx=0;vector<vector<int>>words;bool canon=1;vector<pair<int,int>>edges;
 for(int d:L){if(*min_element(v.begin()+idx,v.begin()+idx+d)!=v[idx]||v[idx+1]>v[idx+d-1]){canon=0;break;}vector<int>sig,ms;for(int k=0;k<d;k++){int a=v[idx+k],b=v[idx+(k+1)%d];edges.push_back({a,b});sig.push_back((c[a]+1)*16+m[a]);}for(int k=0;k<d;k++)for(int st:{-1,1}){vector<int>t;for(int h=0;h<d;h++)t.push_back(sig[(k+st*h+2*d)%d]);if(ms.empty()||t<ms)ms=t;}words.push_back(ms);idx+=d;}if(!canon)continue;
 sort(words.begin(),words.end());vector<int>ws;for(auto&w:words){ws.push_back(-1);ws.insert(ws.end(),w.begin(),w.end());}if(!used.insert(ws).second)continue;raw++;
 U a[18];copy(A0,A0+18,a);int crossed=0;bool ok=1;for(auto[i,j]:edges){int z=m[i]&m[j];if(z&&(c[i]<0||c[j]<0||(z&(B(c[i])|B(c[j]))))){ok=0;break;}
 crossed+=bool(pos&B(i))!=bool(pos&B(j));a[i]|=B(j);a[j]|=B(i);}
 if(!ok||2*crossed<es)continue;
 for(int i=0;i<18&&ok;i++)for(int j=0;j<i;j++)if(ct(a[i]&a[j])+bool(a[i]&B(j))>2)ok=0;if(!ok)continue;coderes++;
 // Known population of four-hit neighbors of each i in O: 2-tau(i); subtract the named four-hits.
 U Y=0;for(int i=0;i<18;i++)if(ct(a[i]&1023)==4)Y|=B(i);int cap=5-es/4-ct(Y);for(int i=0;i<10&&ok;i++){int need=2-ct(a[i]&1023)/2-ct(a[i]&Y);if(need<0||need>cap)ok=0;}if(!ok)continue;
 U pp[4]{},nn[4]{};for(int b=0;b<4;b++){pp[b]=B(10+(b+1)%4)|B(10+(b+3)%4);nn[b]=(15u<<14)|B(10+(b+2)%4);for(int i=0;i<10;i++)if(m[i]&B(b))nn[b]|=B(i);}
 for(int i=0;i<18&&ok;i++)for(int b=0;b<4;b++){int need=4*(1+bool(pp[b]&B(i))-bool(nn[b]&B(i)))+ct(a[i]&pp[b]);if(ct(a[i]&nn[b])>need||ct(a[i]&~nn[b])>14-need)ok=0;}if(!ok)continue;flow++;
 for(int i=0;i<10;i++)cout<<(a[i]&1023)<<" ";cout<<"\n";
 }while(next_permutation(v.begin(),v.end()));}}
 cerr<<"ring scan "<<raw<<" normalized -> "<<coderes<<" codegrees -> "<<flow<<" row marginals\n";
}
