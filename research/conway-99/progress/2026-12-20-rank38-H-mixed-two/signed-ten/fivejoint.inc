unsigned char F[900][900];int lookup1[10000],h4[900][4],npoint,markedClass[2][4][40];U adjoldm[36],blockedOld[10000],edgeAt[10];int Fdim[6];long long surviveF[2][4];
void input5(int cid){string name="fivegram-"+to_string(cid)+".bin";FILE*fp=fopen(name.c_str(),"rb");assert(fp);assert(fread(&npoint,4,1,fp)==1&&npoint<900);fill(lookup1,lookup1+10000,-1);for(int i=0;i<npoint;i++){int j;assert(fread(&j,4,1,fp)==1);lookup1[j]=i;assert(fread(h4[i],4,4,fp)==4);}for(int i=0;i<npoint;i++)assert(fread(F[i],1,npoint,fp)==size_t(npoint));fclose(fp);}
struct Fseen{array<unsigned char,3> wu;};struct Hold{vector<Fseen>s[2];};unordered_map<U,Hold>keep5;
#include "cross5.inc"
Fseen calc5(int si,int *raw,int ep,int &wp,int *sames){Fseen ret{{99,99,99}};int A0[4][5],pil[4]={};int v[5],nr=0;for(int i=0;i<5;i++){v[i]=lookup1[raw[i]];assert(v[i]>=0);for(int j=0;j<4;j++)A0[j][i]=h4[v[i]][j];}
 int inv[7]={0,1,4,5,2,3,6};for(int t=0;t<5&&nr<4;t++){int p=nr;while(p<4&&!A0[p][t])p++;if(p==4)continue;for(int k=0;k<5;k++)swap(A0[p][k],A0[nr][k]);int d=inv[A0[nr][t]];for(int k=0;k<5;k++)A0[nr][k]=d*A0[nr][k]%7;
  for(int j=0;j<4;j++)if(j!=nr&&A0[j][t]){int e=7-A0[j][t];for(int k=0;k<5;k++)A0[j][k]=(A0[j][k]+e*A0[nr][k])%7;}pil[nr++]=t;}
 Fdim[nr]++;int K[5][5]={},d=0;for(int j=0;j<5;j++){bool pre=false;for(int i=0;i<nr;i++)pre|=pil[i]==j;if(pre)continue;K[d][j]=1;for(int i=0;i<nr;i++)K[d][pil[i]]=(7-A0[i][j])%7;d++;}
 int need[15],cost[10][15],q0=0,ends[10][2],extent=0, eok[10];for(int i=0;i<5;i++)for(int j=0;j<i;j++){ends[extent][0]=i;ends[extent][1]=j;
  int x=raw[i],y=raw[j];eok[extent++]=__builtin_popcountll(m[x]&m[y])<2 &&!(blockedOld[x]&m[y])&&!(blockedOld[y]&m[x]);}
 for(int i=0;i<d;i++)for(int j=0;j<=i;j++){int z=0;for(int a=0;a<5;a++)for(int b=0;b<5;b++)z+=K[i][a]*K[j][b]*F[v[a]][v[b]];need[q0]=z%7;for(int k=0;k<10;k++){int a=ends[k][0],b=ends[k][1];cost[k][q0]=(K[i][a]*K[j][b]+K[j][a]*K[i][b])%7;}q0++;}
 now5.clear();
 for(int mask=0;mask<1024;mask++){int f=__builtin_popcount((unsigned)mask),full=ep+f-5*si;if(full<1||full>3||f>3||5*full+wp>17)continue;
 unsigned z=mask;int deg[5]={},nbs[5]={};bool ok=1;int totals[15]={};while(z){int e=__builtin_ctz(z);z&=z-1;if(!eok[e]){ok=0;break;}int a=ends[e][0],b=ends[e][1];deg[a]++;deg[b]++;nbs[a]|=1<<b;nbs[b]|=1<<a;
 for(int g=0;g<q0;g++)totals[g]+=cost[e][g];}if(!ok)continue;for(int g=0;g<q0;g++)if(totals[g]%7!=need[g])ok=0;if(!ok)continue;
 int w=wp;for(int a=0;a<5;a++){w+=choose2(deg[a]+sames[a])-choose2(sames[a]);if(deg[a]+oppbase[raw[a]]<0||deg[a]+oppbase[raw[a]]>5)ok=false;
 for(int b=0;b<a;b++)if(__builtin_popcount(nbs[a]&nbs[b])+__builtin_popcountll(m[raw[a]]&m[raw[b]])>2-(nbs[a]>>b&1))ok=false;
 U seen=0,twice=0;for(int b=0;b<5;b++)if(nbs[a]>>b&1){U m0=m[raw[b]];if(m0&(twice|(seen&positiveOld[raw[a]])))ok=false;twice|=m0&seen;seen|=m0;}}
 if(!ok||w+5*full>17)continue;Fixed ff0{};for(int a=0;a<5;a++)ff0.id[a]=raw[a];ff0.e=full;ff0.w=w;ff0.edges=mask;now5.push_back(ff0);ret.wu[full-1]=min(int(ret.wu[full-1]),w);
 }
 return ret;}
