/* Exact exterior-column audit for the high exceptional station with no degree-one free root. */
#include <iostream>
#include <array>
#include <algorithm>
#include <map>
#include <set>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;using U=unsigned;using L=long long;using Tab=vector<int>;using Row=pair<int,int>;
int ix[26][26];long long countcols=0;int pins=0; long long outerpins=0;const U E=255|(255u<<13),F=(1u<<12)|(1u<<25);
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
 t[0]=73;t[352]=33;t[353]=1;t[354]=8;U ban[26]={};
 for(int i=0;i<26;i++){t[1+i]=14-wt(A[i]);g[i]=3*b(E,i)+2-wt(A[i]&E);t[354]-=(abs(g[i])==2);t[355+i]=4*b(E,i)-g[i];}
 ck(t[354]>=0,"negative global budget");for(int i=0;i<26;i++){t[381+i]=4-4*g[i];for(U v=A[i];v;v&=v-1)t[381+i]-=g[__builtin_ctz(v)];
   for(int j=0;j<i;j++){int c=2-b(A[i],j)-wt(A[i]&A[j]);ck(c>=0,"negative signed codegree");t[ix[i][j]]=c;if(!c){ban[i]|=1u<<j;ban[j]|=1u<<i;}}}
 U light=0;for(int i:{12,25})if(g[i]==1)light|=1u<<i;ck(wt(light)==0,"no light roots");
 for(int h=1;h<=3;h++){vector<U>side[2];for(U k=0;k<8192;k++)if(wt(k)==h){for(int p=0;p<2;p++){U s=k<<(p*13);if((h==1&&(s&light))||(h==3&&((light&(8191u<<(13*p)))&~s)))continue;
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
 struct Out{U k;int h,w,z;vector<Row>r;};
 static bool non(int j){return j<381||j==407||j==408||j>=410;}
 void secondary(Out const&u,vector<Out>const&cs2,vector<bool>const&gone,Tab const&T,array<U,27>const&AH,array<int,27>const&GH){
    Tab Q=T;for(auto [i,v]:u.r)Q[i]-=v;
    Q.resize(466);Q[436]=14-wt(u.k);Q[437]=2+u.h+u.w+b(u.k,26);Q[438]=4-4*u.z;
    for(int t=0;t<27;t++){Q[438]-=b(u.k,t)*GH[t];Q[439+t]=2-b(u.k,t)-wt(AH[t]&u.k);}
    bool bad=false;for(int t=0;t<466;t++)if((t<436?non(t):t!=438)&&Q[t]<0)bad=true;
    char c;cin>>c;if(c=='N'){ck(bad,"incorrect negative residual");return;}ck(c=='P'&&!bad,"bad pin type");
    auto y=get(466);tgt(y,Q);
    for(int j=0;j<int(cs2.size());j++)if(!gone[j]){
        auto const&v=cs2[j];bool ok=true;for(auto [i,a]:v.r)if(non(i)&&a&&Q[i]==0){ok=false;break;}if(!ok)continue;
        int p=wt(u.k&v.k);if(p>2)continue;
        for(int i=0;i<27;i++)if(wt(AH[i]&v.k)+b(v.k,i)>2){ok=false;break;}if(!ok)continue;
        L V=dot(y,v.r);ck(V>=0,"bad second nonadjacent column");countcols++;if(p>1)continue;
        for(int i=0;i<27;i++)if(wt(AH[i]&v.k)+b(v.k,i)+b(u.k,i)>2){ok=false;break;}if(!ok)continue;
        V+=y[436]+y[437]*(v.h==1)+y[438]*v.z;
        for(U t=v.k;t;t&=t-1)V+=y[439+__builtin_ctz(t)];ck(V>=0,"bad second adjacent column");countcols++;
    }
    outerpins++;
 }
 void pin(C const&H){Tab T=t;for(auto [i,k]:H.r)T[i]-=k;T.resize(436);
 T[407]=8;T[408]=5+H.w;T[409]=4-4*H.z;
 for(int i=0;i<26;i++){T[409]-=b(H.s,i)*g[i];T[410+i]=2-b(H.s,i)-wt(H.s&A[i]);}
 vector<Out>vv;map<U,int>find;array<U,27>AH{};array<int,27>GH{};
 for(int i=0;i<26;i++){AH[i]=A[i]|(U(b(H.s,i))<<26);GH[i]=g[i];}AH[26]=H.s;GH[26]=H.z;
 auto add=[&](C const&v,bool adj){
    U k=v.s|(U(adj)<<26);vector<Row> rr=v.r;
    if(adj){rr.emplace_back(407,1);if(v.h==1)rr.emplace_back(408,1);if(v.z)rr.emplace_back(409,v.z);for(U u=v.s;u;u&=u-1)rr.emplace_back(410+__builtin_ctz(u),1);}
    ck(find.emplace(k,int(vv.size())).second,"repeated outer vertex type");vv.push_back({k,v.h,v.w,v.z,move(rr)});
 };
 for(auto const&v:cs){if(v.h==3)continue;int q=wt(H.s&v.s);if(q>2)continue;
 bool ok=true;for(auto [i,k]:v.r)if(i<381&&k&&T[i]==0){ok=false;break;}if(!ok)continue;
 add(v,false);if(q>1)continue;
 for(int i=0;i<26;i++)if(wt(A[i]&v.s)+b(v.s,i)+b(H.s,i)>2){ok=false;break;}if(!ok)continue;
 add(v,true);}
 vector<bool>gone(vv.size());char c;cin>>c;if(c=='T'){
   int groups;cin>>groups;ck(groups>0&&groups<=100,"invalid rounds");while(groups--){
      int m;cin>>m;ck(m>0&&m<=2000,"invalid group");set<int>pending;
      while(m--){U mask;int near;cin>>mask>>near;ck(mask<(1u<<26)&&(near==0||near==1),"invalid key");auto p=find.find(mask|(U(near)<<26));ck(p!=find.end()&&!gone[p->second]&&pending.insert(p->second).second,"bad pinned vertex");secondary(vv[p->second],vv,gone,T,AH,GH);}
      for(int j:pending)gone[j]=true;
   }
 }else ck(c=='P',"bad root leaf");
 auto y=get(436);tgt(y,T);for(int j=0;j<int(vv.size());j++)if(!gone[j]){ck(dot(y,vv[j].r)>=0,"negative H column");countcols++;}
 pins++;
 }
 void run(){char c;cin>>c;if(c=='P'){auto y=get(407);tgt(y,t);for(auto const&v:cs){ck(dot(y,v.r)>=0,"negative full candidate");countcols++;}return;}
 ck(c=='T',"invalid type");int n;cin>>n;ck(n==int(hm.size()),"high footprint coverage");for(int j=0;j<n;j++){U m;cin>>m;auto it=hm.find(m);ck(it!=hm.end(),"repeated or absent H");pin(cs[it->second]);hm.erase(it);}ck(hm.empty(),"unexamined H");}
};
int main(){try{int k=27;for(int i=0;i<26;i++)for(int j=i+1;j<26;j++)ix[i][j]=ix[j][i]=k++;ck(k==352,"indices");
int n;cin>>n;ck(n==43022,"board count");for(int j=0;j<n;j++){Tab B(13);for(int&v:B){cin>>v;ck(bool(cin)&&v>=0&&v<8192,"input");}Board q(B);q.run();}ck(bool(cin)&&pins>0&&outerpins>0,"incomplete");cout<<"PASS 43022 boards, "<<pins<<" possible exceptional sites, "<<outerpins<<" secondary vertices, "<<countcols<<" signed integer column prices.\n";}catch(exception const&e){cerr<<"FAIL: "<<e.what()<<"\n";return 1;}}
