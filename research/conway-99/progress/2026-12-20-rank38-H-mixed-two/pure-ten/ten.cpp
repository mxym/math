#define main prior_main
#include "binary_star_best.cpp"
#undef main
#include <set>
int nx=0, wantB[18],remainingB[18],ordS[10],partner[10],degBP[18][18];
vector<int> domainH[1000];int leftID[3600],rightID[3600],rightIn[1000];Mask cannotPartner[3600];
struct Frame{array<int,10> t;int ed[4];};vector<Frame>frames;array<int,4> h0;int post[10];unsigned long long cnt,capmax;bool found,truncated;
void rec10(int k,const Frame&fr){
 if(k==10){for(int j=0;j<18;j++)assert(remainingB[j]==0);found=true;return;}
 if(++cnt>capmax){truncated=true;return;}
 int pos=ordS[k],oldmate=partner[pos],mate=oldmate<0?-1:post[oldmate];post[pos]=k;
 for(int z:domainH[fr.t[pos]]){
  int y=rightID[z];if(rightIn[y])continue;auto Y=sideR.tr[y];bool ok=1;
  for(int a:Y)if(!remainingB[a])ok=0;
  for(int i=0;i<3;i++)for(int j=0;j<i;j++)if(degBP[Y[i]][Y[j]]>=sideR.D[Y[i]][Y[j]])ok=0;
  for(int j=0;j<k&&ok;j++){int v=V[j],edge=mate==j; if(pop(m[v]&m[z])>2-edge || (edge&&((m[v]&cannotPartner[z])||(m[z]&cannotPartner[v]))))ok=0;}
  if(!ok)continue;
  int prevRank=rankH,prevDep=depN;
  if(!addrow(k,z,mate))continue;
  int hc1[4];copy(h[z],h[z]+4,hc1);for(int i=0;i<rankH;i++){int e=hc1[pivs[i]];for(int j=0;j<4;j++)hc1[j]=mod(hc1[j]-e*hh[i][j]);}
  if(hc1[0]||hc1[1]||hc1[2]||hc1[3])rankH++;else depN++;
  V[k]=z;rightIn[y]=1;for(int a:Y){remainingB[a]--;for(int b:Y)if(a!=b)degBP[a][b]++;}rec10(k+1,fr);
  for(int a:Y){remainingB[a]++;for(int b:Y)if(a!=b)degBP[a][b]--;}rightIn[y]=0;rankH=prevRank;depN=prevDep;
  if(found||truncated)break;
 }post[pos]=-1;
}
int main(int ac,char**av){int mode=atoi(av[1]),start=atoi(av[2]),end=atoi(av[3]);capmax=strtoull(av[4],0,10);
 FILE*f=fopen("pair-11.txt","r");assert(f);input(f);fclose(f);readgram("pair-11.gram");load_real("real-11.bin",sideL.tr.size(),sideR.tr.size());
 string fn="pure-ten-"+to_string(mode)+".txt"; f=fopen(fn.c_str(),"r");assert(f);for(int&v:wantB)assert(fscanf(f,"%d",&v)==1);Frame t;set<int>allowed;
 while(fscanf(f,"%d",&t.t[0])==1){for(int j=1;j<10;j++)assert(fscanf(f,"%d",&t.t[j])==1);for(int&z:t.ed)assert(fscanf(f,"%d",&z)==1);frames.push_back(t);for(int z:t.t)allowed.insert(z);}fclose(f);
 f=fopen("pair-11h1.orbits","r");int n,a,b,chart=0;
 while(fscanf(f," rep %d %d %d",&n,&a,&b)==3){
  if(chart<start||chart>=end){chart++;continue;}init(n,a,b);vector<Cand>cc;for(auto c:cand)if(allowed.count(c.x))cc.push_back(c);
  int kl=sideL.tr.size(),kr=sideR.tr.size();for(auto&d:domainH)d.clear();int ns=cc.size();assert(ns<3600);
  for(int i=0;i<ns;i++){
   auto c=cc[i];m[i]=c.z;domainH[c.x].push_back(i);leftID[i]=c.x;rightID[i]=c.y;
   int z=sideL.z[c.x];h[i][0]=z%7;h[i][1]=z/7%7;h[i][2]=z/49;h[i][3]=dotv[sideR.z[c.y]][singleB];Mask bl=0;
   for(int j=0;j<36;j++){int ct=int(m[i]>>j&1);for(int t=0;t<18;t++)if(j<18?sideL.G[j][t]:sideR.G[j-18][t])ct+=m[i]>>(18*(j/18)+t)&1;assert(ct<=2);if(ct==2)bl|=Mask(1)<<j;}cannotPartner[i]=bl;
   for(int j=0;j<=i;j++){auto d=cc[j];R[i][j]=R[j][i]=mod((i==j?0:4)-b0[0]-lc[c.x]-rc[c.y]-lc[d.x]-rc[d.y]-ll[c.x*kl+d.x]-rrr[c.y*kr+d.y]-lr[c.x*kr+d.y]-lr[d.x*kr+c.y]);
   long long r=(long long)(i==j?28:1)*den-g0[1]-cu[c.x]-cv[c.y]-cu[d.x]-cv[d.y]-uu[c.x*kl+d.x]-vv[c.y*kr+d.y]-uv[c.x*kr+d.y]-uv[d.x*kr+c.y];assert(abs(r)<0x70000000);ri[i][j]=ri[j][i]=r;
   }
  }
  int complete=0,one=0,timeout=0,idx=0;unsigned long long work=0;
  for(auto&fr:frames){if(ac>=6&&idx>=atoi(av[5]))break;idx++;copy(wantB,wantB+18,remainingB);fill(post,post+10,-1);fill(partner,partner+10,-1);
   for(int t=0;t<4;t+=2){int ix=find(fr.t.begin(),fr.t.end(),fr.ed[t])-fr.t.begin(),jx=find(fr.t.begin(),fr.t.end(),fr.ed[t+1])-fr.t.begin();assert(ix<10&&jx<10);partner[ix]=jx;partner[jx]=ix;}
   iota(ordS,ordS+10,0);sort(ordS,ordS+10,[&](int i,int j){return make_pair(domainH[fr.t[i]].size(),partner[i]<0)<make_pair(domainH[fr.t[j]].size(),partner[j]<0);});cnt=0;rankH=depN=geo=0;found=truncated=false;rec10(0,fr);
   if(found)one++;else if(truncated)timeout++;else complete++;work+=cnt;
  }printf("%d %d %d %d %d %d %llu\n",chart,mode,ns,complete,one,timeout,work);fflush(stdout);chart++;
 }fclose(f);}
