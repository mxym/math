#include <unordered_map>
#include <array>
#include <functional>
#include <cstring>
#include <map>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;using U=unsigned long long;using U128=__uint128_t;
int P[48][2],m[72],D,ans=0;U baseg[48],edge[48];U128 force[48][48][2],current[48][2],own[48][2],vtx[2][48];int best;
int pop(U a){return __builtin_popcountll(a);}int p128(U128 a){return pop(U(a))+pop(U(a>>64));}int bit(U a){return __builtin_ctzll(a);}
bool mk(int i,int j){
 for(int s=0;s<2;++s)for(int t=0;t<2;++t){int pair=P[i][s]&P[j][t];if(pop(pair)!=2)continue;U128 cap=0;
  for(int x=0;x<72;++x)if((pair&m[x])==pair)cap|=U128(1)<<x;
  force[i][j][!s]|=cap;force[j][i][!t]|=cap;
 }
 for(int k=0;k<2;++k)if((force[i][j][k]&own[i][k])||(force[j][i][k]&own[j][k]))return false;
 return !(force[i][j][0]&force[i][j][1])&&!(force[j][i][0]&force[j][i][1]);
}
using V=vector<int>;
struct pat {int a[10];};vector<pat> patts[48]; int graph[16],nw=74;int pp[2][16];
using M2=pair<U128,U128>;
vector<M2> solutions[48];
vector<pair<U,U128>> sets(int i,int s,const V& cells){
 int root[16],W=P[i][0]|P[i][1];for(int x=0;x<16;++x)root[x]=pop(graph[x]&P[i][s]);
 vector<pair<U,U128>> out;
 auto dfs=[&](auto&& self,int t,int lx,U128 sel)->void{
  if(t==5){U key=0;for(int a=0;a<16;++a){int cv=root[a]; if(W>>a&1){int want=P[i][s]>>a&1?0:4;if(cv!=want)return;}else if(cv>2)return;
   if(s==0)cv+=4*((P[i][0]>>a&1)-(P[i][1]>>a&1));key|=U(cv)<<(4*a);}
   out.push_back({key,sel});return;}
  int start=(t&&cells[t]==cells[t-1])?lx+1:0;
  for(int z=start;z<73;++z){int wk=(z==72?0:m[z]);if((W&wk)!=cells[t])continue;for(int a=wk;a;a&=a-1)++root[bit(a)];self(self,t+1,z,sel|U128(z!=72)<<z);for(int a=wk;a;a&=a-1)--root[bit(a)];}
 };
 dfs(dfs,0,-1,0);return out;
}
void solutionsFor(int i){
 map<V, vector<pair<U,U128>>> cache[2];auto& out=solutions[i];out.clear();
 for(const pat& t:patts[i]){V A(t.a,t.a+5),B(t.a+5,t.a+10);if(!cache[0].count(A))cache[0][A]=sets(i,0,A);if(!cache[1].count(B))cache[1][B]=sets(i,1,B);
  auto& pa=cache[0][A];auto& nb=cache[1][B];unordered_multimap<U,U128> neg(nb.begin(),nb.end());for(auto [key,x]:pa){auto [a,b]=neg.equal_range(key);for(;a!=b;++a)if(!(x&a->second))out.emplace_back(x,a->second);}
 }sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());
}
bool covered(int i,U128 a,U128 b){for(auto [x,y]:solutions[i])if(!(a&~x)&&!(b&~y))return true;return false;}
bool live(int i,U sel,U128 (&save)[48][2]){
 U128 A=0,B=0;
 while(sel){int j=bit(sel);sel&=sel-1;for(int t=0;t<2;++t)save[j][t]=current[j][t];
  if(!covered(j,current[j][0]|force[j][i][0],current[j][1]|force[j][i][1]))return false;
  A|=force[i][j][0];B|=force[i][j][1];}
 return covered(i,A,B);
}
void walk(U sel,U rem,int n){
 best=max(n,best);int order[48],col[48],l=0,cc=0;U left=rem;
 while(left){++cc;for(U cur=left;cur;){int j=bit(cur);U v=U(1)<<j;cur&=~v;left&=~v;order[l]=j;col[l++]=cc;cur&=~edge[j];}}
 for(int t=l-1;t>=0;--t){if(n+col[t]<=best)return;int i=order[t];U v=U(1)<<i;U128 save[48][2];
 if(live(i,sel,save)){current[i][0]=current[i][1]=0;for(U q=sel;q;){int j=bit(q);q&=q-1;for(int k=0;k<2;++k){current[j][k]|=force[j][i][k];current[i][k]|=force[i][j][k];}}
 walk(sel|v,rem&edge[i],n+1);for(U q=sel;q;){int j=bit(q);q&=q-1;for(int k=0;k<2;++k)current[j][k]=save[j][k];}}
 rem&=~v;}
}
int main(){
 FILE*f=fopen("singleinput.txt","r");for(int& z:graph)fscanf(f,"%d",&z);for(int i=0;i<48;++i){int p,n,l;fscanf(f,"%d%d%d",&p,&n,&l);auto& v=patts[i];v.resize(l);for(auto&t:v)for(int&a:t.a)fscanf(f,"%d",&a);}fclose(f);
 for(auto&v:P)for(int&z:v)scanf("%d",&z);for(U &x:baseg)scanf("%llu",&x);scanf("%d",&D);int bins[50]={};
 for(int d=0;d<D;++d){for(int &z:m)scanf("%d",&z);U good=0;for(int i=0;i<48;++i){edge[i]=0;own[i][0]=own[i][1]=0;for(int j=0;j<48;++j)force[i][j][0]=force[i][j][1]=0;for(int x=0;x<72;++x)for(int t=0;t<2;++t)if(m[x]&P[i][t])own[i][t]|=U128(1)<<x;solutionsFor(i);if(solutions[i].size())good|=U(1)<<i;}
 for(int i=0;i<48;++i)for(int j=i+1;j<48;++j)if((baseg[i]>>j&1)&&mk(i,j)&&covered(i,force[i][j][0],force[i][j][1])&&covered(j,force[j][i][0],force[j][i][1])){edge[i]|=U(1)<<j;edge[j]|=U(1)<<i;}
 best=0;walk(0,good,0);++bins[best];printf("deck %d singles %d upper %d\n",d,pop(good),best);fflush(stdout);}
 for(int k=0;k<50;++k)if(bins[k])printf("HIST %d %d\n",k,bins[k]);
 if(D!=243||bins[4]!=1||bins[6]!=3||bins[7]!=6||bins[8]!=121||bins[9]!=112)return 2;
 puts("PASS: all 243 exterior inventories; maximum possible family size at most 9.");
}
