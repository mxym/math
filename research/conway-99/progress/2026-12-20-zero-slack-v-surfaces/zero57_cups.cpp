#include<cstdio>
#include<cstdint>
#include<array>
#include<vector>
#include<algorithm>
#include<cstdlib>
using namespace std;using M=__uint128_t;int nb,pt[80],ph[80],fhead[80][80],cid[80][80];M base[80],G[80];vector<vector<int>> tri,sq,cy;bool done[24];long long nodes[24],full,pass;int keepmax=4;
M bit(int x){return (M)1<<x;}int pop(M t){return __builtin_popcountll(t)+__builtin_popcountll(t>>64);}
void add(M*g,int x,int y){g[x]|=bit(y);g[y]|=bit(x);}
void cup(int k,int sh){
 int off=24*k; auto t=[&](int i){return off+(i%4+4)%4;};auto b=[&](int i){return off+4+(i%4+4)%4;};auto u=[&](int i){return off+8+(i%8+8)%8;};auto d=[&](int i){return off+16+(i%8+8)%8;};
 sq.push_back({t(0),t(1),t(2),t(3)});sq.push_back({b(0),b(1),b(2),b(3)});
 for(int j=0;j<4;j++){tri.push_back({t(j),u(2*j),u(2*j+1)});tri.push_back({b(j),d(2*j+sh),d(2*j+1+sh)});sq.push_back({t(j),u(2*j+1),u(2*j+2),t(j+1)});sq.push_back({b(j),d(2*j+1+sh),d(2*j+2+sh),b(j+1)});}
 for(int i=0;i<8;i++)sq.push_back({u(i),d(i),d(i+1),u(i+1)});
}
void setup(){for(auto &f:tri)for(int j=0;j<3;j++){pt[f[j]]=&f-&tri[0];add(base,f[j],f[(j+1)%3]);}
 vector<int>ns[80];for(auto &f:sq)for(int j=0;j<4;j++){int a=f[j],b=f[(j+1)%4];add(base,a,b);if(pt[a]!=pt[b]&&find(ns[a].begin(),ns[a].end(),b)==ns[a].end()){ns[a].push_back(b);ns[b].push_back(a);}}
 bool seen[80]={};for(int z=0;z<nb;z++)if(!seen[z]){vector<int>c;int p=-1,x=z;while(!seen[x]){seen[x]=1;c.push_back(x);int y=ns[x][0]==p?ns[x][1]:ns[x][0];p=x;x=y;}cy.push_back(c);}
 for(int i=0;i<nb;i++)for(int j=0;j<nb;j++)fhead[i][j]=-1;
 for(auto&t:tri)for(int i=0;i<3;i++)fhead[t[i]][t[(i+1)%3]]=fhead[t[(i+1)%3]][t[i]]=t[(i+2)%3];
}
int check(int depth){
 for(int i=0;i<80;i++){G[i]=base[i];for(int j=0;j<nb;j++)cid[i][j]=fhead[i][j];}int n=nb;
 for(int k=0;k<(int)cy.size();k++)if(done[k]){auto&a=cy[k];for(int i=0;i<(int)a.size();i++){int x=a[i],y=a[(i+1)%a.size()],u=ph[x],v=ph[y];if(cid[x][y]>=0)continue;if(x==v||x==u||y==v||y==u)return 0;cid[x][y]=cid[y][x]=cid[u][v]=cid[v][u]=n;for(int w:{x,y,u,v})add(G,n,w);n++;}}
 for(auto&f:sq)for(int i=0;i<2;i++){int a=cid[f[i]][f[i+1]],b=cid[f[(i+2)%4]][f[(i+3)%4]];if(a>=0&&b>=0){if(a==b)return 0;add(G,a,b);}}
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pop(G[i]&G[j])>2-int((G[i]>>j)&1))return 0;
 return n;
}
void run(int dep){nodes[dep]++;if(pass>=keepmax)return;int n=check(dep);if(!n)return;int i=0;while(i<(int)cy.size()&&done[i])i++;
 if(i==(int)cy.size()){pass++;printf("PASS %d %d",n,dep);for(int x=0;x<nb;x++)printf(" %d",ph[x]);printf("\n");fflush(stdout);return;}
 auto&a=cy[i];int L=a.size();done[i]=1;
 if(!(L&1)&&L>=4){for(int j=0;j<L;j++)ph[a[j]]=a[(j+L/2)%L];run(dep+1);}
 for(int t=i+1;t<(int)cy.size();t++)if(!done[t]&&int(cy[t].size())==L){auto&b=cy[t];done[t]=1;for(int d:{1,-1})for(int s=0;s<L;s++){for(int j=0;j<L;j++){int u=a[j],v=b[(s+d*j+L)%L];ph[u]=v;ph[v]=u;}run(dep+1);}done[t]=0;}
 done[i]=0;
}
int main(int argc,char**argv){if(argc<2)return 2;nb=24*(argc-1);for(int i=1;i<argc;i++)cup(i-1,atoi(argv[i]));setup();run(0);printf("survivors=%lld levels:",pass);for(int i=0;i<20&&nodes[i];i++)printf(" %lld",nodes[i]);printf("\n");}

