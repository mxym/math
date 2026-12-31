#include<cstdio>
#include<cstdint>
#include<cstdlib>
#include<vector>
#include<array>
#include<algorithm>
#include<cassert>
#include<cstring>
using namespace std;using M=uint64_t;using V=vector<M>;using ST=vector<V>;int bc(M a){return __builtin_popcountll(a);}M bt(int i){return M(1)<<i;}
int nd,nh,nr,np,n,l,rr,cur,code[32],touch[32],hh[32],prc[24],prs[24],link[4],mode;M P[4][2],H[2],touchRoot[4];int si(int i,int k){return code[i]>>k&1;}
bool rootok(M v,int i){for(int k=0;k<nd;k++)if(bc(v&touchRoot[k])>2-int((v>>(nr+k))&1))return false;return true;}
ST gen(){
 ST s(n);H[0]=H[1]=0;memset(P,0,sizeof P);memset(touchRoot,0,sizeof touchRoot);
 for(int i=0;i<nh;i++){H[hh[i]]|=bt(i);for(int k=0;k<nd;k++)if(touch[i]>>k&1)touchRoot[k]|=bt(i);}
 for(int k=0;k<nd;k++)for(int j=0;j<nd;j++)if(link[k]>>j&1)touchRoot[k]|=bt(nr+j);
 for(int k=0;k<nd;k++)s[nr+k]={touchRoot[k]};
 int loc=0;for(int k=0;k<3;k++){int z=0;for(int i=0;i<l;i++)z+=2*si(i,k)-1;for(int sig=0;sig<2;sig++)for(int t=0;t<(nd+3+(sig?-z:z))/2;t++){prc[loc]=k;prs[loc]=sig;P[k][sig]|=bt(nh+loc);loc++;}}assert(loc==np);
 for(int i=0;i<nh;i++){
  int h=hh[i],d=bc(touch[i]);M cr=0,sm=0,rootBits=M(touch[i])<<nr;
  for(int j=0;j<nh;j++){int dist=bc(code[i]^code[j]);if(hh[j]==h){if(dist==3&&(!mode||d||touch[j]))sm|=bt(j);}else if(dist>=2)cr|=bt(j);}
  for(M same=sm;;same=(same-1)&sm){int a=bc(same);for(M cross=cr;;cross=(cross-1)&cr){
   M w=same|cross|rootBits;int need=4+a-2*d;
   if(bc(cross)==need&&rootok(w,i)){
    if(mode&&!d){int cnt=0;for(M v=cross;v;v&=v-1)cnt+=!touch[__builtin_ctzll(v)];if(cnt<2+a)goto next;}
    {int req[4]={},tot=0;bool ok=true;for(int k=0;k<3;k++){int e=0;for(M v=cross;v;v&=v-1)e+=si(i,k)==si(__builtin_ctzll(v),k);req[k]=e+d-a;tot+=req[k];if(req[k]<0||req[k]>bc(P[k][1-si(i,k)]))ok=false;}
    if(ok&&bc(w)+tot<=14){V part[4];for(int k=0;k<3;k++){M p=P[k][1-si(i,k)];for(M z=p;;z=(z-1)&p){if(bc(z)==req[k])part[k].push_back(z);if(!z)break;}}
    for(auto v0:part[0])for(auto v1:part[1])for(auto v2:part[2])s[i].push_back(w|v0|v1|v2);}}
   }
   next: if(!cross)break;
  }if(!same)break;}
  if(s[i].empty())return s;
 }
 for(int u=0;u<np;u++){
  int i=nh+u,k=prc[u],b=prs[u];M so=P[k][1-b];
  for(M j=so;;j=(j-1)&so){int e=bc(j);V sh[2];for(int h=0;h<2;h++){M p=0;for(int t=0;t<nh;t++)if(hh[t]==h&&si(t,k)!=b)p|=bt(t);
  for(M x=p;;x=(x-1)&p){if(bc(x)==4-e&&rootok(x,i))sh[h].push_back(x);if(!x)break;}}
  for(M a:sh[0])for(M c:sh[1]){M m=a|c;bool ok=true;for(int v=0;v<3;v++)if(v!=k){int z=0;for(M x=m;x;x&=x-1)z+=2*si(__builtin_ctzll(x),v)-1;if(z)ok=false;}if(ok)s[i].push_back(m|j);}if(!j)break;}
  if(s[i].empty())return s;
 }
 return s;
}
long long nodes,limit=100;
bool go(ST s){nodes++;if(nodes>limit)return true;for(auto& v:s)if(v.empty())return false;bool ch;do{ch=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){int m=0;for(M x:s[i]){int t=int(x>>j&1);bool found=false;for(M y:s[j])if(int(y>>i&1)==t&&bc(x&y)<=2-t){found=true;break;}if(found)s[i][m++]=x;}if(!m)return false;if(m!=(int)s[i].size()){s[i].resize(m);ch=true;}}}while(ch);
 int z=-1;for(int i=0;i<n;i++)if(s[i].size()>1&&(z<0||s[i].size()<s[z].size()))z=i;if(z<0)return true;V p=s[z];for(M x:p){s[z]={x};if(go(s))return true;}return false;}
bool ac(ST& s){
 for(auto& v:s)if(v.empty())return false; bool ch; do{ch=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){int m=0;for(M x:s[i]){int t=int(x>>j&1);bool found=false;for(M y:s[j])if(int(y>>i&1)==t&&bc(x&y)<=2-t){found=true;break;}if(found)s[i][m++]=x;}if(!m)return false;if(m!=(int)s[i].size()){s[i].resize(m);ch=true;}}}while(ch);return true;
}
int main(int argc,char**argv){if(argc>1)limit=atoll(argv[1]);while(scanf("%d%d%d%d%d",&cur,&l,&rr,&nd,&mode)==5){nh=l+rr;np=3*(3+nd);nr=nh+np;n=nr+nd;assert(n<=44&&nd<=4&&nh<=32);for(int j=0;j<nd;j++)assert(scanf("%d",&link[j])==1);for(int i=0;i<nh;i++){assert(scanf("%d%d",&code[i],&touch[i])==2);hh[i]=i>=l;}nodes=0;ST s=gen();if(!ac(s)||!go(s)){printf("K %d 0\n",cur);continue;}printf("H %d %d\n",cur,n);for(int v=0;v<n;v++){printf("%d %d %zu",v,(v<nh?128*hh[v]+8*touch[v]+code[v]:(v<nr?512+2*prc[v-nh]+prs[v-nh]:520+v-nr)),s[v].size());for(M w:s[v])printf(" %llu",(unsigned long long)w);puts("");}fflush(stdout);}}
