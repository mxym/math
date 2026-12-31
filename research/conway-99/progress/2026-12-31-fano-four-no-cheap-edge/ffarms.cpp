#include<bits/stdc++.h>
using namespace std;using u=uint64_t;int pc(u x){return __builtin_popcountll(x);}int ix(u x){return __builtin_ctzll(x);}vector<int>items(u s){vector<int>l;for(;s;s&=s-1)l.push_back(ix(s));return l;}
struct A{int k,z;u G[32]{},P[2]={3|(31<<4),3|(31<<14)},N[2]={12|(31<<9),12|(31<<19)},S[2],W[2];int vW=0;vector<u>cap,free,pick;int rem[24]{},old[24]{};long long cnt[4]{};ofstream *out;
bool local(){for(int i=0;i<32;i++)for(int j=0;j<i;j++)if(pc(G[i]&G[j])>2-int(G[i]>>j&1))return false;
 for(int t=0;t<2;t++){W[t]=0;for(int i=0;i<32;i++)if(!(S[t]>>i&1)&&!(G[i]&S[t]))W[t]|=1ull<<i;for(int i=0;i<32;i++)if(pc(G[i]&W[t])>(((W[t]|S[t])>>i&1)?0:3))return false;}if(2*pc(W[0]&W[1])>5*pc(W[0]&S[1]))return false;return true;}
void mates(u rest){if(!rest){if(local()){cnt[3]++;u h[34];h[0]=k;h[1]=z;copy(G,G+32,h+2);out->write((char*)h,sizeof h);}return;}int i=ix(rest);rest^=1ull<<i;for(int j:items(rest))if(j>=24&&i>=24&&pc(G[i]&G[j])<=1){G[i]|=1ull<<j;G[j]|=1ull<<i;mates(rest^(1ull<<j));G[i]^=1ull<<j;G[j]^=1ull<<i;}}
void complete(){for(int i=0;i<24;i++)if(i!=z&&rem[i]!=0)return;cnt[1]++;auto a=cap;a.insert(a.end(),pick.begin(),pick.end());assert(a.size()==8);for(int j=0;j<8;j++){G[24+j]=a[j];for(int y:items(a[j]))G[y]|=1ull<<(24+j);}u hood=G[z];assert(pc(hood)==14);u unm=0;bool ok=true;for(int y:items(hood)){int d=pc(G[y]&hood);if(d>=2)ok=false;if(!d)unm|=1ull<<y;}if(unm&((1ull<<24)-1))ok=false;
 if(ok&&local()){cnt[2]++;mates(unm);}for(int j=0;j<8;j++){for(int y:items(a[j]))G[y]^=1ull<<(24+j);G[24+j]=0;}}
void scan(int i){if(pick.size()==6){complete();return;}if(free.size()-i<6-pick.size())return;u m=free[i];for(int j:items(m&~(1ull<<z)))if(!rem[j]){scan(i+1);return;}for(int j:items(m&~(1ull<<z)))rem[j]--;pick.push_back(m);scan(i+1);pick.pop_back();for(int j:items(m&~(1ull<<z)))rem[j]++;scan(i+1);}
void run(){for(int t=0;t<2;t++)S[t]=P[t]|N[t];u neg[2]={P[0]>>z&1?N[0]:P[0],P[1]>>z&1?N[1]:P[1]};for(int j:items(neg[0]&neg[1]))cap.push_back((1ull<<z)|(1ull<<j));assert(cap.size()==2);for(int i=0;i<24;i++)if(i!=z)rem[i]=2-int(G[z]>>i&1)-pc(G[z]&G[i]);for(u a:cap)for(int j:items(a&~(1ull<<z)))rem[j]--;
 for(int x:items(neg[0]&~neg[1]))for(int y:items(neg[1]&~neg[0])){u a=(1ull<<z)|(1ull<<x)|(1ull<<y);bool ok=true;for(int i=0;i<24;i++)if(pc(a&G[i])>2-int(a>>i&1))ok=false;for(int j:items(a))for(int i:items(a))if(i<j&&pc(G[i]&G[j])>=2-int(G[i]>>j&1))ok=false;if(ok)free.push_back(a);}
 cnt[0]=free.size();if(all_of(rem,rem+24,[](int a){return a>=0;}))scan(0);}
};
int main(){ifstream in("fn6ff.boards");ofstream o("ffarm32.raw",ios::binary);int k=0,t;while(in>>t){A a;for(int i=0;i<24;i++)in>>a.G[i];for(int z=0;z<4;z++){A b=a;b.k=k;b.z=z;b.out=&o;b.run();cout<<k<<" "<<z;for(auto s:b.cnt)cout<<" "<<s;cout<<endl;}k++;}assert(k==188);}
