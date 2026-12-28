#include "panel_6.inc"
#include "proj.hpp"
#include "xcols.hpp"
struct Mod {
 int n=0,rank=0,ix[52]{},free[52]{},nf=0;int f[52][104]{},orig[52][52]{},Fz[52][52]{};int sm[52]{},pp[52]{};vector<Col>A;
 static int mod(int x){x%=7;return x<0?x+7:x;}static int inv(int x){int t[]={0,1,4,5,2,3,6};return t[x];}
 Mod(const vector<Col>&a):n(a.size()),A(a){for(int i=0;i<n;i++)for(int j=0;j<n;j++)f[i][j]=orig[i][j]=mod(27*(i==j)+1-9*int(a[i]>>j&1));for(int j=0;j<n;j++){int k=rank;while(k<n&&!f[k][j])k++;if(k==n){free[nf++]=j;continue;}swap(f[rank],f[k]);int s=inv(f[rank][j]);for(int i=rank+1;i<n;i++){int t=f[i][j]*s%7;if(t)for(int c=j;c<n;c++)f[i][c]=mod(f[i][c]-t*f[rank][c]);}ix[rank++]=j;}
 for(int i=0;i<rank;i++)for(int j=0;j<2*rank;j++)f[i][j]=j>=rank?(i==j-rank):orig[ix[i]][ix[j]];for(int j=0;j<rank;j++){int k=j;while(k<rank&&!f[k][j])k++;assert(k<rank);swap(f[j],f[k]);int s=inv(f[j][j]);for(int c=0;c<2*rank;c++)f[j][c]=f[j][c]*s%7;for(int i=0;i<rank;i++)if(i!=j){int t=f[i][j];if(t)for(int c=0;c<2*rank;c++)f[i][c]=mod(f[i][c]-t*f[j][c]);}}
 for(int i=0;i<rank;i++){pp[ix[i]]=i+1;for(int j=0;j<rank;j++)sm[i]+=f[i][rank+j];}
 for(int k=0;k<nf;k++)for(int j=0;j<rank;j++)for(int i=0;i<rank;i++)Fz[k][j]+=orig[free[k]][ix[i]]*f[i][rank+j];
 }
 bool accept(Col m){if(rank>38)return false;if(rank<=36)return true;
  int sel[52],ss=0;for(Col v=m;v;v&=v-1){int i=ind(v);if(pp[i])sel[ss++]=pp[i]-1;}assert(ss<=n);
  for(int k=0;k<nf;k++){int ht=0;for(int j=0;j<rank;j++)ht+=Fz[k][j];for(int t=0;t<ss;t++)ht-=9*Fz[k][sel[t]];if(mod(1-9*int(m>>free[k]&1)-ht))return false;}
  if(rank==37)return true;int tot=0;for(int i=0;i<rank;i++){int v=sm[i];for(int j=0;j<ss;j++)v-=9*f[i][rank+sel[j]];tot+=(1-9*int(m>>ix[i]&1))*v;}return !mod(28-tot);
 }
};
struct Test {int rank=0,ct0=0,ct1=0,ct2=0,phase=0,nonempty=0;vector<pair<Col,array<int,2>>> CC;
 Test(A39 const&src, vector<Col> const&ws, XGen const&X){
 int B=ws.size()/2,n=39+2*B;vector<Col>a(src.begin(),src.end());a.resize(n);Col labs[6]{},blocked=0;for(int j=0;j<2*B;j++){a[39+j]=ws[j]|(1ULL<<(39+(j^1)));for(Col h=ws[j];h;h&=h-1)a[ind(h)]|=1ULL<<(39+j);labs[j/2]|=ws[j]&((1ULL<<27)-1);blocked|=ws[j]&((1ULL<<27)-8);}
 vector<Col>b(n);int deficit[52][52]{};for(int i=0;i<n;i++){if(pop(a[i])>14)return;for(int j=0;j<i;j++){int c=2-int(a[i]>>j&1)-pop(a[i]&a[j]);if(c<0)return;deficit[i][j]=deficit[j][i]=c;if(!c)b[i]|=1ULL<<j,b[j]|=1ULL<<i;}}
 Mod E(a);rank=E.rank;if(rank>38)return; Col promised[2]{};for(auto&x:ws){promised[0]|=1ULL<<X.id[0][int(x>>3)&4095];promised[1]|=1ULL<<X.id[1][int(x>>15)&4095];}Col uf=promised[0],vf=promised[1];int have[52][52]{};
 for(auto&x:X.cols){if(((promised[0]>>x.ur)|(promised[1]>>x.vr))&1)continue;Col base=x.m;bool ok=1;
 for(Col h=base;h;h&=h-1){int i=ind(h);if(b[i]&base){ok=0;break;}}if(!ok)continue;
 int missing[6]{},nm=0;for(int j=0;j<B;j++){int z=pop(base&labs[j]);if(z>=2){ok=0;break;}if(!z)missing[nm++]=j;}if(!ok)continue;
 for(int h=0;h<(1<<nm);h++){Col v=base;for(int j=0;j<nm;j++)v|=1ULL<<(39+2*missing[j]+((h>>j)&1));ct0++;bool good=1;for(Col t=v;t;t&=t-1){int i=ind(t);if((v&b[i])||pop(v&a[i])>1){good=0;break;}}if(!good)continue;ct1++;if(!E.accept(v))continue;ct2++;CC.push_back({v,{x.ur,x.vr}});uf|=1ULL<<x.ur;vf|=1ULL<<x.vr;
 for(Col z=v;z;z&=z-1){int i=ind(z);have[i][i]++;for(Col y=z&(z-1);y;y&=y-1)have[i][ind(y)]++;}
 }}
 if(pop(uf)!=60||pop(vf)!=60)return;phase=1;for(int i=0;i<n;i++){if(have[i][i]<14-pop(a[i]))return;for(int j=i+1;j<n;j++)if(have[i][j]<deficit[i][j])return;}phase=2;
 }
};
int main(int ac,char**av){ini();int k,w,x,m,b;ll u,v;int ok=0,tot=0;A39 last{};Proj p;XGen*X=nullptr;while(cin>>k>>u>>v>>w>>x>>m>>b){auto a=make39(u,v,w,x);if(!X||last!=a){delete X;p=Proj{};p.init(a);X=new XGen(a,p);last=a;}vector<Col>wv(2*b);for(auto&h:wv)cin>>h;Test z(a,wv,*X);if(ac>1){cout<<z.CC.size();for(auto&t:z.CC)cout<<" "<<t.first;cout<<"\n";}else cout<<k<<" "<<u<<" "<<v<<" "<<w<<" "<<x<<" "<<m<<" "<<b<<" "<<z.rank<<" "<<z.phase<<" "<<z.ct1<<" "<<z.ct2<<"\n";}delete X;}
