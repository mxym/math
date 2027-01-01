#define SUPPORT_ONLY
#include "pent-glue.cpp"
#undef SUPPORT_ONLY
constexpr U bit(int i){return U(1)<<i;}
int low(U t){return __builtin_ctzll(t);}
int lit[10],dd[4],dmask[10],mask0;
int partners[5];
void setup(int mask){
 int a[3]={0,1,2};int z=0;do{memcpy(pm[z++],a,3*sizeof(int));}while(next_permutation(a,a+3));
 int ctr=0,r=0;mask0=mask;
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
  int t=ctr++;uv[t][0]=i;uv[t][1]=j;dmask[t]=(1<<i)|(1<<j);
  if(!(mask>>t&1))dd[r++]=t;
 }
 assert(r==4);
}
bool edge(int i,int j){return G[i]>>j&1;}
int av[33][33];U banned[33];int width[33];
void parse(string s){
 ts.clear();assert(s.size()==24);
 for(int i=0;i<6;i++){
  T t;t.e=s[i*4]-'0';lit[t.e]=5+i;int k=0;
  for(int j=0;j<5;j++)if(!(dmask[t.e]>>j&1)){
   t.a[k]=j;
   memcpy(t.p[k],pm[s[4*i+1+k]-48],sizeof(t.p[k]));k++;
  }
  ts.push_back(t);
 }
 core(6);
 for(int i=0;i<33;i++){
  banned[i]=0;width[i]=14-pc(G[i]);
  for(int j=0;j<33;j++)if(i!=j){
   int k=2-edge(i,j)-pc(G[i]&G[j]);assert(k>=0);av[i][j]=k;
   if(!k)banned[i]|=bit(j);
  }
 }
}
inline bool possible(U m){
 for(U b=m;b;b&=b-1)if(m&banned[low(b)])return false;
 for(int v=0;v<33;v++)if(pc(G[v]&m)+((m>>v)&1)>2)return false;
 return true;
}
struct Pack{U r[3];};
vector<Pack> opts2[4];
U pat[4][27];int tri[4][3],prm[4][3],loc[10][3],locmask[4];
int llen[4],pairtype[10][10];
int slot(int k,int j,int v){return 3*tri[k][j]+v;}
int code(int u,int j){return j==0?u%3:j==1?(u/3)%3:u/9;}
int req[4],firstpos[4];
void build(int k){
 int e=dd[k],c=0;llen[k]=0;auto&L=opts2[k];L.clear();
 for(int i=0;i<5;i++)if(!(dmask[e]>>i&1)){
   int b=31^dmask[e]^(1<<i);int j=0;while(dmask[j]!=b)j++;
   tri[k][c]=i;prm[k][c++]=lit[j];if(lit[j])llen[k]++;
 }
 int s=0;while(s<3&&!prm[k][s])s++;assert(s<3);firstpos[k]=s;
 int list[3][9],sz[3]={};
 for(int i=0;i<27;i++){
   U m=0;
   for(int a=0;a<3;a++){
    int x=slot(k,a,code(i,a));m|=bit(x);
    int y=prm[k][a];if(y){U u=G[x]&(7ULL<<(3*y));assert(pc(u)==1);m|=u;}
   }
   pat[k][i]=m;
   if(possible(m)){int t=code(i,s);list[t][sz[t]++]=i;}
 }
 for(int a=0;a<sz[0];a++)for(int b=0;b<sz[1];b++)for(int j=0;j<sz[2];j++){
   U x=pat[k][list[0][a]],y=pat[k][list[1][b]],z=pat[k][list[2][j]];
   if(x&y&z&~32767ULL)continue;
   if(((x&y)|(x&z)|(y&z))&~32767ULL)continue;
   if(pc(x&y)>2||pc(x&z)>2||pc(y&z)>2||pc(x&y&z)>=2)continue;
   if(pc(x&y)==2&&av[low(x&y)][low((x&y)&((x&y)-1))]<2)continue;
   if(pc(y&z)==2&&av[low(y&z)][low((y&z)&((y&z)-1))]<2)continue;
   if(pc(x&z)==2&&av[low(x&z)][low((x&z)&((x&z)-1))]<2)continue;
   L.push_back({x,y,z});
 }
}

