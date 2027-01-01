#include <bits/stdc++.h>
using namespace std;using U=__uint128_t;
U bit(int i){return U(1)<<i;}int pc(U a){return __builtin_popcountll(a)+__builtin_popcountll(a>>64);}int idx(U a){return (uint64_t)a?__builtin_ctzll(a):64+__builtin_ctzll(a>>64);}
struct fld{int p,n,near; vector<map<int,array<int,2>>> ds;};fld G[80];U adj[80],P[80],F[80][80][2],pos[80],neg[80];int ids[80],bn=0,TGT,HID;unsigned long long nodes=0;
struct choice{array<U,2>zero,one,two;}; // use per-mask list capacities
struct need{U bits;int cap;};struct deck{U ban[2];vector<need> mx[2];};vector<deck> plans[80];U allowed0;
bool valid(int i,U p,U n){if(p&n)return 0;for(auto &d:plans[i]){
 if((d.ban[0]&p)||(d.ban[1]&n))continue;bool ok=true;for(int sg=0;sg<2&&ok;++sg)for(auto&r:d.mx[sg])if(pc(r.bits&(sg?n:p))>r.cap){ok=false;break;}if(ok)return true;}return false;}
void prepare(vector<int>h){allowed0=0;
 for(int i=0;i<80;i++){auto &g=G[i];map<int,U> group;for(int w=0;w<83;w++)group[h[w]&(g.p|g.n)]|=bit(w);plans[i].clear();
 for(auto &d:g.ds){bool ok=true;for(auto &[k,v]:d)if(v[0]+v[1]>pc(group[k]))ok=false;if(!ok)continue;
 deck cc;cc.ban[0]=cc.ban[1]=0;for(auto[k,all]:group)for(int sg=0;sg<2;sg++){auto v=d.find(k);int cap=(v==d.end()?0:v->second[sg]);if(!cap)cc.ban[sg]|=all;else if(cap<pc(all))cc.mx[sg].push_back({all,cap});}plans[i].push_back(cc);}
 if(!plans[i].empty())allowed0|=bit(i);
 for(int j=0;j<80;j++){F[i][j][0]=F[i][j][1]=0;if(!(adj[i]&bit(j)))continue;
 for(int sg=0;sg<2;sg++)for(int xx:{G[j].p,G[j].n}){int m=xx&(sg?g.p:g.n);if(__builtin_popcount(m)!=2)continue;for(int t=0;t<83;t++)if((m&h[t])==m)F[i][j][sg]|=bit(t);}}
 }
 for(int i=0;i<80;i++){P[i]=adj[i]&allowed0;for(int j=0;j<80;j++)if((P[i]&bit(j))&&(!valid(i,F[i][j][0],F[i][j][1])||!valid(j,F[j][i][0],F[j][i][1])))P[i]^=bit(j);}
}
bool recv(U cand,int n){
 nodes++;if(n>bn){bn=n;if(bn>=TGT)return true;}
 int vert[80],color[80],tail=0,c=0;U temp=cand;
 while(temp){U cls=temp;c++;while(cls){int j=idx(cls);cls^=bit(j);temp^=bit(j);cls&=~P[j];vert[tail]=j;color[tail++]=c;}}
 for(int o=tail-1;o>=0;o--){if(n+color[o]<=bn)return false;int v=vert[o];U old[80][2];bool ok=true;pos[v]=neg[v]=0;
 for(int t=0;t<n;t++){int i=ids[t];old[t][0]=pos[i];old[t][1]=neg[i];pos[i]|=F[i][v][0];neg[i]|=F[i][v][1];pos[v]|=F[v][i][0];neg[v]|=F[v][i][1];if(!valid(i,pos[i],neg[i]))ok=false;}
 if(ok&&valid(v,pos[v],neg[v])){ids[n]=v;if(recv(cand&P[v],n+1))return true;}
 for(int t=0;t<n;t++){int i=ids[t];pos[i]=old[t][0];neg[i]=old[t][1];}cand^=bit(v);}
 return false;}
int main(int argc,char**argv){ifstream in("light-registry.dat");int L;in>>L;vector<vector<int>> hs(L,vector<int>(83));vector<int> weights(L);for(int a=0;a<L;a++){in>>weights[a];for(int&v:hs[a])in>>v;}
 U near=0;for(int i=0;i<80;i++){auto &g=G[i];in>>g.p>>g.n>>g.near;if(g.near)near|=bit(i);for(int j=0;j<80;j++){int y;in>>y;if(y)adj[i]|=bit(j);}int z;in>>z;while(z--){int nn;in>>nn;map<int,array<int,2>>d;while(nn--){int m,s,c;in>>m>>s>>c;d[m][s<0]=c;}g.ds.push_back(d);}}
 int f=atoi(argv[1]),t=atoi(argv[2]);U mask=f==0?near:(f==1?~near:~U(0));TGT=t;
 for(HID=0;HID<L;HID++){prepare(hs[HID]);bn=0;nodes=0;bool witness=recv(allowed0&mask,0);cout<<HID<<" "<<weights[HID]<<" "<<pc(allowed0&mask)<<" "<<bn<<" "<<nodes<<" "<<witness<<"\n"<<flush;}
}
