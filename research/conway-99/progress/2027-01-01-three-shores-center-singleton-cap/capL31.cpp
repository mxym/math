#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U x){return __builtin_popcountll(x);}int at(U x){return __builtin_ctzll(x);}U bi(int i){return 1ULL<<i;}U bits(int a,int b){return bi(b)-bi(a);}
U g[40],o[28],cm=1+(1<<7)+(1<<14),dm=bits(21,28),le=bits(0,21)^cm,x,y,s=bi(28),star;long long C[12];
int n,h,c,id,yy[3],np[40],nn[40],nb[40],M[40][40],ns[7];bool emit; U Rp,Rn,Yp,Yn,preP;int epos;
void put(int n,U v){g[n]=v;for(U t=v;t;t&=t-1)g[at(t)]|=bi(n);}
void del(int n){for(U t=g[n];t;t&=t-1)g[at(t)]&=~bi(n);g[n]=0;}
bool readpos(){int e=0;for(U v=Rp;v;v&=v-1)e+=pc(g[at(v)]&Rp);if(e>2)return 0;epos=e/2;
int pay=0;for(U v=Rn;v;v&=v-1){int vi=at(v),d=pc(g[vi]&Rp)-2;if(d<0)return 0;pay+=d;}
return pay<=1+epos;}
bool full(){
 int nr=17-pc(Rn),nbt=11-h,rem=99-n,z=rem-nr-nbt;
 int sf=0;
 for(int i=0;i<n;i++){const U v=g[i];int a=!!(Rp&bi(i))-!!(Rn&bi(i)),t=!!(Yp&bi(i))-!!(Yn&bi(i));
 nn[i]=pc(v&Rp)+4*a+2-pc(v&Rn);nb[i]=pc(v&Yp)+4*t+4-pc(v&Yn);np[i]=14-pc(v)-nn[i]-nb[i];
 if(nn[i]<0||nb[i]<0||np[i]<0||nn[i]>nr||nb[i]>nbt||np[i]>z)return 0;
 if(i<21 && nb[i])return 0;
 }
 for(int i=0;i<n;i++)for(int j=0;j<=i;j++){int m=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);M[i][j]=M[j][i]=m;
 if(m<max(0,nn[i]+nn[j]-nr)+max(0,nb[i]+nb[j]-nbt)+max(0,np[i]+np[j]-z) ||
 m>min(nn[i],nn[j])+min(nb[i],nb[j])+min(np[i],np[j]))return 0;}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
 int t=2*M[j][j]-M[i][j];for(U v=g[i];v;v&=v-1)t-=M[at(v)][j];if(t<0)return 0;}
 return 1;
}
struct Opt{array<int,7>a;};
vector<Opt> opts[40];
bool matches(Opt u,Opt v,int m){int lo=0,hi=0;for(int j=0;j<7;j++){lo+=max(0,u.a[j]+v.a[j]-ns[j]);hi+=min(u.a[j],v.a[j]);}return lo<=m&&m<=hi;}
bool colors(){
 ns[0]=3;ns[1]=3;ns[2]=3+c;ns[3]=3;ns[4]=3;ns[5]=6-c;ns[6]=47+c;
 for(int i=0;i<n;i++){
  opts[i].clear();int d[3];for(int j=0;j<3;j++)d[j]=M[i][yy[j]];
  // All outside B and all outside R-negatives are in precisely one root wing.
  if(d[0]+d[1]+d[2]!=nn[i]+nb[i])return 0;
  for(int u=0;u<=min(ns[0],nb[i]);u++)for(int v=0;v<=min(ns[1],nb[i]-u);v++){
   int w=nb[i]-u-v;Opt o{{u,v,w,d[0]-u,d[1]-v,d[2]-w,np[i]}};bool ok=true;for(int j=0;j<7;j++)ok &= (0<=o.a[j]&&o.a[j]<=ns[j]);if(ok)opts[i].push_back(o);}
  if(opts[i].empty())return 0;
 }
 bool change=true;while(change){change=false;for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){auto &r=opts[i];for(int z=int(r.size())-1;z>=0;--z){bool good=false;for(auto v:opts[j])if(matches(r[z],v,M[i][j])){good=true;break;}if(!good){swap(r[z],r.back());r.pop_back();change=true;}}if(r.empty())return 0;}}
 return 1;
}
void core(){
 C[2]++;if(!readpos())return;C[3]++;if(!full())return;C[4]++;if(!colors())return;C[5]++;
 if(emit){cout<<id<<' '<<n<<' '<<yy[0]<<' '<<yy[1];for(int i=0;i<n;i++)cout<<' '<<g[i];cout<<'\n';}
}
void go(){
 for(int j=0;j<28;j++)g[j]=o[j];U xys=(g[yy[0]]|g[yy[1]])&le;U rest=dm^x^y;
 vector<U> bopt;for(U t=rest;;t=(t-1)&rest){if(pc(t)<=3)bopt.push_back(t);if(!t)break;}
 for(int i=0;i<7;i++)for(int j=7;j<14;j++)for(int k=14;k<21;k++){
 U tr=bi(i)|bi(j)|bi(k);if((tr&xys)||pc(tr&cm)>1)continue;
 // xy has no old common neighbor (except the future cap s).
 c=pc(tr&cm);if(c!=1)continue;h=2-c;n=29+h;put(28,tr|x|y);
 bool ok=true;for(int r=0;r<28;r++)if(pc(g[r]&g[28])+int(g[28]>>r&1)>2){ok=false;break;}
 if(!ok){del(28);continue;}C[1]++;
 preP=s|(le&~(xys|tr));Rn=rest|(tr&cm);Rp=preP|bits(29,n);Yp=dm;Yn=le|bits(29,n);
 if(pc(Rp)!=6||pc(Rn)!=5+c)abort();
 for(int i0=0;i0<int(bopt.size());i0++){put(29,bopt[i0]);
  if(h==1)core();
  else for(int i1=i0;i1<int(bopt.size());i1++){put(30,bopt[i1]);core();del(30);
   put(30,bopt[i1]|bi(29));core();del(30);}
  del(29);}
 del(28);}
}
int main(int argc,char**v){int l=argc>1?atoi(v[1]):0,r=argc>2?atoi(v[2]):999999;emit=argc>3;
 while(cin>>id){for(int i=0;i<28;i++)cin>>o[i];if(id<l||id>=r)continue;for(int i=21;i<28;i++)if(o[i]&dm){int j=at(o[i]&dm);if(j<i)continue;yy[0]=i;yy[1]=j;yy[2]=28;x=bi(i);y=bi(j);
 if(o[i]&o[j])continue;C[0]++;go();}}
 for(int i=0;i<6;i++)cerr<<C[i]<<' ';cerr<<'\n';}
