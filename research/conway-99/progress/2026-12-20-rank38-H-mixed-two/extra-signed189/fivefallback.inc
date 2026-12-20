bool geom10(int n,const int *id,int e[][10]){
 for(int i=0;i<n;i++){
  U once=0,twice=0;for(int j=0;j<n;j++)if(e[i][j]){U c=m[id[j]];if((c&blockedOld[id[i]])||(c&(twice|(once&positiveOld[id[i]]))))return false;twice|=once&c;once|=c;}
  for(int j=0;j<i;j++){int cn=__builtin_popcountll(m[id[i]]&m[id[j]]);for(int k=0;k<n;k++)cn+=e[i][k]*e[j][k];if(cn>2-e[i][j])return false;}}
 return true;}
bool kernel10(int n,const int *id,int e[][10]){
 int u[4][10],pv[4]{},d=0,iv[]={0,1,4,5,2,3,6};
 for(int a=0;a<4;a++)for(int i=0;i<n;i++)u[a][i]=h4[lookup1[id[i]]][a];
 for(int i=0;i<n&&d<4;i++){int t=d;while(t<4&&!u[t][i])t++;if(t>=4)continue;for(int k=0;k<n;k++)swap(u[d][k],u[t][k]);int c=iv[u[d][i]];for(int k=0;k<n;k++)u[d][k]=u[d][k]*c%7;
 for(int a=0;a<4;a++)if(a!=d){int g=7-u[a][i];for(int k=0;k<n;k++)u[a][k]=(u[a][k]+g*u[d][k])%7;}pv[d++]=i;}
 int K[10][10]{},r=0;for(int i=0;i<n;i++){bool piv=false;for(int j=0;j<d;j++)piv|=pv[j]==i;if(!piv){K[r][i]=1;for(int j=0;j<d;j++)K[r][pv[j]]=(7-u[j][i])%7;r++;}}
 for(int i=0;i<r;i++){int z[10]{};for(int j=0;j<n;j++)for(int k=0;k<n;k++)z[j]+=K[i][k]*(F[lookup1[id[j]]][lookup1[id[k]]]-e[j][k]);for(int l=0;l<=i;l++){int s=0;for(int k=0;k<n;k++)s+=z[k]*K[l][k];if(s%7)return false;}}
 return true;}
bool fallback10(const Fixed&a,const Fixed&b){int id[10]{},e[10][10]{},r[5]{},c[5]{};int pm[36][36]{};memcpy(pm,et,sizeof(pm));
 for(int i=0;i<10;i++){id[i]=i<5?a.id[i]:b.id[i-5];for(U z=m[id[i]];z;z&=z-1){int u=__builtin_ctzll(z);for(U zz=z&(z-1);zz;zz&=zz-1){int v=__builtin_ctzll(zz);if(--pm[v][u]<0)return false;}}}
 for(int i=0;i<5;i++){r[i]=oppbase[id[i]];c[i]=oppbase[id[5+i]];for(int j=0;j<5;j++){e[i][j]=eg(a,i,j);e[i+5][j+5]=eg(b,i,j);r[i]+=e[i][j];c[i]+=e[i+5][j+5];}}
 auto go=[&](auto &go,int t)->bool{
 if(t==5)return true;
 for(unsigned l=0;l<32;l++)if(__builtin_popcount(l)==c[t]){
 bool ok=true;for(int j=0;j<5;j++){int n=r[j]-(l>>j&1);if(n<0||n>4-t)ok=false;e[j][5+t]=e[5+t][j]=l>>j&1;}
 if(!ok||!geom10(6+t,id,e)||!kernel10(6+t,id,e))continue;for(int j=0;j<5;j++)r[j]-=l>>j&1;bool surv=go(go,t+1);for(int j=0;j<5;j++)r[j]+=l>>j&1;if(surv)return true;}
 return false;};
 return go(go,0);}
