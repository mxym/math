/* Exact exterior-column audit for two degree-one free roots. */
#include <iostream>
#include <array>
#include <algorithm>
#include <map>
#include <set>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;using U=unsigned;using L=long long;using Tab=vector<int>;using Row=pair<int,int>;
int ix[26][26];long long countcols=0;int pins=0;const U E=255|(255u<<13),F=(1u<<12)|(1u<<25);
int wt(U t){return __builtin_popcount(t);}int b(U t,int i){return t>>i&1u;}
void ck(bool ok,const char*s){if(!ok)throw runtime_error(s);}
struct C{U s;int h,w,z;vector<Row>r;};
vector<L> get(int d){int n;cin>>n;ck(bool(cin)&&n>0&&n<=d,"price length");vector<L>y(d);
 while(n--){int i;L a;cin>>i>>a;ck(bool(cin)&&i>=0&&i<d&&a&&a<=1000000000&&a>=-1000000000&&!y[i],"price component");y[i]=a;}return y;}
L dot(vector<L>const&y,vector<Row>const&r){L v=0;for(auto [i,w]:r)v+=y[i]*w;return v;}
void tgt(vector<L>const&y,Tab const&t){L v=0;for(int i=0;i<int(t.size());i++)v+=y[i]*t[i];ck(v<0,"not strict");}
struct Board{
 array<U,26>A{};array<int,26>g{};Tab t=Tab(407);vector<C>cs;map<U,int>hm;
 Board(Tab const&B){for(int i=0;i<13;i++){A[i]=U(B[i])<<13;if(i<8){A[i]|=1u<<(i^1);A[i+13]|=1u<<(13+(i^1));}for(int j=0;j<13;j++)if(b(B[i],j))A[j+13]|=1u<<i;}
 t[0]=73;t[352]=33;t[353]=1;t[354]=6;U ban[26]={};
 for(int i=0;i<26;i++){t[1+i]=14-wt(A[i]);g[i]=3*b(E,i)+2-wt(A[i]&E);t[354]-=(abs(g[i])==2);t[355+i]=4*b(E,i)-g[i];}
 ck(t[354]>=0,"negative global budget");for(int i=0;i<26;i++){t[381+i]=4-4*g[i];for(U v=A[i];v;v&=v-1)t[381+i]-=g[__builtin_ctz(v)];
   for(int j=0;j<i;j++){int c=2-b(A[i],j)-wt(A[i]&A[j]);ck(c>=0,"negative signed codegree");t[ix[i][j]]=c;if(!c){ban[i]|=1u<<j;ban[j]|=1u<<i;}}}
 for(int h=1;h<=3;h++){vector<U>side[2];for(U k=0;k<8192;k++)if(wt(k)==h){for(int p=0;p<2;p++){U s=k<<(p*13);if((h==1&&(s&F))||(h==3&&!(s&F)))continue;
   bool ok=true;for(U u=s;u;u&=u-1)if(ban[__builtin_ctz(u)]&s)ok=false;if(ok)side[p].push_back(s);}}
 for(U x:side[0]){U ex=0;for(U u=x;u;u&=u-1)ex|=ban[__builtin_ctz(u)];
 for(U y:side[1]){if(y&ex)continue;U s=x|y;int w=wt(s&E),z=2-w,pr=z*(z-1)/2;if(pr>t[354]||w>4||(h==3&&w>3))continue;
 bool ok=true;int L0[2]={},H0[2]={},G=0;
 for(int i=0;i<26;i++){int a=b(s,i),v=2-a-wt(s&A[i]);if(v<0){ok=false;break;}if(h!=3)continue;
   G+=a*g[i];int d=t[355+i]+a,rest=t[1+i]-a;if(d<0||d>rest){ok=false;break;}
   int lo=max({0,v-(rest-d),v-(3-w)}),hi=min({v,d,5+w});if(lo>hi){ok=false;break;}L0[i/13]+=lo;H0[i/13]+=hi;}
 if(h==3){for(int p=0;p<2;p++)if(L0[p]>5+w||H0[p]<5+w)ok=false;if(4*w-4-G<-2*(3-w)||4*w-4-G>16)ok=false;}
 if(!ok)continue;C c{s,h,w,z,{{0,1}}};auto&r=c.r;if(h==1)r.emplace_back(352,1);if(h==3)r.emplace_back(353,1);if(pr)r.emplace_back(354,pr);
 for(U u=s;u;u&=u-1){int i=__builtin_ctz(u);r.emplace_back(1+i,1);if(h!=2)r.emplace_back(355+i,h==1?1:-1);
 if(z)r.emplace_back(381+i,z);for(U v=u&(u-1);v;v&=v-1)r.emplace_back(ix[i][__builtin_ctz(v)],1);}
 if(h==3)ck(hm.emplace(s,int(cs.size())).second,"duplicate high site");cs.push_back(move(c));}}}
 }
 void pin(C const&H){Tab T=t;for(auto [i,k]:H.r)T[i]-=k;T.resize(436);
 T[407]=8;T[408]=5+H.w;T[409]=4-4*H.z;
 for(int i=0;i<26;i++){T[409]-=b(H.s,i)*g[i];T[410+i]=2-b(H.s,i)-wt(H.s&A[i]);}
 auto y=get(436);tgt(y,T);
 for(auto const&v:cs){if(v.h==3)continue;int q=wt(H.s&v.s);if(q>2)continue;
 bool ok=true;for(auto [i,k]:v.r)if(i<381&&k&&T[i]==0){ok=false;break;}if(!ok)continue;
 L V=dot(y,v.r);ck(V>=0,"negative nonadjacent candidate");countcols++;if(q>1)continue;
 for(int i=0;i<26;i++)if(wt(A[i]&v.s)+b(v.s,i)+b(H.s,i)>2){ok=false;break;}if(!ok)continue;
 V+=y[407]+y[408]*(v.h==1)+y[409]*v.z;for(U u=v.s;u;u&=u-1)V+=y[410+__builtin_ctz(u)];ck(V>=0,"negative adjacent candidate");countcols++;}
 pins++;
 }
 void run(){char c;cin>>c;if(c=='P'){auto y=get(407);tgt(y,t);for(auto const&v:cs){ck(dot(y,v.r)>=0,"negative full candidate");countcols++;}return;}
 ck(c=='T',"invalid type");int n;cin>>n;ck(n==int(hm.size()),"high footprint coverage");for(int j=0;j<n;j++){U m;cin>>m;auto it=hm.find(m);ck(it!=hm.end(),"repeated or absent H");pin(cs[it->second]);hm.erase(it);}ck(hm.empty(),"unexamined H");}
};
int main(){try{int k=27;for(int i=0;i<26;i++)for(int j=i+1;j<26;j++)ix[i][j]=ix[j][i]=k++;ck(k==352,"indices");
int n;cin>>n;ck(n==855,"board count");for(int j=0;j<n;j++){Tab B(13);for(int&v:B){cin>>v;ck(bool(cin)&&v>=0&&v<8192,"input");}Board q(B);q.run();}ck(bool(cin)&&pins==41,"incomplete");cout<<"PASS 855 boards, "<<pins<<" possible exceptional sites, "<<countcols<<" signed integer column prices.\n";}catch(exception const&e){cerr<<"FAIL: "<<e.what()<<"\n";return 1;}}
