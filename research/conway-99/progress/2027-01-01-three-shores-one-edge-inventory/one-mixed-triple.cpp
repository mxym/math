#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U a){return __builtin_popcountll(a);} U bit(int a){return 1ULL<<a;}
U g[29],old[28];int mk[5],k0,par,tags[11];long long st[10];
int main(int ac,char**av){bool output=ac<2||!atoi(av[1]);while(cin>>par){for(int i=0;i<28;i++)cin>>old[i];
 for(int x=21;x<23;x++)for(int y=23;y<28;y++)for(int z=y+1;z<28;z++){
 mk[0]=x;mk[1]=43-x;mk[2]=y;mk[3]=z;mk[4]=28;U qt=bit(x)|bit(y)|bit(z),sh=qt|bit(mk[1]);st[0]++;
 if(pc(old[x]&old[y])>=2||pc(old[x]&old[z])>=2||pc(old[y]&old[z])>=2)continue;st[1]++;
 for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){
 int ce=(a==0)+(b==7)+(c==14);if(ce>1)continue;U v=qt|bit(a)|bit(b)|bit(c);
 bool ok=true;for(int i=0;i<21;i++)if(i%7){int h=pc(old[i]&sh)+((v>>i)&1);if(h!=1&&h!=2)ok=false;}if(!ok)continue;st[2]++;
 copy(old,old+28,g);g[28]=v;for(int i=0;i<28;i++)if(v>>i&1)g[i]|=bit(28);
 for(int i=0;i<29;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])+((g[i]>>j)&1)>2)ok=false;if(!ok)continue;st[3]++;
 int d[5]={3,3,2,2,4+ce};vector<int> lab;
 for(int i=0;i<5;i++)for(int j=0;j<i;j++){int u=mk[i],v=mk[j],zz=2-int(g[u]>>v&1)-pc(g[u]&g[v]);if(zz<0)ok=false;for(int k=0;k<zz;k++){lab.push_back((1<<i)|(1<<j));d[i]--;d[j]--;}}
 for(int i=0;i<5;i++){if(d[i]<0)ok=false;for(int j=0;j<d[i];j++)lab.push_back(1<<i);}if(!ok||lab.size()!=11)continue;
 bool all=true;for(int a:lab)for(int i=0;i<29;i++){U u=0;for(int j=0;j<5;j++)if(a>>j&1)u|=bit(mk[j]);if(pc(u&g[i])+((u>>i)&1)>2)all=false;}if(!all)continue;st[4]++;
 if(output){cout<<par<<' '<<x<<' '<<y<<' '<<z<<' '<<a<<' '<<b<<' '<<c;sort(lab.begin(),lab.end());for(int u:lab)cout<<' '<<u;cout<<'\n';}
 }}}
 cerr<<"END";for(auto x:st)cerr<<' '<<x;cerr<<'\n';}
