#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <queue>
#include <set>
#include <tuple>
#include <vector>
using namespace std;using U=uint64_t;using V=vector<U>;using D=vector<V>;
int pc(U x){return __builtin_popcountll(x);}int lb(U x){return __builtin_ctzll(x);}U bit(int i){return U(1)<<i;}
int cap[4][4]={{0,4,0,10},{4,0,0,10},{0,0,0,14},{1,1,3,9}};
int ty(int z,int a){return z>>(2*a)&3;}int key(int z){return (ty(z,0)<<6)|(ty(z,1)<<4)|(ty(z,2)<<2)|ty(z,3);}
struct Board{int id,n;array<U,24>M;array<int,24>T;V col;};
struct Or{array<int,24>l,Z;array<U,24>M;vector<int>S,pr;map<int,V>port;map<int,U>far;map<int,V>fc;map<int,array<U,24>>pairs;};
U lift(U m,array<int,24>const &l){U a=0;for(;m;m&=m-1)a|=bit(l[lb(m)]);return a;}int mlabel(U a,vector<int>const&s){int m=0;for(int i=0;i<int(s.size());i++)if(a&bit(s[i]))m|=1<<i;return m;}
Or make(Board const&b,int j,int g,bool right){
 Or o;int f=(g>>2)&1,w=(g>>1)&1,r=g&1;int p[4]={2+f,3-f,w,1-w};
 auto role=[&](int z){if(!right)return z;int t=0;for(int i=0;i<4;i++){int s=ty(z,p[i]);t|=(s<2?s^r:s)<<(2*i);}return t;};
 for(int x=0;x<24;x++){int z=b.T[x];o.Z[x]=role(z);if(min(ty(z,2),ty(z,3))<2)o.S.push_back(x);else o.pr.push_back(x);}
 sort(o.S.begin(),o.S.end(),[&](int i,int k){return key(o.Z[i])<key(o.Z[k]);});for(int i=1;i<int(o.S.size());i++)assert(o.Z[o.S[i]]!=o.Z[o.S[i-1]]);
 for(int i=0;i<int(o.S.size());i++)o.l[o.S[i]]=i;for(int i=0;i<int(o.pr.size());i++)o.l[o.pr[i]]=(right?24:o.S.size())+i;
 for(int x=0;x<24;x++)o.M[x]=lift(b.M[x],o.l);
 for(U c:b.col){U m=c>>8;int z=c&255,t=role(z),k=t*16+mlabel(m,o.S);if(min(ty(z,2),ty(z,3))<2)o.port[k].push_back(lift(m,o.l));else{o.fc[k].push_back(lift(m,o.l));o.far[k]|=lift(m,o.l);auto &arr=o.pairs[k];for(U u=m;u;u&=u-1)arr[lb(u)]|=lift(m,o.l);}}
 for(auto &pp:o.port){auto &v=pp.second;sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());}return o;
}
int rankmod(D const&d,int p,int mx){int a[48][48];int n=d.size();for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=(i==j?28:((d[i][0]>>j&1)?p-8:1))%p;if(p==7)for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(a[i][j]<0)a[i][j]+=p;
 int r=0;for(int j=0;j<n&&r<n;j++){int i=r;while(i<n&&!a[i][j])i++;if(i==n)continue;for(int l=j;l<n;l++)swap(a[i][l],a[r][l]);for(int k=r+1;k<n;k++)if(a[k][j]){int v=a[k][j],w=a[r][j];for(int l=j;l<n;l++)a[k][l]=(a[k][l]*w-a[r][l]*v+p*p)%p;}if(++r>mx)break;}return r;
}
int rr(vector<vector<int>> a,int n,int p){int r=0;for(int j=0;j<n&&r<int(a.size());j++){int i=r;while(i<int(a.size())&&!a[i][j])i++;if(i==int(a.size()))continue;swap(a[i],a[r]);for(int k=r+1;k<int(a.size());k++)if(a[k][j]){int v=a[k][j],w=a[r][j];for(int l=j;l<n;l++)a[k][l]=(a[k][l]*w-a[r][l]*v+p*p)%p;}++r;}return r;}
bool failborder(D const&d,int p,int mx){int n=d.size();vector<int>ix;for(int i=0;i<n;i++)if(d[i].size()==1)ix.push_back(i);if(int(ix.size())*2<=mx)return false;vector<vector<int>> rows,block;for(int i:ix){vector<int>r(n);for(int j=0;j<n;j++)r[j]=((i==j?28:((d[i][0]>>j&1)?p*p-8:1)))%p;rows.push_back(r);vector<int> b;for(int j:ix)b.push_back(r[j]);block.push_back(b);}int a=rr(rows,n,p);return a>mx||(2*a>mx&&2*a-rr(block,ix.size(),p)>mx);}
struct Lin{int n,r=0,a[48][96]{},piv[48]{};Lin(D const&d){n=d.size();for(int i=0;i<n;i++){for(int j=0;j<n;j++)a[i][j]=i==j?0:(d[i][0]&bit(j))?6:1;a[i][n+i]=1;}
 int inv[7]={0,1,4,5,2,3,6};for(int j=0;j<n;j++){int i=r;while(i<n&&!a[i][j])i++;if(i==n)continue;for(int k=0;k<2*n;k++)swap(a[i][k],a[r][k]);int c=inv[a[r][j]];for(int k=0;k<2*n;k++)a[r][k]=a[r][k]*c%7;for(int y=0;y<n;y++)if(y!=r&&a[y][j]){int b=7-a[y][j];for(int k=0;k<2*n;k++)a[y][k]=(a[y][k]+b*a[r][k])%7;}piv[r++]=j;}}
 bool extend(U m){if(r<37)return true;int e[48],c[48];for(int i=0;i<n;i++)c[i]=(m&bit(i))?6:1;
 for(int i=n-1;i>=0;i--){int t=0;for(int j=0;j<n;j++)t+=a[i][j+n]*c[j];e[i]=t%7;if(i>=r&&e[i])return false;}if(r==37)return true;
 int s=0;for(int i=0;i<r;i++)s+=c[piv[i]]*e[i];return s%7==0;}};
struct Solve{int n,limit,nodes=0,leaves=0;bool withfar=false;Or const* aa;Or const* bb;vector<pair<int,U>> outside;vector<int>T;array<U,48> poss{};U may=0;int ng(int i,int k,U x,U y){int b=x>>k&1;if(int(y>>i&1)!=b)return false;int c=pc(x&y);return c<=2-b&&((poss[i]&bit(k))||c==2-b);}
 bool extendible(D const&d){leaves++;if(!outside.size()){set<pair<int,U>>u;for(auto &pp:aa->fc){auto iter=bb->fc.find(pp.first);if(iter!=bb->fc.end())for(U a:pp.second)for(U b:iter->second)u.insert({pp.first/16,a|b});}outside.assign(u.begin(),u.end());}
 Lin K(d);if(K.r>38)return false;U near=0,bad[48]{},able[48]{},types[4][4]={},typeneed[4][4]{},farpop[4][4]={};int ct=0;for(int i=0;i<n;i++){U a=d[i][0];for(int j=0;j<n;j++)if(j!=i&&pc(a&d[j][0])==2-int((a>>j)&1))bad[i]|=bit(j);for(int k=0;k<4;k++)types[k][ty(T[i],k)]|=bit(i);}
 for(auto pair:outside){U m=pair.second;int z=pair.first;if(pc(m)>14)continue;bool ok=true;for(U t=m;t;t&=t-1)if(bad[lb(t)]&m){ok=false;break;}if(!ok)continue;for(int i=0;i<n;i++)if(pc(m&d[i][0])>2-int((m>>i)&1)){ok=false;break;}if(!ok)continue;for(int j=0;j<4&&ok;j++)for(int h=0;h<4;h++){int u=pc(types[j][h]&m),v=cap[ty(z,j)][h];if(u>v||(h<2&&u!=v)){ok=false;break;}}if(!ok||!K.extend(m))continue;
 near|=m;for(U t=m;t;t&=t-1)able[lb(t)]|=m;
 for(int k=0;k<4;k++)typeneed[k][ty(z,k)]|=m;ct++;}
 if(!ct)return false;for(int i=0;i<n;i++){if(!(near&bit(i))&&pc(d[i][0])!=14)return false;for(int k=0;k<4;k++)for(int t=2;t<4;t++)if(pc(types[k][t]&d[i][0])<cap[ty(T[i],k)][t]&&!(typeneed[k][t]&bit(i)))return false;for(int j=0;j<i;j++)if(!((bad[i]|able[i])&bit(j)))return false;}return true;}
 int rec(D d){if(++nodes>limit)return 2;queue<int>q;vector<char>inq(n,1);for(int i=0;i<n;i++)q.push(i);
 while(!q.empty()){int i=q.front();q.pop();inq[i]=0;for(int k=0;k<n;k++)if(i!=k){auto &e=d[k];int t=0;for(U y:e){for(U x:d[i])if(ng(i,k,x,y)){e[t++]=y;break;}}if(!t)return 0;if(t<int(e.size())){e.resize(t);if(!inq[k])q.push(k),inq[k]=1;}}}
 int v=-1;for(int i=0;i<n;i++)if(d[i].size()>1&&(v<0||d[i].size()<d[v].size()))v=i;
 if(v>=0 && withfar && failborder(d,7,38))return 0;
 if(v<0){if(rankmod(d,7,38)>38||rankmod(d,101,44)>44||(withfar&&!extendible(d)))return 0;return 1;}
 auto old=d[v];for(U a:old){d[v]={a};int r=rec(d);if(r)return r;}return 0;}
 int run(Board const&a,Board const&b,Or const&A,Or const&B){
 aa=&A;bb=&B;int s=A.S.size();assert(s==int(B.S.size()));n=48-s;T.assign(n,0);D d(n);
 for(int i=0;i<s;i++){int x=A.S[i],y=B.S[i];if(A.Z[x]!=B.Z[y]||mlabel(a.M[x],A.S)!=mlabel(b.M[y],B.S))return 0;T[i]=A.Z[x];d[i]={A.M[x]|B.M[y]};}
 auto fill=[&](Board const&b,Or const&o,Or const&other){for(int x:o.pr){int i=o.l[x];T[i]=o.Z[x];int k=T[i]*16+mlabel(b.M[x],o.S);auto pp=other.port.find(k);if(pp==other.port.end())return false;for(U y:pp->second)d[i].push_back(o.M[x]|y);}return true;};
 if(!fill(a,A,B)||!fill(b,B,A))return 0;
 U by[4][4]={};for(int i=0;i<n;i++)for(int k=0;k<4;k++)by[k][ty(T[i],k)]|=bit(i);
 for(auto &p:A.far){int k=p.first;auto it=B.far.find(k);if(it==B.far.end())continue;U l=p.second,r=it->second;may|=l|r;auto &u=A.pairs.at(k),&v=B.pairs.at(k);for(int x=0;x<24;x++){if(l&bit(A.l[x]))poss[A.l[x]]|=u[x]|r;if(r&bit(B.l[x]))poss[B.l[x]]|=v[x]|l;}}
 for(int i=0;i<n;i++){auto &e=d[i];int t=0;for(U q:e){int m=pc(q);if(m>14||(m<14&&!(may&bit(i))))continue;bool ok=true;for(int j=0;j<4&&ok;j++)for(int k=0;k<4;k++){int c=pc(q&by[j][k]),v=cap[ty(T[i],j)][k];if(c>v||(k<2&&c!=v)){ok=false;break;}}if(ok)e[t++]=q;}if(!t)return 0;e.resize(t);}return rec(move(d));}
};
int main(int ac,char**av){assert(ac==6);int j=atoi(av[1]),limit=atoi(av[2]),start=ac>3?atoi(av[3]):0,stop=ac>4?atoi(av[4]):100000000;string f=to_string(j);string ext=".clean"; bool deep=(ac==6&&string(av[5])=="deep");ifstream I("boards-"+f+ext),P(deep?("tail-"+f+".dat"):("pairs-"+f+ext));assert(I.good()&&P.good());int n;I>>n;map<int,Board>S;map<int,Or>L;map<pair<int,int>,Or>R;for(int i=0;i<n;i++){Board b;I>>b.id>>b.n;for(auto &v:b.M)I>>v;for(auto &v:b.T)I>>v;b.col.resize(b.n);for(auto &v:b.col)I>>v;assert(I.good()&&!S.count(b.id));S[b.id]=b;L[b.id]=make(b,j,0,0);}
 int i,k,g,c=0,ct[3]={};long long nodes=0,leaves=0;while(P>>i>>k>>g){if(c>=stop)break;if(c++<start)continue;if(!R.count({k,g}))R[{k,g}]=make(S.at(k),j,g,1);Solve z;z.withfar=deep;z.limit=limit;int r=z.run(S.at(i),S.at(k),L.at(i),R.at({k,g}));ct[r]++;nodes+=z.nodes;leaves+=z.leaves;if(r)cout<<"keep "<<c-1<<" "<<i<<" "<<k<<" "<<g<<" "<<r<<" "<<z.nodes<<endl;if(c%5000==0)cerr<<c<<" "<<ct[0]<<" "<<ct[1]<<" "<<ct[2]<<" "<<nodes<<" "<<leaves<<endl;}
 cerr<<"DONE "<<start<<" "<<c<<" "<<ct[0]<<" "<<ct[1]<<" "<<ct[2]<<" "<<nodes<<" "<<leaves<<endl;}
