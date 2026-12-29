#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;int pc(int a){return __builtin_popcount(a);}int st(int a,int i){return a>>i&1;}int n=9,ALL=(1<<9)-1,R[12],S[12],ok[2][512];int rows;
struct H{int neg,pos,k;};long long counts[4][4][4][4]{},binp=0, binc=0; 
int main(){for(int id=0;scanf("%d",&R[0])==1;id++){for(int i=1;i<n;i++)scanf("%d",R+i);fill(S,S+n,0);for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(st(R[i],j))S[j]|=1<<i; for(int e=0;e<2;e++){int *T=e?S:R;for(int m=0;m<=ALL;m++){ok[e][m]=1;for(int x=0;x<n;x++)for(int y=0;y<x;y++)if(st(m,x)&&st(m,y)&&pc(T[x]&T[y])>=2)ok[e][m]=0;}}
for(int a=0;a<n;a++)for(int b=0;b<n;b++)if(a!=b){int A=1<<a,B=1<<b,N=ALL^A^B,NA=R[a],NB=R[b],common=NA&NB; auto hats=[&](int a,int b){vector<H> L;for(int m=1;m<=ALL;m++)if(pc(m)<=3&&st(m,a)&&!st(m,b)&&ok[0][m])for(int p=1;p<=ALL;p++)if(pc(p)==pc(m)&&!(p&R[a])&&ok[1][p])L.push_back({m,p,pc(m)});return L;}; auto HH=hats(a,b),KK=hats(b,a);
for(auto u:HH)for(auto v:KK){if((u.neg&v.neg)||(u.pos&v.pos)||(u.k==3&&v.k==3)||(NA|NB|u.pos|v.pos)!=ALL)continue; int nzx=NB&~NA&~(u.pos|v.pos),nzy=NA&~NB&~(u.pos|v.pos);if(!nzx||!nzy)continue;int ub=u.pos&NB,vc=v.pos&NA;if(pc(ub)>1||pc(vc)>1)continue;int nu=(u.neg|v.neg)&N,nfree=N^nu;
for(int cm=-1;cm;){if(cm==-1)cm=common;else cm=(cm-1)&common;int bp=cm|ub,cp=(common^cm)|vc;int bnreq=n-6+pc(bp)-pc(nu);if(bnreq<0||bnreq>pc(nfree))continue;
int mustB=0,mustC=0;bool bad=false;for(int i=0;i<n;i++)if(st(N,i)){int be=pc(bp&R[i]),ce=pc(cp&R[i]);if(st(nu,i)){if(be>st(u.neg,i)||ce>st(v.neg,i))bad=true;}else{if(be)mustC|=1<<i;if(ce)mustB|=1<<i;}}if(bad||(mustB&mustC)||(pc(mustB)>bnreq)||pc(nfree^mustC)<bnreq)continue;
int free=nfree^mustB^mustC;for(int s=-1;s;){if(s==-1)s=free;else s=(s-1)&free;if(pc(s|mustB)!=bnreq)continue;int bn=(s|mustB|nu),cn=(nu|mustC|(free^s));int ok1=1;for(int p=0;p<n;p++){if(st(bp,p)&&pc(S[p]&bn)>st(u.pos,p)+st(NB,p))ok1=0;if(st(cp,p)&&pc(S[p]&cn)>st(v.pos,p)+st(NA,p))ok1=0;}if(!ok1)continue;
counts[u.k][v.k][pc(common)][pc(ub)+pc(vc)]++;binp++;}}}}printf("id %d cumul %lld\n",id,binp); }for(int i=1;i<=3;i++)for(int j=1;j<=3;j++)for(int k=0;k<=2;k++)for(int l=0;l<3;l++)if(counts[i][j][k][l])printf("heights %d,%d co%d caps%d = %lld\n",i,j,k,l,counts[i][j][k][l]);}
