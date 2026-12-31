#include <bits/stdc++.h>
using namespace std;int pc(int v){return __builtin_popcount((unsigned)v);}int k0(int v){return __builtin_ctz((unsigned)v);}int U[12],F[12][12],m8[12],opts[12][64],ct[12],av[6][7][64],rm[6],cm[6],idx[6];long long nodes,fin,passed,n16;set<array<int,6>>rows;int bid,conf[12][12],cor[12][8];int realword[12];
int stat[60]{};set<array<int,12>> codes;
void rec(int dep,int e){
 nodes++;if(dep==6){if(e!=16)return;fin++;
 int h=0,b=0;for(int i=0;i<6;i++){int a=pc(rm[i]),c=pc(cm[i]);b+=(a==4)+(c==4);h+=(a==6)+(c==6);}
 if(!((h==0&&b==4)||(h==1&&b==2)))return;
 for(int i=0;i<6;i++)for(int j=0;j<i;j++)if(pc(cm[i]&cm[j])+conf[6+i][6+j]>2)return;n16++;
 array<int,12> T{};int tmask=0;for(int i=0;i<12;i++){T[i]=F[i][0]+F[i][2]-F[i][1]-F[i][3]+F[i][4]+F[i][6]-F[i][5]-F[i][7];tmask|=(T[i]>0)<<i;}
 for(int i=0;i<12;i++){int m=i<6?(rm[i]<<6):cm[i-6];int df=(2*pc(m&tmask)-pc(m));realword[i]=df;for(int j=0;j<12;j++)if(j!=i){int r=j<6?(rm[j]<<6):cm[j-6];if(pc(m&r)+conf[i][j]+(m>>j&1)>2)return;}}
 // All K contacts satisfy d_L-d_R=(-4 T(o) - signed O contacts)/2; full role index carries T even through row sorting.
 array<int,12>c;copy(realword,realword+12,c.begin());for(int a=0;a<12;a++)for(int j=0;j<a;j++)if(U[a]==U[j]&&c[a]<c[j])swap(c[a],c[j]);
 if(!codes.empty()&&!codes.count(c))return;passed++;
 array<int,6>rep;copy(rm,rm+6,rep.begin());rows.insert(rep);return;}
 int i=idx[dep];for(int m=0;m<64;m++)if(opts[i][m]){
 int ne=e+pc(m);if(ne>16||ne+6*(5-dep)<16)continue;bool ok=true;
 for(int r=0;r<dep;r++){int l=idx[r];if(pc(rm[l]&m)+conf[l][i]>2||(U[l]==U[i]&&((l<i&&rm[l]>m)||(l>i&&rm[l]<m)))){ok=false;break;}}
 if(!ok)continue;for(int j=0;j<6;j++){int z=cm[j]|((m>>j&1)<<i);int mask=0;for(int t=0;t<=dep;t++)mask|=1<<idx[t];if(!av[j][dep+1][z]){ok=false;break;}}
 if(ok){rm[i]=m;for(int j=0;j<6;j++)cm[j]|=(m>>j&1)<<i;rec(dep+1,ne);for(int j=0;j<6;j++)cm[j]&=~(1<<i);}
 }
}
int main(int argc,char**argv){cin>>bid;for(auto&u:U)cin>>u;for(int i=0;i<12;i++)for(int j=0;j<8;j++){int x;cin>>x;m8[i]|=x<<j;}for(auto&s:F)for(int&v:s)cin>>v;for(int&v:ct)cin>>v;for(int i=0;i<12;i++)for(int j=0;j<ct[i];j++){int v;cin>>v;opts[i][v]=1;}
 if(argc>1){ifstream fi(argv[1]);array<int,12>z;while(fi>>z[0]){for(int j=1;j<12;j++)fi>>z[j];codes.insert(z);}}
 for(int i=0;i<12;i++)for(int j=0;j<12;j++)conf[i][j]=pc(m8[i]&m8[j]);iota(idx,idx+6,0);stable_sort(idx,idx+6,[](int x,int y){return ct[x]<ct[y];});for(int j=0;j<6;j++){int mask=0;for(int h=0;h<6;h++){mask|=1<<idx[h];for(int k=0;k<64;k++)if(opts[j+6][k])av[j][h+1][k&mask]=1;}}
 rec(0,0);cerr<<"e2 "<<bid<<" "<<nodes<<" "<<fin<<" "<<n16<<" "<<passed<<" "<<rows.size()<<endl;for(auto&a:rows){for(int u:a)cout<<u<<" ";cout<<"\n";}}
