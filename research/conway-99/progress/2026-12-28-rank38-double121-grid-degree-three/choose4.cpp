#include "panel_6.inc"
using Sec=array<int,37>;
int iv7(int x){const int u[]={0,1,4,5,2,3,6};return u[x];}int m7(int t){t%=7;return t<0?t+7:t;}
struct Strip {int r=0,ix[37]{},F[37][74]{};vector<int>z;vector<vector<int>>g;vector<Col>cs;
 Strip(A39&a,const vector<Col>&ms):cs(ms){
  for(int i=0;i<37;i++)for(int j=0;j<37;j++)F[i][j]=m7(27*(i==j)+1-9*int(a[i+2]>>(j+2)&1));
  for(int j=0;j<37;j++){int h=r;while(h<37&&!F[h][j])h++;if(h==37)continue;swap(F[h],F[r]);int w=iv7(F[r][j]);for(int i=r+1;i<37;i++){int t=F[i][j]*w%7;if(t)for(int k=j;k<37;k++)F[i][k]=m7(F[i][k]-t*F[r][k]);}ix[r++]=j+2;}
  for(int i=2;i<39;i++)if(find(ix,ix+r,i)==ix+r)z.push_back(i);for(int i=0;i<r;i++)for(int j=0;j<2*r;j++)F[i][j]=j>=r?(i==j-r):m7(27*(i==j)+1-9*int(a[ix[i]]>>ix[j]&1));
  for(int j=0;j<r;j++){int k=j;while(k<r&&!F[k][j])k++;assert(k<r);swap(F[j],F[k]);int w=iv7(F[j][j]);for(int i=0;i<2*r;i++)F[j][i]=F[j][i]*w%7;for(int t=0;t<r;t++)if(t!=j&&F[t][j]){int w=F[t][j];for(int i=0;i<2*r;i++)F[t][i]=m7(F[t][i]-w*F[j][i]);}}
  int m=z.size()+cs.size();g.assign(m,vector<int>(m));for(int u=z.size();u<m;u++){Col x=cs[u-z.size()];int p[37]{};for(int i=0;i<r;i++)for(int j=0;j<r;j++)p[i]=m7(p[i]+F[i][r+j]*(1-9*int(x>>ix[j]&1)));
   for(int v=0;v<=u;v++){int t;if(v<(int)z.size()){t=1-9*int(x>>z[v]&1);for(int j=0;j<r;j++)t-=p[j]*(1-9*int(a[z[v]]>>ix[j]&1));}else{Col y=cs[v-z.size()];t=u==v?28:1;for(int j=0;j<r;j++)t-=p[j]*(1-9*int(y>>ix[j]&1));}g[u][v]=g[v][u]=m7(t);}
  }
 }
 bool ok(const int chosen[],int dep){if(z.size()+dep>37)return true;int ix2[37],mm[37][37]{};int n=z.size();for(int i=0;i<n;i++)ix2[i]=i;for(int i=0;i<dep;i++)ix2[n++]=z.size()+chosen[i];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)mm[i][j]=m7(g[ix2[i]][ix2[j]]-9*int(i>=(int)z.size()&&j>=(int)z.size()&&((i-z.size())^1)==j-z.size()));
  int h=0;for(int j=0;j<n;j++){int k=h;while(k<n&&!mm[k][j])k++;if(k==n)continue;swap(mm[h],mm[k]);int w=iv7(mm[h][j]);if(r+h+1>38)return false;for(int i=h+1;i<n;i++){int t=mm[i][j]*w%7;if(!t)continue;for(int k=j;k<n;k++)mm[i][k]=m7(mm[i][k]-t*mm[h][k]);}h++;}return true;
 }
};
bool enumerateAll=false;vector<array<Col,12>>outputs;struct Eval{A39 a;vector<Col> c;vector<array<int,8>> cp;int kept=0,sh=0,ph=0,mod=0;bool found=0;
 Eval(A39 h,int keepmask=63):a(h){int bb=0;for(int i=3;i<15;i++){int j=ind(a[i]&((1ULL<<15)-8));if(j<i)continue;int q=15+ind(a[i]>>15&4095),w=15+ind(a[j]>>15&4095);if(!(a[q]>>w&1))continue;if(!(keepmask>>bb++&1))continue;Col c0=4|(1ULL<<i)|(1ULL<<q),c1=4|(1ULL<<j)|(1ULL<<w);Col bl=(a[i]|a[j]|a[q]|a[w])>>27;int d0=63^(bl&63),d1=63^(bl>>6&63);assert(pop(d0&7)==1&&pop(d0&56)==1&&pop(d1&7)==1&&pop(d1&56)==1);array<int,8> pp{};
  for(int k=0;k<4;k++){Col m=(Col(k&1?d0:0)<<27)|(Col(k&2?d1:0)<<33),n=(Col(k&1?0:d0)<<27)|(Col(k&2?0:d1)<<33);pp[2*k]=c.size();c.push_back(c0|m);pp[2*k+1]=c.size();c.push_back(c1|n);}cp.push_back(pp);}
  int used[12]{}, left[39][39],first[64]={};for(int i=0;i<39;i++)for(int j=0;j<i;j++)left[i][j]=2-int(a[i]>>j&1)-pop(a[i]&a[j]);Strip S(a,c);
  function<void(int)>rec=[&](int d){if(found&&!enumerateAll)return;if(d==(int)cp.size()){found=1;if(enumerateAll){array<Col,12>v{};for(int z=0;z<2*d;z++)v[z]=c[used[z]];outputs.push_back(v);}return;}for(int k=0;k<4;k++){sh++;int p=cp[d][2*k],q=cp[d][2*k+1];Col m=c[p],n=c[q];assert((m&n)==4);
  bool ok=1;for(int z=0;z<2&&ok;z++){Col t=z?n:m,u=z?m:n;for(Col h=t;h;h&=h-1){int j=ind(h);for(Col r=h&(h-1);r;r&=r-1)if(left[ind(r)][j]<=0){ok=0;break;}if(!ok)break;}
   for(int i=0;i<39&&ok;i++)if(pop(a[i]&t)+int(u>>i&1)>2-int(t>>i&1))ok=0;
   for(int i=0;i<2*d&&ok;i++)if(pop(t&c[used[i]])>2)ok=0;
  }if(!ok)continue;ph++;used[2*d]=p;used[2*d+1]=q;if(!S.ok(used,2*d+2))continue;mod++;
  auto act=[&](Col t,int s){for(Col a=t;a;a&=a-1){int j=ind(a);for(Col r=a&(a-1);r;r&=r-1)left[ind(r)][j]+=s;}};
  act(m,-1);act(n,-1);rec(d+1);act(m,1);act(n,1);if(found&&!enumerateAll)break;
  }};rec(0);
 }};

int main(int ac,char**av){ini();enumerateAll=true;int k,w,x,m,b;ll u,v;while(cin>>k>>u>>v>>w>>x>>m>>b){assert(b==4||b==6);auto a=make39(u,v,w,x);for(int choice=0;choice<(1<<b);choice++)if(pop(choice)==4){outputs.clear();Eval E(a,choice);assert(E.cp.size()==4);for(auto&rr:outputs){cout<<k<<" "<<u<<" "<<v<<" "<<w<<" "<<x<<" "<<m<<" 4";for(int j=0;j<8;j++)cout<<" "<<rr[j];cout<<"\n";}}}}
