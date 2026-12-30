#include <bits/stdc++.h>
using namespace std;using A=array<int,8>;using B=array<int,16>;
unordered_map<unsigned long long,int> tab;vector<A>Ps;vector<string>strs;
unsigned long long key(A a){unsigned long long z=0;for(auto x:a)z=(z<<5)|x;return z;}
vector<A>GL;vector<B>gl;set<B>used;map<vector<int>,long long>stats;long long raw,pass,valid;
void work(int k,A &s,A &a,int idx){if(k<8){for(int j=0;j<=s[k];j++){a[k]=j;work(k+1,s,a,idx);}return;}
 for(int t=1;t<8;t++){bool less=false,gt=false;for(int j=0;j<8;j++){int x=__builtin_parity(j&t)?s[j]-a[j]:a[j];if(x!=a[j]){less=x<a[j];break;}}if(less)return;}raw++;
 B b{};for(int i=0;i<8;i++){b[i]=s[i]-a[i];b[i|8]=a[i];}b[8]++;vector<int>K;
 for(int j=1;j<16;j++)if(b[j]){int bit=j&-j;A q{};for(int x=0;x<16;x++){int y=(x&bit)?(x^j):x;int v=(y&(bit-1))|((y>>1)&~(bit-1));q[v]+=b[x];}q[0]--;auto it=tab.find(key(q));if(it==tab.end())return;K.push_back(it->second);}
 pass++;int low=*min_element(K.begin(),K.end());if(low<idx)return;
 B final=b;for(auto&p:gl){int t=0;for(;t<16;t++)if(b[p[t]]!=final[t])break;if(t<16&&b[p[t]]<final[t])for(int i=t;i<16;i++)final[i]=b[p[i]];}
 if(!used.insert(final).second)return;sort(K.begin(),K.end());K.erase(unique(K.begin(),K.end()),K.end());valid++;for(int i:final)cout<<char('a'+i);for(auto i:K)cout<<' '<<strs[i];cout<<'\n';}
int main(int ac,char**av){ifstream f(av[1]);string s0;
 for(int i=1;i<8;i++)for(int j=1;j<8;j++)for(int k=1;k<8;k++)if(i!=j&&j!=k&&i!=k&&(i^j)!=k)GL.push_back({0,i,j,i^j,k,i^k,j^k,i^j^k});
 for(int i=1;i<16;i++)for(int j=1;j<16;j++)if(i!=j)for(int k=1;k<16;k++)if(k!=i&&k!=j&&k!=(i^j))for(int l=1;l<16;l++)if(l!=i&&l!=j&&l!=(i^j)&&l!=k&&l!=(i^k)&&l!=(j^k)&&l!=(i^j^k)){B pr{};for(int t=0;t<16;t++)pr[t]=((t&1)?i:0)^((t&2)?j:0)^((t&4)?k:0)^((t&8)?l:0);gl.push_back(pr);}
 while(f>>s0){A s{};for(int j=0;j<8;j++)s[j]=s0[j]-'0';bool ok=true;for(int t=1;t<8;t++){int n=0;for(int j=0;j<8;j++)if(__builtin_parity(t&j))n+=s[j];if(n==11)ok=false;}if(!ok)continue;int ix=Ps.size();for(auto&p:GL){A a{};for(int t=0;t<8;t++)a[t]=s[p[t]];tab[key(a)]=ix;}Ps.push_back(s);strs.push_back(s0);}
 for(int i=0;i<Ps.size();i++){A a{};work(0,Ps[i],a,i);}cerr<<Ps.size()<<' '<<gl.size()<<" raw "<<raw<<" shrink "<<pass<<" GL4 "<<valid<<'\n';}

