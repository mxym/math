
#include <array>
#include <vector>
#include <algorithm>
#include <unordered_set>
#include <unordered_map>
#include <cstdio>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <string>
#include <map>
using namespace std; using U=__uint128_t;using I=__int128_t;static const int N=15;using L=unsigned long long;
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int pop(U a){return __builtin_popcountll((L)a)+__builtin_popcountll((L)(a>>64));}
struct Hash{size_t operator()(U x)const{return (L)x^((L)(x>>64)*0x9e3779b97f4a7c15ull);}};
using Set=unordered_set<U,Hash>;int c[N];vector<int>col,word;U all=(U(1)<<105)-1;
struct Canon{int A[N]{};U best;void rec(vector<int>P){while(true){vector<int>Q;for(auto u:P){vector<pair<L,int>>S;for(int v=u;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);L z=0;for(int j:P)z=(z<<4)+pop(A[i]&j);S.emplace_back(z,b);}sort(S.begin(),S.end());for(int k=0;k<(int)S.size();){int m=k+1,t=S[k].second;while(m<(int)S.size()&&S[m].first==S[k].first)t|=S[m++].second;Q.push_back(t);k=m;}}if(Q.size()==P.size())break;P.swap(Q);}
 int r=-1;for(int i=0;i<(int)P.size();i++)if(pop(P[i])>1&&(r<0||pop(P[i])<pop(P[r])))r=i;
 if(r<0){U g=0;for(int j=0;j<N;j++)for(int i=0;i<j;i++)if(A[__builtin_ctz(P[i])]&P[j])g|=U(1)<<pos(i,j);best=min(best,g);return;}int old=P[r],used=0;for(int v=old;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);bool du=false;for(int x=used;x;x&=x-1){int t=x&-x;if(!((A[i]^A[__builtin_ctz(t)])&~(b|t))){du=true;break;}}if(du)continue;used|=b;auto Q=P;Q[r]=b;Q.insert(Q.begin()+r+1,old^b);rec(Q);}}
 U run(U g, bool uncolor=false){for(int i=0;i<N;i++)A[i]=0;for(int j=0;j<N;j++)for(int i=0;i<j;i++)if((g>>pos(i,j))&1){A[i]|=1<<j;A[j]|=1<<i;}best=all;rec(uncolor?vector<int>{(1<<N)-1}:col);return best;}}can;

struct Rel{int plus,minus;};vector<Rel> lift(U a,const vector<int>&W){
 vector<Rel> R;
 for(int w:W){int sz=pop(w);for(int s=w;s;s=(s-1)&w){int h=2*pop(s)-sz;if(h!=0 && h!=9)continue;if(h==0 && s>(w^s))continue;int z=w^s;bool ok=true;
  for(int i=0;i<N&&ok;i++)if(w>>i&1){int n=0;for(int j=0;j<N;j++)if(i!=j&&(a>>pos(i,j)&1))n+=((s>>j)&1)-((z>>j)&1);ok=n==2*(((s>>i)&1)-((z>>i)&1))+4*h/9;}
  if(ok){R.push_back({s,z});}}}return R;}
bool realcheck(U a,U scope,const vector<Rel>&R){
 int cert[N]={},open[N]={};for(int j=1;j<N;j++)for(int i=0;i<j;i++)if(a>>pos(i,j)&1){cert[i]|=1<<j;cert[j]|=1<<i;}else if(!(scope>>pos(i,j)&1)){open[i]|=1<<j;open[j]|=1<<i;}
 for(auto r:R)for(int i=0;i<N;i++){int need=4*(pop(r.plus)-pop(r.minus))/9+2*((r.plus>>i&1)-(r.minus>>i&1))-pop(r.plus&cert[i])+pop(r.minus&cert[i]);if(need>pop(open[i]&r.plus)||-need>pop(open[i]&r.minus))return false;}return true;}
struct Eq {vector<U> rows;vector<int>pivot;int rank;U free;
 Eq(U known){for(int i=0;i<N;i++)for(int t=1;t<=4;t*=2){U s=0;for(int j=0;j<N;j++)if(i!=j&&(c[j]&t))s|=U(1)<<pos(i,j);rows.push_back(s);}
 rank=0;free=all^known;for(int j=0;j<105;j++)if(free>>j&1){int i=rank;while(i<(int)rows.size()&&!(rows[i]>>j&1))i++;if(i==(int)rows.size())continue;swap(rows[i],rows[rank]);pivot.push_back(j);for(i=0;i<(int)rows.size();i++)if(i!=rank&&(rows[i]>>j&1))rows[i]^=rows[rank];rank++;}
 for(int j:pivot)free^=U(1)<<j;}
 bool ok(U g)const{for(int i=rank;i<(int)rows.size();i++)if(pop(g&rows[i])%2)return false;return true;}
 U fill(U g)const{for(int k=0;k<rank;k++)if(pop(rows[k]&g)%2)g^=U(1)<<pivot[k];return g;}};
U scope(int w){U g=0;for(int i=0;i<N;i++)if(w>>i&1)for(int j=0;j<i;j++)if(w>>j&1)g|=U(1)<<pos(i,j);return g;}

vector<L> big(int n){
 // Orbit of each unlabelled pattern under consecutive label swaps. No assumed graph symmetry.
 assert(n==10);vector<L>v{207552266244ull,3320211046400ull};unordered_set<L>S(v.begin(),v.end());L left[10]{},right[10]{},a[10][10]{};for(int k=0;k+1<n;k++)for(int i=0;i<n;i++)if(i!=k&&i!=k+1)a[k][i]=(1ull<<pos(i,k))|(1ull<<pos(i,k+1));
 for(size_t j=0;j<v.size();j++){L g=v[j];for(int k=0;k+1<n;k++){L h=g;for(int i=0;i<n;i++)if(__builtin_parityll(g&a[k][i]))h^=a[k][i];if(S.insert(h).second)v.push_back(h);}}
 fprintf(stderr,"lift%d %zu\n",n,v.size());return v;}
Set table(int w){Set T;vector<int>a;for(int i=0;i<N;i++)if(w>>i&1)a.push_back(i);int n=a.size();if(n==10){static map<int,vector<L>>Y;if(!Y.count(n))Y[n]=big(n);U b[45];for(int i=0;i<n;i++)for(int j=0;j<i;j++)b[pos(i,j)]=U(1)<<pos(a[i],a[j]);for(L g:Y[n]){U x=0;for(;g;g&=g-1)x|=b[__builtin_ctzll(g)];T.insert(x);}return T;}vector<unsigned>src;if(n==6)src={0};else src={0,6402816,31965120,33150580};do{for(auto h:src){U g=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(n==6?i/3==j/3:h>>pos(i,j)&1)g|=U(1)<<pos(a[i],a[j]);T.insert(g);}}while(next_permutation(a.begin(),a.end()));return T;}
bool psd(U g,int zero){I T[N][N];for(int i=0;i<N;i++)for(int j=0;j<N;j++)T[i][j]=(i<zero||j<zero)?0:i==j?22:(g>>pos(i,j)&1)?-5:4;I d=1;
 for(int i=0;i<N;i++){int j=i;for(int k=i;k<N;k++)if(T[k][k]<0)return false;while(j<N&&!T[j][j])j++;if(j==N){for(int k=i;k<N;k++)for(int l=i;l<N;l++)if(T[k][l])return false;return i>=12-zero;}if(i>=12)return false;if(j!=i){for(int k=0;k<N;k++)swap(T[i][k],T[j][k]);for(int k=0;k<N;k++)swap(T[k][i],T[k][j]);}I p=T[i][i];for(int k=i+1;k<N;k++)for(int l=i+1;l<N;l++){I v=T[k][l]*p-T[k][i]*T[i][l];assert(v%d==0);T[k][l]=v/d;}d=p;}return false;}
void print(U g){printf("%llu %llu\n",(L)(g>>64),(L)g);}
int main(int argc,char**argv){assert(argc==2);int l=0;for(int t=0;t<8;t++){assert(argv[1][t]>='0'&&argv[1][t]<='9');int mask=0;for(int j=0;j<argv[1][t]-'0';j++){assert(l<N);c[l]=t;mask|=1<<l++;}if(mask)col.push_back(mask);}assert(l==15);
 for(int r=1;r<8;r++){int m=0;for(int i=0;i<N;i++)if(pop(c[i]&r)&1)m|=1<<i;if(pop(m)==8||pop(m)==6||pop(m)==10)word.push_back(m);}U known=0;Set cur{0};vector<int>chosen;
 while(!word.empty()){
  auto cost=[&](int w){int ov=pop(scope(w)&known);return (pop(w)==6?34:pop(w)==8?103:pop(w)==9?190:240)-ov*10;};auto it=min_element(word.begin(),word.end(),[&](int a,int b){return cost(a)<cost(b);});int w=*it;word.erase(it);U sc=scope(w),ov=sc&known;Set tbl=table(w),next;unordered_map<U,vector<U>,Hash>parts;for(U x:tbl)parts[x&ov].push_back(x);
  known|=sc;chosen.push_back(w);Eq eq(known);long long raw=0;for(U g:cur){auto z=parts.find(g&ov);if(z==parts.end())continue;for(U y:z->second){U x=g|y;if(!eq.ok(x)||!realcheck(x,known,lift(x,chosen)))continue;raw++;next.insert(can.run(x));}}
  cur.swap(next);fprintf(stderr,"w %04x bits%d raw%lld canon%zu free%d\n",w,pop(w),raw,cur.size(),pop(eq.free));if(cur.empty())break;
 }
 Eq eq(known);unsigned long long raw=0,ok=0;int zero=argv[1][0]-48;int nulls=(1<<zero)-1,other=((1<<N)-1)^nulls;U fm=eq.free&scope(other);Set final;col.clear();if(zero)col.push_back(nulls);col.push_back(other);for(U g:cur){auto R=lift(g,chosen);assert(eq.ok(g));for(U u=fm;;u=(u-1)&fm){U x=eq.fill(g|u);assert(!(x&~scope(other)));raw++;if(realcheck(x,all,R)&&psd(x,zero)){ok++;final.insert(can.run(x,false));}if(!u)break;}}
 fprintf(stderr,"DONE raw%llu rank%llu canonical%zu\n",raw,ok,final.size());vector<U>V(final.begin(),final.end());sort(V.begin(),V.end());for(U v:V)print(v);}

