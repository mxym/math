#include <bits/stdc++.h>
using namespace std;int pop(int u){return __builtin_popcount((unsigned)u);}int inv[]={0,1,4,5,2,3,6};int m7(int v){v%=7;return v<0?v+7:v;}
int n,gi,ix,im,ma[14],masks[8],used[14],occ[14][14],gram[8][8],gp[16384],mr[16384],mid[84][2],Eid[14][14],pset[7];long long cnt[9],raw=0;int real(int a,int b){return 1<<pop(a&b);}
bool space(int t){
 int a[8][8];for(int i=0;i<t;i++)for(int j=0;j<t;j++)a[i][j]=gram[i][j];
 // congruence diagonalisation of bordered Gram; swapping both leaves its determinant type unchanged
 int det=1,r=0;for(;r<t;r++){int p=-1;for(int i=r;i<t;i++)if(a[i][i]){p=i;break;}if(p<0){int x=-1,y=-1;for(int i=r;i<t;i++)for(int j=r;j<i;j++)if(a[i][j]){x=i;y=j;break;}if(x<0)break;
 for(int j=r;j<t;j++)a[x][j]=m7(a[x][j]+a[y][j]);for(int i=r;i<t;i++)a[i][x]=m7(a[i][x]+a[i][y]);p=x;}
 if(p!=r){for(int j=r;j<t;j++)swap(a[p][j],a[r][j]);for(int i=r;i<t;i++)swap(a[i][p],a[i][r]);}
 det=m7(det*a[r][r]);int d=inv[a[r][r]];for(int i=r+1;i<t;i++)for(int j=r+1;j<t;j++)a[i][j]=m7(a[i][j]-a[i][r]*a[r][j]*d);}
 return r<6||(r==6&&(det==1||det==2||det==4));}
bool ok(int x,int t){for(int s=x;s;s&=s-1)if(used[__builtin_ctz(s)]==n)return false;
 for(int i=0;i<t;i++){int h=x&masks[i];if(pop(h)>2|| (pop(h)==1&&!(mr[x]&masks[i])))return false;for(int j=0;j<i;j++){int z=x&masks[j],g=masks[i]&masks[j],both=h&z;if(pop(both)>=2 ||(pop(both)==1 && both==h&&both==z&&both==g))return false;}}
 return true;}
void mark(int x,int dt){for(int z=x;z;z&=z-1)used[__builtin_ctz(z)]+=dt;}

using Z=__uint128_t;unsigned char compat[560][560],ds[9][8];Z pos[560],ng[560][8];int mi[16384],imap[560],em[14][14],nm;using U=uint64_t;
const int CS=1<<17;U keys[CS];unsigned char good[CS];int masksidx[8];long long privateKilled=0,tested=0;
bool memo(U k,int d){unsigned int i=(k^(k>>27)) * UINT64_C(11400714819323198485)>>(64-17);
  if(keys[i]==k)return good[i];keys[i]=k;return good[i]=space(d);}
void prepare(vector<int> const& v){nm=0;int t=0;
 for(int a=0;a<14;a++)for(int b=a+1;b<14;b++)if(ma[a]!=b)em[a][b]=em[b][a]=t++;
 auto add=[&](int f){
 int j=nm++;if(j>=560)abort();mi[f]=j;imap[j]=f;pos[j]=0;
 for(int a=0;a<14;a++)if(f>>a&1)for(int b=0;b<a;b++)if(f>>b&1)pos[j]|=Z(1)<<em[a][b];
 int g[3],q=0;for(int a=0;a<14;a++)if(a<ma[a]&&!(f&((1<<a)|(1<<ma[a])))){if(q>=3)abort();g[q++]=a;}if(q!=3)abort();
 for(int v=0;v<8;v++){int x=v&1?ma[g[0]]:g[0],y=v&2?ma[g[1]]:g[1],z=v&4?ma[g[2]]:g[2];ng[j][v]=(Z(1)<<em[x][y])|(Z(1)<<em[ma[x]][z])|(Z(1)<<em[ma[y]][ma[z]]);}
 };for(int i=0;i<n;i++){masksidx[i]=nm;add(masks[i]);}for(int x:v)add(x);
 for(int j=0;j<nm;j++)for(int k=0;k<nm;k++){int h=0;for(int q=0;q<8;q++)if(!(ng[j][q]&pos[k]))h|=1<<q;compat[j][k]=h;}
 for(int j=0;j<n;j++){ds[n][j]=255;for(int k=0;k<n;k++)ds[n][j]&=compat[j][k];}
}
bool coherent(int cnt,int left, Z occupied){if(!left)return true;int id=-1,ch=0,mi=20;
 for(int z=left;z;z&=z-1){int j=__builtin_ctz(z),d=0,idx=masksidx[j];for(int t=ds[cnt][j];t;t&=t-1){int k=__builtin_ctz(t);if(!(ng[idx][k]&occupied))d|=1<<k;}
 int size=pop(d);if(!size)return false;if(size<mi){mi=size;id=j;ch=d;}}
 for(int z=ch;z;z&=z-1)if(coherent(cnt,left^(1<<id),occupied|ng[masksidx[id]][__builtin_ctz(z)]))return true;return false;}
void go(int d,vector<int> const&v,U gk){
 cnt[d]++;if(d==8){if(!coherent(8,255,0)){privateKilled++;return;}cout<<gi<<' '<<ix<<' '<<im;for(int i=0;i<14;i++)cout<<' '<<ma[i];for(int i=0;i<8;i++)cout<<' '<<masks[i];cout<<'\n';return;}
 int k=v.size();for(int j=0;j<=k-(8-d);j++){
 int x=v[j];int idx=mi[x];U nk=gk;bool allow=true;int dn=255;
 for(int i=0;i<d;i++){
 int j=masksidx[i],yy=ds[d][i]&compat[j][idx];ds[d+1][i]=yy;if(!yy){allow=false;break;}dn&=compat[idx][j];
 int h=pop(x&masks[i]);gram[d][i]=gram[i][d]=1<<h;nk=nk*4+h;
 }if(!allow||!dn||!ok(x,d))continue;ds[d+1][d]=dn;masksidx[d]=idx;gram[d][d]=0;
 if(d>=5&&!memo(nk,d+1))continue;masks[d]=x;mark(x,1);
 if(d==7){go(8,v,nk);mark(x,-1);continue;} vector<int> v2;v2.reserve(k-j);for(int h=j+1;h<k;h++)if(pop(x&v[h])<=2&&(pop(x&v[h])!=1||(mr[x]&v[h])))v2.push_back(v[h]);
 if(v2.size()>=7-d)go(d+1,v2,nk);mark(x,-1);}}
int main(int argc,char**argv){int f=0;while(cin>>gi>>ix>>im>>n){for(int i=0;i<n;i++)cin>>masks[i];for(int i=0;i<7;i++){int x,y;cin>>x>>y;ma[x]=y;ma[y]=x;}
 if(argc==2 && atoi(argv[1])!=f++){continue;}memset(used,0,sizeof used);memset(gram,0,sizeof gram);for(int i=0;i<n;i++){mark(masks[i],1);for(int j=0;j<i;j++)gram[i][j]=gram[j][i]=real(masks[i],masks[j]);}
 vector<int> v;for(int x=0;x<(1<<13);x++)if(pop(x)==4){int m=0;for(int z=x;z;z&=z-1)m|=1<<ma[__builtin_ctz(z)];mr[x]=m;if(!(m&x)&&ok(x,n))v.push_back(x);}
 // Most constrained supports first. This is a single sorted selection domain, not a group quotient.
 prepare(v);U key=1;for(int j=0;j<n;j++)for(int i=0;i<j;i++)key=4*key+pop(masks[i]&masks[j]);go(n,v,key);cerr<<"ROW "<<gi<<' '<<ix<<' '<<im<<" options="<<v.size()<<" nodes:";for(int k=0;k<=8;k++)cerr<<' '<<cnt[k];cerr<<endl;
 }}
