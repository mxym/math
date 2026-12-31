#include <array>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <stdexcept>
#include <cstdint>
using namespace std;
struct X{int t,u;array<int,4>v;};
const int NW=44,NB=11;using BA=array<uint64_t,NW>;using BB=array<uint64_t,NB>;vector<BA> adj;vector<BB>sm;BB bmask;int A,goal,K,n,nb,minB,rootgoal,sumMin; vector<int>stackv,wit;vector<X>P;vector<vector<char>>E;long long visit[33]{},bycard[33]{},bycol[33]{},leaf=0;bool found=false;
int dot(X a,X b){return (a.v[0]*b.v[0]+a.v[1]*b.v[1]+a.v[2]*b.v[2]+3*a.v[3]*b.v[3])%7;}
bool good(int q){return q==1||q==2||q==5||q==6;}
bool bbs(X x){int u=x.t*A%7;return x.u==2&&(u==2||u==5);}
bool blue(int i,int j){return E[i][j]==2;}
int fixedB(int i){return (P[i].u==2)+((A*P[i].t%7==2)||(A*P[i].t%7==5));}
bool peel(vector<int>&C,int d){
 for(;;){int base1=(A==2),base2=base1;
   for(int i:stackv){base1+=P[i].u==2;base2+=A*P[i].t%7==2||A*P[i].t%7==5;}
   for(int i:C){base1+=P[i].u==2;base2+=A*P[i].t%7==2||A*P[i].t%7==5;}
   if(min(base1,base2)<minB)return false;
   int B=min(goal-1,base1)+min(goal-1,base2);vector<int>ds;
   for(int i:stackv){int v=fixedB(i);for(int j:stackv)v+=blue(i,j);for(int j:C)v+=blue(i,j);if(v<minB)return false;B+=min(v,goal-1);}
   vector<int>D;for(int i:C){int v=fixedB(i);for(int j:stackv)v+=blue(i,j);for(int j:C)v+=blue(i,j);if(v>=minB){D.push_back(i);ds.push_back(min(v,goal-1));}}
   int need=goal-2-(int)stackv.size();if((int)ds.size()<need)return false;
   sort(ds.begin(),ds.end(),greater<int>());for(int q=0;q<need;q++)B+=ds[q];
   if(B<sumMin)return false;
   if(D.size()==C.size())return true; if((int)D.size()+2+d<goal)return false;C.swap(D);}
}
bool paint(const vector<int>&C,int target){if((int)C.size()<target)return false;vector<vector<int>>bins;
 for(int x:C){bool f=false;for(auto &b:bins){bool ok=true;for(int y:b)if(E[x][y]){ok=false;break;}if(ok){b.push_back(x);f=true;break;}}if(!f){bins.push_back({x});if((int)bins.size()>=target)return true;}}
 return false;
}
// With nine disjoint strong pairs, killing every strong edge except
// the anchor pair (or killing all) removes exactly one endpoint per
// destroyed edge.  An outside point must have one strong partner in
// the selected set, not at either of two already strong anchors.
vector<X>Q;
using Mask=array<uint64_t,99>;
Mask zeroHits,oneHit;
vector<Mask> W,S;
long long leaves24=0,anyEight=0,bestEx=0;
int ck(int v){v%=7;return !v?0:good(v)?(v==2||v==5?2:1):3;}
int val(X x,X y){return ck(x.t*y.u+x.u*y.t+dot(x,y));}
void initExterior(){
 for(int u:{1,2,3})for(int t=1;t<7;t++)for(int k=0;k<2401;k++){int v=k;X x;x.u=u;x.t=t;for(int &w:x.v){w=v%7;v/=7;}if((dot(x,x)+2*u*t)%7==0)Q.push_back(x);}
 assert(Q.size()==6300);
 W.resize(P.size());S.resize(P.size());
 for(int j=0;j<6300;j++){
  int a=ck(Q[j].u),b=ck(A*Q[j].t);
  int c=(a==3)+(b==3);
  uint64_t bit=UINT64_C(1)<<(j%64);int r=j>>6;
  if(!c)zeroHits[r]|=bit;else if(c==1&&A!=4)oneHit[r]|=bit;
  else continue;
  for(int i=0;i<n;i++){
   int v=val(P[i],Q[j]); if(v==3)S[i][r]|=bit;else if(v)W[i][r]|=bit;
  }
 }
}
bool eightExterior(){
 ++leaves24;const int lay=2+stackv.size();assert(lay==(A==4?24:23));
 Mask z=zeroHits,o=oneHit;
 for(auto it=stackv.rbegin();it!=stackv.rend();++it){int p=*it;
  for(int r=0;r<99;r++){
   o[r]=(o[r]&W[p][r])|(z[r]&S[p][r]);
   z[r]&=W[p][r];
  }
 }
 int m=0;for(auto r:o)m+=__builtin_popcountll(r);bestEx=max(bestEx,(long long)m);
 if(leaves24<=50 || leaves24%50000==0){
    int cnt=0;
    for(int t=0;t<(int)Q.size();++t){
        X x=Q[t]; int c1=ck(x.u),c2=ck(A*x.t);
        int a=(c1==3)+(c2==3);
        bool ok=(A!=4||a==0);
        for(int v:stackv){int code=val(x,P[v]);if(!code||a>1){ok=false;break;} a+=code==3;}
        cnt+=ok&&a==1;
    }
    assert(cnt==m);
 }
 if(m>=32-lay){anyEight++;return true;}
 return false;
}

void exact(vector<int>C,int g){if(found)return;if(g==0)C.clear();if(!peel(C,stackv.size()))return;if(g==0) {if(!C.empty())throw runtime_error("exact leaf should take selected only");if(eightExterior()){found=true;wit=stackv;}return;}if(!paint(C,g))return;
 while((int)C.size()>=g){int x=C.back();C.pop_back();vector<int>D;for(int j:C)if(E[x][j])D.push_back(j);stackv.push_back(x);exact(D,g-1);stackv.pop_back();if(found)return;}}

long long ns7=0,ns13=0,ncand=0,ncore=0;

template<size_t W> int ct(const array<uint64_t,W>&a){int n=0;for(auto p:a)n+=__builtin_popcountll(p);return n;}
template<size_t W> int take(array<uint64_t,W>&a){for(int w=0;w<(int)W;w++)if(a[w]){int j=__builtin_ctzll(a[w]);a[w]&=a[w]-1;return w*64+j;}return -1;}
void check(){
 ++ns13;BA a=adj[stackv[0]];for(int u:stackv)for(int w=0;w<NW;w++)a[w]&=adj[u][w];
 if(ct(a)+K+2<goal)return;++ncand;
 vector<int>C;for(int u=take(a);u!=-1;u=take(a))C.push_back(u);
 if(!peel(C,stackv.size()))return;++ncore;exact(C,goal-2-stackv.size());
}
void expand(BB C,int target,bool first,const BB&all){
 if(found)return;int d=stackv.size();
 if(d==target){if(first){++ns7;BB canon=all;
 int lim=*max_element(stackv.begin()+2,stackv.end());
 for(int w=0;w<NB;w++){uint64_t bits=canon[w];while(bits){int j=__builtin_ctzll(bits);bits&=bits-1;int id=w*64+j;if(id<lim&&P[id].t==P[stackv[0]].t)canon[w]&=~(UINT64_C(1)<<j);}}
 expand(canon,K,false,canon);}else check();return;}
 ++visit[d];if(ct(C)<target-d)return;BB rem=C;
 vector<int>ord,col;int k=0;
 while(ct(rem)){k++;BB a=rem;for(int v=take(a);v!=-1;v=take(a)){ord.push_back(v);col.push_back(k);rem[v>>6]&=~(UINT64_C(1)<<(v%64));for(int j=0;j<NB;j++)a[j]&=~sm[v][j];}}
 for(int i=(int)ord.size()-1;i>=0;i--){if(d+col[i]<target||found)return;
 int x=ord[i];C[x>>6]&=~(UINT64_C(1)<<(x%64));BB D,bb{};
 for(int j=0;j<NB;j++){D[j]=C[j]&sm[x][j];if(first)bb[j]=all[j]&sm[x][j];}
 stackv.push_back(x);expand(D,target,first,bb);stackv.pop_back();
 }
}
int main(int argc,char**argv){A=stoi(argv[1]);K=stoi(argv[2]);goal=stoi(argv[3]);minB=stoi(argv[4]);sumMin=stoi(argv[5]);for(int u:{1,2})for(int t=0;t<7;t++)if(good(A*t%7))for(int k=0;k<2401;k++){int val=k;X x;x.u=u;x.t=t;for(int &v:x.v){v=val%7;val/=7;}if((dot(x,x)+2*u*t)%7==0)P.push_back(x);}
 stable_sort(P.begin(),P.end(),[](const X&x,const X&y){return bbs(x)>bbs(y);});n=P.size();initExterior();E.assign(n,vector<char>(n));for(int i=0;i<n;i++)for(int j=0;j<i;j++){int q=(P[i].u*P[j].t+P[j].u*P[i].t+dot(P[i],P[j]))%7;E[i][j]=E[j][i]=!good(q)?0:(q==2||q==5?2:1);}
 adj.resize(n);sm.resize(700);for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(E[i][j]){adj[i][j>>6]|=UINT64_C(1)<<(j%64);if(i<700&&j<700)sm[i][j>>6]|=UINT64_C(1)<<(j%64);} assert(n==2800&&bbs(P[699])&&!bbs(P[700]));set<int>ts;int cases=0;
 for(int i=0;i<n;i++){if(!bbs(P[i])||!ts.insert(P[i].t).second)continue;map<array<int,3>,int>M;
 for(int j=0;j<n;j++)if(E[i][j]&&bbs(P[j])&&P[i].t==P[j].t){int mul=0;for(int s=1;s<7;s++){bool eq=true;for(int k=0;k<4;k++)if(P[i].v[k]*s%7!=P[j].v[k])eq=false;if(eq)mul=s;}
 M[{P[j].t,dot(P[i],P[j]),mul}]=j;}
 for(auto [key,j]:M){vector<int>B,C;for(int k=0;k<n;k++)if(E[i][k]&&E[j][k]){C.push_back(k);if(bbs(P[k])&&P[i].t==P[k].t)B.push_back(k);}stackv={i,j};BB all{}, c{};for(int v=0;v<700;v++)if(E[i][v]&&E[j][v]){all[v>>6]|=UINT64_C(1)<<(v%64);if(P[v].t==P[i].t)c[v>>6]|=UINT64_C(1)<<(v%64);}expand(c,(K+1)/2,true,all);++cases;cerr<<"starter "<<cases<<" reached "<<found<<" n7/n13/ext/core "<<ns7<<"/"<<ns13<<"/"<<ncand<<"/"<<ncore<<endl;if(found)break;}if(found)break;}
 cout <<A<<" "<<cases<<" "<<ns7<<" "<<ns13<<" "<<ncand<<" "<<ncore<<" "<<leaves24<<" "<<anyEight<<" "<<bestEx<<" "<<found<<endl;
 if(cases!=(A==4?8:10)||found)return 1;return 0;}

