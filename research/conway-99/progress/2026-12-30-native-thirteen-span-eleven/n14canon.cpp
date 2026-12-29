#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <string>
#include <cassert>
#include <cstring>
using namespace std;
const int N=14;using sig=unsigned long long;using Key=array<unsigned short,N>;
struct Graph{unsigned short A[N];Key best;void rec(vector<int>P){while(true){vector<int>Q;for(int cell:P){vector<pair<sig,int>>S;for(int b=cell;b;b&=b-1){int i=__builtin_ctz(b);sig h=0;for(int p:P)h=(h<<4)+__builtin_popcount(A[i]&p);S.emplace_back(h,1<<i);}sort(S.begin(),S.end());for(int k=0;k<(int)S.size();){int e=k+1,u=S[k].second;while(e<(int)S.size()&&S[e].first==S[k].first)u|=S[e++].second;Q.push_back(u);k=e;}}if(Q.size()==P.size())break;P.swap(Q);}
 int r=-1;for(int k=0;k<(int)P.size();k++)if(__builtin_popcount(P[k])>1&&(r<0||__builtin_popcount(P[k])<__builtin_popcount(P[r])))r=k;
 if(r<0){Key T{};for(int j=0;j<N;j++){int v=__builtin_ctz(P[j]);int z=0;for(int i=0;i<N;i++)z=(z<<1)+!!(A[v]&P[i]);T[j]=z;}if(T<best)best=T;return;}
 int a=P[r],covered=0;for(int u=a;u;u&=u-1){int b=u&-u,i=__builtin_ctz(b);bool skip=false;for(int v=covered;v;v&=v-1){int w=v&-v,j=__builtin_ctz(w);if(((A[i]^A[j])&~(b|w))==0){skip=true;break;}}if(skip)continue;covered|=b;auto Q=P;Q[r]=b;Q.insert(Q.begin()+r+1,a^b);rec(Q);}}
 Key run(){best.fill(65535);rec({(1<<N)-1});return best;}void edge(int i,int j,int b){if(b){A[i]|=1<<j;A[j]|=1<<i;}}};
int main(int ac,char**av){map<Key,string> R;int lines=0;long long four=0;for(int f=1;f<ac;f++){FILE*fp=fopen(av[f],"r");assert(fp);char s[200];while(fgets(s,sizeof(s),fp)){long long g;int x,a,b,c,t,u,v,n;assert(sscanf(s,"%lld %d %d %d %d %d %d %d %d",&g,&x,&a,&b,&c,&t,&u,&v,&n)==9);Graph G{};for(int j=0;j<9;j++)for(int i=0;i<j;i++)G.edge(i,j,g>>(j*(j-1)/2+i)&1);int ar[4]={x,a,b,c};for(int j=9;j<N;j++)for(int i=0;i<min(j,10);i++)G.edge(i,j,ar[j-9]>>i&1);G.edge(10,11,t);G.edge(10,12,u);G.edge(11,12,v);auto k=G.run();R.emplace(k,s);lines++;four+=n;}fclose(fp);}
 fprintf(stderr,"canon %d -> %zu, four %lld\n",lines,R.size(),four);for(auto&v:R)printf("%s",v.second.c_str());}
