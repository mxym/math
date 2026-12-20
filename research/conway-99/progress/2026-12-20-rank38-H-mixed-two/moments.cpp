#include <array>
#include <vector>
#include <cstdio>
#include <cassert>
#include <algorithm>
using namespace std;
struct Sig{int z[18],shore[3],s,m,p[18];};
Sig F[2][343][343];int Ws[2][3][18],Ds[2][18][18],A[343][343],mul[7][343],rshift[343][7];
int pairgate[343][343];
int mod(int x,int m){return (x%m+m)%m;}
int mn(int v){int t=mod(v,10),q=(v-t)/10;return (q*q*10+t*(2*q+1));}
int main(int argc,char**argv){
 for(int side=0;side<2;side++){for(auto& r:Ws[side])for(auto& x:r)assert(scanf("%d",&x)==1);for(auto& r:Ds[side])for(auto& x:r)assert(scanf("%d",&x)==1);}
 for(int i=0;i<343;i++)for(int j=0;j<343;j++)A[i][j]=(i%7+j%7)%7+7*((i/7%7+j/7%7)%7)+49*((i/49+j/49)%7);
 for(int j=0;j<343;j++)for(int a=1;a<7;a++)mul[a][j]=A[mul[a-1][j]][j];
 for(int g=0;g<343;g++)for(int d=0;d<7;d++)rshift[g][d]=A[g][57*d];
 for(int side=0;side<2;side++)for(int v=1;v<(side?49:343);v++)for(int p=0;p<343;p++){auto&W=Ws[side];auto&D=Ds[side];
  Sig& f=F[side][v][p];int ks[3]={p%7,p/7%7,p/49};for(int i=0;i<18;i++){
   int z=mod(W[0][i]*(v%7)+W[1][i]*(v/7%7)+W[2][i]*(v/49)+ks[i/6]+3,7)-3;
   f.z[i]=z;f.shore[i/6]+=z;f.s+=z;
  }
  for(int i=0;i<18;i++){int sum=10*f.z[i];for(int j=0;j<18;j++)sum+=D[i][j]*f.z[j];f.p[i]=sum;f.m+=sum*f.z[i];}
 }
 vector<int> gauges(343);for(int j=0;j<343;j++)gauges[j]=j;
 // try identical shore shifts first, then all other shifts
 stable_sort(gauges.begin(),gauges.end(),[](int u,int v){return (u%57==0)>(v%57==0);});
 int cuts[6]={},exam=0;
 for(int i=1;i<343;i++){
  if((i%7?i%7:i/7%7?i/7%7:i/49)!=1)continue;
  for(int j=1;j<49;j++){int gate=0;for(int m=1;m<7 && !gate;m++) {
   for(int p:gauges){int sr=2*(p%7+p/7%7+p/49);
    for(int d=0;d<7;d++){
     Sig& f=F[0][mul[m][i]][p];Sig& g=F[1][mul[m][j]][rshift[p][d]];int r=(sr+3*d)%7;
     int s=10*(f.s+g.s), cross=2*f.s*g.s;
     for(int k=0;k<3;k++)cross-=f.shore[k]*g.shore[k];
     int m2=f.m+g.m+cross*2;
     int e=mod(s-60*r,420);
     if(60*m2-s*s<e*(420-e)){gate=1;break;}
     int nrm=m2-2*r*s+60*r*r;if(nrm%49){gate=3;break;}nrm/=49;
     int h[3]={},l=0,v=0;
     for(int u=0;u<18;u++){
      int na=f.p[u]+2*g.s-g.shore[u/6]-10*r;if(na%7){gate=4;break;}int a=na/7;
      int nb=g.p[u]+2*f.s-f.shore[u/6]-10*r;if(nb%7){gate=4;break;}int b=nb/7;
      int fa=mn(a),fb=mn(b);l+=fa;v+=fb;h[u/6]+=fa+fb;
     }
     if(max(l,v)>3*nrm||*max_element(h,h+3)>2*nrm){gate=2;break;}
    }
    if(gate)break;
   }
  }for(int m=1;m<7;m++)pairgate[mul[m][i]][mul[m][j]]=gate;cuts[gate]++;exam++;
  }
 }
 printf("normalized pairs %d counts remain %d split %d site %d\n",exam,cuts[0],cuts[1],cuts[2]);
 if(argc>1){FILE*a=fopen(argv[1],"wb");for(auto&r:pairgate)for(auto x:r)fputc(x,a);fclose(a);}

int hist[9]={},can=0;for(int aa=0;aa<57;aa++){
 int u=aa<49?1+49*(aa%7):aa<56?1+7*(aa-49):7,v=aa<49?7+49*(aa/7):49;
 for(int U=1;U<49;U++)for(int V=1;V<49;V++){
  bool dep=false;for(int k=1;k<7;k++)dep|=V==mul[k][U];if(dep)continue;
  int bc=pairgate[v][V]>0;for(int k=0;k<7;k++)bc+=pairgate[A[u][mul[k][v]]][A[U][mul[k][V]]]>0;
  hist[bc]++;can++;
 }
}printf("full allowed charts %d / %d, violations hist ",hist[0],can);for(int c:hist)printf("%d ",c);puts("");assert(can==114912);
}
