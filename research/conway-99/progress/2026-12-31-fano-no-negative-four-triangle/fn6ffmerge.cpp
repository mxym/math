#include<bits/stdc++.h>
using namespace std;using u=uint32_t;int pc(u x){return __builtin_popcount(x);}int ix(u x){return __builtin_ctz(x);}using G=array<u,30>;struct Card{int z,id;u m,ex[6],in[6];};struct FF{int z;u m,ex[4];};using Rec=array<u,33>;
int main(){map<int,vector<Card>>by;ifstream f("fn6roles.bin",ios::binary),k("fn6roles.bin.keys",ios::binary),fi("fn6ff.roles");Card c;while(f.read((char*)&c,sizeof c))by[c.z].push_back(c);map<int,vector<FF>>obb;FF d;while(fi>>d.z>>d.m>>d.ex[0]>>d.ex[1]>>d.ex[2]>>d.ex[3])obb[d.z].push_back(d);
 ofstream o("fn6ff30.bin",ios::binary);array<u,20> zz;int z=0;long long ct[5]{};u all=(1u<<20)-1,cp=3u<<26,cn=12u<<26;
 while(k.read((char*)zz.data(),80)){set<array<u,13>>seen;for(auto&c:by[z]){array<u,13>key={c.m};copy(c.ex,c.ex+6,key.begin()+1);copy(c.in,c.in+6,key.begin()+7);if(!seen.insert(key).second)continue;
 for(auto&s:obb[z]){ct[0]++;bool ok=true;for(u mark:{s.m,all^s.m}){u a=c.m&mark&1023,b=c.m&mark&~1023u;if(pc(a)!=2||pc(b)!=2){ok=false;break;}for(u x=a;x;x&=x-1)if(b&~zz[ix(x)])ok=false;}if(!ok)continue;ct[1]++;
 G g{};copy(zz.begin(),zz.end(),g.begin());for(int i=0;i<6;i++){g[20+i]=c.ex[i]|(c.in[i]<<20);for(u p=c.ex[i];p;p&=p-1)g[ix(p)]|=1u<<(20+i);}for(int i=0;i<4;i++){g[26+i]=s.ex[i]|(i<2?cn:cp);for(u p=s.ex[i];p;p&=p-1)g[ix(p)]|=1u<<(26+i);}
 u P[3]={(c.m&1023)|(7u<<20),(s.m&1023)|cp,((all^s.m)&~1023u)|cp};u N[3]={(c.m&~1023u)|(56u<<20),(s.m&~1023u)|cn,((all^s.m)&1023)|cn};u bp=((all^c.m)&~1023u)|(7u<<20),bn=((all^c.m)&1023)|(56u<<20);
 auto valid=[&](bool fin){u W[3]{};for(int i=0;i<30;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])>2-int(g[i]>>j&1))return false;
 if(!fin)return true;
 for(int t=0;t<3;t++){u s=P[t]|N[t];for(int i=0;i<30;i++)if(!(s>>i&1)){int p=pc(g[i]&P[t]),n=pc(g[i]&N[t]);if(p!=n||p>1)return false;if(p==0)W[t]|=1u<<i;}
 for(int i=0;i<30;i++){int mx=((s|W[t])>>i&1)?0:3;if(pc(g[i]&W[t])>mx)return false;}}
 for(int t=0;t<3;t++)for(int j=0;j<t;j++){int u=pc(W[t]&(P[j]|N[j]));if(u!=pc(W[j]&(P[t]|N[t]))||u!=2*pc(W[t]&P[j])||u!=2*pc(W[j]&P[t])||u>2||2*pc(W[t]&W[j])>5*u)return false;}
 int H[4]{};for(int i=0;i<30;i++)if(!((bp|bn)>>i&1)){int h=pc(g[i]&bp);if(h>3||h!=pc(g[i]&bn))return false;H[h]++;}return H[3]<=1&&H[0]+H[3]<=9&&H[2]+3*H[3]<=18;};
 if(!valid(false))continue;ct[2]++;vector<u> options[6];for(int i=0;i<6;i++)for(u a=0;a<16;a++){u w=g[20+i]|a<<26;bool p=true;for(int t=1;t<3;t++)if(pc(w&P[t])!=pc(w&N[t])||pc(w&P[t])>1)p=false;if(p)options[i].push_back(a);}
 auto go=[&](auto&&next,int i)->void{if(i==6){ct[3]++;if(!valid(true))return;Rec rr{};rr[0]=z;rr[1]=c.m;rr[2]=s.m;copy(g.begin(),g.end(),rr.begin()+3);o.write((char*)rr.data(),132);ct[4]++;return;}for(u q:options[i]){g[20+i]|=q<<26;for(u x=q;x;x&=x-1)g[26+ix(x)]|=1u<<(20+i);if(valid(false))next(next,i+1);g[20+i]&=~(q<<26);for(u x=q;x;x&=x-1)g[26+ix(x)]&=~(1u<<(20+i));}};go(go,0);
 }}z++;}for(auto v:ct)cerr<<v<<" ";cerr<<"\n";}
