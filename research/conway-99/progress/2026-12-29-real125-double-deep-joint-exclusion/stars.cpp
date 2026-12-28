#include <bits/stdc++.h>
using namespace std;int ng,nf,sz[45],F[20][45],q[20],kind[20],s,id,pop,grp,l[45],u[45],x[45],T[20],rem[20],c[20][45],d[20][45],low[45],hi[45],lim[20],got[20],nen[20];long long cnt;ofstream out;
void go(int j,int degree){
 if(degree<low[j]||degree>hi[j])return;
 for(int k=0;k<nf;k++)if(rem[k]<c[k][j]||rem[k]>d[k][j]||got[k]>lim[k])return;
 if(j==ng){
 for(int k=0;k<nf;k++)if(kind[k]<8&&F[k][grp]==-1&&nen[k]>2)return;
 cnt++;out.put((char)id);for(int z=0;z<ng;z++)out.put((char)x[z]);return;}
 for(int a=l[j];a<=u[j]&&a<=degree;a++){
 x[j]=a;for(int k=0;k<nf;k++){rem[k]-=a*F[k][j];got[k]+=a*(F[k][j]==1);nen[k]+=a*(F[k][j]==-1);}
 go(j+1,degree-a);for(int k=0;k<nf;k++){rem[k]+=a*F[k][j];got[k]-=a*(F[k][j]==1);nen[k]-=a*(F[k][j]==-1);}}
}
int main(int ac,char**av){out.open(av[1],ios::binary);cin>>ng>>nf;for(int j=0;j<ng;j++)cin>>sz[j];for(int k=0;k<nf;k++){cin>>q[k]>>kind[k];for(int j=0;j<ng;j++)cin>>F[k][j];}
while(cin>>id>>pop>>grp){for(int i=0;i<ng;i++)cin>>l[i];for(int i=0;i<ng;i++)cin>>u[i];for(int k=0;k<nf;k++){rem[k]=-4*F[k][grp]-2*q[k];lim[k]=kind[k]<8?(F[k][grp]==1?1:F[k][grp]==-1?4:2):99;if(kind[k]==10&&F[k][grp]){for(int j=0;j<ng;j++)if(F[k][j]==F[k][grp])u[j]=0;} }bool reject=false;for(int j=0;j<ng;j++)if(l[j]>u[j])reject=true;
for(int j=ng-1;j>=0;j--){low[j]=l[j]+low[j+1];hi[j]=u[j]+hi[j+1];for(int k=0;k<nf;k++){c[k][j]=c[k][j+1]+min(l[j]*F[k][j],u[j]*F[k][j]);d[k][j]=d[k][j+1]+max(l[j]*F[k][j],u[j]*F[k][j]);}}cnt=0;if(!reject)go(0,14);cerr<<id<<":"<<cnt<<" ";}cerr<<endl;}
