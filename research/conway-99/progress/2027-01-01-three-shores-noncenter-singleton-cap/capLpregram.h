// Disposable early exact deductions. All three pools cover the whole complement.
int pn[3],pa[48][4],pe[3][3];
Bproj smallproj[2];
struct FF{U v;int h, ei, bb,plain,mask;};vector<FF> fine;
bool prepold(){
 pn[0]=12-c;pn[1]=9+c;pn[2]=47+c;
 U b0=bits(29,n0);int ycu=0,bc=0;
 for(U i=b0;i;i&=i-1)bc+=pc(g[at(i)]&b0);
 pe[0][0]=maxhidden;pe[1][1]=8-bc/2;pe[0][1]=4*pn[0];
 for(int i=0;i<n0;i++){
 pa[i][0]=nn[i];pa[i][1]=nb[i];pa[i][2]=np[i];pa[i][3]=0;
 if(b0&bi(i))pe[1][1]-=nb[i]; // edges joining a named blind to unnamed blinds
 if(dm&bi(i))pe[0][1]+=nn[i];if(Yn&bi(i))pe[0][1]-=nn[i];
 }pe[1][0]=pe[0][1];
 for(int i=0;i<2;i++){pe[i][2]=14*pn[i]-2*pe[i][i]-pe[i][1-i];for(int j=0;j<n0;j++)pe[i][2]-=pa[j][i];pe[2][i]=pe[i][2];}
 int twice=14*pn[2]-pe[0][2]-pe[1][2];for(int j=0;j<n0;j++)twice-=pa[j][2];if(twice&1)return false;pe[2][2]=twice/2;
 for(auto &l:pe)for(int k:l)if(k<0)return false;
 for(int j=0;j<2;j++)if(!smallproj[j].prep(g,n0,pa,pe,pn,j))return false;
 return colors();
}
bool smallrow(ZR v,FF &f){
 U m=v.v;int r=v.h;
 int b=4+pc(m&dm)-pc(m&Yn), l=14-pc(m)-v.de-b;
 if(b<0||l<0)return false;
 array<int,3> d={v.de,b,l};
 for(int j=0;j<2;j++)if(!smallproj[j].test(m,0,d,pn))return false;
 int req[3], mnow[40], ds=14-pc(m);
 for(int i=0;i<n0;i++){mnow[i]=2-int(m>>i&1)-pc(g[i]&m);if(mnow[i]<0)return false;}
 for(int i=0;i<n0;i++){
 int t=2*ds-mnow[i]-int(m>>i&1)*ds;
 for(U vs=g[i];vs;vs&=vs-1)t-=mnow[at(vs)];if(t<0)return false;
 }
 int t=2*ds-ds;for(U vs=m;vs;vs&=vs-1)t-=mnow[at(vs)];if(t<0)return false;
 for(int i=0;i<3;i++)req[i]=mnow[yy[i]];
 int mask=0;
 for(int mate=0;mate<(v.de?3:1);mate++){
 int b7[7]={req[0],req[1],req[2],0,0,0,l};
 if(v.de){if(!b7[mate]||(mate==r&&r!=2))continue;--b7[mate];b7[3+mate]=1;}
 if(b7[0]+b7[1]+b7[2]!=b)continue;
 bool ok=true;
 for(int i=0;i<n0&&ok;i++){
  ok=false;int mi=int(m>>i&1);
  for(auto &o:opts[i]){if(o.a[3+r]<mi)continue;int lo=0,hi=0;
  for(int j=0;j<7;j++){int p=o.a[j]-(j==3+r?mi:0), sz=ns[j]-int(j==3+r);
    lo+=max(0,p+b7[j]-sz);hi+=min(p,b7[j]);}
  if(lo<=mnow[i]&&mnow[i]<=hi){ok=true;break;}
 }}
 if(ok)mask|=1<<mate;
 }
 if(!mask)return false;f={m,r,v.de,b,l,mask};return true;
}
int fixedPortPair(int i,int j){
 auto &a=fine[i],&b=fine[j];int old=pc(a.v&b.v);if(old>2)return false;
 // Match in R-negative shore: no common neighbor anywhere in that shore.
 if(a.v&b.v&Rn)return false;
 int res=0;for(int adj=0;adj<=1;adj++){
 if(adj){
 bool mc=true;for(U v=a.v;v;v&=v-1){int x=at(v);if(pc(g[x]&b.v)+int(b.v>>x&1)>1)mc=false;}for(U v=b.v;v;v&=v-1){int x=at(v);if(pc(g[x]&a.v)+int(a.v>>x&1)>1)mc=false;}if(!mc)continue;
 if(!a.ei||!b.ei||old>1||!(a.mask>>b.h&1)||!(b.mask>>a.h&1))continue;
 if(!(a.v&s)&&!(b.v&s)&&pc(a.v&b.v&Rp)!=1)continue;
 }
 for(int aa=0;aa<3;aa++)if(a.mask>>aa&1)for(int bb=0;bb<3;bb++)if(b.mask>>bb&1){
 if(adj&&(aa!=b.h||bb!=a.h))continue;
 int lo=0,hi=min(a.plain,b.plain);
 for(int k=0;k<3;k++){int u=2-int(a.v>>yy[k]&1)-pc(a.v&g[yy[k]])-int(a.ei&&k==aa);
 int v=2-int(b.v>>yy[k]&1)-pc(b.v&g[yy[k]])-int(b.ei&&k==bb);int sz=ns[k];
 lo+=max(0,u+v-sz);hi+=min(u,v);}
 int paid=2-adj-old;
 if(lo<=paid&&paid<=hi)res|=1<<adj;
 }}return res;
}
