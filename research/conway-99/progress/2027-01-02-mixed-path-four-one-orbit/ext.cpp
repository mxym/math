#include <bits/stdc++.h>
using namespace std; using U=unsigned long long;using V=vector<U>; U b(int i){return 1ull<<i;} int pc(U v){return __builtin_popcountll(v);} int ct(U v){return __builtin_ctzll(v);}const U BASE=(1ull<<26)-1;
extern "C" void dsyev_(char*,char*,int*,double*,int*,double*,double*,int*,int*);
struct Real{
 int n; V K;double Z[60][60]{},one[60]{},sum=0;bool ok=true,usable=false;
 __int128 qt(const long long *q)const{long long ss=0;__int128 z=0;
  for(int i=0;i<n;i++){ss+=q[i];z+=(__int128)27*q[i]*q[i];for(U t=K[i]&(b(i)-1);t;t&=t-1)z-=(__int128)18*q[i]*q[ct(t)];}
  return z+(__int128)ss*ss;
 }
 Real(V const&M):n(M.size()),K(M){int nn=n,cap=8192,res;double H[3600]{},vals[60],w[8192];char Vv='V',Uu='U';
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i+j*n]=1+27*(i==j)-9*int(bool(K[i]&b(j)));dsyev_(&Vv,&Uu,&nn,H,&nn,vals,w,&cap,&res);if(res)return;
 for(int k=0;k<n&&vals[k]<-1e-7;k++){long long q[60];for(int i=0;i<n;i++)q[i]=llround(20000*H[i+k*n]);if(qt(q)<0){ok=false;return;}}
 for(int k=0;k<n;k++){
   double d=vals[k]>1e-7?1/vals[k]:200;
   for(int i=0;i<n;i++){double u=H[i+k*n]*d;for(int j=0;j<n;j++)Z[i][j]+=u*H[j+k*n];}}
 for(int i=0;i<n;i++){one[i]=std::accumulate(Z[i],Z[i]+n,0.0);sum+=one[i];}
 usable=true;
 }
 bool add(U m)const{if(!usable)return true;double a=sum;for(U s=m;s;s&=s-1){int i=ct(s);a-=18*one[i];for(U t=m;t;t&=t-1)a+=81*Z[i][ct(t)];}
 if(a<28+1e-7)return true;long long q[60],inner=0;
 for(int i=0;i<n;i++){double z=one[i];for(U t=m;t;t&=t-1)z-=9*Z[i][ct(t)];if(!std::isfinite(z)||std::abs(z)>19000)return true;q[i]=llround(512*z);inner+=q[i]*(1-9*int(bool(m&b(i))));}return qt(q)-1024*inner+28*512*512>=0;
 }
};

struct NeedH{
 int lo[3]={99,99,99},hi[3]={-1,-1,-1};
 bool make(int h,int have[3],bool fano=false){
   auto tryit=[&](int a,int b,int c){
    int v[]={a,b,c};for(int l=0;l<3;l++)if(v[l]<have[l])return;
    for(int l=0;l<3;l++)lo[l]=min(lo[l],v[l]-have[l]),hi[l]=max(hi[l],v[l]-have[l]);
   };
   if(fano){if(h<0)tryit(0,10,0);else if(h==0)tryit(0,14,0);else if(h==1)tryit(3,9,0);}
   else if(h<0)tryit(0,8,2);
   else for(int q=0;q<=(h==0?3:4);q++){int a=q+(h==0?2:h==1?-1:-4);if(a<0||a>(h==0?5:h==1?3:0))continue;tryit(q,14-2*h-q-a,a);}
   return hi[0]>=0;
 }
};

struct Scan{
 int nlim=500,dlim=12;long nodes=0,maxn=0;int sn=0;
 U sup[2]{},pos[2]{};
 map<U,int>quota[2];V initial;
 void setup(V const&K,U fp,U fm,U dp,U dm,V const&H){
 pos[0]=fp;pos[1]=dp;sup[0]=fp|fm;sup[1]=dp|dm;
 for(int f=0;f<2;f++){
  quota[f][0]=f==0?15:11;for(U a=pos[f];a;a&=a-1)for(U q=sup[f]&~pos[f];q;q&=q-1){
  auto i=ct(a),j=ct(q);quota[f][b(i)|b(j)]=2-int(bool(K[i]&b(j)));}}
 for(U h:H){quota[1][h]++;for(U aa=h&dp;aa;aa&=aa-1)for(U bb=h&dm;bb;bb&=bb-1)quota[1][b(ct(aa))|b(ct(bb))]--;}
 for(auto [f,w]:quota[0])for(auto [d,v]:quota[1])if(w&&v&&((f^d)&15)==0)initial.push_back(f|d);
 }
 bool go(V const&K,V const&inp){
 if(++nodes>nlim||inp.size()>60000)return true;int n=K.size();maxn=max(maxn,(long)n);assert(n<57);
 Real real(K);if(!real.ok)return false;
 int need[60][60]{},num[60][60]{},count[60][2][3]{};U forb[60]{},ban[2][3]{},cat[2][3]{};
 NeedH needs[2][60];map<U,int> rem[2]={quota[0],quota[1]},avail[2];
 for(int i=0;i<n;i++){if(pc(K[i])>14)return false;need[i][i]=14-pc(K[i]);
 for(int j=0;j<i;j++){int d=2-!!(K[i]&b(j))-pc(K[i]&K[j]);if(d<0)return false;need[i][j]=d;if(!d){forb[i]|=b(j);forb[j]|=b(i);}}
 for(int f=0;f<2;f++)if(!(b(i)&sup[f])){U k=K[i]&sup[f];if(--rem[f][k]<0)return false;
 int h=pc(k&pos[f]);if(h>(f?2:1))return false;cat[f][h]|=b(i);}}
 for(int f=0;f<2;f++)for(int i=0;i<n;i++){
 int have[3];for(int c=0;c<3;c++)have[c]=pc(K[i]&cat[f][c]);
 if(!needs[f][i].make(b(i)&sup[f]?-1:pc(K[i]&pos[f]),have,!f))return false;
 for(int c=0;c<3;c++)if(!needs[f][i].hi[c])ban[f][c]|=b(i);}
 V out;out.reserve(inp.size());int total=0;
 for(U m:inp){
  U a=m&sup[0],d=m&sup[1];int u=min(rem[0][a],rem[1][d]);if(pc(m)>=3)u=min(u,1);if(!u||pc(m)>14)continue;
  bool ok=true;for(U s=m;s;s&=s-1)if(forb[ct(s)]&m){ok=false;break;}if(!ok)continue;
  for(int i=0;i<n;i++)if(pc(K[i]&m)>2-!!(m&b(i))){ok=false;break;}if(!ok)continue;
  for(int f=0;f<2;f++){int h=pc(pos[f]&m);if(m&ban[f][h]){ok=false;break;}
   int have[3];for(int j=0;j<3;j++)have[j]=pc(m&cat[f][j]);NeedH T;if(!T.make(h,have,!f)){ok=false;break;}}
  if(!ok||!real.add(m))continue;
  total+=u;avail[0][a]+=u;avail[1][d]+=u;out.push_back(m);
  for(U s=m;s;s&=s-1){int i=ct(s);num[i][i]+=u;for(U t=s&(s-1);t;t&=t-1)num[ct(t)][i]+=u;for(int f=0;f<2;f++)count[i][f][pc(pos[f]&m)]+=u;}
 }
 if(total<99-n)return false;int best=INT_MAX,typ=0,fid=0,height=0;U mask=0,exact=0;
 for(int i=0;i<n;i++)for(int j=0;j<=i;j++)if(int d=need[i][j]){int k=num[i][j];if(k<d)return false;if(k<best){best=k;typ=1;mask=b(i)|b(j);}}
 for(int f=0;f<2;f++){for(int i=0;i<n;i++)for(int h=0;h<3;h++)if(int d=needs[f][i].lo[h]){int k=count[i][f][h];
 if(k<d)return false;if(k<best){best=k;typ=2;mask=b(i);fid=f;height=h;}}
 for(auto [x,d]:rem[f])if(d){int k=avail[f][x];if(k<d)return false;if(k<best){best=k;typ=3;mask=0;fid=f;exact=x;}}}
 if(!typ||n>=26+dlim)return true;
 for(U m:out){if((m&mask)!=mask|| (typ==2&&pc(m&pos[fid])!=height)||(typ==3&&(m&sup[fid])!=exact))continue;
  V next,out2;next=K;next.push_back(m);for(U s=m;s;s&=s-1)next[ct(s)]|=b(n);out2.reserve(2*out.size());
  for(U t:out){int o=pc(t&m);if(o>2)continue;out2.push_back(t);if(o<2)out2.push_back(t|b(n));}
  if(go(next,out2))return true;
 }
 return false;}
};
int main(int ac,char**av){int a,e,ix,nh;U fp,fm,dp,dm;long total=0,t=0,rn=0;
 while(cin>>a>>e>>ix>>nh>>fp>>fm>>dp>>dm){V G(26);for(U& x:G)cin>>x;
 for(int i=0;i<nh;i++){int j;cin>>j;V H(8);for(U& x:H)cin>>x;Scan R;R.setup(G,fp,fm,dp,dm,H);
 R.nlim=ac>1?atoi(av[1]):100;R.dlim=ac>2?atoi(av[2]):9;bool live=R.go(G,R.initial);
 rn+=R.nodes;if(live){cout<<a<<" "<<e<<" "<<ix<<" "<<j<<" "<<R.nodes<<" "<<R.maxn<<endl;t++;}
 if((++total%500)==0)cerr<<total<<" live "<<t<<" nodes "<<rn<<endl;}}
 cerr<<"TOTAL "<<total<<" live "<<t<<" nodes "<<rn<<endl;}

