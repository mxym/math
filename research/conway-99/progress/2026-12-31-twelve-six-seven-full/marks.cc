#include <bits/stdc++.h>
using namespace std;
int bc(int v){return __builtin_popcount((unsigned)v);}
int key(int a,int b,int c,int d,int x,int y){int k=0;for(int z:{a,b,c,d,x,y}){if(abs(z)>4)abort();k=9*k+z+4;}return k;}
struct S{int m,h,j,n;};int main(){int t;cin>>t;vector<map<int,int>> want(t);for(auto &v:want){int i,n;cin>>i>>n;while(n--){int a,b,c,d,x,y,r;cin>>a>>b>>c>>d>>x>>y>>r;v[key(a,b,c,d,x,y)]=r;}}cin>>t;
while(t--){int idx,K[10],nm,nb;cin>>idx;for(int&v:K)cin>>v;cin>>nm>>nb;vector<array<int,4>> ms(nm);for(auto &u:ms)for(auto &v:u)cin>>v;vector<long>hist(want.size());for(int k=0;k<nb;k++){int l;cin>>l;array<int,6>sps={};for(int j=0;j<3*l;j++)cin>>sps[j];int n;cin>>n;vector<S>A(n);for(auto &a:A)cin>>a.m>>a.h>>a.j>>a.n;for(auto r:ms){int side=r[0]>=5,p=1<<r[0]|1<<r[2],q=1<<r[1]|1<<r[3],l=(side?992:31)^p,rr=(side?31:992)^q;
map<int,int> tally;for(int i=0;i<10;i++){int m=K[i],h=(i>=5)==side?1:2-bc(m),j=(i>=5)!=side?1:2-bc(m),co[4];for(int x=0;x<4;x++)co[x]=i==r[x]?3:-int(m>>r[x]&1);int a=h-3*(l>>i&1)+bc(m&l),b=j-3*(rr>>i&1)+bc(m&rr);tally[key(co[0],co[1],co[2],co[3],a,b)]++;}
for(auto a:A){int m=a.m,x=(side?a.j:a.h)+bc(m&l),y=(side?a.h:a.j)+bc(m&rr);auto kk=[&](int z){return -int(m>>r[z]&1);};tally[key(kk(0),kk(1),kk(2),kk(3),x,y)]+=a.n;}
for(int y=0;y<(int)want.size();y++)if(tally==want[y]){hist[y]++;cout<<"fit "<<idx<<' '<<y<<' '<<k<<' '<<r[0]<<' '<<r[1]<<' '<<r[2]<<' '<<r[3]<<' '<<l<<' '<<sps[0]<<' '<<sps[3]<<'\n';}}}
cerr<<"shape "<<idx;for(auto v:hist)cerr<<' '<<v;cerr<<endl;}}
