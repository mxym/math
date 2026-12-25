#include <cstdio>
#include <iostream>
#include <fstream>
#include <vector>
#include <set>
#include <map>
#include <array>
#include <string>
#include <algorithm>
#include <cassert>
using namespace std;using U=unsigned;using Z=unsigned long long;
int nbit(U a){return __builtin_popcount(a);}
int first(U a){return __builtin_ctz(a);}
int L[15][2],deg[15][4][6],A[24],hubs[24],legbit[24],rm[24][24];U elig[15],freep[24];vector<U> choices[5];int counters[20];
void init(){for(U x=0;x<16;x++)choices[nbit(x)].push_back(x);for(int i=0;i<24;i++){int b=i%8;hubs[i]=2*(b/4)+((b%4)/2);legbit[i]=4+2*(i/8)+(b%2);}}
void gen(int t,int s,int ci,U m,vector<U>&out){
 if(ci<6){
  for(U a:choices[deg[t][s][ci]]){
   U b=a<<(4*ci);bool ok=true;for(U f=b;f;f&=f-1)if((freep[first(f)]&(b|m))!= (b|m)){ok=false;break;}
   if(ok)gen(t,s,ci+1,m|b,out);
  }return;
 }
 for(int j=0;j<24;j++)if(nbit(A[j]&m)>2-int(m>>j&1))return;
 out.push_back(m);
}
bool haspart(int t,vector<U>(&g)[4],U eligible){
 // Four true outside sites partition all disjoint core sites. Sort, exact complements for last pair.
 int ord[4]={0,1,2,3};sort(ord,ord+4,[&](int i,int j){return g[i].size()<g[j].size();});
 set<U> last(g[ord[3]].begin(),g[ord[3]].end());
 for(U a:g[ord[0]])for(U b:g[ord[1]])if(!(a&b)){U need=eligible^(a|b);for(U c:g[ord[2]])if((c&need)==c&&last.count(need^c))return true;}
 return false;
}

struct Opt{array<U,4> g;vector<int> pairs;};
vector<Opt> cand[15];int id[24][24],np,rem[300],want[300];U all=0xFFFFFF;
bool physical(int t,array<U,4> const&g){
 // All four exterior sites have their true square, including the two incident true near anchor labels.
 int P[4]={0,1,2,3};do{
  bool ok=1;for(int j=0;j<4&&ok;j++){
   U mask=g[P[j]];int aa=L[t][0],bb=L[t][1],a0=2*aa+(j/2),b0=2*bb+(j%2);
   // A near endpoint in a third direction is nonadjacent; its known common source-core sites use capacity two.
   int nc[14]={};for(U b=mask;b;b&=b-1){int k=first(b);nc[hubs[k]]++;nc[legbit[k]]++;}
   for(int k=0;k<14;k++){int e=(k==a0||k==b0);
    int common=nc[k]+int((k^1)==a0||(k^1)==b0);
    // one square neighbour at the same corner bit on either label, and one at the opposite bit.
    for(int q:{j^1,j^2})common+=int(k==2*aa+q/2||k==2*bb+q%2);
    if(common>2-e){ok=0;break;}
   }
   for(int k=0;k<24&&ok;k++){
    const int e=mask>>k&1;
    int common=nbit(A[k]&mask)+int((g[P[j^1]]>>k)&1)+int((g[P[j^2]]>>k)&1)
               +int(hubs[k]==a0||hubs[k]==b0)+int(legbit[k]==a0||legbit[k]==b0);
    if(common>2-e)ok=0;
   }
  }
  if(ok)return true;
 }while(next_permutation(P,P+4));
 return false;
}
void partitions(int t,vector<U>(&g)[4]){
 auto &out=cand[t];out.clear();int ord[4]={0,1,2,3};sort(ord,ord+4,[&](int i,int j){return g[i].size()<g[j].size();});
 set<U>last(g[ord[3]].begin(),g[ord[3]].end());set<array<U,4>>seen;
 for(U a:g[ord[0]])for(U b:g[ord[1]])if(!(a&b)){U need=elig[t]^(a|b);for(U c:g[ord[2]])if((c&need)==c&&last.count(need^c)){
  array<U,4>p={a,b,c,need^c};sort(p.begin(),p.end());if(!seen.insert(p).second||!physical(t,p))continue;
  Opt o;o.g=p;for(U M:p)for(U I=M;I;I&=I-1){int i=first(I);for(U J=I&(I-1);J;J&=J-1)o.pairs.push_back(id[i][first(J)]);}
  out.push_back(o);
 }}
}
int oknum(vector<int> &ts){for(int a:ts)if(!rem[a])return 0;return 1;}
using D=vector<vector<int>>;
bool search(D const&ds, int used){
 if(used==15){for(int i=0;i<np;i++)if(rem[i])return false;return true;}
 int best=-1;D next(15);
 int lo[300]={},hi[300]={};
 for(int t=0;t<15;t++)if(!ds[t].empty()){
  int count[300]={};
  for(int k:ds[t])if(oknum(cand[t][k].pairs)){
   next[t].push_back(k);for(int e:cand[t][k].pairs)count[e]++;
  }
  if(next[t].empty())return false;
  if(best<0||next[t].size()<next[best].size())best=t;
  for(int e=0;e<np;e++){lo[e]+=count[e]==int(next[t].size());hi[e]+=count[e]>0;}
 }
 for(int e=0;e<np;e++)if(rem[e]<lo[e]||rem[e]>hi[e])return false;
 vector<int>ops=next[best];next[best].clear();
 for(int j:ops){for(int e:cand[best][j].pairs)--rem[e];if(search(next,used+1))return true;for(int e:cand[best][j].pairs)++rem[e];}return false;
}
int main(int argc,char**argv){init();string path=argv[1];ifstream spec(path+".outer"),in(path+".out");ofstream out(path+".joint");for(int i=0;i<24;i++)for(int j=i+1;j<24;j++)id[i][j]=id[j][i]=np++;for(int t=0;t<15;t++){spec>>L[t][0]>>L[t][1];int l=L[t][0],r=L[t][1];for(int s=0;s<4;s++)for(int c=0;c<6;c++)spec>>deg[t][s][c];for(int j=0;j<24;j++)if(l!=hubs[j]/2&&r!=hubs[j]/2&&l!=legbit[j]/2&&r!=legbit[j]/2)elig[t]|=1<<j;}
 int p,q,r,ix=0,saved=0;
 int order[15]={};for(int j=0;j<15;j++)order[j]=j;sort(order,order+15,[&](int i,int j){return nbit(elig[i])<nbit(elig[j]);});
 while(in>>p>>q>>r){for(int j=0;j<24;j++)in>>A[j];for(int i=0;i<24;i++){freep[i]=1<<i;for(int j=0;j<24;j++)if(j!=i){rm[i][j]=2-((A[i]>>j)&1)-nbit(A[i]&A[j])-int(hubs[i]==hubs[j])-int(legbit[i]==legbit[j]);if(rm[i][j]>0)freep[i]|=1<<j;}}
 bool ok=1;for(int ii=0;ii<15;ii++){int t=order[ii];vector<U> g[4];for(int s=0;s<4;s++){gen(t,s,0,0,g[s]);if(g[s].empty()){ok=false;break;}}if(!ok||!haspart(t,g,elig[t])){counters[t]++;ok=0;break;}}
 if(ok)counters[17]++;D ds(15);if(ok)for(int ii=0;ii<15;ii++){int t=order[ii];vector<U>g[4];for(int j=0;j<4;j++)gen(t,j,0,0,g[j]);partitions(t,g);if(cand[t].empty()){++counters[15];ok=false;break;}for(int j=0;j<int(cand[t].size());j++)ds[t].push_back(j);}
 if(ok){for(int i=0;i<24;i++)for(int j=i+1;j<24;j++)rem[id[i][j]]=rm[i][j];ok=search(ds,0);if(!ok)counters[16]++;}
 if(ok){out<<ix<<'\n';saved++;}ix++;}cout<<ix<<" -> "<<saved<<" prices";for(int j=0;j<18;j++)cout<<" "<<counters[j];cout<<endl;}
