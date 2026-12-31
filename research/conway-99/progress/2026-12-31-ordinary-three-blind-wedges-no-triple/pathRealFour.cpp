#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;using V=vector<int>;int pc(U m){return __builtin_popcountll(m);}template<class T>void each(U m,T f){while(m){int i=__builtin_ctzll(m);m&=m-1;f(i);}}
U K[58];int nA[16],A[11]={10,17,96,1,2,4,4},P[11],I,J,x1,pi,ni,h8[8];long long money[12];
void edge(int i,int j){K[i]^=1ull<<j;K[j]^=1ull<<i;}
#include "CFreal.inc"
bool viable(int n){for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pc(K[i]&K[j])>2-int(K[i]>>j&1))return false;return true;}
long long full=0,sur=0,valid=0;
void mt(U z){if(z){int i=__builtin_ctzll(z);U r=z^(1ull<<i);each(r,[&](int j){edge(i,j);mt(r^(1ull<<j));edge(i,j);});return;}
 if(!viable(41))return;valid++;int f=chk41();money[1-f]++;if(f==1)sur++;
}
void solve(){full=sur=valid=0;memset(money,0,sizeof money);fill(K,K+58,0);for(int i=0;i<16;i++)K[i]=nA[i];for(int i=0;i<8;i++)each(h8[i],[&](int s){edge(16+i,s);});
 for(int b=0;b<11;b++){for(int c=0;c<b;c++)if(A[b]>>c&1)edge(24+b,24+c);each(P[b],[&](int x){edge(24+b,16+x);});}edge(pi,35);edge(ni,35);each(I,[&](int x){edge(16+x,35);});each(J,[&](int b){edge(24+b,35);});
 V q[3];for(int s=0;s<35;s++){int v=2-int(K[35]>>s&1)-pc(K[35]&K[s]);assert(v>=0);if(s>=16&&s<24){assert(v==(s==16+x1));continue;}for(int k=0;k<v;k++)q[s<8?0:s<16?1:2].push_back(s);}
 assert(q[0].size()==5&&q[1].size()==5&&q[2].size()==6);
 for(int k=0;k<5;k++)edge(35,36+k);
 edge(36,16+x1); // unique d=1 tip is site 36
 auto pp=q[0],nn=q[1],bb=q[2];vector<int> bp;
 // Group the two blind pins of site 36 as an unordered, distinct pair.
 for(int k=0;k<6;k++)for(int j=k+1;j<6;j++){int b0=bb[k],b1=bb[j];if(b0==b1||(k&&bb[k]==bb[k-1])||(j>k+1&&bb[j]==bb[j-1]))continue;
 V rest;for(int u=0;u<6;u++)if(u!=k&&u!=j)rest.push_back(bb[u]);edge(36,b0);edge(36,b1);
 for(int i=0;i<5;i++){if(i&&pp[i]==pp[i-1])continue;V pr;for(int u=0;u<5;u++)if(u!=i)pr.push_back(pp[u]);edge(36,pp[i]);for(int u=0;u<4;u++)edge(37+u,pr[u]);
 for(int j=0;j<5;j++){if(j&&nn[j]==nn[j-1])continue;V nr;for(int u=0;u<5;u++)if(u!=j)nr.push_back(nn[u]);edge(36,nn[j]);
 if(viable(41))do{for(int u=0;u<4;u++)edge(37+u,nr[u]);do{
 bool can=1;for(int u=1;u<4;u++)if(pr[u-1]==pr[u]&&make_pair(nr[u-1],rest[u-1])>make_pair(nr[u],rest[u]))can=0;if(!can)continue;
 for(int u=0;u<4;u++)edge(37+u,rest[u]);full++;if(viable(41)){bool ok=1;U z=0;each(K[35],[&](int x){int r=pc(K[35]&K[x]);if(r>1||(!r&&x<36))ok=0;if(!r)z|=1ull<<x;});if(ok&&pc(z)%2==0)mt(z);}
 for(int u=0;u<4;u++)edge(37+u,rest[u]);}while(next_permutation(rest.begin(),rest.end()));for(int u=0;u<4;u++)edge(37+u,nr[u]);}while(next_permutation(nr.begin(),nr.end()));edge(36,nn[j]);}
 edge(36,pp[i]);for(int u=0;u<4;u++)edge(37+u,pr[u]);}
 edge(36,b0);edge(36,b1);}
}
int main(int ac,char**av){int lo=ac>1?atoi(av[1]):0,hi=ac>2?atoi(av[2]):1000000; vector<array<int,11>>p;array<int,11> row;ifstream r("blindp7.can");while(r>>row[0]){for(int i=1;i<11;i++)r>>row[i];p.push_back(row);}ifstream d("blinddecks.dat");for(int &x:nA)d>>x;
 int i=0,j;while(cin>>j>>I>>J>>x1>>pi>>ni){for(auto&x:h8)cin>>x;int k=i++;if(k<lo||k>=hi)continue;copy(p[j].begin(),p[j].end(),P);solve();cout<<k<<" "<<j<<" "<<full<<" "<<valid<<" "<<sur;for(auto x:money)cout<<" "<<x;cout<<endl;}}
