#include <vector>
#include <algorithm>
#include <iostream>
#include <sstream>
#include <fstream>
#include <array>
#include <map>
#include <set>
#include <cassert>
using namespace std;using L=unsigned long long;
L B(int v){return 1ull<<v;}int pc(L x){return __builtin_popcountll(x);}int pop(L&x){int t=__builtin_ctzll(x);x&=x-1;return t;}
int cor[4]={24,26,25,27};int Q[4][4]={{0,0,8,6},{0,4,8,2},{2,4,4,4},{3,2,8,1}};
using tag=array<int,5>;map<tag,int> R;vector<pair<int,map<tag,int>>> specs;
struct ccol{int l,r,cat;L mask;vector<int>rows;};
struct Exact{vector<int>d=vector<int>(0),free,xx,lo;vector<vector<int>> per,col;vector<int>state;int mk(int v){if(v<0)throw 1;d.push_back(v);return d.size()-1;}
 void add(vector<int> rs){sort(rs.begin(),rs.end());assert(unique(rs.begin(),rs.end())==rs.end());col.push_back(rs);}
 bool propagate(vector<int>*lr){
  per.resize(d.size());for(int j=0;j<(int)col.size();j++)for(int i:col[j])per[i].push_back(j);
  state.assign(col.size(),-1);vector<int>cnt(d.size());for(int i=0;i<d.size();i++)cnt[i]=per[i].size();
  vector<int>queue,sch;vector<char> sched(col.size()),inq(d.size());auto post=[&](int j){if(!sched[j]){sched[j]=1;sch.push_back(j);}};
  auto agenda=[&](int i){if(!inq[i]){inq[i]=1;queue.push_back(i);}};
  auto force=[&](int j,int val)->bool{if(state[j]!=-1)return state[j]==val;state[j]=val;
   for(int i:col[j]){d[i]-=val;cnt[i]--;if(d[i]<0||cnt[i]<d[i])return false;agenda(i);}return true;};
  for(int i=0;i<(int)d.size();i++)agenda(i);
  for(;;){
   while(queue.size()){int i=queue.back();queue.pop_back();inq[i]=0;if(d[i]<0||d[i]>cnt[i])return false;if(cnt[i]&&(!d[i]||d[i]==cnt[i])){int v=!!d[i];for(int j:per[i])if(state[j]<0&&!force(j,v))return false;}}
   for(int axis=0;axis<2;axis++){
    auto& groups=lr[axis];int num=groups.size(),m=d.size();
    vector<int>tab(num*m),deg(num),mn(m),mx(m);
    for(int a=0;a<num;a++){int k=groups[a];if(!d[k])continue;assert(d[k]==1);deg[a]=cnt[k];int off=a*m;
     for(int j:per[k])if(state[j]<0){for(int i:col[j])tab[off+i]++;}
     for(int i=0;i<m;i++)if(tab[off+i]){mx[i]++;mn[i]+=tab[off+i]==deg[a];}}
    for(int i=0;i<m;i++)if(d[i]>mx[i]||d[i]<mn[i])return false;
    for(int a=0;a<num;a++){int k=groups[a];if(!d[k])continue;int off=a*m;
      vector<int>need,zero;
      for(int i=0;i<m;i++){int b=tab[off+i];if(!b||b==deg[a])continue;if(d[i]==mx[i])need.push_back(i);if(d[i]==mn[i])zero.push_back(i);}
      if(need.empty()&&zero.empty())continue;
      for(int j:per[k])if(state[j]<0){bool bad=0;for(int i:need)if(!binary_search(col[j].begin(),col[j].end(),i)){bad=1;break;}if(!bad)for(int i:zero)if(binary_search(col[j].begin(),col[j].end(),i)){bad=1;break;}if(bad)post(j);}
    }
   }
   if(sch.empty())break;for(int j:sch){if(!force(j,0))return false;sched[j]=0;}sch.clear();
  }
  free=cnt;return true;
 }

};
extern long current_input;extern int spec_i;
long branch_nodes=0,deep=0;
bool possible(Exact&X, vector<int>*lr,int depth,int budget){
 ++branch_nodes;deep=max(deep,long(depth));if(!X.propagate(lr))return false;if(!budget)return true;
 int best=-1,deg=100000,j0=-1;for(int i=0;i<(int)X.d.size();i++)if(X.d[i]==1&&X.free[i]>=2&&X.free[i]<deg){deg=X.free[i];best=i;}
 if(best<0)return true;
 // pick the lexicographically first available option of that rarest unmet row; branch on its binary value.
 for(int j:X.per[best])if(X.state[j]<0){j0=j;break;}assert(j0>=0);
 for(int a:{0,1}){Exact Y;Y.d=X.d;for(int j=0;j<X.col.size();j++)if(X.state[j]<0&&j!=j0)Y.col.push_back(X.col[j]);
  if(a)for(int i:X.col[j0])--Y.d[i];
  if(possible(Y,lr,depth+1,budget-1))return true;}
 return false;
}

long hist[20]={},tested=0,nfr=0,passes=0,empt=0;bool out=false;
int solve(vector<int>&v,map<tag,int> popu){
 int k=v[3],n=28+k;L gg[40]={},I=v[6],E=v[7],Z=v[5],N[4],P[4];for(int i=0;i<4;i++){N[i]=v[10+i];P[i]=B(cor[(i+1)%4])|B(cor[(i+3)%4]);}for(int i=0;i<28;i++)gg[i]=v[14+i];
 for(int a=0;a<k;a++){int i=28+a,m=v[42+2*a];gg[i]=v[43+2*a];I|=B(i);for(L x=gg[i];x;)gg[pop(x)]|=B(i);for(int q=0;q<4;q++)if(m>>q&1)N[q]|=B(i);}
 L cl[4]={I,E,(B(n)-1)&~(I|E|Z),Z};int tc[40],nn[40][4],cc[40][4];
 int pairs[40][40];Exact X;vector<int> lr[2];int qi[40][4],ni[40][4];
 for(int i=0;i<n;i++){
  int t=0;while(!(cl[t]&B(i)))t++;tc[i]=t;int m=0;for(int h=0;h<4;h++)if(N[h]&B(i))m|=1<<h;
  tag T;int role=3,c=-1;if(i>=24&&i<28)role=0,c=find(cor,cor+4,i)-cor;else{int co=0;for(int a=0;a<4;a++)if(gg[i]&B(cor[a]))co|=1<<a;
    if(pc(co)==2){role=1;for(c=0;c<4;c++)if(co==((1<<c)|(1<<((c+1)%4))))break;assert(c<4);}
    else if(pc(co)==1)role=2,c=__builtin_ctz(co);else assert(co==0);}
  T={role,c,m,t==0?-2:t==1?-1:0,t==0?1:t==3?-1:0};if(--popu[T]<0)return 0;
 }
 // only after template match
 nfr++;map<tag,int> fi;for(auto [T,ct]:popu)if(ct){assert(T[0]>=2);fi[T]=X.mk(ct);}
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)pairs[i][j]=pairs[j][i]=X.mk(2-int((gg[i]>>j)&1)-pc(gg[i]&gg[j]));
 for(int i=0;i<n;i++)for(int h=0;h<4;h++){cc[i][h]=Q[tc[i]][h]-pc(gg[i]&cl[h]);nn[i][h]=4+4*(int(!!(P[h]&B(i)))-int(!!(N[h]&B(i))))+pc(gg[i]&P[h])-pc(gg[i]&N[h]);qi[i][h]=X.mk(cc[i][h]);ni[i][h]=X.mk(nn[i][h]);}
 vector<L> opt[2];for(int d=0;d<2;d++)for(L x=gg[24+d];x;){int a=pop(x);for(L y=x;y;){int b=pop(y);if((gg[a]&B(b))||X.d[pairs[a][b]]!=1)continue;opt[d].push_back(B(a)|B(b));lr[d].push_back(pairs[a][b]);}}
 for(L l:opt[0])for(L r:opt[1]){if((l&(3ull<<26))!=(r&(3ull<<26)))continue;L near=l|r;int cap=(near&B(26))?1:(near&B(27))?3:-1;
  for(int ei=0;ei<(1<<k);ei++){L ne=near|((L)ei<<28);int it=pc(ne&I),tp=it==0?1:it==2?2:it==3?3:-1;if(tp<0)continue;bool ok=true;
   for(int j=0;j<4;j++)if(pc(ne&cl[j])>Q[tp][j])ok=false;if(!ok)continue;
   for(int i=0;i<n;i++)if(pc(ne&gg[i])+int(!!(ne&B(i)))>2)ok=false;if(!ok)continue;
   vector<int> pre;for(L a=ne;a;){int i=pop(a);if(!cc[i][tp])ok=false;pre.push_back(qi[i][tp]);for(L b=a;b;){int j=pop(b),ix=pairs[i][j];if(!X.d[ix])ok=false;pre.push_back(ix);}}
   if(!ok)continue;
   for(auto [T,ix]:fi){if(T[1]!=cap||T[3]!=-(tp==1)||T[4]!=-(tp==3))continue;int m=T[2];bool good=true;auto rs=pre;rs.push_back(ix);
    for(int h=0;h<4;h++){if(pc(ne&N[h])>4*(1-(m>>h&1))+pc(ne&P[h]))good=false;if(!(m>>h&1))continue;for(L x=ne;x;){int i=pop(x);if(!nn[i][h])good=false;rs.push_back(ni[i][h]);}}
    if(good)X.add(rs);
   }
  }
 }
 if(!possible(X,lr,0,8))return 1;
 if(out){cout<<"M "<<current_input<<" "<<spec_i<<" "<<X.d.size()<<" "<<X.col.size()<<"\n";for(int d:X.d)cout<<d<<" ";cout<<"\n";for(int j=0;j<X.col.size();j++){if(X.state[j]!=-1){cout<<"0\n";continue;}cout<<X.col[j].size();for(auto x:X.col[j])cout<<" "<<x;cout<<"\n";}}
 return 4;
}
long current_input; int spec_i;
int main(int argc,char**argv){out=argc>1;ifstream ff("Tpop");int ns;ff>>ns;for(int j=0;j<ns;j++){int ix,m;ff>>ix>>m;map<tag,int> S;while(m--){tag T;for(auto&a:T)ff>>a;int k;ff>>k;S[T]=k;}specs.push_back({ix,S});}
 string l;long a=0;while(getline(cin,l)){if(l.empty()||l[0]!='C')continue;stringstream ss(l.substr(2));vector<int>v;int t;while(ss>>t)v.push_back(t);bool yes=false;int matched=0;current_input=a;spec_i=-1;for(auto&[id,F]:specs){++spec_i;int k=0;try{k=solve(v,F);}catch(int){k=1;}hist[k]++;if(k){matched++;if(k==4)yes=true;}}
  if(yes){passes++;if(!out)cout<<l<<'\n';}if(!matched)empt++;if(++a%100==0)fprintf(stderr,"%ld %ld %ld %ld %ld %ld %ld\n",a,empt,nfr,passes,hist[1],hist[2],hist[3]);}
 fprintf(stderr,"BRANCH %ld depth %ld\n",branch_nodes,deep);fprintf(stderr,"END %ld %ld %ld %ld %ld %ld %ld\n",a,empt,nfr,passes,hist[1],hist[2],hist[3]);}
