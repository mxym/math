#include <cstdio>
#include <cmath>
#include <iostream>
#include <set>
#include <cstdlib>
#include <cassert>
#include <array>
#include <vector>
#include <map>
#include <algorithm>
#include <cstdint>
using namespace std;
using U=uint32_t; U B(int i){return 1u<<i;} int pc(U x){return __builtin_popcount(x);} int pop(U&x){int i=__builtin_ctz(x);x&=x-1;return i;}
int cor[4]={24,26,25,27};const U leaves=3|(3u<<12);U wing(int c){assert(c%2==0);return 4092u<<(6*c);}
struct F{array<int,4> h;array<int,6> far;};
map<array<int,3>,vector<F>> Fs;
array<int,2> pa[6];U g[28],neg[4],pos[4]; int freep[28][28];U allex[3][16384];vector<U> ext[3];
struct Types {U zero,I,E,Ep;int k;}; long long ct[12]{};
int enc(U ep,U em,U n[4]){vector<int> y;for(U m=ep;m;)pop(m),y.push_back(0);for(U m=em;m;){int x=pop(m),mask=0;for(int h=0;h<4;h++)if(n[h]&B(x))mask|=1<<h;y.push_back(mask);}sort(y.begin(),y.end());return y.size()*256+(y.size()?y[0]:0)+(y.size()>1?16*y[1]:0);}
struct extE {int c,m,w;};
int norm(int x){return (x>>8)&3;}
using ll=unsigned long long;
ll visit=0,leaf=0,trunc0=0,pass8=0; vector<vector<U>> *Eop;
int initD[28],added[28],addedP[28],pp[28],nnI[28];
U EP0,Em0,Is,Eu,selected[8];uint8_t liveP[8];int residual[28][28];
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


using LL=unsigned long long;
LL b64(int i){return 1ull<<i;}int pp64(LL S){return __builtin_popcountll(S);}int po64(LL &S){int i=__builtin_ctzll(S);S&=S-1;return i;}
F fcur;vector<extE> ecur;long long ex_calls=0,ex_live=0,ex_opc=0;int branchcap=0;long long timec=0;

bool certifiedNegative(int n,int A[42][42]){
 double L[42][42]{},d[42]{},x[42]{};long long w[42];for(int i=0;i<n;i++){
  for(int j=0;j<i;j++){double v=A[i][j];for(int k=0;k<j;k++)v-=L[i][k]*L[j][k]*d[k];
   L[i][j]=d[j]>1e-8?v/d[j]:0;}
  double v=A[i][i];for(int j=0;j<i;j++)v-=L[i][j]*L[i][j]*d[j];
  if(v>=-1e-7){d[i]=v>1e-8?v:0;continue;}
  x[i]=1;double mx=1;for(int j=i-1;j>=0;j--){x[j]=0;for(int k=j+1;k<=i;k++)x[j]-=L[k][j]*x[k];mx=std::max(mx,std::abs(x[j]));}
  for(const int scale:{16,256,4096,65536,1048576,67108864}){
   for(int j=0;j<=i;j++)w[j]=llround(x[j]*scale/mx);__int128 val=0;
   for(int j=0;j<=i;j++){val+=(__int128)A[j][j]*w[j]*w[j];for(int k=0;k<j;k++)val+=(__int128)2*A[j][k]*w[j]*w[k];}
   if(val<0)return true;
  }
  // No contradictory integer witness found: never use floating-point sign by itself.
  return false;
 }return false;
}
long negbase=0,negfill=0;int gm8[42][42];
void gramset(F &f){int n=26,tab[4][16]{};for(int c=0;c<4;c++){int l=norm(f.h[c]),p=0;for(int j=0;j<l;j++){int m=f.h[c]>>(4*j)&15;tab[c][m]++;p+=!m;}int tr=15^(1<<((c+2)%4));tab[c][tr]+=2+p-l/2;}
 vector<int> ii;for(int i=0;i<28;i++)if(i!=24&&i!=25)ii.push_back(i);for(int a=0;a<n;a++){int i=ii[a];for(int b=0;b<n;b++)gm8[a][b]=27*(a==b)+1-9*int(g[i]>>ii[b]&1);for(int h=0;h<4;h++)gm8[n+h][a]=gm8[a][n+h]=14+63*(int(pos[h]>>i&1)-int(neg[h]>>i&1));}
 for(int j=0;j<6;j++){int a=pa[j][0],b=pa[j][1],m=(1<<a)|(1<<b),ip=4+((a-b)%2?-2:2)+f.far[j];for(int c=0;c<4;c++)for(int z=0;z<16;z++)if((m&z)==m)ip+=tab[c][z];gm8[n+a][n+b]=gm8[n+b][n+a]=63*ip-308;}
 for(int j=0;j<4;j++)gm8[n+j][n+j]=63*26-308;}
bool failfill(int use,int k){int n=30;for(int h=0;h<k;h++)if(use>>h&1){int q=0;for(int i=0;i<28;i++)if(i!=24&&i!=25){gm8[q][n]=gm8[n][q]=1-9*int(selected[h]>>i&1);q++;}for(int i=0;i<4;i++){gm8[q][n]=gm8[n][q]=14-63*int(ecur[h].m>>i&1);q++;}for(;q<n;q++)gm8[n][q]=gm8[q][n]=1;gm8[n][n]=28;n++;}return certifiedNegative(n,gm8);}

bool outer8(){
 if(failfill((1<<(int)ecur.size())-1,ecur.size())){++negfill;return false;}++ex_calls;const int k=ecur.size(),n=28+k;LL gg[40]{},e=Eu,ip=EP0,ii=Is,br=0,nn[4]{},pp[4]{};for(int i=0;i<4;i++){nn[i]=neg[i];pp[i]=pos[i];}
 for(int i=0;i<28;i++)gg[i]=g[i];
 for(int h=0;h<k;h++){int x=28+h;e|=b64(x);if(ecur[h].w)ip|=b64(x);for(int j=0;j<4;j++)if(ecur[h].m>>j&1)nn[j]|=b64(x);gg[x]=selected[h];for(LL z=gg[x];z;)gg[po64(z)]|=b64(x);}
 int q[40][3]{},nr[40][4]{},cr[40][3]{},pr[40][40]{},ng[40][4]{},deg_i[40]{},deg_b[40]{},d0[40]{};
 for(int i=0;i<n;i++)if(pp64(gg[i]&e)==2)br|=b64(i);
 Exact X;vector<int>lr[2];using tag=array<int,2>;map<tag,int> specs;
 for(int h:{1,3}){
  int es=fcur.h[h],npos=0,no=norm(es);int counts[4];for(int j=0;j<4;j++)counts[j]=h==j?4:(h-j)%2?5:0;
  for(int j=0;j<no;j++){int m=(es>>(4*j))&15;npos+=!m;for(int l=0;l<4;l++)counts[l]-=m>>l&1;}
  int mi=15^(1<<((h+2)%4)),ni=2+npos-no/2;specs[{h,mi}]=ni;for(int j=0;j<4;j++)if(h!=(j+2)%4)specs[{h,1<<j}]=counts[j]-ni;
 }
 int ys[4]={5,5,5,5},nfi=0;for(int j=0;j<6;j++){int m=0;for(int h:pa[j]){m|=1<<h;ys[h]-=fcur.far[j];}specs[{-1,m}]=fcur.far[j];nfi+=fcur.far[j];}
 specs[{-1,0}]=51-nfi-ys[0]-ys[1]-ys[2]-ys[3];map<tag,int>T;for(auto [a,s]:specs)if(s)T[a]=X.mk(s);
 vector<LL> pairs[2];
 for(int i=0;i<n;i++){
  int ne=pp64(gg[i]&e),np=pp64(gg[i]&ip);int w=e&b64(i)?((ip&b64(i))?1:-1):ii&b64(i)?-2:0;
  if(ne!=(e&b64(i)?0:2*int(!!(br&b64(i)))))throw 1;
  q[i][0]=d0[i]=14-pp64(gg[i]);q[i][1]=deg_i[i]=4+2*w+np-ne/2-pp64(gg[i]&ii);q[i][2]=deg_b[i]=(e&b64(i)?14:br&b64(i)?7:8)-pp64(gg[i]&br);
  for(int h=0;h<3;h++)cr[i][h]=X.mk(q[i][h]);
  for(int h=0;h<4;h++){ng[i][h]=4+4*(int(!!(pp[h]&b64(i)))-int(!!(nn[h]&b64(i))))+pp64(gg[i]&pp[h])-pp64(gg[i]&nn[h]);nr[i][h]=X.mk(ng[i][h]);}
  for(int j=0;j<i;j++)pr[i][j]=pr[j][i]=X.mk(2-int(gg[i]>>j&1)-pp64(gg[i]&gg[j]));
 }
 for(int d=0;d<2;d++)for(LL z=gg[24+d];z;){int i=po64(z);for(LL v=z;v;){int j=po64(v);if((gg[i]&b64(j))||X.d[pr[i][j]]!=1)continue;pairs[d].push_back(b64(i)|b64(j));lr[d].push_back(pr[i][j]);}}
 for(LL l:pairs[0])for(LL r:pairs[1]){
  if((l^r)&(3ull<<26))continue;LL near=l|r;int cap=near&b64(26)?1:near&b64(27)?3:-1;
  for(int s=0;s<1<<k;s++){LL v=near|((LL)s<<28);int ne=pp64(v&e),np=pp64(v&ip);if(ne!=0&&ne!=2)continue;bool good=true;
   for(int i=0;i<n;i++)if(pp64(v&gg[i])+int(!!(v&b64(i)))>2)good=false;
   if(!good)continue;int db=ne?7:8;if(pp64(v&br)>db||pp64(v&~(br|e))>14-db-ne)continue;
   vector<int> pre;for(LL z=v;z;){int i=po64(z);if(!d0[i]||ne&&!deg_b[i]||!ne&&d0[i]==deg_b[i])good=false;pre.push_back(cr[i][0]);if(ne)pre.push_back(cr[i][2]);for(LL y=z;y;){int j=po64(y);if(!X.d[pr[i][j]])good=false;pre.push_back(pr[i][j]);}}if(!good)continue;
   for(auto[tt,jx]:T){int c=tt[0],m=tt[1];if(c!=cap)continue;int w=cap<0?-__builtin_popcount(m):1-__builtin_popcount(m);assert(w==0||w==-2);if(w==-2&&np<ne/2)continue;int di=4+2*w+np-ne/2;if(pp64(v&ii)>di||pp64(v&~ii)>14-di)continue;
    bool ok=true;auto rs=pre;rs.push_back(jx);for(LL z=v;z;){int i=po64(z);if(w==-2){if(!deg_i[i])ok=false;rs.push_back(cr[i][1]);}else if(d0[i]==deg_i[i])ok=false;}
    for(int h=0;h<4;h++){
     int i0=4*(1-int(m>>h&1))+pp64(v&pp[h]);if(pp64(v&nn[h])>i0||pp64(v&~nn[h])>14-i0)ok=false;
     for(LL z=v;z;){int i=po64(z);if(m>>h&1){if(!ng[i][h])ok=false;rs.push_back(nr[i][h]);}else if(ng[i][h]==d0[i])ok=false;}
    }
    if(ok)X.add(rs);
   }
  }
 }
 ex_opc+=X.col.size();if(!possible(X,lr,0,branchcap))return false;
 ++ex_live;return true;
}

static bool dfs8(int used,int dep,int size,bool any,int&cost,int budget){
 if(++cost>budget){++trunc0;return true;}++visit;
 if(dep==size){++leaf;U br=0;
  for(int i=0;i<28;i++){
   int n=initD[i]+added[i],p=pp[i]+addedP[i];
   if(n==1)return false;if(n==2)br|=B(i);
   if((Is&B(i))&&(n==2&&!p||nnI[i]>(n==2&&p==2)))return false;
   if(!( (Eu|Is)&B(i))&&nnI[i]>4+p-n/2)return false;
  }
  for(int i=0;i<28;i++)if(pc(g[i]&br)>((Eu&B(i))?14:(br&B(i))?7:8))return false;
  for(int j=0;j<size;j++)if(pc(selected[j]&br)!=pc(selected[j]))return false;
  ++pass8;try{return outer8();}catch(int){return false;}
 }
 U sat=0,must=0,zpos=0,zneg=0;
 for(int i=0;i<28;i++){int n=initD[i]+added[i],p=pp[i]+addedP[i];if(n==1)must|=B(i);if(n>=2)sat|=B(i);
  if((Is&B(i))&&(nnI[i]||n-p>0))zneg|=B(i); // paired I or one observed E- cannot accept another E-
 } // zpos intentionally empty; PP and PM in either wing remain possible
 if(pc(must)>4*(size-dep))return false;
 int seen[28]={},nopts[8]={},best=100000,bg=-1,bv=-1;
 vector<U> val[8];
 for(int h=0;h<size;h++)if(!(used>>h&1)){
  for(U S:(*Eop)[h]){bool order=1;for(int a=0;a<size;a++)if((used>>a&1)&&ecur[h].c==ecur[a].c&&ecur[h].m==ecur[a].m&&((a<h)!=(selected[a]<S)))order=false;if(!order)continue;if(S&(sat|(liveP[h]?zpos:zneg)))continue;if(dep+1==size&&must&~S)continue;
   bool ok=true;for(U m=S;m&&ok;){int i=pop(m);for(U j=m;j;)if(!residual[i][pop(j)])ok=false;}if(!ok)continue;
   for(int a=0;a<size&&ok;a++)if((used>>a&1)&&pc(selected[a]&S)>2)ok=false;if(!ok)continue;
   for(U m=must&S;m;)seen[pop(m)]++;val[h].push_back(S);
  }
  if(val[h].empty())return false;if((int)val[h].size()<best){best=val[h].size();bg=h;}
 }
 for(U m=must;m;){int v=pop(m);if(!seen[v])return false;if(seen[v]<best){best=seen[v];bv=v;}}
 for(int h=0;h<size;h++)if(!(used>>h&1)&&(bv>=0||h==bg))for(U S:val[h]){
  if(bv>=0&&!(S&B(bv)))continue;
  selected[h]=S;for(U m=S;m;){int i=pop(m);++added[i];addedP[i]+=liveP[h];for(U j=m;j;){int z=pop(j);--residual[i][z];--residual[z][i];}}
  bool ok=dfs8(used|1<<h,dep+1,size,any,cost,budget);
  for(U m=S;m;){int i=pop(m);--added[i];addedP[i]-=liveP[h];for(U j=m;j;){int z=pop(j);++residual[i][z];++residual[z][i];}}
  if(ok)return true;
 }
 return false;
}

void ck(int r,U b1,U b3){
 vector<Types> opts[2];U nl=0;for(U l=leaves;l;)nl|=g[pop(l)];U v[2];for(int s=0;s<2;s++){v[s]=wing(2*s);U t=v[s]&~nl;
 for(U x=t;x;x=(x-1)&t)if(pc(x)==4){bool ok=1;for(U z=x;z;){int k=pop(z);if(g[k]&z)ok=0;}if(!ok)continue;
 U p=v[s]&~(x|b1|b3),i=v[s]&x&b1&b3,e=v[s]&~(x^b1^b3);if(pc(e)!=0&&pc(e)!=2)continue;
 if(e&nl)continue;U nn[4]={s?0:x,b1,s?x:0,b3};int k=enc(p,e&~p,nn);
 opts[s].push_back({x,i,e,p,k});}}
 for(auto&x:opts[0])for(auto&y:opts[1]){
 auto it=Fs.find({x.k,y.k,r});if(it==Fs.end())continue;
 neg[0]=leaves|B(25)|x.zero;neg[1]=b1;neg[2]=leaves|B(24)|y.zero;neg[3]=b3;
 U E=x.E|y.E,Ip=leaves|x.I|y.I,Ep=x.Ep|y.Ep,Em=E&~Ep;
 bool ok=1;int mv[28],ni[28],di[28];U forb=E|leaves;
 for(int v=0;v<28;v++){int a=pc(g[v]&E),b=pc(g[v]&Ep),i=pc(g[v]&Ip);
  if(a>2||((E&B(v))&&a)||((leaves&B(v))&&a)||((Ip&B(v))&&(i>1||pc(g[v]&Em)>1||((g[v]&Em)&&i))))ok=0;
  if(i>(Ep&B(v)?6:Em&B(v)?2:Ip&B(v)?1:5))ok=0;
  if(a==2||E&B(v)||leaves&B(v))forb|=B(v);mv[v]=a;ni[v]=b;di[v]=i;
  for(int h=0;h<4;h++)if(pc(g[v]&neg[h])>4+4*((int)(pos[h]>>v&1)-(int)(neg[h]>>v&1))+pc(g[v]&pos[h]))ok=0;
 }if(!ok)continue;++ct[0];
 U ab[3][16][2]{};vector<U> R[3][16][2]; // options by c=P,Q,far; mask only E+ or E− as given
 for(int z=0;z<3;z++)for(U ne:ext[z]){if(ne&forb)continue;int c=z==2?-1:1+z*2,qnt=pc(ne&Ip);
  for(int m=0;m<16;m++){if(z==2?pc(m)!=1:(m!=0&&(pc(m)!=2||(m>>( (c+2)%4)&1))))continue;bool yes=true;int p=!m;
   if(qnt>(p?6:2))continue;for(int h=0;h<4;h++){
    if(pc(ne&neg[h])>4*(1-(m>>h&1))+pc(ne&pos[h]))yes=0;
    if(m>>h&1)for(U nn=ne;nn;){int v=pop(nn);if(pc(g[v]&neg[h])==4+4*((int)(pos[h]>>v&1)-(int)(neg[h]>>v&1))+pc(g[v]&pos[h]))yes=0;}
   }
   if(!p)for(U n=ne&Ip;n;){int v=pop(n);if(di[v]||g[v]&Em)yes=false;}
   if(yes)R[z][m][p].push_back(ne);
  }
 }
 for(auto &F:it->second){++ct[1];int y[4]={5,5,5,5};for(int i=0;i<6;i++)for(int a:pa[i])y[a]-=F.far[i];vector<extE> ev;
  for(int z=0;z<2;z++){int h=F.h[1+2*z];for(int j=0;j<norm(h);j++){int m=h>>(4*j)&15;ev.push_back({z,m,!m});}}
  for(int h=0;h<4;h++)for(int a=0;a<y[h];a++)ev.push_back({2,1<<h,0});assert((int)ev.size()+pc(E)==8);
  if(any_of(ev.begin(),ev.end(),[&](extE e){return R[e.c][e.m][e.w].empty();}))continue;
  // Check optimistically possible pair hits with only 8 E. For each core site's final ev-neighborhood, count available E per sign.
  bool good=1;
  for(int v=0;v<28;v++){
   int mayP=0,mayM=0;
   for(auto e:ev){U any=0;for(auto ns:R[e.c][e.m][e.w])if(ns&B(v)){any=1;break;}if(any){if(e.w)mayP++;else mayM++;}}
   if(mv[v]==1&&!mayP&&!mayM)good=0;
   if((Ip&B(v))&&di[v]&&ni[v]+mayP<2)good=0;
  }if(!good)continue;ct[2]++;
    Eu=E;Is=Ip;EP0=Ep;fcur=F;ecur=ev;std::copy(mv,mv+28,initD);std::copy(ni,ni+28,pp);std::copy(di,di+28,nnI);
    for(int v=0;v<28;v++)for(int j=0;j<28;j++)residual[v][j]=freep[v][j];
    vector<vector<U>> bins;for(int h=0;h<(int)ev.size();h++){auto e=ev[h];bins.push_back(R[e.c][e.m][e.w]);liveP[h]=e.w;}
    gramset(F);if(certifiedNegative(30,gm8)){++negbase;continue;}bool badbin=0;for(int h=0;h<(int)ev.size();h++){vector<U> ns;for(U S:bins[h]){selected[h]=S;if(!failfill(1<<h,ev.size()))ns.push_back(S);}bins[h].swap(ns);if(bins[h].empty())badbin=1;}if(badbin){++negfill;continue;}Eop=&bins;int cost=0;if(dfs8(0,0,ev.size(),true,cost,20000))ct[3+pc(Ep)]++;

 }
 }}
int main(int argc,char**argv){if(getenv("D8"))branchcap=atoi(getenv("D8"));FILE*f=fopen(getenv("O8F")?getenv("O8F"):"o8.frames","r");F u;while(fscanf(f,"%d",&u.h[0])==1){for(int i=1;i<4;i++)assert(fscanf(f,"%d",&u.h[i])==1);for(int &ff:u.far)assert(fscanf(f,"%d",&ff)==1);Fs[{u.h[0],u.h[2],u.far[4]}].push_back(u);}assert(!Fs.empty());int c=0;for(int i=0;i<4;i++){pos[i]=B(cor[(i+1)%4])|B(cor[(i+3)%4]);for(int j=i+1;j<4;j++)pa[c++]={i,j};}
 int id,x,y,s,r,n=0;U b1,b3;while(scanf("%d%d%d%d%d",&id,&x,&y,&s,&r)==5){for(auto &x:g)scanf("%u",&x);scanf("%u%u",&b1,&b3);++n;if(getenv("N8")&&n>atoi(getenv("N8")))break;
 if(argc>1&&id!=atoi(argv[1]))continue;if(getenv("ROWMOD")&&n%atoi(getenv("ROWMOD"))!=atoi(getenv("ROWRES")))continue;
 for(int z=0;z<3;z++)ext[z].clear();
 for(int i=0;i<28;i++)for(int j=0;j<i;j++)freep[i][j]=freep[j][i]=2-(g[i]>>j&1)-pc(g[i]&g[j]);
 for(U a=g[24];a;){int i=pop(a);for(U b=a;b;){int j=pop(b);if((g[i]&B(j))||freep[i][j]!=1)continue;U L=B(i)|B(j);
 for(U c=g[25];c;){int q=pop(c);for(U d=c;d;){int w=pop(d);if((g[q]&B(w))||freep[q][w]!=1)continue;U K=B(q)|B(w);
 if(((L^K)&(3u<<26))||((L|K)&leaves))continue;U ns=L|K;bool ok=1;
 for(U m=ns;m;){int v=pop(m);for(U x=m;x;)if(!freep[v][pop(x)])ok=0;}
 for(int v=0;v<28;v++)if(pc(g[v]&ns)+(ns>>v&1)>2)ok=0;if(ok)ext[L&B(26)?0:L&B(27)?1:2].push_back(ns);
 }}}}
 ck(r,b1,b3);
 if(n%1000==0){fprintf(stderr,"fullO %lld negative %ld/%ld outer %lld live %lld truncated %llu\n",leaf,negbase,negfill,ex_calls,ex_live,trunc0);fprintf(stderr,"%d %d %lld %lld %lld\n",n,id,ct[0],ct[1],ct[2]);fflush(stderr);}
 }printf("END %d ",n);for(auto x:ct)printf(" %lld",x);printf(" cover %lld live %lld options %lld\n",ex_calls,ex_live,ex_opc);printf("negative %ld %ld\n",negbase,negfill);printf("DFS %llu leaf %llu pass %llu TIME %llu\n",visit,leaf,pass8,trunc0);}
