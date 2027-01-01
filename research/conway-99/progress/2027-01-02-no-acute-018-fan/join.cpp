#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using V=array<int,16>;using G=array<U,33>;struct A1{int x,y,z,H[2];};struct Hf{U h;vector<array<U,26>> B;};struct Board{array<U,18>K;array<Hf,3>V;};

U bit(int i){return U(1)<<i;}int pc(U a){return __builtin_popcountll(a);}int lo(U a){assert(a);return __builtin_ctzll(a);}
vector<int> ids(U a){vector<int>v;while(a){v.push_back(lo(a));a&=a-1;}return v;}
array<U,16>C;vector<Board>bs;
vector<vector<int>> cycles(const vector<int>&P,const U* A,int x){vector<vector<int>>q;for(int y:P)if(y!=x && pc(A[x]&A[y])==1){vector<int>l{x,y};bool ok=1;while(l.size()<8){vector<int>j;for(int t:P)if(t!=l.back()&&t!=l[l.size()-2]&&pc(A[t]&A[l.back()])==1)j.push_back(t);if(j.size()!=1||find(l.begin(),l.end(),j[0])!=l.end()){ok=0;break;}l.push_back(j[0]);}if(ok&&pc(A[x]&A[l.back()])==1)q.push_back(l);}return q;}
struct Op {int n;array<int,8> f;U a[8];};
vector<Op> ops(const Hf&h){vector<Op>o;U P=(h.h&511)|(15ull<<18),M=(h.h&(511<<9))|(15ull<<22);int idx=0;
for(auto&A:h.B){Op r;r.n=idx++;array<U,26>K;for(int i=0;i<26;i++)K[i]=A[i]&(P|M);
if(cycles(ids(P),K.data(),lo(P)).empty())continue;
for(int i=0;i<8;i++){r.f[i]=A[18+i]&((1<<18)-1);r.a[i]=A[18+i]>>18;}o.push_back(r);}return o;}
bool single(const Board&bo,const Op&a,const Op&b,int i,int j){array<U,33>e={};for(int n=0;n<18;n++)e[n]=bo.K[n];
 int m[8];int n=26;for(int k=0;k<8;k++)m[k]=k==j?18+i:n++;
 for(int k=0;k<8;k++){int s=18+k,t=m[k];for(int v:ids(a.f[k])){e[s]|=bit(v);e[v]|=bit(s);}for(int v:ids(b.f[k])){e[t]|=bit(v);e[v]|=bit(t);}for(int v:ids(a.a[k]))e[s]|=bit(18+v);for(int v:ids(b.a[k]))e[t]|=bit(m[v]);}
 for(int k=0;k<33;k++)for(int v=0;v<k;v++)if(pc(e[k]&e[v])>2-int(e[k]>>v&1))return false;return true;}
using E39=array<U,39>;long atrow=0,nlocal=0,narc=0;int sv;bool compatible(int a,U x,int b,U y){return int(x>>b&1)==int(y>>a&1)&&pc(x&y)<=2-int(x>>b&1);}
bool complete_rows(const E39&e,U *P,U *N){
 U ALL=bit(39)-1,W=bit(18)-1,S[6];for(int i=0;i<6;i++)S[i]=P[i]|N[i];array<vector<U>,39> rows;
 for(int i=0;i<18;i++)rows[i]={e[i]};
 for(int i=18;i<39;i++){
 U know=W|bit(i);
 for(int j=0;j<3;j++)if(S[j]>>i&1)know|=S[j];
 U free=ALL^know; assert(!(e[i]&free));U ok=free;for(int j=0;j<6;j++){if(P[j]>>i&1)ok&=~P[j];if(N[j]>>i&1)ok&=~N[j];}
 for(U x=ok;;x=(x-1)&ok){U row=e[i]|x;bool v=pc(row)<=14;
 for(int j=0;j<6&&v;j++){int p=pc(row&P[j]),n=pc(row&N[j]);if(P[j]>>i&1)v=p==0&&n==4;else if(N[j]>>i&1)v=p==4&&n==0;else v=p==n&&p<=(j<3?2:3);}
 for(int a=0;a<39&&v;a++)if(a!=i&&(pc(row&e[a])>2-int(row>>a&1)))v=false;
 if(v)rows[i].push_back(row);if(!x)break;}
 if(rows[i].empty())return false;}
 nlocal++;

 function<bool(array<vector<U>,39>&,int)> dfs=[&](array<vector<U>,39>&r0,int depth){bool changed=true;while(changed){changed=false;for(int i=18;i<39;i++){vector<U> valid;for(U r:r0[i]){bool good=1;for(int j=18;j<39&&good;j++)if(i!=j){bool seen=0;for(U rr:r0[j])if(compatible(i,r,j,rr)){seen=1;break;}good=seen;}if(good)valid.push_back(r);}if(valid.empty())return false;changed|=valid.size()!=r0[i].size();r0[i].swap(valid);}}
 
 int key=-1;for(int i=18;i<39;i++)if(r0[i].size()>1&&(key<0||r0[i].size()<r0[key].size()))key=i;
 if(key>=0){bool found=0;for(U r:r0[key]){auto r1=r0;r1[key]={r};found|=dfs(r1,depth+1);}return found;}
 for(int j=0;j<6;j++){U high=0;for(int i=0;i<39;i++)if(!(S[j]>>i&1)&&pc(r0[i][0]&P[j])==(j<3?2:3))high|=bit(i);
 if(j>=3&&pc(high)>1)return false;if(j<3)for(int i:ids(high))if(r0[i][0]&high)return false;}
 static ofstream out("terminal.txt");for(int i=0;i<6;i++)out<<P[i]<<" "<<N[i]<<" ";for(int i=0;i<39;i++)out<<r0[i][0]<<" ";out<<endl;
 return true;};
 if(!dfs(rows,0))return false;narc++;
 return true;
}

int main(){for(int j:{43,86,89,101,149,172,178,202}){static int n=8;C[n]=j;for(int u:ids(j))C[u]|=bit(n);++n;}int k;cin>>k;assert(k==3);bs.resize(k);for(auto&b:bs){for(auto&v:b.K)cin>>v;for(auto&h:b.V){int n;cin>>h.h>>n;h.B.resize(n);for(auto&v:h.B){copy(b.K.begin(),b.K.end(),v.begin());for(int i=18;i<26;i++){cin>>v[i];for(int j:ids(v[i]))v[j]|=bit(i);}for(int i=18;i<22;i++){U m;cin>>m;v[i]|=m<<22;for(int j:ids(m))v[j+22]|=bit(i);}}}}
 

int cc=0;for(auto&bo:bs){cc++;array<vector<Op>,3>D;for(int i=0;i<3;i++)D[i]=ops(bo.V[i]);cout<<cc<<" sizes "<<D[0].size()<<" "<<D[1].size()<<" "<<D[2].size()<<endl;
 struct Ch{int v,x,y;};vector<vector<Ch>> link[3];map<tuple<int,int,int>,vector<pair<int,int>>> lookup;
 int at=-1;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){at++;link[at].resize(D[i].size());map<tuple<int,int>,vector<int>>allowed;for(int u=0;u<D[j].size();u++)for(int x=0;x<8;x++)allowed[{D[j][u].f[x],x/4}].push_back(u*8+x);
 long cnt=0,ok=0;for(int v=0;v<D[i].size();v++){auto&a=D[i][v];for(int x=0;x<8;x++)for(auto r:allowed[{a.f[x],1-x/4}]){int t=r/8,y=r%8;cnt++;if(single(bo,a,D[j][t],x,y)){link[at][v].push_back({t,x,y});lookup[{at,v,t}].push_back({x,y});ok++;}}}cout<<"pair "<<i<<j<<" "<<cnt<<" "<<ok<<endl;}
 long ct=0,valid=0;
 for(int i=0;i<D[0].size();i++)for(auto p:link[0][i])for(auto q:link[1][i]){auto it=lookup.find({2,p.v,q.v});if(it==lookup.end()||p.x==q.x)continue;for(auto [r,s]:it->second){if(r==p.y||s==q.y)continue;ct++;array<U,39> e={};copy(bo.K.begin(),bo.K.end(),e.begin());int ids[3][8];int id0=18;
 for(int j=0;j<3;j++)for(int v=0;v<8;v++)ids[j][v]= j==1&&v==p.y?ids[0][p.x]:j==2&&v==q.y?ids[0][q.x]:j==2&&v==s?ids[1][r]:id0++;
 assert(id0==39);
 int ch[]={i,p.v,q.v};for(int j=0;j<3;j++)for(int v=0;v<8;v++){int z=ids[j][v];auto &w=D[j][ch[j]];for(U m=w.f[v];m;m&=m-1){int t=lo(m);e[z]|=bit(t);e[t]|=bit(z);}for(U m=w.a[v];m;m&=m-1)e[z]|=bit(ids[j][lo(m)]);}
 bool ok=1;for(int x=0;x<39&&ok;x++)for(int y=0;y<x;y++)if(pc(e[x]&e[y])>2-int(e[x]>>y&1)){ok=0;break;}if(ok){atrow++;U p0[6],m0[6];for(int d0=0;d0<3;d0++){U pp=bo.V[d0].h&511,mm=bo.V[d0].h&(511<<9),plus=0,minus=0;for(int r0=0;r0<8;r0++)((r0<4)?plus:minus)|=bit(ids[d0][r0]);p0[d0]=pp|plus;m0[d0]=mm|minus;p0[3+d0]=((511)^pp)|minus;m0[3+d0]=((511<<9)^mm)|plus;}if(!complete_rows(e,p0,m0))continue;valid++;if(valid<3)cout<<"valid "<<cc<<" "<<i<<" "<<p.v<<" "<<q.v<<" "<<p.x<<p.y<<q.x<<q.y<<r<<s<<endl;}
 }}cout<<"done "<<cc<<" "<<ct<<" "<<atrow<<" "<<nlocal<<" "<<narc<<" "<<valid<<endl;}
}
