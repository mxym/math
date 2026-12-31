#include<bits/stdc++.h>
using namespace std;int pc(int m){return __builtin_popcount((unsigned)m);}int g[7],A[7],R[7];long long raw=0,post=0,fin=0;
void done(){raw++;int x[8]={},d[8]={},H[8][8]={},sl=0;for(int p=0;p<8;p++){for(int i=0;i<7;i++)if(R[i]>>p&1){x[p]|=1<<i;d[p]+=g[i];}if(pc(x[p])!=3||d[p]>5)return;d[p]=5-d[p];sl+=d[p];}
 for(int p=0;p<8;p++)for(int q=0;q<p;q++)H[p][q]=2-pc(x[p]&x[q]);assert(sl==2||sl==4);post++;
 vector<pair<int,int>>extra;auto go=[&](auto&&self,int k,int start)->void{if(k==0){fin++;cout<<pc(A[0])<<" ";for(int z:R)cout<<z<<" ";for(auto[p,q]:extra)cout<<8*p+q<<" ";cout<<'\n';return;}
 for(int i=start;i<64;i++){int p=i/8,q=i%8;if(q>=p||!d[p]||!d[q]||H[p][q]==0)continue;
 d[p]--;d[q]--;H[p][q]--;extra.emplace_back(p,q);self(self,k-1,i);extra.pop_back();H[p][q]++;d[p]++;d[q]++;}};go(go,sl/2,0);}
void rec(int k,array<int,8> C){if(k==7){done();return;}for(int m=0;m<256;m++)if(pc(m)==2+g[k]){auto D=C;
 bool ok=true;for(int p=0;p<8;p++){D[p]=2*C[p]+(m>>p&1);if(pc(D[p])>3||pc(D[p])+6-k<3||(p&&C[p]==C[p-1]&&(m>>(p-1)&1)<(m>>p&1)))ok=false;
 for(int q=0;q<p;q++)if(pc(D[p]&D[q])>2)ok=false;}if(!ok)continue;R[k]=m;
 for(int j=0;j<k;j++)if(pc(R[j]&m)+pc(A[j]&A[k])>2-(A[j]>>k&1))ok=false;
 for(int j=0;j<=k;j++)for(int p=0;p<8;p++){int c=(R[j]>>p)&1;for(int i=0;i<=k;i++)c+=(R[i]>>p)&(A[j]>>i)&1;if(c>2)ok=false;}
 if(ok)rec(k+1,D);}}
int main(){for(auto a:{array<int,7>{10,17,96,1,2,4,4},array<int,7>{28,96,1,1,1,2,2}}){copy(a.begin(),a.end(),A);for(int i=0;i<7;i++)g[i]=pc(A[i]);raw=post=fin=0;rec(0,{});cerr<<g[0]<<" "<<raw<<" "<<post<<" "<<fin<<"\n";}}
