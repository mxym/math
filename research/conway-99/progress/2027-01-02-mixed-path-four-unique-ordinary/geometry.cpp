#include<cstdint>
using U=uint64_t;inline int bc(U x){return __builtin_popcountll(x);}inline int lo(U x){return __builtin_ctzll(x);}
#include <vector>
#include <map>
#include <unordered_map>
#include <algorithm>
#include <climits>
#include <vector>
#include <algorithm>
#include <map>
static bool econ(int n,U T,U const*A,U const*G,U const*masks,U const*shore,int nf,std::map<U,int>*supply,std::vector<std::pair<U,int>>const&col,U const*ban){
 std::vector<U> pts;std::vector<int> initial;
 for(auto [u,k]:col){
  bool ok=true;for(U q=T;q;q&=q-1){int i=lo(q);if(bc(A[i]&u)>2-int(u>>i&1)){ok=false;break;}}if(ok){pts.push_back(u);initial.push_back(bc(u)>=3?1:k);}}
 int l=pts.size();std::vector<std::vector<int>> rows;std::vector<int> req;bool ok=true;
 auto put=[&](int rhs,auto test){if(rhs<0){ok=false;return;}std::vector<int> id;int sum=0;for(int j=0;j<l;j++)if(test(pts[j])){id.push_back(j);sum+=initial[j];}
  if(rhs>sum){ok=false;return;}if(!id.empty()){rows.push_back(id);req.push_back(rhs);}};
 put(99-bc(T),[](U u){return true;});
 for(int f=0;f<=nf;f++)for(auto [v,k]:supply[f])put(k,[&,f,v](U u){return (u&masks[f])==v;});
 for(U q=T;q;q&=q-1){int i=lo(q);U ii=q&-q;for(U t=q;t;t&=t-1){int j=lo(t);U mask=ii|(t&-t);put(i==j?14-bc(A[i]):2-int(A[i]>>j&1)-bc(A[i]&A[j]),[&](U u){return (u&mask)==mask;});}}
 std::vector<U> white(nf,0);
 for(int f=0;f<=nf;f++){
  U S=masks[f],P=shore[f];
  U wh=0,h2=0;for(U q=T&~S;q;q&=q-1){int i=lo(q),a=bc(A[i]&P);if(!a)wh|=q&-q;if(a==2)h2|=q&-q;}
  if(f!=nf)white[f]=wh;
  for(U q=T;q;q&=q-1){int i=lo(q);bool core=S>>i&1;int hi=bc(A[i]&P);U ib=1ULL<<i;
   if(f<nf||core||hi==2){
    int dark=f<nf?(core||hi==0?0:3):core?0:4;
    put(dark-bc(A[i]&wh),[S,ib](U v){return !(v&S)&&(v&ib);});
    if(f==nf)put((core?2:0)-bc(A[i]&h2),[P,ib](U v){return (v&ib)&&bc(v&P)==2;});
   }
  }
 }
 for(int f=0;f<nf;f++)for(int g=0;g<f;g++){
  int t=bc(masks[f]&masks[g]),u=bc(masks[f]&white[g]);int delta=3*t+5*u-12;
  if(delta%2!=0)return false;U S=masks[f]|masks[g];put(delta/2-bc(white[f]&white[g]),[S](U v){return (v&S)==0;});
 }
 if(!ok)return false;
 std::vector<std::vector<int>> conflict(l);for(int i=0;i<l;i++)for(int j=0;j<i;j++)if(bc(pts[i]&pts[j])>2){conflict[i].push_back(j);conflict[j].push_back(i);}
 int nodes=0;auto dfs=[&](auto&&self,std::vector<int> lb,std::vector<int> ub)->bool{
  if(++nodes>160)return true;int best=-1,bcost=INT_MAX;bool change;
  do{change=false;best=-1;bcost=INT_MAX;
   for(int r=0;r<int(rows.size());r++){int lo=0,hi=0,open=0;for(int j:rows[r]){lo+=lb[j];hi+=ub[j];open+=lb[j]!=ub[j];}
    if(lo>req[r]||hi<req[r])return false;
    if(lo<req[r]&&open>0&&open<bcost){best=r;bcost=open;}
    for(int j:rows[r]){int x=std::max(lb[j],req[r]-hi+ub[j]),y=std::min(ub[j],req[r]-lo+lb[j]);if(x>y)return false;
     if(x!=lb[j]||y!=ub[j]){change=true;lb[j]=x;ub[j]=y;}}
   }
   for(int j=0;j<l;j++)if(lb[j])for(int v:conflict[j])if(ub[v]){if(lb[v])return false;ub[v]=0;change=true;}
  }while(change);
  if(best<0)return true;
  for(int j:rows[best])if(ub[j]>lb[j]){auto L=lb;L[j]++;if(self(self,L,ub))return true;ub[j]=lb[j];}
  return false;};
 return dfs(dfs,std::vector<int>(l,0),initial);
}

static int more(int n,U const*G,U const*K,U const*F,int nf,int const*Z){
 const U all=(1ULL<<n)-1,D=65535;U S=0,ss[6]{};for(int f=0;f<nf;f++){ss[f]=F[2*f]|F[2*f+1];S|=ss[f];}
 const U T=S|D;
 struct R{U m;int w;};std::vector<std::vector<R>> dom(n);
 for(U q=T;q;q&=q-1){
  int i=lo(q);std::vector<U> rows{G[i]};U know=K[i];
  for(int f=0;f<nf;f++){U s=ss[f],p=F[2*f],v=F[2*f+1];if(know&s && (know&s)==s)continue;std::vector<U> next;
   for(U r:rows){auto add=[&](U x){if(!((x^r)&s&know))next.push_back(r|x);};add(0);for(U a=p;a;a&=a-1)for(U b=v;b;b&=b-1)add((a&-a)|(b&-b));}
   rows.swap(next);know|=s;if(rows.empty())return 0;
  }
  for(U r:rows){if(bc(r)>14)continue;int w=0;bool ok=true;
   for(int f=0;f<nf;f++)if(!((ss[f]>>i)&1)){
    int x=bc(r&F[2*f]),y=bc(r&F[2*f+1]);if(x!=y||x>1){ok=false;break;}if(!x)w|=1<<f;}
   for(U q=all;ok&&q;q&=q-1){int j=lo(q);if(i!=j&&bc(r&G[j])>2-int(r>>j&1))ok=false;}
   if(ok)dom[i].push_back({r,w});
  }
  if(dom[i].empty())return 0;
 }
 auto revise=[&](){
 bool change;do{change=false;
 for(U t=T;t;t&=t-1){int i=lo(t);auto&v=dom[i];
 for(int k=int(v.size())-1;k>=0;--k){R a=v[k];bool pass=true;
  for(U x=T&~(1ULL<<i);x;x&=x-1){int j=lo(x);bool edge=(a.m>>j)&1;bool t=false;for(R b:dom[j])if(edge==bool((b.m>>i)&1)&&bc(a.m&b.m)<=2-edge&&(!edge||!(a.w&b.w))){t=true;break;}if(!t){pass=false;break;}}
  if(!pass){v[k]=v.back();v.pop_back();change=true;}
 }if(v.empty())return false;}
 for(int f=0;f<nf;f++)for(int g=0;g<nf;g++)if(f!=g){U other=ss[g]&~ss[f],dark=0,could=0;
  for(U t=other;t;t&=t-1){int i=lo(t);bool wb=false,bb=false;for(auto a:dom[i]){if(a.w>>f&1)wb=true;else bb=true;}if(!bb)dark|=1ULL<<i;if(wb)could|=1ULL<<i;}
  int z=Z[f*nf+g],k=z==1?3:2,maximum=-1,minimum=99;
  for(int v:std::vector<int>{0,k})if((v!=0||z==0||z==4)&&bc(dark)<=v&&bc(could)>=v){maximum=std::max(maximum,v);minimum=std::min(minimum,v);}
  if(maximum<0)return false;
  for(U t=could&~dark;t;t&=t-1){int i=lo(t);auto &v=dom[i];for(int l=int(v.size())-1;l>=0;--l){bool w=v[l].w>>f&1;if(w&&bc(dark)==maximum||!w&&bc(could)==minimum){v[l]=v.back();v.pop_back();change=true;}}if(v.empty())return false;}
 }
 }while(change);return true;};
 auto ext=[&](){
 U A[60]{},masks[6]{},shore[6]{};std::map<U,int> supply[7],got[7];masks[nf]=D;shore[nf]=255;for(int f=0;f<nf;f++){masks[f]=ss[f];shore[f]=F[2*f];}
 for(U x=T;x;x&=x-1){int i=lo(x);A[i]=dom[i][0].m&T;}
 for(int f=0;f<=nf;f++){U s=masks[f],p=shore[f];supply[f][0]=f==nf?11:15;
  for(U a=p;a;a&=a-1)for(U b=s^p;b;b&=b-1)supply[f][(a&-a)|(b&-b)]=2-int(A[lo(a)]>>lo(b)&1);
  if(f==nf)for(int h=16;h<24;h++){U m=G[h]&D;++supply[f][m];for(U x=m&255;x;x&=x-1)for(U y=m&65280;y;y&=y-1)--supply[f][(x&-x)|(y&-y)];}
  for(U t=T&~s;t;t&=t-1)if(--supply[f][A[lo(t)]&s]<0)return false;
 }
 int req[60][60]{},have[60][60]{};U ban[60]{};
 for(U x=T;x;x&=x-1){int i=lo(x);req[i][i]=14-bc(A[i]);if(req[i][i]<0)return false;
  for(U y=x&(x-1);y;y&=y-1){int j=lo(y);req[i][j]=2-int(A[i]>>j&1)-bc(A[i]&A[j]);if(req[i][j]<0)return false;if(!req[i][j]){ban[i]|=1ULL<<j;ban[j]|=1ULL<<i;}}
 }
 std::vector<std::pair<U,int>> cols{{0,999}};U used=0;
 for(int h=0;h<=nf;h++){int f=h? h-1:nf;U s=masks[f],common=used&s;
  std::unordered_map<U,std::vector<std::pair<U,int>>> bins;for(auto [u,k]:supply[f])if(k)bins[u&common].push_back({u,k});
  std::vector<std::pair<U,int>> next;for(auto [u,k]:cols)for(auto [v,m]:bins[u&common]){U z=v|u;bool ok=true;
   for(U j=z;j;j&=j-1)if(ban[lo(j)]&z){ok=false;break;}
   if(ok)next.push_back({z,std::min(k,m)});}
  used|=s;cols.swap(next);
 }
 int cap=0;for(auto [u,k]:cols){bool ok=true;for(U q=T;q;q&=q-1){int i=lo(q);if(bc(A[i]&u)>2-int(u>>i&1)){ok=false;break;}}if(!ok)continue;
  int v=bc(u)>=3?1:k;cap+=v;for(int f=0;f<=nf;f++)got[f][u&masks[f]]+=v;
  for(U a=u;a;a&=a-1){int i=lo(a);for(U b=a;b;b&=b-1)have[i][lo(b)]+=v;}}
 if(cap<99-bc(T))return false;for(int f=0;f<=nf;f++)for(auto [v,k]:supply[f])if(got[f][v]<k)return false;
 for(U a=T;a;a&=a-1)for(U b=a;b;b&=b-1)if(have[lo(a)][lo(b)]<req[lo(a)][lo(b)])return false;return econ(n,T,A,G,masks,shore,nf,supply,cols,ban);
 };
 int cnt=0;
 auto dfs=[&](auto&&self)->bool{
  if(++cnt>1000)return true;if(!revise())return false;int x=-1,num=100000;
  for(U q=T;q;q&=q-1){int i=lo(q);int k=dom[i].size();if(k>1&&k<num){num=k;x=i;}}
  if(x<0)return ext();
  auto saved=dom;for(auto v:saved[x]){dom=saved;dom[x]={v};if(self(self))return true;}
  return false;};
 return dfs(dfs);
}

extern "C" int possible(int n,U*G,U*K,U const*F,int nf,int const*Z){
 if(n>=64)return 1;U all=(1ULL<<n)-1;for(int i=0;i<n;i++)K[i]|=1ULL<<i;bool change;
 do {change=false;
 auto no=[&](int i,U mask){mask&=all;if(mask&G[i])return false;U x=mask&~K[i];if(x)change=true;K[i]|=x;while(x){int k=lo(x);x&=x-1;K[k]|=1ULL<<i;}return true;};
 auto yes=[&](int i,U mask){mask&=all;if(mask&K[i]&~G[i])return false;U x=mask&~K[i];if(x)change=true;K[i]|=x;G[i]|=x;while(x){int k=lo(x);x&=x-1;K[k]|=1ULL<<i;G[k]|=1ULL<<i;}return true;};
 for(int i=0;i<n;i++){
  if(bc(G[i])>14)return 0;if(bc(G[i])==14&&!no(i,all&~G[i]))return 0;
  for(int j=0;j<i;j++){int c=bc(G[i]&G[j]);if(c>2-((G[i]>>j)&1))return 0;if(c==2&&!no(i,1ULL<<j))return 0;
   if(c==2-int((G[i]>>j)&1)){if(!no(i,G[j]&~G[i])||!no(j,G[i]&~G[j]))return 0;}}}
 for(int f=0;f<nf;f++){
  U P=F[2*f],Q=F[2*f+1],S=P|Q,blind=0,bright=0;
  for(U m=all&~S;m;){int i=lo(m);m&=m-1;U p=G[i]&P,q=G[i]&Q,pp=(p|(P&~K[i])),qq=(q|(Q&~K[i]));
   if(bc(p)>1||bc(q)>1)return 0;if(p&&!no(i,P&~p))return 0;if(q&&!no(i,Q&~q))return 0;
   if(!pp||!qq){blind|=1ULL<<i;if(!no(i,S))return 0;continue;}if(p||q){bright|=1ULL<<i;if(bc(pp)==1&&!yes(i,pp))return 0;if(bc(qq)==1&&!yes(i,qq))return 0;}}
  for(int g=0;g<nf;g++)if(f!=g){U M=(F[2*g]|F[2*g+1])&~S;int z=Z[f*nf+g],cap=z==1?3:2;int low=bc(blind&M),up=bc(M&~bright);
   if(low>cap)return 0;if((z==1||z==2||low>0)&&up<cap)return 0;
   if((z==1||z==2||low>0)&&up==cap){for(U m=M&~bright;m;m&=m-1){int i=lo(m);blind|=1ULL<<i;if(!no(i,S))return 0;}}
   if(bc(blind&M)==cap)for(U m=M&~blind;m;m&=m-1){int i=lo(m);U pp=P&(G[i]|~K[i]),qq=Q&(G[i]|~K[i]);if(!pp||!qq)return 0;if(bc(pp)==1&&!yes(i,pp))return 0;if(bc(qq)==1&&!yes(i,qq))return 0;}
  }
  if(bc(blind)>15)return 0;for(U m=blind;m;m&=m-1)if(!no(lo(m),blind))return 0;
 }
 }while(change);return more(n,G,K,F,nf,Z);
}
