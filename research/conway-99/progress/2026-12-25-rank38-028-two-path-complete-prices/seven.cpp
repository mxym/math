// Exhaustive finite graph verifier. Labels use lexicographic order on unordered vertex pairs.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;using U=uint64_t;
const int n=7;int ii[9][9],ed[36][2],num=0;U full;
int pc(U w){return __builtin_popcountll(w);}
U bit(int a,int b){return U(1)<<ii[a][b];}
array<int,n> adj(U w){array<int,n>d{};while(w){int i=__builtin_ctzll(w);w&=w-1;int a=ed[i][0],b=ed[i][1];d[a]|=1<<b;d[b]|=1<<a;}return d;}
int rank9(U h,U f,U ell){int G[n][n];for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=i==j?5:(h&bit(i,j))?4:(f&bit(i,j))?5:(ell&bit(i,j))?1:2;
 int rk=0,inv[]={0,1,4,5,2,3,6};for(int j=0;j<n;j++){
 int k=rk;while(k<n&&!G[k][j])k++;if(k==n)continue;for(int i=j;i<n;i++)swap(G[k][i],G[rk][i]);
 for(int i=rk+1;i<n;i++)if(G[i][j]){int z=7-G[i][j]*inv[G[rk][j]]%7;for(int q=j;q<n;q++)G[i][q]=(G[i][q]+z*G[rk][q])%7;}if(++rk>=5)return 5;}return rk;}
long long countH=0,baseF=0,tests=0,ok[8]{};U exampleH=0,exampleF=0,exampleL=0;set<U>seen;
void Hprobe(U h){if(pc(h)<5||seen.count(h))return;seen.insert(h);auto d=adj(h);U fopts=0;for(int i=0;i<n;i++){for(int j=i+1;j<n;j++){int co=pc(d[i]&d[j]);if(d[i]>>j&1){if(co>1)return;}else if(!co)fopts|=bit(i,j);}}
 countH++;vector<U> F={0};for(U k=fopts;k;k&=k-1){U b=k&-k;F.push_back(b);int q=__builtin_ctzll(b);for(U t=k^b;t;t&=t-1){U a=t&-t;int p=__builtin_ctzll(a);if(ed[p][0]!=ed[q][0]&&ed[p][1]!=ed[q][0]&&ed[p][0]!=ed[q][1]&&ed[p][1]!=ed[q][1])F.push_back(a|b);}}
 for(U f:F){int low=3*pc(f)+2*pc(h)-15;if(low<0)continue;baseF++;U avail=full^h^f;auto valid=[&](U el){
 if(pc(f)==2){int p=__builtin_ctzll(f),q=__builtin_ctzll(f&(f-1));int a=ed[p][0],b=ed[p][1],c=ed[q][0],d=ed[q][1];auto r=[&](int j,int k){return (h&bit(j,k))?8:(el&bit(j,k))?11:10;};if(r(a,d)+r(b,c)!=r(a,c)+r(b,d))return;}
 // Any blue four-cycle must charge at least one diagonal radius eleven.
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(!(el&bit(i,j))){unsigned k=d[i]&d[j];if(pc(k)>=2){for(int a=0;a<n;a++)if((k>>a)&1)for(int b=0;b<a;b++)if(((k>>b)&1)&&!(el&bit(a,b)))return;}}
 tests++;int rk=rank9(h,f,el);ok[rk]++;if(rk<=4){cout<<"candidate "<<h<<" "<<f<<" "<<el<<"\n";exampleH=h;exampleF=f;exampleL=el;}};
 auto subset=[&](auto&& self,U el,U it,int need)->void{valid(el);if(need<=0)return;while(it){U b=it&-it;it^=b;self(self,el|b,it,need-1);}};subset(subset,0,avail,low);}}
// Canonical label by sorting degrees, then taking minimum code over all permutations inside each degree class.
U canon(U h,int k){auto d=adj(h);vector<vector<int>> groups(k);for(int i=0;i<k;i++)groups[pc(d[i])].push_back(i);
 int order[n]{};U best=~U(0);auto rec=[&](auto&& self,int j,int at)->void {if(j==k){U m=0;for(int i=0;i<k;i++)for(int q=i+1;q<k;q++)if(h&bit(order[i],order[q]))m|=bit(i,q);best=min(best,m);return;}auto w=groups[j];do{copy(w.begin(),w.end(),order+at);self(self,j+1,at+w.size());}while(next_permutation(w.begin(),w.end()));};rec(rec,0,0);return best;}
void generate(){set<U>D={0}; for(int i=1;i<n;i++){set<U>E;for(U h:D)for(U j=0;j<(U(1)<<i);j++){U m=h;for(int k=0;k<i;k++)if((j>>k)&1)m|=bit(i,k);auto d=adj(m);bool ok=true;for(int a=0;a<=i;a++)for(int b=0;b<a;b++)if((m&bit(a,b))&&(pc(d[a]&d[b])>1))ok=0;if(ok)E.insert(canon(m,i+1));}D.swap(E);}for(auto h:D)Hprobe(h);}
int main(){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){ii[i][j]=ii[j][i]=num;ed[num][0]=i;ed[num++][1]=j;}full=(U(1)<<num)-1;generate();cout<<"blue graphs "<<countH<<" red choices "<<baseF<<" matrices "<<tests<<" ranks ";for(int i=0;i<=7;i++)cout<<ok[i]<<' ';cout<<" example "<<exampleH<<' '<<exampleF<<' '<<exampleL<<'\n';}
