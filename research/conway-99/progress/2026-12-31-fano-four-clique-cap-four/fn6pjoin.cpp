#include<bits/stdc++.h>
using namespace std;using u=uint32_t;using v=uint64_t;int pc(v x){return __builtin_popcountll(x);}int ix(v x){return __builtin_ctzll(x);}const u B=(1<<24)-1;
struct R{u hd[10],g[32];u P,N,H;int k,j,M,id;};
struct Q{int r;array<int,4>at;};
using Key=array<u,4>;
vector<R>r;int cut=41;ofstream passed;bool better=false;long long nodes=0;
bool valid(R&a,R&b,array<int,4>w,array<int,4>z){
 // coembed exact old signatures and entire 3rd- and 4th-line induced graphs
 int to[32];iota(to,to+24,0);fill(to+24,to+32,-1);int M=a.M;for(int i=0;i<4;i++){if(z[i]<24&&w[i]!=z[i])return false;to[z[i]]=w[i];}for(int i=24;i<b.M;i++)if(to[i]<0)to[i]=M++;assert(M<=44);v g[44]{},dense[44]{},S[4],P[4];for(int i=0;i<a.M;i++){g[i]=a.g[i];dense[i]=(1ull<<a.M)-1;}auto cv=[&](u x){v y=0;while(x){int j=ix(x);x&=x-1;y|=1ull<<to[j];}return y;};
 v bb=0;for(int i=0;i<b.M;i++)bb|=1ull<<to[i];for(int i=0;i<b.M;i++){v m=cv(b.g[i]);int s=to[i];if((g[s]^m)&dense[s]&bb)return false;g[s]|=m;dense[s]|=bb;}
 P[0]=a.hd[4];P[1]=a.hd[6];P[2]=a.P;P[3]=cv(b.P);S[0]=a.hd[4]|a.hd[5];S[1]=a.hd[6]|a.hd[7];S[2]=a.H;S[3]=cv(b.H);
 for(int i=0;i<M;i++){if(pc(g[i])>14)return false;for(int j=0;j<i;j++)if(pc(g[i]&g[j])>2-int(g[i]>>j&1))return false;
  for(int t=0;t<4;t++)if(!(S[t]>>i&1)){int x=pc(g[i]&P[t]),y=pc(g[i]&(S[t]^P[t]));if(max(x,y)>1||(x&&!y&&!(S[t]&~P[t]&~dense[i]))||(y&&!x&&!(P[t]&~dense[i])))return false;}}
 return true;}
void group(int k,vector<int>&rr){map<Key,vector<Q>> idx;map<pair<int,int>,vector<int>> tested;map<int,set<int>> E;long long calls=0,hits=0,ways=0;
 for(int i:rr){auto&a=r[i];for(u x=a.P;x;x&=x-1){int p=ix(x);for(u y=x&(x-1);y;y&=y-1){int q=ix(y);u nn=a.g[p]&a.g[q]&a.N;assert(pc(nn)==2);Q c{i,{p,q,ix(nn),ix(nn&(nn-1))}};Key ky;for(int j=0;j<4;j++){int s=c.at[j];ky[j]=s<24?(1u<<24)+s:a.g[s]&B;}for(int j:{0,2})if(ky[j]>ky[j+1]){swap(ky[j],ky[j+1]);swap(c.at[j],c.at[j+1]);}idx[ky].push_back(c);}}}
 for(auto&[key,C]:idx){for(int i=0;i<C.size();i++)for(int j=0;j<i;j++){Q&h=C[i],&l=C[j];R&a=r[h.r],&b=r[l.r];if(a.j==b.j||E[h.r].count(l.r))continue;
 u shared=a.H&b.H&B,known=0;for(int p:h.at)if(p<24)known|=1u<<p;if(shared!=known||(a.H&(a.hd[4]|a.hd[5]))==(b.H&(b.hd[4]|b.hd[5]))||(a.H&(a.hd[6]|a.hd[7]))==(b.H&(b.hd[6]|b.hd[7])))continue;
 calls++;bool ok=false;for(int t=0;t<4&&!ok;t++){auto z=l.at;if(t&1){if(key[0]!=key[1])continue;swap(z[0],z[1]);}if(t&2){if(key[2]!=key[3])continue;swap(z[2],z[3]);}ways++;ok=valid(a,b,h.at,z);}
 if(ok){hits++;E[h.r].insert(l.r);E[l.r].insert(h.r);passed<<k<<" "<<h.r<<" "<<l.r<<"\n";}}}
 long long kt=0,kq=0;set<pair<int,int>>role2;set<array<int,3>>role3;set<array<int,4>>role4;for(auto &[i,lr]:E){for(int j:lr)if(j<i){role2.insert(minmax(r[i].j,r[j].j));for(int l:E[j])if(l<j&&lr.count(l)){kt++;array<int,3>s{r[i].j,r[j].j,r[l].j};sort(s.begin(),s.end());role3.insert(s);
 for(int m:E[l])if(m<l&&lr.count(m)&&E[j].count(m)){kq++;array<int,4>w{s[0],s[1],s[2],r[m].j};sort(w.begin(),w.end());role4.insert(w);}}}}
 cout<<k<<" "<<rr.size()<<" "<<calls<<" "<<ways<<" "<<hits<<" "<<kt<<" "<<kq<<" "<<role2.size()<<" "<<role3.size()<<" "<<role4.size()<<endl;
}
int main(int ac,char**av){ifstream in("fn6positri.raw",ios::binary);passed.open("fn6jk.edges");R a{};map<int,vector<int>> by;while(in.read((char*)a.hd,40)){a.M=a.hd[3];assert(a.M>=30 && a.M<=32 && in.read((char*)a.g,4*a.M));a.P=a.hd[8];a.N=a.hd[9];a.H=a.P|a.N;a.k=a.hd[0];a.j=a.hd[1];a.id=r.size();r.push_back(a);by[a.k].push_back(a.id);}
 assert(in.eof() && in.gcount()==0 && r.size()==15565);int low=ac>1?atoi(av[1]):0,up=ac>2?atoi(av[2]):190;for(auto&[k,rr]:by)if(k>=low&&k<up)group(k,rr);}
