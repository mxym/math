#include<bits/stdc++.h>
using namespace std;using Ch=array<int,7>;using ui=uint32_t;using ull=uint64_t;const int full=16383;
bool E(int i,int j){return !((11>>((j-i+7)%7))&1);}
vector<Ch>perm;map<Ch,int>num;ui F[2][128][128];int pcount[16384];int mat[14][14],weights[14][14];vector<int> qb;int wm[14][14],memo[1<<14],tag[1<<14],it=0,Im;int DP(int m){if(!m)return 0;if(tag[m]==it)return memo[m];int i=__builtin_ctz(m),a=m^(1<<i);int b=a&wm[i][0];int best=9999;for(;b;b&=b-1){int j=__builtin_ctz(b);best=min(best,weights[i][j]+DP(a^(1<<j)));}return tag[m]=it,memo[m]=best;}
ui OK[1001];array<int,4>ft[1001];array<int,2>rows[1001];int lay[14];int sup[15],pmx[15],top, threshold;

using Bits=array<ull,16>;
struct Count { Bits solo{},doubleok{}; };
Bits prohib[14][14];
int localTarget,localMax;long long nodes=0;
void Dfs(int available,const Count& valid,int val){
 ++nodes;if(val<=localTarget)return;if(!available){localTarget=val;localMax=val;return;}
 int i=__builtin_ctz(available);int rest=available^(1<<i);int jj=rest&wm[i][0];for(;jj;jj&=jj-1){int j=__builtin_ctz(jj);Count child;int tot=0;for(int k=0;k<16;k++){ull a=~prohib[i][j][k];tot+=__builtin_popcountll(child.solo[k]=valid.solo[k]&a);tot+=__builtin_popcountll(child.doubleok[k]=valid.doubleok[k]&a);}if(tot>localTarget)Dfs(rest^(1<<j),child,tot);}
}

int main(int argc,char**argv){threshold=argc>1?atoi(argv[1]):120;Ch p{};iota(p.begin(),p.end(),0);
 do{num[p]=perm.size();perm.push_back(p);}while(next_permutation(p.begin(),p.end()));for(int i=0;i<=full;i++)pcount[i]=__builtin_popcount(i);
 int S=0;for(int a=0;a<128;a++)if(pcount[a]==4)for(int b=0;b<128;b++)if(pcount[b]==4){int dr[7]{},dc[7]{},K=0;for(int i=0;i<7;i++)if(a>>i&1)for(int j=0;j<7;j++)if(b>>j&1&&E(i,j))++dr[i],++dc[j],++K;if(K==7){int ar=0,br=0;for(int j=0;j<7;j++){if(dr[j]>=2)ar|=1<<j;if(dc[j]>=2)br|=1<<j;}for(int s=0;s<128;s++)for(int t=s;;t=(t-1)&s){if((s&~a)==0&&(t&~ar)==0)F[0][s][t]|=1U<<S;if((s&~b)==0&&(t&~br)==0)F[1][s][t]|=1U<<S;if(!t)break;}++S;}}
 assert(S==28);vector<pair<Ch,Ch>>aut;for(Ch R:perm){Ch C;bool ok=1;for(int j=0;j<7;j++){int k=0;for(;k<7;k++){int i=0;while(i<7&&E(i,j)==E(R[i],k))++i;if(i==7)break;}if(k==7){ok=0;break;}C[j]=k;}if(ok)aut.emplace_back(R,C);}assert(aut.size()==168);
 int j=0;for(int i=0;i<14;i++)for(int k=0;k<i;k++)for(int l=0;l<k;l++)for(int m=0;m<l;m++){ft[j]={i,k,l,m};int a=0,b=0;for(int u:ft[j]){b|=a&(1<<(u%7));a|=1<<(u%7);}rows[j]={a,b};j++;}assert(j==1001);
 for(int j=0;j<1001;++j)for(int u:ft[j])for(int v:ft[j])prohib[u][v][j>>6]|=1ULL<<(j&63); vector<int> seen(5040);int reps=0,worlds=0,checked=0;for(int ii=0;ii<5040;++ii){if(seen[ii])continue;++reps;auto P=perm[ii];for(auto [R,C]:aut){Ch f;for(int i=0;i<7;i++)f[R[i]]=C[P[i]];seen[num[f]]=1;}for(auto Q:perm){int ec=0,bad=0;for(int i=0;i<7;i++){bad+=P[i]==Q[i];lay[i]=P[i];lay[7+i]=Q[i];ec+=E(i,P[i])+E(i,Q[i]);}if(bad)continue;++worlds;
 int h=0;Count U;for(int j=0;j<1001;j++){auto [a,b]=rows[j];int c=0,d=0;for(int u:ft[j]){int e=1<<lay[u];d|=c&e;c|=e;}OK[j]=F[0][a][b]&F[1][c][d];if(OK[j]){U.solo[j>>6]|=1ULL<<(j&63);h++;if(pcount[b]==1&&pcount[d]==1&&__builtin_popcount(OK[j])>=2){U.doubleok[j>>6]|=1ULL<<(j&63);h++;}}}pmx[ec]=max(pmx[ec],h);int ub=h;if(h>max(threshold,sup[ec])){it++;checked++;memset(weights,0,sizeof(weights));for(int i=0;i<14;i++){wm[i][0]=0;for(int j=0;j<14;j++)if(i%7!=j%7&&lay[i]!=lay[j])wm[i][0]|=1<<j;}
 for(int j=0;j<1001;j++)if(OK[j])for(int u:ft[j])for(int v:ft[j])if(u<v)weights[u][v]+=1+((U.doubleok[j>>6]>>(j&63))&1);
 int m=DP(full);assert(m<9999);ub=min(ub,h-m+42);if(ub>max(threshold,sup[ec])){localTarget=max(threshold,sup[ec]);localMax=localTarget;Dfs(full,U,h);ub=localMax;}}
 sup[ec]=max(sup[ec],ub);if(ub>top){top=ub;cerr<<"top "<<top<<" ec "<<ec<<" h "<<h<<endl;}}}
 cout<<"dfs "<<nodes<<"\n";cout<<"reps "<<reps<<" worlds "<<worlds<<" checked "<<checked<<" threshold "<<threshold<<"\n";for(int i=0;i<=14;i++)cout<<i<<' '<<pmx[i]<<' '<<sup[i]<<"\n"; }

