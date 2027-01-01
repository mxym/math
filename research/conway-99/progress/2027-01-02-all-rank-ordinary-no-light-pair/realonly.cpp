#include <bits/stdc++.h>
using namespace std; using U=unsigned long long;using V=vector<U>; U b(int i){return 1ull<<i;} int pc(U v){return __builtin_popcountll(v);} int ct(U v){return __builtin_ctzll(v);}const U BASE=(1ull<<39)-1;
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

int fields[144][2][26];
struct NeedH{
 int lo[3]={99,99,99},hi[3]={-1,-1,-1};
 bool make(int h,int have[3]){
   auto tryit=[&](int a,int b,int c){
    int v[]={a,b,c};for(int l=0;l<3;l++)if(v[l]<have[l])return;
    for(int l=0;l<3;l++)lo[l]=min(lo[l],v[l]-have[l]),hi[l]=max(hi[l],v[l]-have[l]);
   };
   if(h<0)tryit(0,8,2);
   else for(int q=0;q<=(h==0?3:4);q++){int a=q+(h==0?2:h==1?-1:-4);if(a<0||a>(h==0?5:h==1?3:0))continue;tryit(q,14-2*h-q-a,a);}
   return hi[0]>=0;
 }
};
struct Scan{int nlim=400,dlim=11;long long nodes=0,full=0,kframe=0;
 int role=0;U pos[2]{},support[2]{};
 void setup(int hh){role=hh;for(int t=0;t<2;t++)for(int i=0;i<26;i++)if(fields[hh][t][i]){support[t]|=b(i);if(fields[hh][t][i]>0)pos[t]|=b(i);}}
 bool go(V const&K,V const&inp){if(++nodes>nlim)return true;int n=K.size();assert(n<58);Real real(K);if(!real.ok)return false;
  int need[60][60]{},num[60][60]{},target=-1,want=-1,minv=INT_MAX;U forb[60]{};
  for(int i=0;i<n;i++){
   if(pc(K[i])>14)return false;need[i][i]=14-pc(K[i]);for(int j=0;j<i;j++){int d=2-!!(K[i]&b(j))-pc(K[i]&K[j]);if(d<0)return false;need[i][j]=d;if(!d){forb[i]|=b(j);forb[j]|=b(i);}}
  }

  U cat[2][3]{},ban[2][3]{};NeedH needs[2][58];
  int count[58][2][3]{},gt[2][3]{},global[2][3]{},valH[]={11,64,8};
  for(int t=0;t<2;t++){
    for(int i=0;i<n;i++)if(!(b(i)&support[t])){int c=pc(K[i]&pos[t]);if(c>2)return false;cat[t][c]|=b(i);}
    for(int c=0;c<3;c++){global[t][c]=valH[c]-pc(cat[t][c]);if(global[t][c]<0)return false;}
    for(int i=0;i<n;i++){int have[3];for(int c=0;c<3;c++)have[c]=pc(K[i]&cat[t][c]);
      if(!needs[t][i].make((b(i)&support[t])?-1:pc(K[i]&pos[t]),have))return false;
      for(int c=0;c<3;c++)if(!needs[t][i].hi[c])ban[t][c]|=b(i);
    }
  }
  V out;out.reserve(inp.size());
  for(U m:inp){if(pc(m)>14)continue;bool ok=true;for(U s=m;s;s&=s-1)if(forb[ct(s)]&m){ok=false;break;}if(!ok)continue;
   for(int i=0;i<n;i++)if(pc(K[i]&m)>2-!!(m&b(i))){ok=false;break;}if(!ok||!real.add(m))continue;

   int hg[2];for(int t=0;t<2;t++){int c=hg[t]=pc(m&pos[t]);if((ban[t][c]&m)||!global[t][c]){ok=false;break;}
    int have[3];for(int j=0;j<3;j++)have[j]=pc(m&cat[t][j]);NeedH test;if(!test.make(c,have)){ok=false;break;}
   }if(!ok)continue;
   for(int t=0;t<2;t++){gt[t][hg[t]]++;for(U a=m;a;a&=a-1)count[ct(a)][t][hg[t]]++;}
   out.push_back(m);
   for(U s=m;s;s&=s-1){int i=ct(s);num[i][i]++;for(U y=s&(s-1);y;y&=y-1)num[ct(y)][i]++;}
  }
  for(int i=0;i<n;i++)for(int j=0;j<=i;j++)if(int d=need[i][j]){int k=num[i][j];if(k<d)return false;if(k<minv){minv=k;target=i;want=j;}}

  int cneed=-1,ctype=-1;for(int t=0;t<2;t++)for(int c=0;c<3;c++){
    if(gt[t][c]<global[t][c])return false;if(global[t][c]&&gt[t][c]<minv){target=want=n;minv=gt[t][c];cneed=t;ctype=c;}
    for(int i=0;i<n;i++){int d=needs[t][i].lo[c],k=count[i][t][c];if(k<d)return false;if(d&&k<minv){target=want=i;minv=k;cneed=t;ctype=c;}}
  }
  if(out.size()<size_t(99-n))return false; if(n>=39+dlim||target<0)return true;
  U piv=(target==n?0:b(target)|b(want));V branches;for(U m:out)if((m&piv)==piv&&(cneed<0||pc(m&pos[cneed])==ctype))branches.push_back(m);
  for(U m:branches){V K2=K,more;K2.push_back(m);for(U s=m;s;s&=s-1)K2[ct(s)]|=b(n);more.reserve(2*out.size());
   for(U t:out){if((m&BASE)==(t&BASE))continue;int o=pc(m&t);if(o>2)continue;more.push_back(t);if(o<2)more.push_back(t|b(n));}
   if(go(K2,more))return true;
  }
  return false;
 }
};
int main(int argc,char**argv){long long tot=0,live=0;string l,k;
 ifstream af("near26hosts.raw");string line;for(auto &r:fields){assert(getline(af,line));istringstream z(line);string tag;int skip;z>>tag;for(int i=0;i<26;i++)z>>skip;for(auto&t:r)for(auto&v:t)z>>v;assert(z);}
 while(getline(cin,l)){assert(getline(cin,k));istringstream zz(l),yy(k);int a,h,s,u;zz>>a>>h>>s>>u;V K(39),cols;for(U&x:K)zz>>x;string st;yy>>st;assert(st=="COL");U m;while(yy>>m)cols.push_back(m);Scan T;T.setup(h);T.nlim=argc>1?atoi(argv[1]):400;T.dlim=argc>2?atoi(argv[2]):11;bool ok=T.go(K,cols);if(ok){cout<<l<<endl;++live;}cerr<<tot++<<" "<<a<<"/"<<h<<"/"<<u<<" "<<cols.size()<<" "<<T.nodes<<" "<<ok<<endl;
 }cerr<<"TOTAL "<<tot<<" "<<live<<endl;}
