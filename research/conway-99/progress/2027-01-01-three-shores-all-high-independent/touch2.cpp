#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U x){return __builtin_popcountll(x);}int at(U x){return __builtin_ctzll(x);}U bit(int i){return 1ULL<<i;}
const U DM=127ULL<<21,BB=2047ULL<<28,cm=1|(1<<7)|(1<<14);U g[39];int h[7],ban[11];vector<int>ll;
int rem(int i,int j){return (i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);}
bool oldrow(U r){for(int i=0;i<28;i++)if(pc(g[i]&r)+int(r>>i&1)>2)return false;for(U p=r;p;p&=p-1)for(U q=p&(p-1);q;q&=q-1)if(rem(at(p),at(q))<1)return false;return true;}
vector<U> sets(int m){vector<U>a;
 for(int x=0;x<5;x++)for(int y=7;y<12;y++)for(int z=14;z<19;z++){U r=bit(x)|bit(y)|bit(z)|(U(m)<<21);if(pc(r&cm)>1||!oldrow(r))continue;a.push_back(r);}return a;}
long long total[6]={};void calc(int id,int j){
 if(ll.size()!=2)return;int m=ll[0],n=ll[1];if(pc(m)!=2||pc(n)!=2||pc(m&15)!=1||pc(n&15)!=1||m&n||((m|n)&3)==3||((m|n)&12)==12)return;
 int z=21+at(U(112&~(m|n)));U D=DM^bit(z);auto a=sets(m),b=sets(n);bool p=false,q=false,yes=false;long long ct=0;
 for(U r:a)for(U s:b){if(r&s)continue;bool ok=true;for(int i=0;i<28;i++){
 int y=(i<21)?int(i%7==0)-1:1;
 int H=3*int(D>>i&1)-2*y-pc(D&g[i])-int(r>>i&1)-int(s>>i&1);if(H!=(i==z?-2:(g[z]>>i&1)?0:clamp(H,-1,0))){ok=false;break;}}
 if(!ok)continue;p=true;
 vector<int>g1(11);for(int i=28;i<39;i++){int k=pc(D&g[i]),lo=2-k,hi=(g[z]>>i&1?2:3)-k;int k0=pc(DM&g[i]); // low cap only
 for(int t=max(0,lo);t<=min(2,hi);t++)if(t<2||k0<=1)g1[i-28]|=1<<t;}
 int nr=3+pc(r&cm),ns=3+pc(s&cm);
 for(int x=0;x<2048;x++)if(pc(x)==nr){U v=r|U(x)<<28;if(!oldrow(v))continue;
  int must=0,maybe=0;bool good=true;for(int i=0;i<11;i++){int a0=x>>i&1;bool no=g1[i]>>a0&1,yi=g1[i]>>(a0+1)&1;if(!no&&!yi){good=false;break;}if(yi){if(no)maybe|=1<<i;else must|=1<<i;}}if(!good)continue;
  for(int y0=maybe;;y0=(y0-1)&maybe){int y=must|y0;if(pc(y)==ns&&pc(x&y)==1&&oldrow(s|U(y)<<28)){
    U w=s|U(y)<<28;bool ok=true;for(int i=0;i<28;i++){
    // For t and any old station, u is an additional common neighbor when it sees that station.
    if(pc(g[i]&v)+int(v>>i&1)+int(w>>i&1)>2||pc(g[i]&w)+int(v>>i&1)+int(w>>i&1)>2){ok=false;break;}}
    if(ok){q=true;ct++;yes=true;goto found;}}
    if(!y0)break;}}
 }found:total[0]++;total[1]+=p;total[2]+=q;total[3]+=ct;if(yes)cout<<id<<' '<<j<<'\n';
}
int main(){string l;while(getline(cin,l)){istringstream s(l);int id,j,t;s>>id>>j;for(int &i:h)s>>i;for(auto&x:g)s>>x;for(int&i:ban)s>>i;s>>t;ll.resize(t);for(auto&m:ll)s>>m;calc(id,j);}cerr<<"END";for(auto t:total)cerr<<" "<<t;cerr<<"\n";}

