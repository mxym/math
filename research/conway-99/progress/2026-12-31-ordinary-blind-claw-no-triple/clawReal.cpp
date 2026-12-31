#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;using V=vector<int>;int pc(U m){return __builtin_popcountll(m);}template<class T>void each(U m,T f){while(m){int i=__builtin_ctzll(m);m&=m-1;f(i);}}
U K[58];int nA[16],A[11]={28,32,1,1,1,2,128,64},P[11],I,J,pi,ni,h8[8];long long money[12];
void edge(int i,int j){K[i]^=1ull<<j;K[j]^=1ull<<i;}
#include "CFreal.inc"
bool viable(int n){for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pc(K[i]&K[j])>2-int(K[i]>>j&1))return false;return true;}
long long full=0,sur=0,valid=0;
void mt(U z){if(z){int i=__builtin_ctzll(z);U r=z^(1ull<<i);each(r,[&](int j){edge(i,j);mt(r^(1ull<<j));edge(i,j);});return;}
 if(!viable(41))return;valid++;int f=chk41();money[1-f]++;if(f==1)sur++;
}
void solve(){full=sur=valid=0;memset(money,0,sizeof money);fill(K,K+58,0);for(int i=0;i<16;i++)K[i]=nA[i];for(int i=0;i<8;i++)each(h8[i],[&](int s){edge(16+i,s);});
 for(int b=0;b<11;b++){for(int c=0;c<b;c++)if(A[b]>>c&1)edge(24+b,24+c);each(P[b],[&](int x){edge(24+b,16+x);});}edge(pi,35);edge(ni,35);each(I,[&](int x){edge(16+x,35);});each(J,[&](int b){edge(24+b,35);});
 V q[3];for(int s=0;s<35;s++){int v=2-int(K[35]>>s&1)-pc(K[35]&K[s]);assert(v>=0);if(s>=16&&s<24){assert(!v);continue;}for(int k=0;k<v;k++)q[s<8?0:s<16?1:2].push_back(s);}
 for(auto v:q)assert(v.size()==5);
 for(int k=0;k<5;k++){edge(35,36+k);edge(36+k,q[0][k]);}
 do{for(int k=0;k<5;k++)edge(36+k,q[1][k]);do{
 bool can=1;for(int k=1;k<5;k++)if(q[0][k-1]==q[0][k]&&make_pair(q[1][k-1],q[2][k-1])>make_pair(q[1][k],q[2][k]))can=0;if(!can)continue;
 for(int k=0;k<5;k++)edge(36+k,q[2][k]);full++;
 if(viable(41)){bool ok=1;U z=0;each(K[35],[&](int x){int r=pc(K[35]&K[x]);if(r>1||(!r&&x<36))ok=0;if(!r)z|=1ull<<x;});if(ok&&pc(z)%2==0)mt(z);}
 for(int k=0;k<5;k++)edge(36+k,q[2][k]);}while(next_permutation(q[2].begin(),q[2].end()));for(int k=0;k<5;k++)edge(36+k,q[1][k]);
 }while(next_permutation(q[1].begin(),q[1].end()));}
int main(int ac,char**av){int lo=ac>1?atoi(av[1]):0,hi=ac>2?atoi(av[2]):1000000; vector<array<int,11>>p;array<int,11> row;ifstream r("blindh8.can");while(r>>row[0]){for(int i=1;i<11;i++)r>>row[i];p.push_back(row);}ifstream d("blinddecks.dat");for(int &x:nA)d>>x;
 int i=0,j;while(cin>>j>>I>>J>>pi>>ni){for(auto&x:h8)cin>>x;int k=i++;if(k<lo||k>=hi)continue;copy(p[j].begin(),p[j].end(),P);solve();cout<<k<<" "<<j<<" "<<full<<" "<<valid<<" "<<sur;for(auto x:money)cout<<" "<<x;cout<<endl;}}
