#include <bits/stdc++.h>
using namespace std;using U=unsigned;
int A[16];array<U,26>g{};
int pc(U x){return __builtin_popcount(x);}
vector<int> sites(U m){vector<int>r;for(int j=0;j<26;j++)if(m>>j&1)r.push_back(j);return r;}
using Mask=unsigned long long;int f0[41],f1[41];const Mask ALL=(1ULL<<41)-1;
int count(Mask x){return __builtin_popcountll(x);}
struct emb{array<int,16> s;};vector<emb> E[2];
void embgen(U m,U P,U M,int sch){
 E[sch].clear();auto po=sites(P&m),no=sites(M&m);
 for(int b:{8,10,11,12}){
  U far=65535&~(A[0]|A[b]);auto pp=sites(far&255),nn=sites(far&65280);
  for(int r:pp)for(int s:nn){
   vector<int> p=po,n=no;do{do{
    array<int,16> f{};f[0]=0;f[b]=7;f[r]=38+sch;f[s]=39-sch;
    int i=0,j=0;for(int v:pp)if(v!=r)f[v]=p[i++];for(int v:nn)if(v!=s)f[v]=n[j++];
    i=26+6*sch;for(int v:sites(A[0]))if(v!=b)f[v]=i++;
    for(int v:sites(A[b]))if(v)f[v]=i++;
    bool ok=true;for(int x=0;x<16;x++)for(int y=0;y<x;y++)if(f[x]<26&&f[y]<26&&(f[x]<14&&f[y]<14||f[x]>=14&&f[y]>=14||f[x]==0||f[x]==7||f[y]==0||f[y]==7)&&((A[x]>>y&1)!=(g[f[x]]>>f[y]&1)))ok=false;
    if(ok)E[sch].push_back({f});
   }while(next_permutation(n.begin(),n.end()));}while(next_permutation(p.begin(),p.end()));
  }
 }
}
struct field{Mask plus,minus;int type;};
struct board{
 array<Mask,41> lo{},hi{};vector<field>F;int status=1;
 board(){hi.fill(ALL);for(int i=0;i<41;i++)hi[i]^=1ull<<i;}
 void set(int i,int j,int v){
  if(i==j){if(v)status=0;return;}
  if(v){if(!(hi[i]>>j&1))status=0;lo[i]|=1ull<<j;lo[j]|=1ull<<i;}
  else{if(lo[i]>>j&1)status=0;hi[i]&=~(1ull<<j);hi[j]&=~(1ull<<i);}
 }
 void add(int*t,int ty){
  Mask p=0,n=0;for(int x=0;x<41;x++){if(t[x]==1)p|=1ull<<x;else if(t[x]==-1)n|=1ull<<x;else if(t[x]!=0)status=0;}F.push_back({p,n,ty});
  int vc=count(p),dc=count(n);if(ty==0&&(vc!=7||dc!=7)||ty==1&&(vc!=8||dc!=8)||ty==2&&(vc!=6||dc!=17))status=0;
  for(auto s:{p,n})if(ty<2||s==p)
   for(auto v=s;v;v&=v-1)for(auto w=s;w;w&=w-1){int i=__builtin_ctzll(v),j=__builtin_ctzll(w);if(i<j)set(i,j,ty==2&&i==0&&j==7);}
 }
 int req(int x,Mask m,int low,int high,bool&ch){
  int mn=count(m&lo[x]),mx=count(m&hi[x]);if(low>high||mn>high||mx<low)return 0;
  if(mn==high||mx==low){int v=(int)(mx==low);for(Mask w=m&hi[x]&~lo[x];w;w&=w-1){set(x,__builtin_ctzll(w),v);ch=true;}}
  return status;
 }
 bool prop(){
  bool ch=true;while(ch&&status){ch=false;
   for(int i=0;i<41;i++){
    if(!req(i,ALL,0,14,ch))return false;
    for(auto&t:F){
     int s=int(t.plus>>i&1)-int(t.minus>>i&1);
     if(t.type<2&&s){if(!req(i,s>0?t.minus:t.plus,4,4,ch))return false;continue;}
     if(t.type==2&&s>0){int v=6+(i==0||i==7);if(!req(i,t.minus,v,v,ch))return false;continue;}
     int dp=-4*s-2*(t.type==2); // positive neighbors minus negative neighbors
     int c=t.type==0?1:t.type==1?2:s<0?4:6;
     int nmin=max(count(lo[i]&t.minus),count(lo[i]&t.plus)-dp),nmax=min({count(hi[i]&t.minus),count(hi[i]&t.plus)-dp,c-dp});
     if(nmin>nmax||!req(i,t.minus,nmin,nmax,ch)||!req(i,t.plus,nmin+dp,nmax+dp,ch))return false;
    }
    for(int j=0;j<i;j++){
     Mask cm=lo[i]&lo[j];int n=count(cm),v=2-(lo[i]>>j&1);
     if(n>v)return false;if(n==2&&(hi[i]>>j&1)){set(i,j,0);ch=true;}
     else if(n==v){for(Mask m=lo[i]&hi[j]&~cm;m;m&=m-1){set(j,__builtin_ctzll(m),0);ch=true;}
      for(Mask m=lo[j]&hi[i]&~cm;m;m&=m-1){set(i,__builtin_ctzll(m),0);ch=true;}}
    }
   }
  }return status;
 }
};
long long tests=0,surv=0;long long startOK=0;
void joint(const emb&x,const emb&y){
 board B;int a[41]={},b[41]={},w[41],aa[41]={},bb[41]={};
 for(int i=0;i<26;i++)for(int j=0;j<i;j++)if(i<14||j>=14||j==0||j==7)B.set(i,j,g[i]>>j&1);
 for(auto it:{make_pair(&x,a),make_pair(&y,b)}){auto e=it.first;int*p=it.second;for(int i=0;i<16;i++){
  p[e->s[i]]=i<8?1:-1;
  for(int j=0;j<i;j++)B.set(e->s[i],e->s[j],A[i]>>j&1);
 }}
 if(!B.status)return;
 B.add(f0,0);B.add(f1,0);B.add(a,1);B.add(b,1);
 for(int i=0;i<41;i++){
  int ia=i<26?(g[0]>>i&1):(26<=i&&i<29||32<=i&&i<35||i==40);
  int ib=i<26?(g[7]>>i&1):(29<=i&&i<32||35<=i&&i<38||i==40);
  B.set(i,0,ia);B.set(i,7,ib);aa[i]=3*(i==0)-ia;bb[i]=3*(i==7)-ib;
  if(i!=0&&i!=7&&(ia||ib))B.set(i,40,0);
  if(f0[i]+f1[i]+a[i]+b[i]!=aa[i]-bb[i])abort();
 }
 for(auto ff:{f0,f1})for(auto yy:{a,b}){for(int i=0;i<41;i++)w[i]=aa[i]-ff[i]-yy[i];B.add(w,2);for(int i=0;i<41;i++)w[i]=bb[i]+ff[i]+yy[i];B.add(w,2);}
 tests++;startOK+=B.status;if(B.prop())surv++;
}
int main(){
 int rows[8]={43,86,89,101,149,172,178,202};for(int i=0;i<8;i++){A[i+8]=rows[i];for(int j=0;j<8;j++)if(rows[i]>>j&1)A[j]|=1<<(8+i);}
 // Two full signed Fanos share exactly the edge (0,7); no other cross edges are prescribed.
 for(int a=0;a<2;a++)for(int p=1;p<=7;p++)for(int n=1;n<=7;n++)if(pc(p&n)%2){
   int x=a==0?p-1:(p==1?0:14+p-2), y=a==0?7+n-1:(n==1?7:20+n-2);
   g[x]|=1u<<y;g[y]|=1u<<x;
 }
 // Verify the four directed C8 edge types by computing the entire signed automorphism group.
 array<int,8> perm{0,1,2,3,4,5,6,7};set<pair<int,int>> orbit[4];int autos=0;
 do{
   array<int,8> down{};bool valid=true;
   for(int i=0;i<8;i++){
     U im=0;for(int j=0;j<8;j++)if(rows[i]>>j&1)im|=1u<<perm[j];
     int k=find(rows,rows+8,int(im))-rows;if(k==8){valid=false;break;}down[i]=k;
   }
   if(valid){autos++;int idx[]={0,2,3,4};for(int r=0;r<4;r++)orbit[r].emplace(perm[0],8+down[idx[r]]);}
 }while(next_permutation(perm.begin(),perm.end()));
 set<pair<int,int>>both; for(auto&r:orbit){if(r.size()!=8)abort();both.insert(r.begin(),r.end());}
 if(both.size()!=32)abort();
 cout<<"signed C8 automorphisms "<<autos<<"; directed (+,-) edge orbit sizes "<<orbit[0].size()<<","<<orbit[1].size()<<","<<orbit[2].size()<<","<<orbit[3].size()<<"\n";
 U R=((1u<<26)-1)&~(g[0]|g[7]);
 U pp=R&(((1u<<7)-1)|(((1u<<6)-1)<<14)),mm=R^pp;
 for(int i=0;i<41;i++){f0[i]=i<7?1:i<14?-1:0;f1[i]=i==0?1:i==7?-1:i<14?0:i<20?1:i<26?-1:0;}
 set<pair<int,int>> covered;int id=0;
 map<pair<int,int>,int>sizes;
 for(U m=R;m;m=(m-1)&R){
  U r0=m&16383,r1=m&~16383;
  if(pc(r0&pp)!=1||pc(r0&mm)!=2||pc(r1&pp)!=2||pc(r1&mm)!=1)continue;
  auto token=[&](U z){int t=0;for(U v=z&pp;v;v&=v-1)t+=pc(g[__builtin_ctz(v)]&z&mm);return t;};
  auto sig=make_pair(token(r0),token(r1));sizes[sig]++;if(!covered.insert(sig).second)continue;
  embgen(m,mm,pp,0);embgen(R^m,mm,pp,1);cerr<<"split "<<m<<" C6 "<<sig.first<<","<<sig.second<<" maps "<<E[0].size()<<","<<E[1].size()<<endl;
  for(auto&x:E[0])for(auto&y:E[1])joint(x,y);
  cerr<<"cumulative "<<tests<<" no fixed conflicts "<<startOK<<" remaining "<<surv<<endl;id++;
 }
 if(covered.size()!=4)abort();
 multiset<int> ns;for(auto &kv:sizes)ns.insert(kv.second);if(ns!=multiset<int>{9,18,18,36})abort();
 cerr<<id<<" abstract split classes / "<<tests<<" diagrams / "<<startOK<<" no initial conflicts / "<<surv<<" survive"<<endl;
 if(startOK!=tests||surv)abort();
}
