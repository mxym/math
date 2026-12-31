#include<bits/stdc++.h>
using namespace std;using u=uint32_t;int pc(u x){return __builtin_popcount(x);}
const int MX=625, NR=150;using B=bitset<MX>;struct C{int r[6];u mask;};struct S{int w;array<int,25>m{};array<u,12>a{};};
int k,t,PN,NN,base[150],low[150];u g[24],W[2],sm[4]={31u<<4,31u<<9,31u<<14,31u<<19};int start[4]={4,9,14,19};vector<C>cards;B in[NR],conf[MX],all;
int idx(int s,int i,int j){return s*25+5*i+j;}
bool legal(u m){for(int i=0;i<24;i++){if(pc(g[i]&m)>2-int(m>>i&1))return 0;for(int j=0;j<i;j++)if((m>>i&m>>j&1)&&pc(g[i]&g[j])>=2-int(g[i]>>j&1))return 0;}return 1;}
void make(){int sh[6][2]={{0,2},{1,3},{0,3},{1,2},{0,1},{2,3}};for(int a=0;a<6;a++)for(int i=0;i<5;i++)for(int j=0;j<5;j++){int x=start[sh[a][0]]+i,y=start[sh[a][1]]+j,r=idx(a,i,j);base[r]=2-int(g[x]>>y&1)-pc(g[x]&g[y]);low[r]=a<4?base[r]:0;}
 W[0]=W[1]=0;for(int h=0;h<2;h++){u S=15|sm[2*h]|sm[2*h+1];for(int i=0;i<24;i++)if(!(S>>i&1)&&!(g[i]&S))W[h]|=1u<<i;}
 for(int s=4;s<6;s++)for(int i=0;i<5;i++)for(int j=0;j<5;j++){int r=idx(s,i,j),f=(s==4?0:1);u m=(1u<<(start[2*f]+i))|(1u<<(start[2*f+1]+j));if(!legal(m)|| (m&W[1-f]))low[r]=base[r];}
 for(auto&x:in)x.reset();all.reset();cards.clear();for(int a=0;a<5;a++)for(int b=0;b<5;b++)for(int c=0;c<5;c++)for(int d=0;d<5;d++){
 C h{{idx(0,a,c),idx(1,b,d),idx(2,a,d),idx(3,b,c),idx(4,a,b),idx(5,c,d)},(1u<<(4+a))|(1u<<(9+b))|(1u<<(14+c))|(1u<<(19+d))};
 bool ok=legal(h.mask);for(auto r:h.r)if(base[r]<=0)ok=0;if(!ok)continue;int s=cards.size();cards.push_back(h);all.set(s);for(auto r:h.r)in[r].set(s);}
 for(int i=0;i<cards.size();i++){conf[i].reset();for(int j=0;j<cards.size();j++)if(pc(cards[i].mask&cards[j].mask)>=3)conf[i].set(j);}}
#include "ff52star.inc"
int cnt,nodecap;int dfs(B left,int *v,int*l,B chosen){if(++cnt>nodecap)return 2;int bi=-1;size_t best=1000;for(int r=0;r<NR;r++){if(l[r]<=0)continue;auto W=(left&in[r]);int m=W.count();if(m<l[r])return 0;if(m==l[r]){bi=r;best=m;break;}if(m<best){bi=r;best=m;}}
 if(bi<0){leafs++;Actual x;return x.run(v,chosen);}auto a=left&in[bi];if(best==l[bi]){while(a.any()){int j=a._Find_first();if(!left[j])return 0;a.reset(j);chosen.set(j);left&=~conf[j];for(int r:cards[j].r){l[r]--;if(--v[r]<0)return 0;if(!v[r])left&=~in[r];}}return dfs(left,v,l,chosen);}
 for(int j=a._Find_first();j<MX;j=a._Find_next(j)){left.reset(j);B b=left&~conf[j];int v2[NR],l2[NR];memcpy(v2,v,NR*4);memcpy(l2,l,NR*4);for(int r:cards[j].r){l2[r]--;if(!--v2[r])b&=~in[r];}auto b2=chosen;b2.set(j);int ans=dfs(b,v2,l2,b2);if(ans)return ans;}return 0;}
int main(int ac,char**av){mode=2;branchcap=ac>2?atoi(av[2]):15;ifstream in(av[1],ios::binary);ifstream src("fn6ff.boards");u forms[188][24];int T[188];for(int k=0;k<188;k++){src>>T[k];for(auto&g:forms[k])src>>g;}uint32_t rec[76];int nb=0;while(in.read((char*)rec,sizeof rec)){k=rec[0];t=T[k];copy(forms[k],forms[k]+24,g);make();Actual x;copy(rec+1,rec+76,x.m);bool ans=x.loaded();cout<<nb++<<" "<<k<<" "<<ans<<" actual search "<<inn<<" stars "<<x.stars<<endl;}}