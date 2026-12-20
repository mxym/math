#include <cstdio>
#include <algorithm>
#include <vector>
#include <cstring>
#include <map>
#include <set>
#include <tuple>
#include <string>
using namespace std;int charge=4;const int refund=8;using M=unsigned;const int INF=999999,CAP=420;
int E[21][2],tag[7][7];M emask[21],sw[6][21];vector<M>su[22];
int pop(M x){return __builtin_popcount(x);}
void build(){int k=0,idx[7][7];for(int i=0;i<7;i++)for(int j=i+1;j<7;j++){E[k][0]=i;E[k][1]=j;idx[i][j]=idx[j][i]=k;emask[k]=(1<<i)|(1<<j);k++;}
 for(int s=0;s<6;s++)for(int i=0;i<21;i++){int x=E[i][0],y=E[i][1];auto S=[&](int a){return a==s?s+1:a==s+1?s:a;};sw[s][i]=1<<idx[S(x)][S(y)];}
 vector<unsigned char>vis(1<<21);vector<M>q;for(M m=0;m<(1<<21);m++){if(vis[m])continue;su[pop(m)].push_back(m);q.clear();q.push_back(m);vis[m]=1;for(unsigned j=0;j<q.size();j++)for(int s=0;s<6;s++){M h=0;for(M t=q[j];t;t&=t-1)h|=sw[s][__builtin_ctz(t)];if(!vis[h])vis[h]=1,q.push_back(h);}}}

int phi(int d){return d>=3?d-2*(d%2):-(d==1);}
set<tuple<int,int,int,int,int,int>> sig; unsigned dopt[7][7][7][7][2][8],choiceOpt[7];int bestS,bestB,bestZ,bestO,curS,curB,curZ,curO,choices[7],oldchoices[7],args[7][7][7][7][2][8];int w,alpha,lo[7][7][7][7][2][8],best=9999999,need[22][86],IS=0,V,R,Z,H, base,b[7],z[7],h[7],p[7],Bmask;
void prep(){for(int b=0;b<=6;b++)for(int z=0;z+b<=6;z++)for(int h=0;h+z+b<=6;h++)for(int p=0;p+h+z+b<=6;p++)for(int special=0;special<2;special++){
 int *arr=lo[b][z][h][p][special];for(int q=0;q<8;q++)arr[q]=9999999;
 int a=2*z+h;if(b+a==1&&!p)continue;
 for(int i=0;i<=b/2;i++)for(int j=0;j<=p;j++){int up=a+i+2*j,um=a+b-i+2*(p-j),c=b==2&&!i;
 int L=(up>=3?2*((h+i)/2):0)+(um>=3?2*((h+b-i)/2)-2*c:0);
 int n=(i==2&&b-i>0)+(b-i==2&&i>0);
 bool g=special&&!b&&!z&&((h==0&&p==0)||(h==2&&p==0)||(h==0&&p==2&&(j==0||j==p)));
 bool sing=b==1&&((up==1&&um==2)||(up==0&&um==3)),bad=b==1&&((up==1&&um>=4)||(up==0&&um>=5)),split=(!b&&!z&&!h&&p==2&&j==1)||(!b&&!z&&up==3&&um==3);int tax=charge*(bad+2*split);int Q=c+2*g+4*sing;n-=(i==2&&b-i>0&&(um%2))+(b-i==2&&i>0&&(up%2));int poor=c&&up>=2&&up%2==0&&um==2;int v=refund*(n-poor)-tax-57*(phi(up)+phi(um))+114*L-w*((up==4)+(um==4))-2*alpha*n;if(v<=arr[Q]){auto &o=dopt[b][z][h][p][special][Q];if(v<arr[Q])o=0; int df=(up==4)+(um==4),taxef=bad+2*split;o|=1u<<(df+3*taxef);arr[Q]=v;args[b][z][h][p][special][Q]=8*i+j;}
 }
}}
int ntab[7],bit[7][8],cost[7][8],KVAL[128];
void go(int i,int c,int mask,int ss,bool reg){if(i==7){int bonus=charge*(KVAL[mask|ss]-KVAL[mask]);bool z16=V==0&&R==16&&Z==4&&count(z,z+7,2)==4;int V0=c+8*w*z16+bonus+alpha*KVAL[mask]+(reg?4*w:0);if(V0==0){unsigned poss=1;bool taxed=false;int d4=0,spl=0;for(int q=0;q<7;q++){unsigned m=choiceOpt[q],u0=0;for(int dd=0;dd<9;dd++)if(m>>dd&1u){u0|=poss<<(dd%3);if(dd>=3)taxed=true;}poss=u0;int ab=choices[q]%100,ig=ab/8,jg=ab%8,u=2*z[q]+h[q]+ig+2*jg,d=2*z[q]+h[q]+b[q]-ig+2*(p[q]-jg);d4+=(u==4)+(d==4);spl+=b[q]==2&&ig==1;}for(int dd=0;dd<16;dd++)if(poss>>dd&1u)sig.emplace(V,R,dd,reg,bonus,spl+10*taxed);}if(V0<best){best=V0;bestS=curS;bestB=curB;bestZ=curZ;bestO=curO;for(int k=0;k<7;k++)oldchoices[k]=choices[k];}return;}
 for(int j=0;j<ntab[i];j++){int v=bit[i][j];choiceOpt[i]=dopt[b[i]][z[i]][h[i]][p[i]][IS][v];choices[i]=args[b[i]][z[i]][h[i]][p[i]][IS][v]+100*p[i]+1000*h[i]+10000*z[i]+100000*b[i];go(i+1,c+cost[i][j],mask|((v&1)<<i),ss|((int(bool(v&4)))<<i),reg&&bool(v&2));}}
void rev(M t){if(!t){for(int i=0;i<7;i++){auto arr=lo[b[i]][z[i]][h[i]][p[i]][IS];ntab[i]=0;for(int j=0;j<8;j++)if(arr[j]<9999999){int k=ntab[i]++;bit[i][k]=j;cost[i][k]=arr[j];}if(!ntab[i])return;}go(0,base,0,0,IS);return;}
 int j=__builtin_ctz(t),x=E[j][0],y=E[j][1];t&=t-1;h[x]++;p[y]++;rev(t);h[x]--;p[y]--;h[y]++;p[x]++;rev(t);h[y]--;p[x]--;}
int main(int argc,char**argv){if(argc<3)return 2;charge=atoi(argv[3]);w=atoi(argv[1]);alpha=57;int threshold=0;int v,r,d;FILE *in=fopen(argv[2],"r");while(fscanf(in,"%d %d %d",&v,&r,&d)==3){need[v][r]=d<threshold;}fclose(in);prep();build();
 for(V=0;V<=21;V++)for(R=0;R<=84;R+=2)if(need[V][R]){best=9999999;IS=V==0&&R==8;
 for(Z=0;Z<=R/4;Z++){H=(R-4*Z)/2;int k=V+Z+H;if(k>21)continue;
 for(M s:su[k]){M mk=0;for(M t=s;t;t&=t-1){int j=__builtin_ctz(t);bool ok=true;for(M t2=s;t2;t2&=t2-1)if(!(emask[j]&emask[__builtin_ctz(t2)])){ok=false;break;}if(ok)mk|=1<<j;}
 for(M B=s;;B=(B-1)&s){if(pop(B)==V){memset(b,0,sizeof(b));for(int m=0;m<128;m++)KVAL[m]=0;
 for(M t=B;t;t&=t-1){int j=__builtin_ctz(t);for(int x:E[j])b[x]++;for(int n=0;n<128;n++)if((n&emask[j])==emask[j])KVAL[n]++;}
 M rem=s^B;for(M zz=rem;;zz=(zz-1)&rem){if(pop(zz)==Z){M O=rem^zz;memset(z,0,sizeof(z));for(M t=zz;t;t&=t-1){int j=__builtin_ctz(t);for(int x:E[j])z[x]++;}int em=pop(B&mk)+4*pop(zz&mk)+2*pop(O&mk);
 curS=s;curB=B;curZ=zz;curO=O;base=(292-alpha-2*w/3)*V+(198-w/2)*R-1128+2*w+84*em;rev(O);}if(!zz)break;}}if(!B)break;}}}
 printf("%d %d %d %d %d %d %d",V,R,best,bestS,bestB,bestZ,bestO);for(int j=0;j<7;j++)printf(" %d",oldchoices[j]);puts("");for(auto [a,b,c,d,e,f]:sig)printf("signature: %d %d D4=%d Reg=%d bonus=%d split=%d\n",a,b,c,d,e,f);sig.clear();fflush(stdout);}
}


