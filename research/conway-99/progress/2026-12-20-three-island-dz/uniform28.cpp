#include<bits/stdc++.h>
using namespace std;using O=array<int,7>;using U=uint64_t;int pc(U x){return __builtin_popcountll(x);}int ct(U x){return __builtin_ctzll(x);}
O id={0,1,2,3,4,5,6};O compose(O a,O b){O c{};for(int i=0;i<7;i++)c[i]=a[b[i]];return c;}O inv(O a){O p{};for(int i=0;i<7;i++)p[a[i]]=i;return p;}
int main(){int ed[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}};int G0[7]{};for(auto&q:ed)G0[q[0]]|=1<<q[1],G0[q[1]]|=1<<q[0];int H[]={18,34,12,68,40,80,96}; // 14 15 23 26 35 46 56
 O p0=id;vector<O>ao;do{bool ok=p0[0]==0;for(int j=0;j<7;j++)for(int k=0;k<7;k++)if(((G0[j]>>k)&1)!=((G0[p0[j]]>>p0[k])&1))ok=false;if(!ok)continue;
 O p{};for(int j=0;j<7;j++){int zm=0;for(int k=0;k<7;k++)if(H[j]>>k&1)zm|=1<<p0[k];p[j]=find(H,H+7,zm)-H;assert(p[j]<7);}ao.push_back(p);}while(next_permutation(p0.begin(),p0.end()));assert(ao.size()==4);
 vector<O>all;map<O,int> idx;p0=id;do{idx[p0]=all.size();all.push_back(p0);}while(next_permutation(p0.begin(),p0.end()));
 vector<int>sp(5040),ca(5040),valid(5040);vector<array<int,4>> mult(5040);for(int i=0;i<5040;i++){
 auto p=all[i];sp[i]=5040;for(auto b:ao)sp[i]=min(sp[i],idx[compose(b,p)]);int ext[7][7]{};for(int a=0;a<7;a++)for(int b=0;b<7;b++)ext[a][b]=2-(a==0&&b==0)-int(a!=0&&b==0&&((G0[0]>>a)&1))-int(a==0&&b!=0&&((G0[0]>>b)&1));
 for(int t=0;t<7;t++)for(int a=0;a<7;a++)if((H[t]>>a)&1)for(int b=0;b<7;b++)if((H[p[t]]>>b)&1)ext[a][b]--;
 bool ok=true;for(int a=0;a<7;a++)for(int b=0;b<7;b++)if(ext[a][b]<0)ok=false;valid[i]=ok;}
 for(int i=0;i<5040;i++){ca[i]=i;for(int a=0;a<4;a++){mult[i][a]=sp[idx[compose(all[i],ao[a])]];ca[i]=min({ca[i],mult[i][a],sp[idx[compose(inv(all[i]),ao[a])]]});}}
 vector<int>l;for(int i=0;i<5040;i++)if(sp[i]==i&&valid[i])l.push_back(i);long long triple=0,c28=0,gg=0,tally[4]{};ofstream out("double14-A2uni28.tsv");set<pair<int,int>> seen;map<int,long long>wd;
 for(int pi:l)if(ca[pi]==pi){O p=all[pi];for(int qi:l){O q=all[qi],pr=inv(p);int pcq=idx[compose(q,pr)];if(!valid[pcq]||ca[qi]<pi||ca[pcq]<pi)continue;if(seen.count({pi,qi}))continue;
 auto save=[&](O u,O v){int a=idx[u],b=idx[v];for(int k=0;k<4;k++)seen.insert({mult[a][k],mult[b][k]});};O allr[3]={id,p,q};
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j)save(compose(allr[j],inv(allr[i])),compose(allr[3-i-j],inv(allr[i])));triple++;
 U G[28]{};auto edge=[&](int a,int b){G[a]|=1ull<<b;G[b]|=1ull<<a;};for(auto&v:ed)for(int a=0;a<3;a++)edge(7*a+v[0],7*a+v[1]);edge(0,7);edge(0,14);edge(7,14);for(int i=0;i<7;i++)for(int j=0;j<7;j++)for(int a=0;a<3;a++)if(H[allr[a][i]]>>j&1)edge(21+i,7*a+j);
 bool ok=1;for(int j=0;j<28;j++)for(int k=0;k<j;k++)if(pc(G[j]&G[k])+((G[j]>>k)&1)>2)ok=0;if(!ok)continue;c28++;
 vector<pair<int,int>> ee;for(int j=21;j<28;j++)for(int k=21;k<j;k++)if(pc(G[j]&G[k])<2)ee.push_back({j,k});
 auto rec=[&](auto&&me,int z,int n)->void{bool pass=1;for(int j=21;j<28;j++)for(int k=0;k<j;k++)if(pc(G[j]&G[k])+((G[j]>>k)&1)>2)pass=0;if(!pass)return;int deg2=0,p3=0;
 for(int j=21;j<28;j++){int d=pc(G[j]>>21);if(d>=3)return;deg2+=(d==2);if(d==2)for(int k=21;k<j;k++)if((G[j]>>k&1)&&pc(G[k]>>21)==2)p3++;}
 if(p3)return;gg++;tally[n]++;out<<pi<<' '<<qi<<' '<<n;for(int j=21;j<28;j++)out<<' '<<(G[j]>>21);out<<'\n';if(n==3)return;
 for(int t=z;t<ee.size();t++){auto[j,k]=ee[t];edge(j,k);me(me,t+1,n+1);G[j]^=1ull<<k;G[k]^=1ull<<j;}};
 rec(rec,0,0);
 }}
cout<<"side "<<l.size()<<" trio "<<triple<<" cap "<<c28<<" labelled A2D "<<gg<<" by-e";for(auto v:tally)cout<<' '<<v;cout<<endl;
}
