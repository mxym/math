#include <array>
#include <vector>
#include <cstdio>
#include <algorithm>
#include <cassert>
using namespace std;
typedef unsigned U;using row=array<U,8>;using Core=array<U,24>;
int order[2][3][8],cell[3][3],kind[24][2],cur[6];vector<row>A,B;
vector<Core>patt[6];
int pc(U x){return __builtin_popcount(x);}int lo(U x){return __builtin_ctz(x);}
int maps[32][2][2][16],cod[32],gf[32],bi[32];
int eqrow(const row& m){for(int i=0;i<(int)A.size();i++)if(A[i]==m)return i;assert(false);return -1;}
void initmaps(){
 for(int s=0;s<32;s++)for(int tr=0;tr<2;tr++)for(int swap=0;swap<2;swap++)for(int g=0;g<16;g++){
  row x{};int p[8]{0,1,2,3,4,5,6,7},q[8]{0,1,2,3,4,5,6,7};if(g&1)std::swap(p[0],p[1]);if(g&2)std::swap(q[0],q[1]);
  if(g&4)std::swap(p[3],p[4]),std::swap(q[3],q[4]);if(g&8)std::swap(p[6],p[7]),std::swap(q[6],q[7]);
  if(swap)for(int u=2;u<8;u++)p[u]=2+(p[u]-2+3)%6,q[u]=2+(q[u]-2+3)%6;
  for(int i=0;i<8;i++)for(int j=0;j<8;j++){int bit=tr?(A[s][q[j]]>>p[i]&1):(A[s][p[i]]>>q[j]&1);x[i]|=bit<<j;}
  maps[s][tr][swap][g]=eqrow(x);
 }
 for(int s=0;s<32;s++){int k=0;for(int i=0;i<2;i++)for(int g=0;g<16;g++)if(maps[s][0][0][g]==eqrow(B[i])){k++;bi[s]=i;gf[s]=g;}assert(k==1);}
}
int off(int i,int a){return a-(a>i);}
int form(int p[],int ex,int tr){
 int old[2][3];for(int i=0;i<3;i++)old[0][i]=eqrow(B[cur[i]]),old[1][i]=cur[3+i];
 int x[2][3],g[3][3]{},out[6];
 for(int i=0;i<3;i++){int j=!i;int sw=off(p[i],p[j])==1;for(int w=0;w<2;w++)x[w][i]=maps[old[w^ex][p[i]]][tr][sw][0];}
 for(int i=0;i<3;i++){int sw=gf[x[0][i]];out[i]=bi[x[0][i]];g[i][i]=sw&3;for(int j=0;j<3;j++)if(i!=j)g[i][j]=sw>>(2+off(i,j))&1;}
 for(int j=0;j<3;j++){int sw=g[j][j];for(int i=0;i<3;i++)if(i!=j)sw|=g[i][j]<<(2+off(j,i));out[j+3]=maps[x[1][j]][0][0][sw];}
 return (((((out[0]*2+out[1])*2+out[2])*32+out[3])*32+out[4])*32+out[5]);
}
bool covered[262144]{};int orbit_weight=0,numorbit=0,orgnodes[25]{};bool gauge(int index){
 if(covered[index])return false;
 int p[3]={0,1,2};int img[24],sz=0;do{for(int ex:{0,1})for(int tr:{0,1}){int u=form(p,ex,tr);assert(u>=index&&!covered[u]);img[sz++]=u;}}while(next_permutation(p,p+3));
 assert(img[0]==index);sort(img,img+24);sz=unique(img,img+24)-img;for(int l=0;l<sz;l++)covered[img[l]]=true;numorbit++;orgnodes[sz]++;orbit_weight=sz;return true;
}

using V=unsigned long long;
long long total_checked=0,weightedleaves=0,fullgood=0,visits=0,formed=0,failedprop=0,mh[49]={};int limit_run=262144,beg=0;
int inv101[101];
int groups[2][3]{};
struct Conf{U P,N;V full;};
// A row configuration enumerates the complete 48-site neighbor subset of one site.
// Arcs are mutual-edge consistency plus the genuine lambda/mu common-neighbor caps.
struct AC{
 vector<Conf>ch[48];
 V dom[48]{};
 V cap[48][64][48];
 bool reduce(V*a,int v){
  int st[64],count=0;bool on[48]{};
  if(v>=0){st[count++]=v;on[v]=true;}else for(int i=0;i<48;i++)st[count++]=i,on[i]=true;
  while(count){int i=st[--count];on[i]=false;
   for(int j=0;j<48;j++)if(j!=i){
    V d=a[j],bad=0;while(d){int p=__builtin_ctzll(d);d&=d-1;if(!(cap[j][p][i]&a[i]))bad|=1ull<<p;}
    if(bad){a[j]^=bad;if(!a[j])return false;if(!on[j]){st[count++]=j;on[j]=true;}}
   }
  }return true;
 }
 bool rec(V*d){
  visits++;int k=99,v=-1;for(int i=0;i<48;i++){int h=__builtin_popcountll(d[i]);if(h>1&&h<k)k=h,v=i;}if(v<0){
   // 9 times the projector numerator for the -4 eigenspace: 27I-9A+J, rank 44.
   int M[48][48];for(int i=0;i<48;i++){V neighbors=ch[i][__builtin_ctzll(d[i])].full;for(int j=0;j<48;j++) M[i][j]=(102+27*(i==j)-9*(int)(neighbors>>j&1))%101;}
   int rank=0;for(int j=0;j<48;j++){int i=rank;while(i<48&&!M[i][j])i++;if(i==48)continue;for(int c=j;c<48;c++)swap(M[rank][c],M[i][c]);int x=inv101[M[rank][j]];for(i=rank+1;i<48;i++)if(M[i][j]){int r=M[i][j]*x%101;for(int c=j;c<48;c++)M[i][c]=(M[i][c]+10100-r*M[rank][c])%101;}rank++;}
   mh[rank]++;weightedleaves+=orbit_weight;return rank<=44;
  }
  V r=d[v];while(r){V s=r&-r;r-=s;V z[48];copy(d,d+48,z);z[v]=s;if(reduce(z,v)&&rec(z))return true;}
  return false;
 }
 bool solve(const Core &m){
  Core t{};for(int i=0;i<24;i++)for(int j=0;j<24;j++)if(m[i]>>j&1)t[j]|=1<<i;
  // all six potential extra edges are included if both endpoint row/column capacity allow;
  // up to one per vertex in each such pair -- checked below
  int ex[48];fill(ex,ex+48,-1);
  for(int p=0;p<24;p++)for(int n=0;n<24;n++){
   int i=kind[p][0],j=kind[p][1];if(i==j||kind[n][0]!=j||kind[n][1]!=i)continue;
   if(m[p]&(groups[0][j]|groups[1][i])||t[n]&(groups[0][i]|groups[1][j]))continue;
   assert(ex[p]==-1&&ex[24+n]==-1);ex[p]=n;ex[24+n]=p;
  }
  for(int i=0;i<48;i++){
   int f=i%24,offset=i/24;const auto &r=offset?t:m;
   for(int s=0;s<1+(ex[i]>=0);s++){
    U cross=r[f]|(s?(1u<<ex[i]):0),poss=0;
    int req[2]={};for(int a:{0,1})for(int k=0;k<3;k++)if(k!=kind[f][a]){int h=pc(cross&groups[a][k]);assert(h<=1);if(h)req[a]|=1<<k;}
    if(pc(req[0])!=pc(req[1]))continue;
    for(int j=0;j<24;j++)if((req[0]>>kind[j][0]&1)&&(req[1]>>kind[j][1]&1)&&pc(cross&r[j])<=1)poss|=1<<j;
    auto add=[&](U n){if(offset)ch[i].push_back({cross,n,cross|((V)n<<24)});else ch[i].push_back({n,cross,n|((V)cross<<24)});};
    int k=pc(req[0]);assert(k==1||k==2);
    while(poss){int j=lo(poss);poss&=poss-1;if(k==1)add(1<<j);else{U rr=poss;while(rr){int l=lo(rr);rr&=rr-1;if(kind[j][0]!=kind[l][0]&&kind[j][1]!=kind[l][1])add((1<<j)|(1<<l));}}}
   }
   int l=ch[i].size();if(!l)return false;assert(l<64);dom[i]=(1ull<<l)-1;
  }
  formed++;
  for(int i=0;i<48;i++)for(int j=0;j<i;j++){
   for(int l=0;l<ch[j].size();l++)cap[j][l][i]=0;
   for(int p=0;p<ch[i].size();p++){auto a=ch[i][p];V ok=0;int e=a.full>>j&1;
    for(int l=0;l<ch[j].size();l++){auto b=ch[j][l];
     if((b.full>>i&1)==e&&__builtin_popcountll(a.full&b.full)<=2-e){ok|=1ull<<l;cap[j][l][i]|=1ull<<p;}
    }
    cap[i][p][j]=ok;
   }
  }
  if(!reduce(dom,-1)){failedprop++;return false;}return rec(dom);
 }
};
void testcase(Core m){
 int ind=total_checked++;if(!gauge(ind))return;
 if(!groups[0][0])for(int i=0;i<24;i++)for(int t:{0,1})groups[t][kind[i][t]]|=1<<i;
 AC a;if(a.solve(m)){fullgood++;if(fullgood<=2){printf("good at %d\n",ind);fflush(stdout);}}
}

// Independently place one of the two row gauges and one of the 32 labeled column cores.
void run(Core old, int n){
 if(n==6){testcase(old);return;}
 for(int t=0;t<(int)patt[n].size();t++){
  cur[n]=t;Core u=old;for(int i=0;i<24;i++)u[i]|=patt[n][t][i];
  run(u,n+1);
 }
}
int main(){for(int i=1;i<=100;i++)for(int j=1;j<=100;j++)if(i*j%101==1)inv101[i]=j;int k;row r;while(scanf("%d",&k)==1){for(auto &a:r)scanf("%u",&a);(k?A:B).push_back(r);}
 assert(A.size()==32&&B.size()==2);initmaps();int top=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++){cell[i][j]=top;for(int l=0;l<(i==j?2:3);l++,top++){kind[top][0]=i;kind[top][1]=j;}}assert(top==24);
 for(int w=0;w<2;w++)for(int i=0;i<3;i++){int idx=0;for(int z=0;z<3;z++){int j=z?(z-1+(z-1>=i)):i;int base=w?cell[j][i]:cell[i][j];for(int l=0;l<(i==j?2:3);l++) order[w][i][idx++]=base+l;}
 for(auto m:(w?A:B)){Core v={};for(int x=0;x<8;x++)for(int y=0;y<8;y++)if(m[x]>>y&1)v[order[w][i][x]]|=1u<<order[w][i][y];patt[3*w+i].push_back(v);}}
 run({},0);
 assert(total_checked==262144 && numorbit==11634 && formed==11634 && visits==27697);
 assert(orgnodes[2]==8 && orgnodes[4]==10 && orgnodes[6]==88 && orgnodes[8]==1 && orgnodes[12]==1258 && orgnodes[24]==10269);
 assert(2*8+4*10+6*88+8+12*1258+24*10269==262144);
 assert(mh[48]==21 && fullgood==0);
 for(int i=0;i<48;i++)assert(!mh[i]);
 printf("PASS 262144 mother diagrams, 11634 symmetry representatives, 27697 local search nodes; 21 surviving local graphs (weighted %lld), every one has rank 48 mod 101, exceeding 44.\n",weightedleaves);
}
