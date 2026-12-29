#define main basis9main
#include "basis9.cpp"
#undef main
#include <cstring>
#include <string>
#include <cstdint>
// For a 10-basis positive definite every 9-principal minor is positive. Retain every augmentation with new vertex of least lex (degree,sum-neighbor-degrees). Therefore at least one augmentation of each 10-basis appears.
int main(int argc,char**argv){
 n=9;
 if(argc<2)return 1;
 if(string(argv[1])=="base"){set<ll>L{0};for(n=2;n<=9;n++){set<ll>C;for(ll g:L)for(int a=0;a<1<<(n-1);a++)C.insert(canon(g|((ll)a<<((n-1)*(n-2)/2))));L.swap(C);}FILE*fp=fopen("n13bases.bin","wb");for(ll g:L)assert(fwrite(&g,8,1,fp)==1);fclose(fp);return 0;}
 FILE*fp=fopen("n13bases.bin","rb");assert(fp);int lo=atoi(argv[1]),hi=atoi(argv[2]);fseek(fp,8LL*lo,SEEK_SET);string path="n13out-"+to_string(lo)+"-"+to_string(hi)+".tsv";FILE*out=fopen(path.c_str(),"w");assert(out);
 long long pos=0,aug=0,trip=0,m4=0;ll g;
 for(int ind=lo;ind<hi&&fread(&g,8,1,fp)==1;ind++){int M[10][10]{},V[10][10],q=0,nb[9]{},deg[9]{};
 for(int i=0;i<9;i++)for(int j=0;j<9;j++){int e=edge(g,i,j);nb[i]|=e<<j;deg[i]+=e;M[i][j]=i==j?22:e?-5:4;}if(!posdef(M))continue;pos++;
 for(int p:{1009,1013,1019,1021,1031})if(inverse(M,p,V)){q=p;break;}assert(q);
 static int F[512][9],f[512],v0[512],sq[3000],mul[1032];int d[9]{};
 for(int k=0;k<9;k++)for(int j=0;j<9;j++)d[k]+=4*V[k][j];
 for(int y=0;y<512;y++){int t=0,s=0;for(int j=0;j<9;j++){F[y][j]= y?imod(F[y&(y-1)][j]-9*V[j][__builtin_ctz(y)],q):imod(d[j],q);t+=F[y][j]*((y>>j&1)?-5:4);s+=4*F[y][j];}f[y]=imod(22-t,q);v0[y]=imod(s,q);}
 for(int j=0;j<2*q+25;j++)sq[j]=j*j%q;
 for(int x=0;x<512;x++){int dx=__builtin_popcount(x),s=0,dm=20;for(int i=0;i<9;i++){int dd=deg[i]+(x>>i&1);dm=min(dm,dd);if(x>>i&1)s+=dd;}if(dx>dm)continue;
 bool bad=false;for(int i=0;i<9;i++)if(deg[i]+(x>>i&1)==dx){int v=(x>>i&1)*dx+__builtin_popcount(x&nb[i]);for(int j=0;j<9;j++)if(nb[i]>>j&1)v+=deg[j];if(v<s){bad=true;break;}}if(bad)continue;
 for(int i=0;i<9;i++)M[i][9]=M[9][i]=(x>>i&1)?-5:4;M[9][9]=22;n=10;bool ok=posdef(M);n=9;if(!ok)continue;aug++;
 // An exact basis may be singular at the chosen prime; use a separate full 10x10 inverse in that rare case.
 vector<int>X;int A[1024][10],mods=q;bool exceptional=!f[x];
 if(exceptional){for(int p:{1013,1019,1021,1031,1033,1039,1049}){n=10;if(inverse(M,p,V)){mods=p;n=9;break;}n=9;}assert(mods!=q);for(int a=0;a<1024;a++){int t=0;for(int i=0;i<10;i++){int ss=0;for(int j=0;j<10;j++)ss+=V[i][j]*((a>>j&1)?-5:4);A[a][i]=imod(ss,mods);t+=A[a][i]*((a>>i&1)?-5:4);}if(imod(t,mods)==22)X.push_back(a);}assert(inverse(M,q,V));}
 else{int sxy[512],step[9];for(int j=0;j<9;j++)step[j]=imod(-9*F[x][j],q);for(int j=0;j<q;j++)mul[j]=f[x]*j%q;
 for(int y=0;y<512;y++){int z;if(y){z=sxy[y&(y-1)]+step[__builtin_ctz(y)];if(z>=q)z-=q;}else z=v0[x];sxy[y]=z;int t=mul[f[y]];if(sq[z+q-4]==t)X.push_back(y);if(sq[z+5]==t)X.push_back(y+512);}
 if(X.size()<3)continue;
 int rec=power(f[x],q-2,q);for(int a:X){int y=a&511,t=imod((((a&512)?-5:4)-sxy[y])*rec,q);for(int i=0;i<9;i++)A[a][i]=imod(F[y][i]-t*F[x][i],q);A[a][9]=t;}}
 if(X.size()<3)continue;int m=X.size();vector<vector<int>>cross(m,vector<int>(m,-1));for(int i=0;i<m;i++)for(int j=0;j<i;j++){int t=0;for(int k=0;k<10;k++)t+=A[X[i]][k]*((X[j]>>k&1)?-5:4);t=imod(t,mods);cross[i][j]=t==4?0:t==mods-5?1:-1;}
 for(int i=0;i<m;i++)for(int j=0;j<i;j++)if(cross[i][j]>=0)for(int k=0;k<j;k++)if(cross[i][k]>=0&&cross[j][k]>=0){trip++;int p=0;for(int l=0;l<k;l++)if(cross[i][l]>=0&&cross[j][l]>=0&&cross[k][l]>=0)p++;m4+=p;
 fprintf(out,"%lld %d %d %d %d %d %d %d %d\n",g,x,X[k],X[j],X[i],cross[j][k],cross[i][k],cross[i][j],p);}
 }if((ind-lo)%10000==0){fprintf(stderr,"i%d pos%lld aug%lld tri%lld q4%lld\n",ind,pos,aug,trip,m4);fflush(out);}
 }fclose(out);printf("end %d %d %lld %lld %lld %lld\n",lo,hi,pos,aug,trip,m4);
}
