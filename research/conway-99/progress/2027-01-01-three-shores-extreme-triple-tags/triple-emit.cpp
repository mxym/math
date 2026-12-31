#include <bits/stdc++.h>
using namespace std;using U=uint64_t; U bit(int i){return 1ULL<<i;} int pc(U x){return __builtin_popcountll(x);} int at(U x){return __builtin_ctzll(x);}
const U D=127ULL<<21,BM=2047ULL<<28,cm=1|(1ULL<<7)|(1ULL<<14); U g[39],bad[39],chosen[3];
int h[7],ban[11],m,tag[3],basev[39],caps[3],dm[39][39],e,exc,dd[3],id,p,vis;long long total[4]={};
int pay(int v){return v*(v+1)/2;}
struct Row{U v;int mu;};vector<Row> rows[3];
bool ok(U v){
 for(U x=v;x;x&=x-1)if((bad[at(x)]&v))return false;int matches=0;
 for(int i=0;i<39;i++){int k=pc(v&g[i]);if(k+((v>>i)&1)>2)return false;if(v>>i&1)matches+=k;}
 int freeB=0;for(U b=v&BM;b;b&=b-1)freeB+=!(g[at(b)]&v);return 2*pc(v)-matches-2*(freeB/2)<=14;
}
void generate(int p){
 vector<U> b[12];int tg=tag[p];for(int z=0;z<2048;z++)b[pc(z)].push_back(U(z)<<28);
 for(int i=0;i<7;i++)for(int j=7;j<14;j++)for(int k=14;k<21;k++){
 U a=bit(i)|bit(j)|bit(k)|(U(tg)<<21);int ce=pc(a&cm);if(ce>1)continue;
 for(U bm:b[4+ce]){
 U v=a|bm;if(!ok(v))continue;int mu=0;
 for(int d=21;d<28;d++)mu+=2-int(v>>d&1)-pc(g[d]&v);
 if(mu<=exc)rows[p].push_back({v,mu});}
 }
}
long long tuples;bool ledger(){
 int n=39+m,neg=0,pp=-1,np=0,ex=0,q=3+m,Ss=-11*q,norm=e==1?57:72;U K[42];
 copy(g,g+39,K);
 for(int j=0;j<m;j++){K[39+j]=chosen[j];for(U a=chosen[j];a;a&=a-1)K[at(a)]|=bit(39+j);}
 int val[42]={};for(int j=0;j<39;j++){val[j]=basev[j];Ss-=val[j];norm-=val[j]*val[j];if(val[j]>1)return false;if(val[j]==1){pp=j;np++;}ex+=pay(val[j]);} if(np>1||ex>exc||Ss>0)return false;
 if(np){for(int i=0;i<n;i++){if((K[pp]>>i&1)&&val[i]>=0)return false;if(val[i]<=-2 && (val[i]<-2||!(K[pp]>>i&1)&&(pp<28||pp>=39||i<28||i>=39)))return false;}}
 int rem=99-n,extE=exc-ex; U marked=D|(((1ULL<<m)-1)<<39);
 for(int i=0;i<n;i++)if(i<28||i>=39){
   int deg=14-pc(K[i]),need=4*val[i]+2*q;for(U z=K[i];z;z&=z-1)need+=val[at(z)];
   if(deg<0||need<0||need>deg+extE||-Ss-need<0||-Ss-need>rem-deg+extE)return false;
   if(val[i]==1&&need<deg)return false;
   // Every remaining site can meet at most one named D. It sees some of the at-most-three triple sites.
   int h=0,k=0;for(U z=marked;z;z&=z-1){int j=at(z);int a=(i==j?14:2-int(K[i]>>j&1))-pc(K[i]&K[j]);if(a<0)return false;
   if(j<39)k+=a;else h+=a;}
   if(k>deg||h+k!=need)return false;
 }
 return true;}
bool solve(int k,int used){
 int lo=0;for(int i=0;i<39;i++){int a=basev[i];if(i<21||i>=28){int l=m-k;int best=pay(a);while(l--)best=min(best,pay(--a));lo+=best;}else lo+=pay(a);}
 if(lo+used>exc)return false;
 if(k==m){if(ledger()){cout<<id<<char(32)<<p<<char(32)<<m; for(auto x:g)cout<<char(32)<<x;for(int j=0;j<m;j++)cout<<char(32)<<chosen[j];cout<<char(10);tuples++;}return false;}
 ++vis;
 for(auto r:rows[k]){
 U v=r.v;int cost=used+r.mu;bool go=true;
 for(int j=0;j<k;j++){
  U w=chosen[j],inter=v&w;int s=pc(inter);if(s>2){go=false;break;}cost+=2-s;
  for(U z=inter;z&&go;z&=z-1)for(U a=z;a;a&=a-1)if(dm[at(z)][at(a)]<2)go=false;
 }
 if(!go||cost>exc)continue;
 if(k>=2){U inter=v&chosen[0]&chosen[1];for(U z=inter;z&&go;z&=z-1)for(U a=z;a;a&=a-1)if(dm[at(z)][at(a)]<3)go=false;}
 if(!go)continue;chosen[k]=v;U x=v&~D;for(U z=x;z;z&=z-1)--basev[at(z)];bool yes=solve(k+1,cost);for(U z=x;z;z&=z-1)++basev[at(z)];if(yes)return true;
 }
 return false;
}
int main(){string l;while(getline(cin,l)){
 istringstream a(l);a>>id>>p;for(int&i:h)a>>i;for(U&v:g)a>>v;for(int&i:ban)a>>i;a>>m;assert(m==2||m==3);for(int j=0;j<m;j++){a>>tag[j];assert(pc(tag[j])==3);rows[j].clear();}
 e=3-m;exc=e==1?1:3;vis=0;for(int i=0;i<39;i++){
  basev[i]=(i>=21&&i<28)?1-pc(g[i]&D):i<21&&i%7==0?0:2-pc(g[i]&D);
  if(i>=21&&i<28)for(int k=0;k<m;k++)basev[i]-=tag[k]>>(i-21)&1;
  bad[i]=0;for(int j=0;j<39;j++){int s=dm[i][j]=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);if(!s&&i!=j)bad[i]|=bit(j);}
 }
 total[0]++;int pD=0;for(int i=21;i<28;i++)pD+=pay(basev[i]);if(pD>exc)continue;
 for(int j=0;j<m;j++)generate(j);bool yes=true;for(int j=0;j<m;j++)if(rows[j].empty())yes=false;if(!yes)continue;total[1]++;
 sort(rows,rows+m,[](const auto&a,const auto&b){return a.size()<b.size();});if(solve(0,0)){cout<<l<<'\n';total[2]++;total[3]+=vis>1000000;}
 }
 cerr<<tuples<<char(32)<<"END";for(auto x:total)cerr<<" "<<x;cerr<<"\n";
}
