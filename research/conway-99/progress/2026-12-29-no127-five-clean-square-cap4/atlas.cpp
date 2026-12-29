#include<bits/stdc++.h>
using namespace std;
using ll=unsigned long long;using T=array<int,36>;using G=array<int,36>;using bl=array<int,9>;
template<class F>void nextp(F f){array<int,3>x{0,1,2};do{f(x);}while(next_permutation(x.begin(),x.end()));}
int main(int ac,char**av){ vector<bl> B;bl k={};for(int a=0;a<19683;a++){int j=a;for(auto&x:k)x=j%3,j/=3;bool ok=1;for(int e=0;e<3;e++)ok&=k[3*e]+k[3*e+1]+k[3*e+2]==2&&k[e]+k[e+3]+k[e+6]==2;if(ok)B.push_back(k);}assert(B.size()==21);
 vector<G>gr;nextp([&](auto p){nextp([&](auto q){for(int sw=0;sw<2;sw++)for(int a=0;a<2;a++)for(int b=0;b<2;b++){G f;for(int i=0;i<6;i++)for(int j=0;j<6;j++){int u=3*((i/3)^a)+p[i%3],v=3*((j/3)^b)+q[j%3];f[6*i+j]=sw?6*v+u:6*u+v;}gr.push_back(f);}});});assert(gr.size()==288);
 auto block=[&](T t){int res=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++){bl b;for(int u=0;u<3;u++)for(int v=0;v<3;v++)b[3*u+v]=t[6*(3*i+u)+3*j+v];res=21*res+int(find(B.begin(),B.end(),b)-B.begin());}return res;};
 int n=21*21*21*21;vector<bool>done(n);int count=0,total=0,Ucount=0,rawcnt=0;map<int,int>dist;
 for(int key=0;key<n;key++){if(done[key])continue;T C;int tmp=key;for(int z=3;z>=0;z--){auto b=B[tmp%21];tmp/=21;for(int i=0;i<3;i++)for(int j=0;j<3;j++)C[6*(3*(z/2)+i)+3*(z%2)+j]=b[3*i+j];}vector<int>stab;
  for(int h=0;h<(int)gr.size();h++){T c;for(int j=0;j<36;j++)c[gr[h][j]]=C[j];if(c==C)stab.push_back(h);done[block(c)]=true;}count++;
  vector<ll> us;int columns[6]{},quad[4]{};ll over=0,supp=0;for(int j=0;j<36;j++)if(C[j]==2)over|=1ULL<<j;for(int j=0;j<36;j++)if(C[j])supp|=1ULL<<j;
  function<void(int,ll)>rec=[&](int i,ll u){if(i==6){for(auto&v:quad)if(v!=3)return;us.push_back(u);return;}for(int j=0;j<6;j++)for(int k=0;k<j;k++){int sj=6*i+j,sk=6*i+k;if(!C[sj]||!C[sk]||columns[j]==2||columns[k]==2)continue;ll pair=(1ULL<<sj)|(1ULL<<sk);if((over>>6*i&63)&~(pair>>6*i))continue;int q=2*(i/3)+j/3,p=2*(i/3)+k/3;columns[j]++;columns[k]++;quad[p]++;quad[q]++;if(quad[p]<=3&&quad[q]<=3)rec(i+1,u|pair);columns[j]--;columns[k]--;quad[q]--;quad[p]--;}};rec(0,0);rawcnt+=us.size();set<ll>seen;int local=0;
  for(ll u:us){if(seen.count(u))continue;local++;cout<<key<<" "<<u<<" "<<((supp^u)|over)<<"\n";for(auto h:stab){ll v=0;for(int j=0;j<36;j++)if(u>>j&1)v|=1ULL<<gr[h][j];seen.insert(v);seen.insert((supp^v)|over);}}
  assert(seen.size()==us.size());if(local)total++;Ucount+=local;dist[local]++;
 }
 cerr<<"C matrices "<<n<<"/"<<count<<" eligible "<<total<<" split-boards "<<Ucount<<" preorbit "<<rawcnt<<"\n";
}

