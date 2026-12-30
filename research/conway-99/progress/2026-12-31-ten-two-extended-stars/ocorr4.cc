#include<bits/stdc++.h>
using namespace std; using U=uint64_t; int bc(int m){return __builtin_popcount((unsigned)m);}
int ix[10][10],P[10],E[10][10],C[10],leaf[10],v[10],mask[10],tag[10],gph[10];int main(){int top=0;for(int i=0;i<10;i++)for(int j=0;j<i;j++){ix[i][j]=ix[j][i]=top++;}for(int i=0;i<10;i++)cin>>C[i]>>leaf[i]>>v[i]>>mask[i];for(auto &rr:E)for(int &u:rr)cin>>u;
for(int t=0;t<8;t++){
vector<pair<int,int>> es; auto ring=[&](int x,int n){for(int i=0;i<n;i++)es.push_back({x+i,x+(i+1)%n});};
if(t==1)ring(0,4);if(t==2)ring(0,8);if(t==3)ring(0,3),ring(3,5);if(t==4)ring(0,4),ring(4,4);if(t>=5){for(int i=2;i<10;i++)es.push_back({(i>=6),i});int vv[3][8]={{2,3,4,5,6,7,8,9},{2,3,4,6,5,7,8,9},{2,6,3,7,4,8,5,9}};for (int k=0;k<8;k+=2)es.push_back({vv[t-5][k],vv[t-5][k+1]});}
iota(P,P+10,0);unordered_set<U> out;int good=0;do {U word=0;bool ok=1;for(auto[i,j]:es){int x=P[i],y=P[j];if(!(E[x][y]&2)|| ((mask[x]&mask[y])&& (!C[x]||!C[y]||((C[x]|C[y])&(mask[x]&mask[y]))))){ok=0;break;}word|=1ULL<<ix[x][y];}if(!ok||out.count(word))continue;
int ng[10]={};for(auto[i,j]:es){ng[P[i]]|=1<<P[j];ng[P[j]]|=1<<P[i];}
for(int i=0;i<10&&ok;i++)for(int j=0;j<i;j++){int a=ng[i]>>j&1,n=bc(ng[i]&ng[j])+bc(C[i]&C[j])+bc(leaf[i]&leaf[j]);if((a?1:2)<n||!(E[i][j]&(1<<a))){ok=0;break;}}
if(!ok)continue;out.insert(word);
}while(next_permutation(P,P+10));cerr<<t<<" "<<out.size()<<endl;vector<U> ss(out.begin(),out.end());sort(ss.begin(),ss.end());for(auto m:ss)cout<<t<<" "<<m<<"\n";}}
