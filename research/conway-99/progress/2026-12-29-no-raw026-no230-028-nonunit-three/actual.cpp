#include <bits/stdc++.h>
using namespace std;int pc(int x){return __builtin_popcount(x);}
int WP[12],WN[12],p[8],n[8],a[8],N,P,lm,rm,mode,nb;
long long stat[8];int rows[13],hiN[13],loN[13],ctr[13],col[13],cdep[13],target[24][8],W[24],nS;
bool exactcomp(int *D,int len,int*w) {
 int s[8]={};for(int i=0;i<len;i++)s[w[i]]+=D[i];for(int i=0;i<4;i++)if(s[i]!=s[7^i])return false;return true;
}
bool rec(vector<vector<int>>&choices,vector<int>&ord,int k){
 if(k==P){stat[3]++;int dP[12]={},dN[14]={};
 for(int i=0;i<P;i++)dP[i]=pc(rows[i])-4+2*(lm>>i&1);
 for(int i=0;i<N;i++)dN[i]=ctr[i]-4+2*(rm>>i&1);
 if(!exactcomp(dP,P,WP)||!exactcomp(dN,N,WN))return false;stat[4]++;return true;
 }
 int i=ord[k],dp=lm>>i&1,rem=P-1-k;
 for(int s:choices[i]){
 bool ok=true;for(int z=0;z<k;z++){int j=ord[z];if(pc(s&rows[j])>2-(dp&(lm>>j&1)))ok=false;}if(!ok)continue;
 for(int j=0;j<N;j++){int v=s>>j&1;if(ctr[j]+v>hiN[j]||ctr[j]+v+rem<loN[j]||pc((col[j]|(v<<i))&lm)>2-(mode==2&&(rm>>j&1)))ok=false;if(v)for(int jj=0;jj<j;jj++)if((s>>jj&1)&&pc(col[j]&col[jj])+1>2-((rm>>j&1)&(rm>>jj&1)))ok=false;}if(!ok)continue;
 for(int j=0;j<N;j++)if(s>>j&1){ctr[j]++;col[j]|=1<<i;}rows[i]=s;
 if(rec(choices,ord,k+1))return true;
 for(int j=0;j<N;j++)if(s>>j&1){ctr[j]--;col[j]^=1<<i;}
 }
 return false;
}
vector<int> stars(int*w,int len,int d){vector<int> v;if(!d)return {0};for(int s=0;s<1<<len;s++)if(pc(s)==d){int u[3]={};for(int i=0;i<len;i++)if(s>>i&1)for(int j=0;j<3;j++)u[j]+=(w[i]>>j)&1;if(u[0]==d/2&&u[1]==d/2&&u[2]==d/2)v.push_back(s);}return v;}
void eval(){stat[0]++;int u=0,v=0;
 for(int t=0;t<8;t++){n[t]=a[t]-p[t];for(int j=0;j<p[t];j++)WP[u++]=t;for(int j=0;j<n[t];j++)WN[v++]=t;}
 auto sr=stars(WN,N,mode==2?6:8),sl=stars(WP,P,mode==1?0:mode==2?6:8);for(int l:sl)for(int r:sr){
 lm=l;rm=r;vector<vector<int>> choices(P);bool ok=true;
 for(int j=0;j<N;j++){loN[j]=4-2*(r>>j&1);hiN[j]=loN[j]+n[7^WN[j]];}
 for(int i=0;i<P;i++){int lo=4-2*(l>>i&1),hi=lo+p[7^WP[i]],can=0,req=0;for(int j=0;j<N;j++)if(pc(WP[i]^WN[j])<=1){can|=1<<j;if(WP[i]==WN[j])req|=1<<j;}
 for(int s=can;;s=(s-1)&can){if(pc(s)>=lo&&pc(s)<=hi&&(s&req)==req&&pc(s&r)<=2-(mode==2&&(l>>i&1)))choices[i].push_back(s);if(!s)break;}if(choices[i].empty()){ok=false;break;}}
 if(!ok)continue;stat[1]++;vector<int> ord(P);iota(ord.begin(),ord.end(),0);sort(ord.begin(),ord.end(),[&](int i,int j){return choices[i].size()<choices[j].size();});fill(ctr,ctr+N,0);fill(col,col+N,0);
 if(rec(choices,ord,0)){stat[5]++;if(stat[5]<10){cerr<<"survive ";for(int k=0;k<8;k++)cerr<<p[k];cerr<<" "<<l<<" "<<r<<"\n";}}
 }}
void go(int i,int n){if(n<0)return;if(i==8){if(n==0)eval();return;}for(p[i]=max(0,a[i]-2);p[i]<=min(a[i],2);p[i]++)go(i+1,n-p[i]);}
int main(int ac,char**av){mode=atoi(av[1]);P=mode==1?11:10;N=mode==1?13:10;int f=(N+P)/4;for(int b=0;b<=f;b++){fill(stat,stat+8,0);for(int i=0;i<8;i++)a[i]=pc(i)%2?b:f-b;go(0,P);cout<<mode<<" parity "<<b;for(int i=0;i<6;i++)cout<<" "<<stat[i];cout<<endl;}}
