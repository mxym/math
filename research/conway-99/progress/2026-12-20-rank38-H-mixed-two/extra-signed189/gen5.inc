unsigned char F[1200][1200];int lookup1[10000],h4[1200][4],npoint,markedClass[2][4][40];U adjoldm[36],blockedOld[10000],edgeAt[10];int Fdim[6];long long surviveF[2][4];
void input5(int cid){string name="spgram-"+to_string(cid)+".bin";FILE*fp=fopen(name.c_str(),"rb");assert(fp);assert(fread(&npoint,4,1,fp)==1&&npoint<1200);fill(lookup1,lookup1+10000,-1);for(int i=0;i<npoint;i++){int j;assert(fread(&j,4,1,fp)==1);lookup1[j]=i;assert(fread(h4[i],4,4,fp)==4);}for(int i=0;i<npoint;i++)assert(fread(F[i],1,npoint,fp)==size_t(npoint));fclose(fp);}
struct Fseen{array<unsigned char,3> wu;};struct Hold{vector<Fseen>s[2];};unordered_map<U,Hold>keep5;
#include "cross10.inc"
Fseen calc5(int si,int *raw,int ep,int &wp,int *sames){Fseen ret{{99,99,99}};int A0[4][5],pil[4]={};int v[5],nr=0;for(int i=0;i<5;i++){v[i]=lookup1[raw[i]];assert(v[i]>=0);for(int j=0;j<4;j++)A0[j][i]=h4[v[i]][j];}
 int inv[7]={0,1,4,5,2,3,6};for(int t=0;t<5&&nr<4;t++){int p=nr;while(p<4&&!A0[p][t])p++;if(p==4)continue;for(int k=0;k<5;k++)swap(A0[p][k],A0[nr][k]);int d=inv[A0[nr][t]];for(int k=0;k<5;k++)A0[nr][k]=d*A0[nr][k]%7;
  for(int j=0;j<4;j++)if(j!=nr&&A0[j][t]){int e=7-A0[j][t];for(int k=0;k<5;k++)A0[j][k]=(A0[j][k]+e*A0[nr][k])%7;}pil[nr++]=t;}
 Fdim[nr]++;int K[5][5]={},d=0;for(int j=0;j<5;j++){bool pre=false;for(int i=0;i<nr;i++)pre|=pil[i]==j;if(pre)continue;K[d][j]=1;for(int i=0;i<nr;i++)K[d][pil[i]]=(7-A0[i][j])%7;d++;}
 int need[15],cost[10][15],q0=0,ends[10][2],extent=0, eok[10];for(int i=0;i<5;i++)for(int j=0;j<i;j++){ends[extent][0]=i;ends[extent][1]=j;
  int x=raw[i],y=raw[j];eok[extent++]=__builtin_popcountll(m[x]&m[y])<2 &&!(blockedOld[x]&m[y])&&!(blockedOld[y]&m[x]);}
 for(int i=0;i<d;i++)for(int j=0;j<=i;j++){int z=0;for(int a=0;a<5;a++)for(int b=0;b<5;b++)z+=K[i][a]*K[j][b]*F[v[a]][v[b]];need[q0]=z%7;for(int k=0;k<10;k++){int a=ends[k][0],b=ends[k][1];cost[k][q0]=(K[i][a]*K[j][b]+K[j][a]*K[i][b])%7;}q0++;}
 now5.clear();
 unsigned allowed=0;for(int j=0;j<10;j++)if(eok[j])allowed|=1<<j;
 for(unsigned bits=0;;bits=(bits-allowed)&allowed){
 int mask=bits,f=__builtin_popcount(bits);
 int deg[5]={},nbs[5]={},totals[15]={};for(unsigned z=mask;z;z&=z-1){int e=__builtin_ctz(z);int a=ends[e][0],b=ends[e][1];deg[a]++;deg[b]++;nbs[a]|=1<<b;nbs[b]|=1<<a;for(int g=0;g<q0;g++)totals[g]+=cost[e][g];}
 bool ok=1;for(int g=0;g<q0;g++)if(totals[g]%7!=need[g])ok=0;
 int aa=wp+f,bb=0,ab=0,Lsum=0;
 for(int a=0;a<5&&ok;a++){int E=deg[a],B=E+oppbase[raw[a]];if(B<0||B>5){ok=false;break;}aa+=choose2(E);bb+=choose2(B);ab+=E*B;Lsum+=B;
 for(int b=0;b<a;b++)if(__builtin_popcount((unsigned)(nbs[a]&nbs[b]))+__builtin_popcountll(m[raw[a]]&m[raw[b]])>2-(nbs[a]>>b&1))ok=false;
 U seen=0,twice=0;for(int b=0;b<5;b++)if(nbs[a]>>b&1){U m0=m[raw[b]];if(m0&(twice|(seen&positiveOld[raw[a]])))ok=false;twice|=m0&seen;seen|=m0;}}
 if(ok&&aa<=20&&bb<=20&&Lsum+ab<=50){Fixed t{};for(int i=0;i<5;i++)t.id[i]=raw[i];t.e=f;t.edges=mask;t.a2=aa;t.b2=bb;t.ab=ab;t.L=Lsum;now5.push_back(t);}
 if(bits==allowed)break;
 }
 return ret;}
