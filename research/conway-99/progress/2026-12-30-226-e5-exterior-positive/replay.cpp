#include<cstdio>
#include<cstdlib>
#include<vector>
#include<array>
#include<algorithm>
#include<cassert>
using namespace std;
constexpr int N=14,All=(1<<14)-1;
int pc[1<<14];int ct(int a){return pc[a];}
struct side{int a,t,n[N],f[N],r[2],pos=0,neg=3;void set(){r[0]=r[1]=0;
for(int i=0;i<N;i++){if(ct(n[i])==2)pos|=1<<i;if(!n[i])neg|=1<<i;for(int j=0;j<2;j++)if((f[i]>>j)&1)r[j]|=1<<i;}}};
bool root(side &A,side &B,int flipA,int flipB){
 int free=2-A.a-B.a;
 for(int i=0;i<2;i++){
  int v=B.r[i^flipB], xp=ct(v&B.pos)+ct(A.n[i]&A.pos);if(ct(v&B.neg)+ct(A.n[i]&A.neg)>xp+free)return 0;
 }
 // opposite roots' common cap can only be inside A or exterior, but both see distinct poles by the mark.
 return 1;
}
vector<int> mask_by_r[15][4];unsigned long long tested[3][3],passed[3][3];
bool opts(side &A,side &B,int fa,int fb,int nozero,vector<vector<int>>&all){
 int free=2-A.a-B.a;
 for(int i=0;i<14;i++){
  int flag=A.f[i];if(fa)flag=((flag&1)<<1)|(flag>>1);
  int pn=A.n[i],d=ct(pn),n=4+d,ok=0;
  auto check=[&](int m){
   if((m&3)!=flag)return false;
   if(A.pos>>i&1 && (m&B.pos))return false;
   int pos=ct(m&B.pos)+ct(pn&A.pos),neg=ct(m&B.neg)+ct(pn&A.neg);
   if(neg>4+4*((A.pos>>i&1)-(A.neg>>i&1))+pos+free)return false;
   for(int j=0;j<2;j++)if(i!=j){
    int edge=(pn>>j)&1,com=ct(m&B.r[j^fb])+ct(pn&A.n[j]);
    if(com>2-edge || (nozero&&edge&&ct(m&B.r[j^fb])!=1))return false;
   }
   for(int j=0;j<14;j++){
     int edge=(m>>j)&1, lower=ct(B.n[j]&m);
     for(int k=0;k<2;k++)if((pn>>k&1)&&(B.r[k^fb]>>j&1))lower++;
     if(lower>2-edge)return false;
   }
   return true;
  };
  all.emplace_back(); auto&v=all.back();if(i<2){if(check(B.r[i^fb]))v.push_back(B.r[i^fb]);}else for(int m:mask_by_r[n][flag])if(check(m))v.push_back(m);ok=!v.empty();
  if(!ok)return false;
 }
 return true;
}


long long nodes;bool AC(side&A,side&B,vector<vector<int>>aa,vector<vector<int>>bb,int hz,int depth=2){nodes++;
 vector<vector<int>> v=aa;v.insert(v.end(),bb.begin(),bb.end());int loop=0;
 while(1){int change=0;loop++;for(int i=0;i<28;i++){
 auto&si=i<14?A:B;auto&sj=i<14?B:A;int u=i%14,nu=si.n[u];
 for(int j=0;j<28;j++){if(i==j)continue;int w=j%14;
 vector<int>out;bool same=(i<14)==(j<14);
 if(same){int edge=nu>>w&1,hi=2-edge-ct(nu&si.n[w]);
 for(auto m:v[i])if(any_of(v[j].begin(),v[j].end(),[&](int n){int h=ct(m&n);return h<=hi&&(hz||!edge||h==1);}))out.push_back(m);
 }else{int nw=sj.n[w];
 for(auto m:v[i]){int edge=m>>w&1,lim=2-edge-ct(m&nw);
 if(any_of(v[j].begin(),v[j].end(),[&](int n){if((n>>u&1)!=edge||ct(n&nu)>lim)return false;
 int exneed=0;if(si.neg>>u&1 && sj.pos>>w&1)exneed=ct(nu&si.pos)+ct(m&sj.pos)-ct(nu&si.neg)-ct(m&sj.neg);
 if(sj.neg>>w&1 && si.pos>>u&1)exneed=ct(nw&sj.pos)+ct(n&si.pos)-ct(nw&sj.neg)-ct(n&si.neg);
 return exneed+ct(n&nu)<=lim;}))out.push_back(m);
 }}
 change+=v[i].size()-out.size();v[i].swap(out);if(v[i].empty())return false;
 }}if(!change)break;
 }
 if(!depth)return true;
 int w=-1;for(int j=0;j<28;j++)if(v[j].size()>1&&(w<0||v[j].size()<v[w].size()))w=j;
 if(w<0){for(int z=0;z<28;z++)fprintf(stderr,"%d,",v[z][0]);fprintf(stderr," full\n");return true;}
 for(int m:v[w]){auto u=v;u[w]={m};vector<vector<int>>x(u.begin(),u.begin()+14),y(u.begin()+14,u.end());if(AC(A,B,x,y,hz,depth-1))return true;}
 return false;
}

#include<map>
#include<tuple>
using T=tuple<int,int,int,int>;
struct fare{int lev,gap;vector<pair<int,int>> y;};
long long allgap=1000000000,ncol=0;
void purchase(side&A,side&B,const vector<vector<int>>&p,const vector<vector<int>>&q,const fare&F){
 int wh[2][14][14]={},ctar[14][14]={},sg[224]={},lev=F.lev;
 for(auto ij:F.y){int j=ij.first,w=ij.second;assert(j>=0&&w>0&&w<65536);
  if(j<224){sg[j]+=w;continue;}j-=224;
  if(j<224){sg[j]-=w;continue;}j-=224;
  if(j<182){int k=j/91;j%=91;bool done=false;for(int u=0;u<14&&!done;u++)for(int v=u+1;v<14;v++)if(!j--){wh[k][u][v]+=w;done=1;break;}assert(done);continue;}j-=182;
  assert(lev==2&&j<196);ctar[j/14][j%14]+=w;
 }
 long long beta=0,lo=0;
 for(int k=0;k<2;k++){
  auto&v=k?q:p;auto &own=k?B:A,&opp=k?A:B;
  for(int u=0;u<14;u++)for(int t=u+1;t<14;t++)beta+=wh[k][u][t]*(2-(own.n[u]>>t&1)-ct(own.n[u]&own.n[t]));
  for(int u=0;u<14;u++){
   beta+=sg[k*14+u];int minv=1<<30;ncol+=v[u].size();
   for(int m:v[u]){
    int x=sg[k*14+u];
    for(int j=0;j<14;j++){
     if(m>>j&1){x+=(k?-sg[28+j*14+u]:sg[28+u*14+j]);for(int l=j+1;l<14;l++)if(m>>l&1)x+=wh[k^1][j][l];}
     if(lev==2)x+=(k?ctar[j][u]*ct(m&opp.n[j]):ctar[u][j]*(ct(m&opp.n[j])+(m>>j&1)));
    }minv=min(minv,x);
   }lo+=minv;
  }
 }
 for(auto &z:ctar)for(int x:z)beta+=2*x;
 assert(lo-beta==F.gap&&F.gap>0);allgap=min(allgap,lo-beta);
}
int main(int ac,char**av){
 assert(ac==2);FILE*fp=fopen(av[1],"r");assert(fp);map<T,fare> fs;int i,j,f,g,lv,m,n;
 while(fscanf(fp,"%d%d%d%d%d%d%d",&i,&j,&f,&g,&lv,&m,&n)==7){fare a{lv,m,{}};for(int w=0;w<n;w++){int x,y;assert(2==fscanf(fp,"%d%d",&x,&y));a.y.emplace_back(x,y);}assert(fs.emplace(T{i,j,f,g},a).second);}fclose(fp);
 for(int x=1;x<=All;x++)pc[x]=pc[x>>1]+(x&1);for(int x=0;x<=All;x++)mask_by_r[ct(x)][x&3].push_back(x);
 int nb;assert(scanf("%d",&nb)==1);vector<side>S(nb);for(auto&A:S){assert(scanf("%d%d",&A.a,&A.t)==2);for(auto &v:A.n)assert(scanf("%d",&v)==1);for(auto &v:A.f)assert(scanf("%d",&v)==1);A.set();}
 int pairs=0,kept=0,priced=0,tail=0;
 for(i=0;i<nb;i++)if(S[i].a==1)for(j=0;j<nb;j++)if(S[j].a==1)for(f=0;f<2;f++)for(g=0;g<2;g++){
  pairs++;side&A=S[i],&B=S[j];vector<vector<int>>p,q;
  if(!opts(A,B,f,g,0,p)||!opts(B,A,g,f,0,q))continue;kept++;
  T key{i,j,f,g};if(fs.count(key)){purchase(A,B,p,q,fs.at(key));fs.erase(key);priced++;}
  else{tail++;long long n0=nodes;assert(!AC(A,B,p,q,1,28));printf("tail %d %d %d %d: %lld integer nodes; zero\n",i,j,f,g,nodes-n0);fflush(stdout);}
 }
 assert(fs.empty());printf("PASS paired=%d nonempty=%d prices=%d gap=%lld maskcolumns=%lld tails=%d nodes=%lld\n",pairs,kept,priced,allgap,ncol,tail,nodes);
 assert(pairs==62500&&kept==1373&&priced==1366&&tail==7&&nodes==295995);
}