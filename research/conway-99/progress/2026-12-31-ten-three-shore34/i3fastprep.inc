using BI=mpz_class;
struct EStep{int p;BI prev,pivot;array<BI,10> col;};
struct ECore{int n,rem[10];vector<EStep> steps;ll hit[10][30];};ECore XS[2];
bool goodExact=false;bool needExact=true;long long tryExact=0,noExact[2]={};int currentSite=-1,currentLeaf=-1;
// S is the exact Schur numerator after deleting the fixed 27 (or 23) columns.
bool makeEX(){
 for(int g=0;g<2;g++){
 auto&z=XS[g];int n=iv[g].n;int vin[10][30]={};BI P[10][10];z.steps.clear();z.n=10;
 for(int i=0;i<10;i++){z.rem[i]=i;int m=0;for(int k=0;k<NI;k++)m|=((maskI[k]>>i)&1)<<k;
 for(int j=0;j<n;j++)vin[i][j]=coreval(i,j,g,m);
 for(int j=0;j<n;j++){ll a=0;for(int k=0;k<n;k++)a+=iv[g].U[j][k]*vin[i][k];z.hit[i][j]=a;}}
 for(int i=0;i<10;i++)for(int j=0;j<10;j++){ll r=iv[g].d*form(g,i,j);for(int k=0;k<n;k++)r-=z.hit[i][k]*vin[j][k];P[i][j]=long(r);}
 BI prev=1;
 while(z.n){
 int k=-1;for(int t=0;t<z.n;t++){int i=z.rem[t];if(P[i][i]<0)return false;if(P[i][i]>0&&k<0)k=t;}
 if(k<0){for(int a=0;a<z.n;a++)for(int c=0;c<z.n;c++)if(P[z.rem[a]][z.rem[c]]!=0)return false;break;}
 int pi=z.rem[k];swap(z.rem[k],z.rem[--z.n]);EStep e{pi,prev,P[pi][pi],{}};for(int t=0;t<z.n;t++){int j=z.rem[t];e.col[j]=P[j][pi];}
 for(int a=0;a<z.n;a++)for(int b=0;b<z.n;b++){int i=z.rem[a],j=z.rem[b];BI d=e.pivot*P[i][j]-e.col[i]*e.col[j];assert(d%prev==0);P[i][j]=d/prev;}
 prev=e.pivot;z.steps.push_back(move(e));}}return true;}
#include "ifastschur.inc"
