#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <cstring>
#include <map>
#include <string>
using namespace std;using M=unsigned;const int INF=999999,CAP=420;
int E[21][2],tag[7][7];M emask[21],sw[6][21];vector<M>su[22];
int pop(M x){return __builtin_popcount(x);}
void build(){int k=0,idx[7][7];for(int i=0;i<7;i++)for(int j=i+1;j<7;j++){E[k][0]=i;E[k][1]=j;idx[i][j]=idx[j][i]=k;emask[k]=(1<<i)|(1<<j);k++;}
 for(int s=0;s<6;s++)for(int i=0;i<21;i++){int x=E[i][0],y=E[i][1];auto S=[&](int a){return a==s?s+1:a==s+1?s:a;};sw[s][i]=1<<idx[S(x)][S(y)];}
 vector<unsigned char>vis(1<<21);vector<M>q;for(M m=0;m<(1<<21);m++){if(vis[m])continue;su[pop(m)].push_back(m);q.clear();q.push_back(m);vis[m]=1;for(unsigned j=0;j<q.size();j++)for(int s=0;s<6;s++){M h=0;for(M t=q[j];t;t&=t-1)h|=sw[s][__builtin_ctz(t)];if(!vis[h])vis[h]=1,q.push_back(h);}}}
int phi(int d){return d>=3?d-2*(d&1):-(d==1);}
int f[7][7][7][7][4],C=20,enable=1;
void rates(){for(int b=0;b<=6;b++)for(int z=0;z+b<=6;z++)for(int h=0;h+z+b<=6;h++)for(int p=0;p+h+z+b<=6;p++)for(int i=0;i<=b/2;i++){
 int &lo=f[b][z][h][p][i];lo=INF;int w=2*z+h;if(b+w==1&&!p)continue;
 for(int j=0;j<=p;j++){int up=w+i+2*j,um=w+b-i+2*(p-j),c=b==2&&!i;
 int L=(up>=3?2*((h+i)/2):0)+(um>=3?2*((h+b-i)/2)-2*c:0);
 int bad=!b&&!z&&up==3&&um==3,ex=(enable&&b==1&&!((um==2&&h==1)||(um==3&&!h)));
 lo=min(lo,-57*(phi(up)+phi(um))+114*L-C*(bad+ex));}
} }
int ntag=0;string name[24];using K=unsigned long long;map<K,int>an[7];
int b[7],z[7],h[7],p[7],js[18],lf[18][4],lens[18],tabs[18][4],nl,base,vv;
void prices(int i,int cost,K key){if(i==nl){auto &A=an[vv];if(cost<CAP&&(!A.count(key)||A[key]>cost))A[key]=cost;return;}for(int j=0;j<lens[i];j++)prices(i+1,cost+lf[i][j],key+((K)1<<(3*tabs[i][j])));}
void rev(M t){if(!t){int c=base;nl=0;for(int a=0;a<7;a++){int *g=f[b[a]][z[a]][h[a]][p[a]];if(!b[a]){if(g[0]>=INF)return;c+=g[0];continue;}int l=0;for(int i=0;i<=b[a]/2;i++)if(g[i]<INF){lf[nl][l]=g[i];tabs[nl][l++]=tag[b[a]][i];}if(!l)return;lens[nl++]=l;}prices(0,c,0);return;}
 int j=__builtin_ctz(t),x=E[j][0],y=E[j][1];t&=t-1;h[x]++;p[y]++;rev(t);h[x]--;p[y]--;h[y]++;p[x]++;rev(t);h[y]--;p[x]--;}
int main(int argc,char**argv){C=argc>1?atoi(argv[1]):20;enable=argc>2?atoi(argv[2]):1;rates();build();
 for(int b=1;b<=6;b++)for(int i=0;i<=b/2;i++){tag[b][i]=ntag;name[ntag++]=(i?to_string(i):"")+to_string(b-i);}
 for(vv=0;vv<=6;vv++)for(int r=0;r<=40;r+=2){if(!r&&!vv)continue;if(178*vv+84*r-1128 -C*(r/3+enable*2*vv)>=CAP)continue;
 for(int nz=0;nz<=r/4;nz++){int no=(r-4*nz)/2,k=vv+nz+no;if(k>21)continue;
 for(M s:su[k]){M mk=0;for(M t=s;t;t&=t-1){int j=__builtin_ctz(t);bool ok=true;for(M w=s;w;w&=w-1)if(!(emask[j]&emask[__builtin_ctz(w)])){ok=false;break;}if(ok)mk|=1<<j;}
 for(M B=s;;B=(B-1)&s){if(pop(B)==vv){memset(b,0,sizeof(b));for(M t=B;t;t&=t-1){int j=__builtin_ctz(t);for(int u:E[j])b[u]++;}M rem=s^B;
 for(M Z=rem;;Z=(Z-1)&rem){if(pop(Z)==nz){M O=rem^Z;memset(z,0,sizeof(z));for(M t=Z;t;t&=t-1){int j=__builtin_ctz(t);for(int u:E[j])z[u]++;}int em=pop(B&mk)+4*pop(Z&mk)+2*pop(O&mk);
 base=292*vv+198*r+84*em-1128;rev(O);}if(!Z)break;}}if(!B)break;}}}
 fprintf(stderr,"%d %d complete\n",vv,r);}
 for(int v=0;v<=6;v++)for(auto&[q,val]:an[v]){vector<string>a;for(int i=0;i<ntag;i++)for(int k=0;k<int((q>>(3*i))&7);k++)a.push_back(name[i]);sort(a.begin(),a.end());string s;for(auto t:a){if(s.size())s+=",";s+=t;}printf("%d %s %d\n",v,s.size()?s.c_str():"-",val);}
}
