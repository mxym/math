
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
using namespace std;using L=unsigned long long;using X=__uint128_t;using I=__int128_t;static const int N=18;
struct U{
 X a;L b;constexpr U(X v=0,L w=0):a(v),b(w){} explicit operator bool()const{return a||b;} explicit operator L()const{return (L)a;}
 friend U operator|(U x,U y){return U(x.a|y.a,x.b|y.b);} friend U operator&(U x,U y){return U(x.a&y.a,x.b&y.b);} friend U operator^(U x,U y){return U(x.a^y.a,x.b^y.b);} friend U operator~(U x){return U(~x.a,~x.b);}
 friend U operator-(U x,U y){return U(x.a-y.a,x.b-y.b-(x.a<y.a));}friend U operator+(U x,U y){return U(x.a+y.a,x.b+y.b+(x.a+y.a<x.a));}
 friend bool operator==(U x,U y){return x.a==y.a&&x.b==y.b;} friend bool operator!=(U x,U y){return !(x==y);} friend bool operator<(U x,U y){return x.b!=y.b?x.b<y.b:x.a<y.a;}
 friend U operator<<(U x,int n){if(!n)return x;if(n>=128)return U(0,(L)(x.a<<(n-128)));return U(x.a<<n,(n>=64?0:x.b<<n)|(L)(x.a>>(128-n)));}
 friend U operator>>(U x,int n){if(!n)return x;if(n>=128)return U(x.b>>(n-128),0);return U((x.a>>n)|(X(x.b)<<(128-n)),n>=64?0:x.b>>n);}
 U&operator^=(U y){return *this=*this^y;} U&operator&=(U y){return *this=*this&y;} U&operator|=(U y){return *this=*this|y;}
};
int first(U z){return (L)z.a?__builtin_ctzll((L)z.a):(L)(z.a>>64)?64+__builtin_ctzll((L)(z.a>>64)):128+__builtin_ctzll(z.b);}
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int pop(U a){return __builtin_popcountll((L)a)+__builtin_popcountll((L)(a>>64))+__builtin_popcountll(a.b);}
struct Hash{size_t operator()(U x)const{return (x.b*0xff1235cb1bfe337dull)^(L)x^((L)(x>>64)*0x9e3779b97f4a7c15ull);}};
using Set=unordered_set<U,Hash>;int c[N];vector<int>col,word;U all=(U(1)<<153)-1;
struct Canon{int A[N]{};U best;void rec(vector<int>P){while(true){vector<int>Q;for(auto u:P){vector<pair<X,int>>S;for(int v=u;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);X z=0;for(int j:P)z=(z<<5)+pop(A[i]&j);S.emplace_back(z,b);}sort(S.begin(),S.end());for(int k=0;k<(int)S.size();){int m=k+1,t=S[k].second;while(m<(int)S.size()&&S[m].first==S[k].first)t|=S[m++].second;Q.push_back(t);k=m;}}if(Q.size()==P.size())break;P.swap(Q);}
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
 Eq(U known){for(int i=0;i<N;i++)for(int t=1;t<=8;t*=2){U s=0;for(int j=0;j<N;j++)if(i!=j&&(c[j]&t))s|=U(1)<<pos(i,j);rows.push_back(s);}
 rank=0;free=all^known;for(int j=0;j<153;j++)if(free>>j&1){int i=rank;while(i<(int)rows.size()&&!(rows[i]>>j&1))i++;if(i==(int)rows.size())continue;swap(rows[i],rows[rank]);pivot.push_back(j);for(i=0;i<(int)rows.size();i++)if(i!=rank&&(rows[i]>>j&1))rows[i]^=rows[rank];rank++;}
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
 for(int i=0;i<N;i++){int j=i;for(int k=i;k<N;k++)if(T[k][k]<0)return false;while(j<N&&!T[j][j])j++;if(j==N){for(int k=i;k<N;k++)for(int l=i;l<N;l++)if(T[k][l])return false;return i>=14-zero;}if(i>=14)return false;if(j!=i){for(int k=0;k<N;k++)swap(T[i][k],T[j][k]);for(int k=0;k<N;k++)swap(T[k][i],T[k][j]);}I p=T[i][i];for(int k=i+1;k<N;k++)for(int l=i+1;l<N;l++){I v=T[k][l]*p-T[k][i]*T[i][l];I div=i==0?I(9):d;assert(v%div==0);T[k][l]=v/div;}d=p;}return false;}
bool ok11(U g,const int*w){for(int t=1;t<16;t++)if(pop(w[t])==11){int all=w[t],v[N]={};for(int i=0;i<N;i++)if(all>>i&1)for(int j=0;j<N;j++)if(i!=j&&(all>>j&1)&&bool((g>>pos(i,j))&1))v[i]|=1<<j;int live=0;for(int i=0;i<N;i++){if(!v[i])continue;if(__builtin_popcount(v[i])!=2)return false;live|=1<<i;}if(__builtin_popcount(live)!=5&&__builtin_popcount(live)!=9)return false;int s=live&-live,u=0;while(s!=u){u=s;for(int i=0;i<N;i++)if(u>>i&1)s|=v[i];}if(s!=live)return false;}return true;}
void print(U g){printf("%llu %llu %llu\n",g.b,(L)(g>>64),(L)g);}

#include <set>
#include <numeric>
struct Item {U sc;int wm;vector<int>labels;string kind;};map<string,vector<U>>basis;
vector<U> orbit(string key,const vector<U>&seeds){int s=0;vector<pair<int,int>>sw;
 for(char k:key){int n=k-'0';for(int i=s;i+1<s+n;i++)sw.push_back({i,i+1});s+=n;}
 vector<U>v=seeds;Set S(seeds.begin(),seeds.end());for(int h=0;h<(int)v.size();h++){U g=v[h];for(auto [i,j]:sw){U x=g;for(int t=0;t<s;t++)if(i!=t&&j!=t&&((g>>pos(i,t)^g>>pos(j,t))&1))x^=(U(1)<<pos(i,t))|(U(1)<<pos(j,t));if(S.insert(x).second)v.push_back(x);}}return v;}
int main(int ac,char**av){assert(ac==3);FILE*f=fopen(av[2],"r");assert(f);char typ[20];L hi,lo;map<string,vector<U>>seeds;for(string s:{"155","157","244","246","335","337","355","444","066"})seeds[s]={};while(fscanf(f,"%19s%llu%llu",typ,&hi,&lo)==3)seeds[typ].push_back(U(hi)<<64|lo);fclose(f);
 int h=0;for(int c0=0;c0<16;c0++){int n=av[1][c0]-'a',m=0;for(int k=0;k<n;k++){c[h]=c0;m|=1<<h++;}if(m)col.push_back(m);}assert(h==N);int w[16]{};vector<Item>items;
 for(int s=1;s<16;s++){for(int j=0;j<N;j++)if(pop(s&c[j])&1)w[s]|=1<<j;int k=pop(w[s]);if(k==6||k==8||k==10){word.push_back(w[s]);items.push_back({scope(w[s]),w[s],{},to_string(k)});}}
 for(int s=1;s<16;s++)for(int t=s+1;t<16;t++)if((s^t)>t){
  vector<int>x{w[s]&w[t],w[s]&~w[t],w[t]&~w[s]};sort(x.begin(),x.end(),[](int a,int b){return make_pair(pop(a),a)<make_pair(pop(b),b);});
  string key;vector<int>pts;for(int q:x){key+=char('0'+pop(q));for(int j=0;j<N;j++)if(q>>j&1)pts.push_back(j);}
  if(!seeds.count(key))continue;if(seeds[key].empty()){fprintf(stderr,"impossible %s\n",key.c_str());return 0;}
  items.push_back({scope(w[s]|w[t]),0,pts,key});if(!basis.count(key))basis[key]=orbit(key,seeds[key]);}
 U kn=0;Set cur{0};
 while(!items.empty()){
  auto cost=[&](const Item&i){int size=i.wm?(pop(i.wm)==6?10:pop(i.wm)==8?1191:30744):basis[i.kind].size();int d=0;while((1<<d)<size)d++;return 10*d-9*pop(i.sc&kn)-pop(i.sc&~kn);};
  auto it=min_element(items.begin(),items.end(),[&](auto&x,auto&y){return cost(x)<cost(y);});Item f=*it;items.erase(it);U sc=f.sc,same=sc&kn;
  Set T;if(f.wm)T=table(f.wm);else{int n=f.labels.size();U mapPos[153];for(int j=0;j<n;j++)for(int i=0;i<j;i++)mapPos[pos(i,j)]=U(1)<<pos(f.labels[i],f.labels[j]);for(U z:basis[f.kind]){U x=0;while(z){int p=first(z);z&=z-1;x|=mapPos[p];}T.insert(x);}}
  unordered_map<U,vector<U>,Hash>part;for(U g:T)part[g&same].push_back(g);kn|=sc;Eq eq(kn);Set next;long long raw=0;vector<int>complete;for(int m:word)if(!(scope(m)&~kn))complete.push_back(m);
  for(U a:cur){auto it=part.find(a&same);if(it==part.end())continue;for(U b:it->second){U z=a|b;if(!eq.ok(z)||!realcheck(z,kn,lift(z,complete)))continue;raw++;next.insert(can.run(z));}}
  cur.swap(next);fprintf(stderr,"piece %s raw %lld canon %zu\n",f.kind.c_str(),raw,cur.size());if(cur.empty())break;}
 Eq eq(kn);int z=av[1][0]-'a',P=(1<<z)-1,K=((1<<N)-1)^P;U fm=eq.free&scope(K);col.clear();if(P)col.push_back(P);col.push_back(K);Set fin;long long raw=0,ok=0;
 fprintf(stderr,"PRE %zu free%d\n",cur.size(),pop(fm));if(cur.size() && pop(fm)>26){fprintf(stderr,"RETAIN expensive free\n");return 42;}for(U q:cur){auto R=lift(q,word);for(U d=fm;;d=(d-1)&fm){U g=eq.fill(q|d);assert(!(g&~scope(K)));raw++;if(ok11(g,w)&&realcheck(g,all,R)&&psd(g,z)){ok++;fin.insert(can.run(g,false));}if(!d)break;}}
 fprintf(stderr,"DONE raw%lld rank%lld canonical%zu\n",raw,ok,fin.size());vector<U>v(fin.begin(),fin.end());sort(v.begin(),v.end());for(U g:v)print(g);}
