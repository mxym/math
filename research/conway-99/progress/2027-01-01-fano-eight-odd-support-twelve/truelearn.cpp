#include<bits/stdc++.h>
using namespace std;
// Independent certificate finder, not relied upon by the RUP checker.
struct Solver{
 int n,tick=0,hdr=0,conf=0,gen=0;double inc=1;
 vector<vector<int>> c,w;
 vector<int>tr,rs,dl,pos,st,seen,phase;vector<signed char> val;vector<double>act;
 priority_queue<pair<double,int>>heap;
 Solver(int n):n(n),w(2*n+2),rs(n+1,-1),dl(n+1),pos(n+1),seen(n+1),phase(n+1,-1),val(n+1),act(n+1){}
 int id(int l){return 2*abs(l)+(l<0);}int v(int l){return l<0?-val[-l]:val[l];}
 void bump(int a){act[a]+=inc;if(act[a]>1e80){for(int i=1;i<=n;i++)act[i]*=1e-80;inc*=1e-80;refill();}if(!val[a])heap.push({act[a],-a});}
 void refill(){heap={};for(int i=1;i<=n;i++)if(!val[i])heap.push({act[i],-i});}
 bool put(int l,int r){if(v(l))return v(l)==1;int a=abs(l);val[a]=phase[a]=(l>0?1:-1);rs[a]=r;dl[a]=st.size();pos[a]=tr.size();tr.push_back(l);return true;}
 int add(vector<int> row,bool orig){if(orig){sort(row.begin(),row.end());row.erase(unique(row.begin(),row.end()),row.end());}
  int ci=c.size();c.push_back(move(row));auto&z=c.back();
  if(z.size()>=2){w[id(z[0])].push_back(ci);w[id(z[1])].push_back(ci);}
  return ci;
 }
 int prop(){while(hdr<(int)tr.size()){int notl=-tr[hdr++];auto&ls=w[id(notl)];for(size_t j=0;j<ls.size();){
 int ci=ls[j];auto&z=c[ci];if(z[0]==notl)swap(z[0],z[1]);assert(z[1]==notl);
 if(v(z[0])>0){j++;continue;}size_t k=2;while(k<z.size()&&v(z[k])<0)++k;
 if(k<z.size()){swap(z[1],z[k]);w[id(z[1])].push_back(ci);ls[j]=ls.back();ls.pop_back();continue;}
 if(!put(z[0],ci))return ci;++j;}}return -1;}
 void undo(int d){if((int)st.size()<=d)return;int sz=st[d];while((int)tr.size()>sz){int a=abs(tr.back());tr.pop_back();val[a]=0;heap.push({act[a],-a});}hdr=min(hdr,sz);st.resize(d);}
 pair<vector<int>,int> learnt(int ci){++gen;int todo=0,j=tr.size(),last=0;vector<int>z(1,0);int lev=st.size();
  do{assert(ci>=0);for(int l:c[ci]){int a=abs(l);if(a==abs(last)||seen[a]==gen||!dl[a])continue;seen[a]=gen;bump(a);if(dl[a]==lev)todo++;else z.push_back(l);}
    do{assert(j>0);last=tr[--j];}while(seen[abs(last)]!=gen);ci=rs[abs(last)];--todo;
  }while(todo);
  z[0]=-last;
  // Delete directly redundant literals (their reasons only depend on kept, earlier-assigned literals).
  size_t t=1;for(size_t k=1;k<z.size();k++){int a=abs(z[k]),r=rs[a];bool red=r>=0;
   if(red)for(int l:c[r])if(abs(l)!=a&&dl[abs(l)]&&seen[abs(l)]!=gen){red=false;break;}
   if(!red)z[t++]=z[k];}z.resize(t);
  int bt=0,bj=1;for(int k=1;k<(int)z.size();k++)if(dl[abs(z[k])]>bt)bt=dl[abs(z[k])],bj=k;if(z.size()>1)swap(z[1],z[bj]);return {z,bt};
 }
 bool run(int maxc){refill();int restart=150,next=150;
 for(;;){int ci=prop();
 if(ci>=0){conf++;if(st.empty()){cout<<"0\n";return true;}auto [z,bt]=learnt(ci);undo(bt);for(int v:z)cout<<v<<" ";cout<<"0\n";
 int nr=add(z,false);if(!put(z[0],nr))throw runtime_error("learnt assertion");inc/=0.95;
 if(conf>maxc)throw runtime_error("search limit; not a disproof");continue;}
 if(conf>=next){undo(0);restart=restart*105/100+1;next=conf+restart;if(heap.size()>20u*n)refill();continue;}
 int a=0;while(heap.size()){auto t=heap.top();heap.pop();a=-t.second;if(!val[a]&&act[a]==t.first)break;a=0;}
 if(!a)return false;st.push_back(tr.size());put(phase[a]*a,-1);
 }}
};
int main(int ac,char**av){ios::sync_with_stdio(false);cin.tie(nullptr);string s,t;int n,m;cin>>s>>t>>n>>m;assert(s=="p"&&t=="cnf");Solver S(n);
 for(int i=0;i<m;i++){vector<int>z;int x;while(cin>>x&&x)z.push_back(x);int ci=S.add(z,true);if(z.empty()||z.size()==1&&!S.put(z[0],ci)){cout<<"0\n";return 0;}}bool uns=S.run(ac>1?atoi(av[1]):1000000);cerr<<"conflicts="<<S.conf<<" unsat="<<uns<<"\n";return uns?0:2;}
