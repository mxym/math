#include <cstdio>
#include <cassert>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <unordered_map>
#include <unordered_set>
#include <array>
using namespace std;using U=__uint128_t;using L=unsigned long long;
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int pop(unsigned a){return __builtin_popcount(a);}
void print(U g){printf("%llu %llu\n",(L)(g>>64),(L)g);}
struct Rel{int plus,minus;};
vector<Rel> relations(U g){vector<Rel>R;
 for(int w:{0x3c03,0xc303,0xff00})for(int t=w;t;t=(t-1)&w){
 if(pop(t)!=pop(w^t) || t>(w^t))continue;int cost=0;
 for(int i=0;i<16;i++)if(w>>i&1)for(int j=0;j<16;j++)if(w>>j&1){
 int a=t>>i&1?1:-1,b=t>>j&1?1:-1,h=i==j?22:(g>>pos(i,j)&1)?-5:4;cost+=a*b*h;}
 if(cost==0)R.push_back({t,w^t});}return R;}
int modrank(U g){int a[16][16],r=0;for(int i=0;i<16;i++)for(int j=0;j<16;j++)a[i][j]=i==j?22:(g>>pos(i,j)&1)?96:4;
 for(int j=0;j<16;j++){int p=r;while(p<16&&!a[p][j])p++;if(p==16)continue;for(int l=0;l<16;l++)swap(a[r][l],a[p][l]);for(int k=r+1;k<16;k++){int q=a[k][j];for(int l=j;l<16;l++)a[k][l]=(a[k][l]*a[r][j]-q*a[r][l]+10100)%101;}r++;}return r;}
#include <chrono>
#include <tuple>
using E=unsigned long long;int ext[10]={0,1,8,9,10,11,12,13,14,15};
int w4[4][5]={{0,4,5,8,9},{1,6,7,8,9},{0,2,3,6,7},{1,2,3,4,5}};
int ce[1<<15];vector<array<int,6>> perms[1<<15];
int subg(U g,const int *y,int n){int b=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)b|=int(g>>pos(y[i],y[j])&1)<<pos(i,j);return b;}
struct Chart{U g;int sh[4];};vector<Chart> charts;
map<pair<int,int>,unordered_set<E>> atlas;set<int> need;unordered_set<int> ckeys;
void insert11(E g){int v5[5],v6[6];for(int p=0;p<2048;p++)if(pop(p)==5){
 int a=0,b=0;for(int j=0;j<11;j++)if(p>>j&1)v5[a++]=j;else v6[b++]=j;
 int k=subg(g,v6,6);if(ce[k]<0){array<int,6>pp={0,1,2,3,4,5};int best=32768;do{int h=subg(k,pp.data(),6);if(h<best){best=h;perms[k].clear();}if(h==best)perms[k].push_back(pp);}while(next_permutation(pp.begin(),pp.end()));ce[k]=best;}
 int center=ce[k];ckeys.insert(center);do{int t=subg(g,v5,5);if(!need.count(t))continue;auto&bank=atlas[{t,center}];for(const auto& pp:perms[k]){E R=0;for(int j=0;j<5;j++)for(int a=0;a<6;a++)R|=((g>>pos(v5[j],v6[pp[a]]))&1)<<(6*j+a);bank.insert(R);}}while(next_permutation(v5,v5+5));
 }}
struct Rows{vector<int>w;vector<E>list;unordered_multimap<E,E>ix;E shared;};Rows rr[4];U bas;int inner;bool valid[1024];long long leaves=0,slot=0,safe=0;
E scatter(E r,int h){E g=0;for(int j=0;j<5;j++)g|=((r>>(6*j))&63)<<(6*w4[h][j]);return g;}
bool pare(E x,E masked){for(int i=0;i<6;i++){int bk=0,know=0;for(int j=0;j<10;j++)if((masked>>(6*j+i))&1){know|=1<<j;if(x>>(6*j+i)&1)bk|=1<<j;}
 bool ok=false;for(int z=bk;;){if(valid[z]){ok=true;break;}int d=(~know)&1023;int t=(z&d);if(t==d)break;z=bk|((t-d)&d);}if(!ok)return false;}return true;}
void rec(int i,E x,E mask){if(i==4){leaves++;U g=bas;for(int j=0;j<10;j++)for(int h=0;h<6;h++)if(x>>(6*j+h)&1)g|=U(1)<<pos(h+2,ext[j]);print(g);assert(modrank(g)>=14);safe++;return;}
 auto& Q=rr[i];auto bounds=Q.ix.equal_range(x&Q.shared);E m=mask;for(int h:Q.w)m|=E(63)<<(6*h);
 for(auto it=bounds.first;it!=bounds.second;++it){E z=x|it->second;if(!pare(z,m))continue;rec(i+1,z,m);}
}
int main(int ac,char**av){assert(ac==3);fill(ce,ce+32768,-1);L a,b;FILE* f=fopen(av[1],"r");assert(f);
 while(fscanf(f,"%llu%llu",&a,&b)==2){Chart C;C.g=(U(a)<<64)|b;for(int j=0;j<4;j++){int v[5];for(int i=0;i<5;i++)v[i]=ext[w4[j][i]];C.sh[j]=subg(C.g,v,5);need.insert(C.sh[j]);}charts.push_back(C);}fclose(f);
 f=fopen(av[2],"r");assert(f);while(fscanf(f,"%llu",&a)==1)insert11(a);fclose(f);int z=0;
 for(auto&C:charts){int k=z++;bas=C.g;auto rel=relations(bas);
 for(int i=0;i<1024;i++){int mask=0;for(int j=0;j<10;j++)if(i>>j&1)mask|=1<<ext[j];
 valid[i]=true;for(auto R:rel)if(pop(mask&R.plus)-pop(mask&R.minus)!=4*(pop(R.plus)-pop(R.minus))/9)valid[i]=false;
 for(int w: {0x3c03,0xc303,0xff00})if(pop(mask&w)&1)valid[i]=false;}
 long long before=leaves;int cnt=0;for(int ri:ckeys){int order[4]={0,1,2,3};sort(order,order+4,[&](int a,int b){return (make_pair(atlas[{C.sh[a],ri}].size(),a)<make_pair(atlas[{C.sh[b],ri}].size(),b));});
 if(atlas[{C.sh[order[0]],ri}].empty())continue;
 bas=C.g;for(int j=0;j<6;j++)for(int h=0;h<j;h++)if(ri>>pos(j,h)&1)bas|=U(1)<<pos(h+2,j+2);
 cnt++;E mask=0;for(int i=0;i<4;i++){auto& Q=rr[i];Q.w.clear();Q.ix.clear();int h=order[i];E m=0;for(int j:w4[h]){Q.w.push_back(j);m|=E(63)<<(6*j);}Q.shared=mask&m;for(E s:atlas[{C.sh[h],ri}]){E p=scatter(s,h);if(pare(p,m))Q.ix.emplace(p&Q.shared,p);}mask|=m;}
 rec(0,0,0);}
 fprintf(stderr,"chart %d common %d exact joins %lld total %lld ranked %lld uniq %zu\n",k,cnt,leaves-before,leaves,safe,size_t(0));}
 
}
