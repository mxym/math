#include<bits/stdc++.h>
using namespace std;const int K=10;bool deny(int q,int g){q=abs(q);return g<11*q||(q==0&&((g>0&&g<14)||g==16||g==24||g==26))||(q==1&&g<=21)||(q==2&&(g<=24||g==28||g==30));}
int main(){int n,t;while(cin>>n>>t){int qk[K]={1,1,1,1,2,2,2,2,7-t,3},G[K][K],co[K];for(auto&r:G)for(int&v:r)cin>>v;vector<array<int,K>>S(n);for(auto&r:S)for(int&v:r)cin>>v;vector<int>use(n,1);vector<vector<int>>E(n,vector<int>(n));for(int i=0;i<n;i++)for(int j=0;j<=i;j++){cin>>E[i][j];E[j][i]=E[i][j];}int root[4];for(int &v:root)cin>>v;
 struct form{int q,g;vector<int>z;};vector<form>pool;bool dead=false;int ix=1;for(int i=0;i<8;i++)ix*=3;
 for(int num=0;num<ix&&!dead;num++){int m=num,n0=0;for(int i=0;i<8;i++){co[i]=m%3-1;m/=3;n0+=abs(co[i]);}if(n0>6)continue;
 for(co[8]=-1;co[8]<=1;co[8]++)for(co[9]=-1;co[9]<=1;co[9]++){if(!co[8]&&!co[9])continue;int q=inner_product(co,co+K,qk,0),g=0;if(q<0)continue;for(int a=0;a<K;a++)for(int b=0;b<K;b++)g+=co[a]*G[a][b]*co[b];
 if(deny(q,g)){dead=1;break;}if(g>95||(g>60&&g>11*q+18))continue;
 vector<int>z(n);for(int i=0;i<n;i++)z[i]=inner_product(co,co+K,S[i].begin(),0);
 for(int i=0;i<n;i++)if(use[i])for(int a:{-1,1}){int qq=q+a,nn=g+23+2*a*(7*z[i]+2*q);if(deny(qq,nn))use[i]=0;int mu=11*qq;for(int k=0;k<4;k++){int v=z[root[k]]+a*S[i][k];mu+=v;nn-=v*v;}if(*max_element(S[i].begin(),S[i].begin()+4)<3){int v=z[i]+3*a;mu+=v;nn-=v*v;}if(nn<abs(mu))use[i]=0;}
 pool.push_back({q,g,move(z)});}}
 if(dead){cout<<"FIELD"<<endl;continue;}sort(pool.begin(),pool.end(),[](auto&a,auto&b){return a.g<b.g;});for(auto&f:pool){for(int i=0;i<n;i++)if(use[i])for(int j=0;j<=i;j++)if(use[j])for(int e=0;e<=1;e++)if(E[i][j]>>e&1){
 bool ok=1;for(int a:{-1,1})for(int b:{-1,1})if(ok){int q=f.q+a+b,g=f.g+46+2*a*b*(2-7*e)+14*(a*f.z[i]+b*f.z[j])+4*f.q*(a+b);if(deny(q,g)){ok=false;continue;}int mu=11*q;for(int h=0;h<4;h++){int v=f.z[root[h]]+a*S[i][h]+b*S[j][h];mu+=v;g-=v*v;}if(*max_element(S[i].begin(),S[i].begin()+4)<3){int v=f.z[i]+3*a-b*e;mu+=v;g-=v*v;}if(*max_element(S[j].begin(),S[j].begin()+4)<3){int v=f.z[j]+3*b-a*e;mu+=v;g-=v*v;}if(g<abs(mu))ok=false;}
 if(!ok)E[i][j]&=~(1<<e);}}
 for(int u:use)cout<<u;cout<<" ";for(int i=0;i<n;i++)for(int j=0;j<=i;j++)cout<<E[i][j];cout<<endl;}}
