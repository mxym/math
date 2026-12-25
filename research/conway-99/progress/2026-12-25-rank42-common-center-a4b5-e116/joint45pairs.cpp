#include<bits/stdc++.h>
using namespace std;int ns[9]={4,5,7,7,6,6,1,14,49},ca[7]={0,0,4,5,11,11,1};int G[7][7],F[7][9],z[12],wp[7],wk;string why;int low[5]={0,23,28,33,46};int m2(int n,int s){int q=s/n,r=s%n;if(r<0){r+=n;q--;}return (n-r)*q*q+r*(q+1)*(q+1);}int fold(int a){return (a+256)/9-28;} // 256=28*9+4
bool no(int a,int n){int k=fold(a);n+=99*k*k-22*a*k;a=abs(a-9*k);return n<low[a]||a==0&&(n>0&&n<22||n==24)||a==1&&(n==25||n==27)||a==3&&(n==35||n==37);}

int nf,sc[220],obs[220][9],allstats[220][7];bool keep[220];int qv[]={1,-1,1,0,-1,0,0,0,0},wv[]={1,-1,0,1,0,-1,0,0,0};bool valid[5][100][49];
bool adm(int a,int n,int v){for(int i=-4;i<=4;i++){int aa=a+i,t=n+23*i*i+2*i*(7*v+2*a),o=fold(aa);t+=99*o*o-22*aa*o;aa-=9*o;int u=v+3*i+o;if(aa<0)aa=-aa,u=-u;if(no(aa,t)||u*(u+1)>t-11*aa||u*(u-1)>t+11*aa||u*u+m2(98,-11*aa-u)>t)return false;if(aa==1&&t==23&&(u<-1||u>1&&u!=3))return false;}return true;}

uint8_t good2[5][71][31][31][2];bool terminal(int a,int n,int x,int y,int e){if(no(a,n)||x*x+y*y+m2(97,-11*a-x-y)>n)return false;if(a<0)a=-a,x=-x,y=-y;
 if(a==1&&n==23){if(x==3&&y!=-e||y==3&&x!=-e||x==1&&y==1&&e)return false;}
 if(a==2&&n==28&&x==1&&y==1&&e)return false;return true;}
bool adm2(int a,int n,int x,int y,int e){if(!terminal(a,n,x,y,e))return false;for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++){
 int b=a+i+j,k=fold(b),t=n+23*(i*i+j*j)+2*i*j*(2-7*e)+2*i*(7*x+2*a)+2*j*(7*y+2*a)-22*b*k+99*k*k;b-=9*k;
 if(!terminal(b,t,x+3*i-e*j+k,y+3*j-e*i+k,e))return false;}return true;}
void check(){if(z[11]!=116)return;uint8_t ms[220][220];memset(ms,3,sizeof ms);int cnt=0;for(int A=-2;A<=2;A++)for(int B=-2;B<=2;B++)for(int P=-1;P<=1;P++)for(int Q=-1;Q<=1;Q++)for(int x0=-2;x0<=2;x0++){
 int w[]={0,0,A,B,P,Q,x0};bool sign=false;for(int i=2;i<7;i++)if(w[i]){sign=w[i]>0;break;}if(!sign)continue;
 int a=0,n0=0,gq=0,gw=0;for(int i=2;i<7;i++){a+=w[i]*ca[i];gq+=w[i]*G[i][0];gw+=w[i]*G[i][1];for(int j=2;j<7;j++)n0+=w[i]*w[j]*G[i][j];}
 int k=fold(a);n0+=-22*k*a+99*k*k;a-=9*k;int sg=a<0?-1:1,aa=abs(a);int base[220];for(int j=0;j<nf;j++){base[j]=k;for(int i=2;i<7;i++)base[j]+=w[i]*allstats[j][i];}
 for(int q=-9;q<=9;q++)for(int r=-9;r<=9;r++){int n=n0+22*(q*q+r*r)+18*q*r+2*(q*gq+r*gw);if(n<0||n>70)continue;cnt++;int v[220];for(int j=0;j<nf;j++)v[j]=sg*(base[j]+q*allstats[j][0]+r*allstats[j][1]);for(int j=0;j<nf;j++)for(int jj=j;jj<nf;jj++)if(ms[j][jj]){if(abs(v[j])>15||abs(v[jj])>15){ms[j][jj]=0;continue;}for(int e=0;e<2;e++)if(!good2[aa][n][v[j]+15][v[jj]+15][e])ms[j][jj]&=~(1<<e);}}}
 for(int k:z)cout<<k<<' ';for(int i=0;i<nf;i++)for(int j=0;j<nf;j++)cout<<int(ms[min(i,j)][max(i,j)]);cout<<'\n';}
int main(){ifstream pf("profile45.def");pf>>nf;for(int j=0;j<nf;j++){pf>>sc[j];for(int&v:obs[j])pf>>v;int h=sc[j];int D[9];for(int k=0;k<9;k++)D[k]=3*(k==h)-obs[j][k];int V[]={qv[h],wv[h],D[0],D[1],D[0]+D[2],D[0]+D[3],D[6]};copy(V,V+7,allstats[j]);}
 for(int a=0;a<=4;a++)for(int n=0;n<100;n++)for(int v=-24;v<=24;v++)valid[a][n][24+v]=adm(a,n,v);for(int a=0;a<=4;a++)for(int n=0;n<=70;n++)for(int u=-15;u<=15;u++)for(int v=-15;v<=15;v++)for(int e=0;e<=1;e++)good2[a][n][15+u][15+v][e]=adm2(a,n,u,v,e);int N;cin>>N;for(int t=0;t<N;t++){for(int&v:z)cin>>v;for(auto&r:G)for(int&v:r)cin>>v;for(auto&r:F)for(int&v:r)cin>>v;check();}}
