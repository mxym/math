#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using V=array<int,16>;using G=array<U,33>;struct A1{int x,y,z,H[2];};struct Hf{U h;vector<array<U,26>> B;};struct Board{array<U,18>K;array<Hf,3>V;};
using Arm=array<int,32>;using J=pair<G,int>;
U bit(int i){return U(1)<<i;}int pc(U a){return __builtin_popcountll(a);}int lo(U a){assert(a);return __builtin_ctzll(a);}
vector<int> ids(U a){vector<int>v;while(a){v.push_back(lo(a));a&=a-1;}return v;}
vector<Board>bs;
vector<vector<int>> cycles(const vector<int>&P,const U* A,int x){vector<vector<int>>q;for(int y:P)if(y!=x && pc(A[x]&A[y])==1){vector<int>l{x,y};bool ok=1;while(l.size()<8){vector<int>j;for(int t:P)if(t!=l.back()&&t!=l[l.size()-2]&&pc(A[t]&A[l.back()])==1)j.push_back(t);if(j.size()!=1||find(l.begin(),l.end(),j[0])!=l.end()){ok=0;break;}l.push_back(j[0]);}if(ok&&pc(A[x]&A[l.back()])==1)q.push_back(l);}return q;}
struct Op {int n;array<int,8> f;U a[8];};
vector<Op> ops(const Hf&h){vector<Op>o;U P=(h.h&511)|(15ull<<18),M=(h.h&(511<<9))|(15ull<<22);int idx=0;
for(auto&A:h.B){Op r;r.n=idx++;array<U,26>K;for(int i=0;i<26;i++)K[i]=A[i]&(P|M);
if(cycles(ids(P),K.data(),lo(P)).empty())continue;
for(int i=0;i<8;i++){r.f[i]=A[18+i]&((1<<18)-1);r.a[i]=A[18+i]>>18;}o.push_back(r);}return o;}
bool singletwo(const Board&bo,const Op&a,const Op&b,int i,int j){
 U e[34]={};copy(bo.K.begin(),bo.K.end(),e);
 int m[8];for(int k=0;k<8;k++)m[k]=j>=0&&k==j?18+i:26+k;
 for(int k=0;k<8;k++){int x=18+k,y=m[k];e[x]|=U(a.f[k])|(a.a[k]<<18);e[y]|=U(b.f[k]);
 for(U f=a.f[k];f;f&=f-1)e[lo(f)]|=bit(x);for(U f=b.f[k];f;f&=f-1)e[lo(f)]|=bit(y);for(U f=b.a[k];f;f&=f-1)e[y]|=bit(m[lo(f)]);}
 for(int k=0;k<34;k++)for(int v=0;v<k;v++)if(pc(e[k]&e[v])>2-int(e[k]>>v&1))return false;return true;}
long cert34=0,cert42=0,psd42=0;
bool negwitness(const U* rows,int n){
 double L[42][42]={},D[42];
 for(int k=0;k<n;k++){
  double d=28;
  for(int i=0;i<k;i++)d-=L[k][i]*L[k][i]*D[i];
  if(!isfinite(d)||fabs(d)<1e-8)return false;
  if(d<0){
   double x[42]={};x[k]=1;double m=1;for(int i=k-1;i>=0;i--){for(int j=i+1;j<=k;j++)x[i]-=L[j][i]*x[j];m=max(m,abs(x[i]));}if(!isfinite(m))return false;
   long long z[42]={},s=0,C=0;
   for(int i=0;i<=k;i++){z[i]=llround(x[i]*(10000/m));s+=z[i];C+=27*z[i]*z[i];for(U w=rows[i]&(bit(i)-1);w;w&=w-1)C-=18*z[i]*z[lo(w)];}return C+s*s<0;}
  D[k]=d;for(int j=k+1;j<n;j++){double r=1-9*int(rows[j]>>k&1);for(int i=0;i<k;i++)r-=L[j][i]*L[k][i]*D[i];L[j][k]=r/d;}
 }
 return false;
}

struct Twogate{
 U u[34],fp[4],fm[4],hi[4]={},sup[4]={};int pp[2][8],k;vector<unsigned long long> V[34]; U fixed=0,sol[34]={};long visits=0;
 bool crossokay(int x,U a,int y,U b){
  int f=a>>y&1;if(f!=int(b>>x&1)||pc(a&b)>2-f)return false;
  for(int t=0;t<4;t++)if((t%2||f)&&!((sup[t]>>x|sup[t]>>y)&1)&&pc(a&fp[t])==(t%2?3:2)&&pc(b&fp[t])==(t%2?3:2))return false;
  return true;
 }
 bool rec(){
  visits++;if(pc(fixed)==k){if(negwitness(sol,k)){cert34++;return false;}return true;}
  int v=-1;vector<U> B;
  for(U s=(bit(k)-1)^fixed;s;s&=s-1){int x=lo(s);vector<U> tmp;
   for(U r:V[x]){bool ok=true;for(U t=fixed;t;t&=t-1){int y=lo(t);if(!crossokay(x,r,y,sol[y])){ok=false;break;}}
   if(ok){tmp.push_back(r);if(v>=0&&tmp.size()>=B.size())break;}}
   if(tmp.empty())return false;if(v<0||tmp.size()<B.size()){v=x;B=move(tmp);if(B.size()==1)break;}}
  fixed|=bit(v);for(U r:B){sol[v]=r;if(rec())return true;}fixed^=bit(v);return false;
 }
 bool test(const Board&bo,const Op&a,const Op&b,int sa,int sb,int sh,int th){
  k=18;for(int i=0;i<8;i++)pp[0][i]=k++;for(int i=0;i<8;i++)pp[1][i]=i==sb?pp[0][sa]:k++;
  memset(u,0,sizeof(u));copy(bo.K.begin(),bo.K.end(),u);int h[2]={sh,th};
  for(int i:{0,1}){auto&o=i==0?a:b;auto &v=pp[i];U ap=0,am=0;for(int j=0;j<8;j++){auto x=v[j];((j<4)?ap:am)|=bit(x);for(U m=o.a[j];m;m&=m-1)u[x]|=bit(v[lo(m)]);u[x]|=o.f[j];for(U m=o.f[j];m;m&=m-1)u[lo(m)]|=bit(x);}
   fp[2*i]=(h[i]&511)|ap;fm[2*i]=(h[i]&(511<<9))|am;fp[2*i+1]=(511^(h[i]&511))|am;fm[2*i+1]=((511<<9)^(h[i]&(511<<9)))|ap;}
  for(int t=0;t<4;t++){sup[t]=fp[t]|fm[t];U K=(bit(18)-1)|sup[t&2];for(U s=K&~sup[t];s;s&=s-1){int z=lo(s);if(pc(u[z]&fp[t])==(t&1?3:2))hi[t]|=bit(z);}}
  U block[34]={};for(int i=0;i<k;i++)for(int j=0;j<i;j++){int r=2-int(u[i]>>j&1)-pc(u[i]&u[j]);if(r<0)return false;if(r==0){block[i]|=bit(j);block[j]|=bit(i);}}
  for(int i:{0,1}){int o=1-i,t=2*o,skip=i==0?sa:sb;
   U rhs=(sup[t]>>18)<<18;if(sa>=0)rhs^=bit(pp[0][sa]);
   for(int j=0;j<8;j++)if(j!=skip){
    int x=pp[i][j];U init=u[x];U open=rhs;for(U s=init;s;s&=s-1)open&=~block[lo(s)];for(U s=open;s;s&=s-1){int y=lo(s);if(pc(init&u[y])>=2||(block[x]&u[y]))open^=bit(y);}
    int p=pc(init&fp[t]),m=pc(init&fm[t]),yp=pc(init&fp[t+1]),ym=pc(init&fm[t+1]);int pcap=(init&hi[t])?1:2,ycap=hi[t+1]?2:3;
    bool good=false;for(U s=open;;s=(s-1)&open){
     int z=pc(s&fp[t]),v=pc(s&fm[t]);if(p+z==m+v&&p+z<=pcap&&yp+v==ym+z&&yp+v<=ycap){
      U row=s|init;bool yes=true;for(int y=0;y<k&&yes;y++)if(y!=x&&pc(row&u[y])>2-int(row>>y&1))yes=false;
      if(yes){good=true;V[x].push_back(row);}}
     if(!s)break;}
    if(!good)return false;}
  }
   fixed=(bit(18)-1);if(sa>=0)fixed|=bit(pp[0][sa]);for(U s=fixed;s;s&=s-1){int i=lo(s);sol[i]=u[i];for(U t=s&(s-1);t;t&=t-1){int j=lo(t);if(!crossokay(i,u[i],j,u[j]))return false;}}
   return rec();}
};
using E39=array<U,42>;long atrow=0,nlocal=0,narc=0;int sv;bool compatible(int a,U x,int b,U y){return int(x>>b&1)==int(y>>a&1)&&pc(x&y)<=2-int(x>>b&1);}
bool complete_rows(const E39&e,U *P,U *N,int nv){
 U ALL=bit(nv)-1,W=bit(18)-1,S[6];for(int i=0;i<6;i++)S[i]=P[i]|N[i];array<vector<U>,42> rows;
 for(int i=0;i<18;i++)rows[i]={e[i]};
 for(int i=18;i<nv;i++){
 U know=W|bit(i);
 for(int j=0;j<3;j++)if(S[j]>>i&1)know|=S[j];
 U free=ALL^know; assert(!(e[i]&free));U ok=free;
 for(int x:ids(ok))if(pc(e[x]&e[i])>=2)ok^=bit(x);
 for(int x:ids(ok)){bool allow=true;for(int z:ids(e[i]))if(pc(e[x]&e[z])>=2-int(e[x]>>z&1)){allow=false;break;}if(!allow)ok^=bit(x);}
 for(int x:ids(ok)){bool allow=true;for(int z:ids(e[x]))if(pc(e[i]&e[z])>=2-int(e[i]>>z&1)){allow=false;break;}if(!allow)ok^=bit(x);}for(int j=0;j<6;j++){if(P[j]>>i&1)ok&=~P[j];if(N[j]>>i&1)ok&=~N[j];}
 for(U x=ok;;x=(x-1)&ok){U row=e[i]|x;bool v=pc(row)<=14;
 for(int j=0;j<6&&v;j++){int p=pc(row&P[j]),n=pc(row&N[j]);if(P[j]>>i&1)v=p==0&&n==4;else if(N[j]>>i&1)v=p==4&&n==0;else v=p==n&&p<=(j<3?2:3);}
 for(int a=0;a<nv&&v;a++)if(a!=i&&(pc(row&e[a])>2-int(row>>a&1)))v=false;
 if(v)rows[i].push_back(row);if(!x)break;}
 if(rows[i].empty())return false;}
 nlocal++;

 function<bool(array<vector<U>,42>&,int)> dfs=[&](array<vector<U>,42>&r0,int depth){bool changed=true;while(changed){changed=false;for(int i=18;i<nv;i++){vector<U> valid;for(U r:r0[i]){bool good=1;for(int j=18;j<nv&&good;j++)if(i!=j){bool seen=0;for(U rr:r0[j])if(compatible(i,r,j,rr)){seen=1;break;}good=seen;}if(good)valid.push_back(r);}if(valid.empty())return false;changed|=valid.size()!=r0[i].size();r0[i].swap(valid);}}
 if(depth==0&&nlocal<3){cerr<<"arc";for(int i=18;i<nv;i++)cerr<<" "<<r0[i].size();cerr<<endl;}
 int key=-1;for(int i=18;i<nv;i++)if(r0[i].size()>1&&(key<0||r0[i].size()<r0[key].size()))key=i;
 if(key>=0){bool found=0;for(U r:r0[key]){auto r1=r0;r1[key]={r};found|=dfs(r1,depth+1);}return found;}
 for(int j=0;j<6;j++){U high=0;for(int i=0;i<nv;i++)if(!(S[j]>>i&1)&&pc(r0[i][0]&P[j])==(j<3?2:3))high|=bit(i);
 if(j>=3&&pc(high)>1)return false;if(j<3)for(int i:ids(high))if(r0[i][0]&high)return false;}
 U gg[42];for(int i=0;i<nv;i++)gg[i]=r0[i][0];if(sv==0&&negwitness(gg,nv)){cert42++;return false;}psd42++;static ofstream out(string("mixed42-")+to_string(sv)+".txt");out<<nv<<" ";for(int i=0;i<6;i++)out<<P[i]<<" "<<N[i]<<" ";for(int i=0;i<nv;i++)out<<r0[i][0]<<" ";out<<endl;
 return true;};
 if(!dfs(rows,0))return false;narc++;
 return true;
}

int main(int argc,char**argv){int k;cin>>k;bs.resize(k);for(auto&b:bs){for(auto&v:b.K)cin>>v;for(auto&h:b.V){int n;cin>>h.h>>n;h.B.resize(n);for(auto&v:h.B){copy(b.K.begin(),b.K.end(),v.begin());for(int i=18;i<26;i++){cin>>v[i];for(int j:ids(v[i]))v[j]|=bit(i);}for(int i=18;i<22;i++){U m;cin>>m;v[i]|=m<<22;for(int j:ids(m))v[j+22]|=bit(i);}}}}
 

sv=argc>1?atoi(argv[1]):77;int cc=0;for(auto&bo:bs){cc++;array<vector<Op>,3>D;for(int i=0;i<3;i++)D[i]=ops(bo.V[i]);cout<<cc<<" sizes "<<D[0].size()<<" "<<D[1].size()<<" "<<D[2].size()<<endl;
 struct Ch{int v,x,y;};vector<vector<Ch>> link[3];map<tuple<int,int,int>,vector<pair<int,int>>> lookup;
 for(int pattern:{3,5,6,1,2,4,0}){if(argc>1&&pattern!=atoi(argv[1]))continue;if(argc>2&&cc!=atoi(argv[2]))continue;int at=-1;lookup.clear();for(auto&x:link)x.clear();for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){at++;link[at].resize(D[i].size());map<tuple<int,int>,vector<int>>allowed;for(int u=0;u<D[j].size();u++)for(int x=0;x<8;x++)allowed[{D[j][u].f[x],x/4}].push_back(u*8+x);
 long cnt=0,ok=0;for(int v=0;v<D[i].size();v++){auto&a=D[i][v];vector<tuple<int,int,int>> opts;if(pattern>>at&1){for(int x=0;x<8;x++)for(auto r:allowed[{a.f[x],1-x/4}])opts.emplace_back(x,r/8,r%8);}else for(int t=0;t<D[j].size();t++)opts.emplace_back(-1,t,-1);
 for(auto[x,t,y]:opts){cnt++;if(pattern==0?Twogate().test(bo,a,D[j][t],x,y,bo.V[i].h,bo.V[j].h):singletwo(bo,a,D[j][t],x,y)){link[at][v].push_back({t,x,y});lookup[{at,v,t}].push_back({x,y});ok++;}}}cout<<"pair "<<i<<j<<" "<<cnt<<" "<<ok<<endl;}
 if(getenv("ONLYWHOLEPAIR"))continue;long ct=0,valid=0;
 for(int i=0;i<D[0].size();i++)for(auto p:link[0][i])for(auto q:link[1][i]){auto it=lookup.find({2,p.v,q.v});if(it==lookup.end()||(p.x>=0&&p.x==q.x))continue;for(auto [r,s]:it->second){if((r>=0&&r==p.y)||(s>=0&&s==q.y))continue;ct++;array<U,42> e={};copy(bo.K.begin(),bo.K.end(),e.begin());int ids[3][8];int id0=18;
 for(int j=0;j<3;j++)for(int v=0;v<8;v++)ids[j][v]= j==1&&v==p.y?ids[0][p.x]:j==2&&v==q.y?ids[0][q.x]:j==2&&v==s?ids[1][r]:id0++;
 assert(id0==42-pc(pattern));
 int ch[]={i,p.v,q.v};for(int j=0;j<3;j++)for(int v=0;v<8;v++){int z=ids[j][v];auto &w=D[j][ch[j]];for(U m=w.f[v];m;m&=m-1){int t=lo(m);e[z]|=bit(t);e[t]|=bit(z);}for(U m=w.a[v];m;m&=m-1)e[z]|=bit(ids[j][lo(m)]);}
 bool ok=1;for(int x=0;x<id0&&ok;x++)for(int y=0;y<x;y++)if(pc(e[x]&e[y])>2-int(e[x]>>y&1)){ok=0;break;}if(ok){atrow++;if(atrow%100000==0)cerr<<"count "<<atrow<<" "<<nlocal<<" "<<narc<<endl;U p0[6],m0[6];for(int d0=0;d0<3;d0++){U pp=bo.V[d0].h&511,mm=bo.V[d0].h&(511<<9),plus=0,minus=0;for(int r0=0;r0<8;r0++)((r0<4)?plus:minus)|=bit(ids[d0][r0]);p0[d0]=pp|plus;m0[d0]=mm|minus;p0[3+d0]=((511)^pp)|minus;m0[3+d0]=((511<<9)^mm)|plus;}if(!complete_rows(e,p0,m0,id0))continue;valid++;if(valid<3)cout<<"valid "<<cc<<" "<<i<<" "<<p.v<<" "<<q.v<<" "<<p.x<<p.y<<q.x<<q.y<<r<<s<<endl;}
 }}cout<<"done "<<cc<<" "<<pattern<<" "<<ct<<" "<<atrow<<" "<<nlocal<<" "<<narc<<" "<<valid<<" cert "<<cert34<<" "<<cert42<<" "<<psd42<<endl;}}
}
