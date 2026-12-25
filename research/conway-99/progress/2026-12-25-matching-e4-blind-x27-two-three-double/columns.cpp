/* Pure integer replay for the blind H, two endpoint doubles. */
#include <array>
#include <algorithm>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;
using U=unsigned; using L=long long; using Tab=vector<int>; using Row=pair<int,int>;
constexpr int n=26,dim=434; const U E=255u|(255u<<13);
long long audited=0,pinned=0; int ix[n][n];
void req(bool ok,const char*s){if(!ok)throw runtime_error(s);}
int wt(U m){return __builtin_popcount(m);} int bit(U m,int i){return (m>>i)&1u;}
struct C{U s;int near,h,w,g;vector<Row> f;};
vector<L> price(int d){
 int n;cin>>n;req(bool(cin)&&n>=1&&n<=d,"bad price size");vector<L>y(d);
 for(int j=0;j<n;j++){int i;L a;cin>>i>>a;req(bool(cin)&&i>=0&&i<d&&a!=0&&a>=-1000000000&&a<=1000000000&&!y[i],"bad coefficient");y[i]=a;}return y;
}
L dot(vector<L>const&y,vector<Row>const&f){L v=0;for(auto [i,a]:f)v+=y[i]*a;return v;}
void target(Tab const&b,vector<L>const&y){L v=0;for(int i=0;i<int(b.size());i++)v+=L(b[i])*y[i];req(v<0,"not strict on physical target");}
struct Board{
 array<U,n>A{};array<int,n>g{};Tab b=Tab(dim);vector<C>cs;map<pair<U,int>,int>lookup;
 Board(Tab const&B){
   for(int i=0;i<13;i++){A[i]=U(B[i])<<13;if(i<8){A[i]|=1u<<(i^1);A[13+i]|=1u<<(13+(i^1));}for(int j=0;j<13;j++)if(bit(B[i],j))A[13+j]|=1u<<i;}
   b[0]=72;b[352]=30;b[353]=2;b[354]=14;b[355]=3;
   U ban[n]={};
   for(int i=0;i<n;i++){
      g[i]=3*bit(E,i)+2-wt(A[i]&E);if(abs(g[i])==2)--b[355];
      b[i+1]=14-wt(A[i]);b[356+i]=2;b[382+i]=4*bit(E,i)-g[i];
   }
   req(b[355]==0||b[355]==1,"invalid remaining physical cost");
   for(int i=0;i<n;i++){
      b[408+i]=4-4*g[i];for(U t=A[i];t;t&=t-1)b[408+i]-=g[__builtin_ctz(t)];
      for(int j=0;j<i;j++){int v=2-bit(A[i],j)-wt(A[i]&A[j]);req(v>=0,"negative initial capacity");b[ix[i][j]]=v;if(!v){ban[i]|=1u<<j;ban[j]|=1u<<i;}}
   }
   for(int h=1;h<=2;h++){
     vector<U>m[2];for(U k=0;k<8192;k++)if(wt(k)==h)for(int q=0;q<2;q++){
        U s=k<<(13*q);bool ok=true;for(U t=s;t;t&=t-1)if(ban[__builtin_ctz(t)]&s)ok=false;if(ok)m[q].push_back(s);
     }
     for(U a:m[0]){
        U excl=0;for(U t=a;t;t&=t-1)excl|=ban[__builtin_ctz(t)];
        for(U d:m[1]){if(d&excl)continue;U s=a|d;int w=wt(E&s),z=2-w;bool ok=true;
          for(int i=0;i<n;i++)if(wt(A[i]&s)+bit(s,i)>2){ok=false;break;}if(!ok)continue;
          for(int near=0;near<=1;near++){
            int cost=(abs(z)==2)+max(near?z:-z,0);if(cost>b[355])continue;
            C col{s,near,h,w,z,{{0,1}}};auto&f=col.f;
            if(h==1)f.emplace_back(352,1);if(h==1&&near)f.emplace_back(353,1);if(near)f.emplace_back(354,1);if(cost)f.emplace_back(355,cost);
            for(U t=s;t;t&=t-1){
              int i=__builtin_ctz(t);f.emplace_back(1+i,1);if(near)f.emplace_back(356+i,1);if(h==1)f.emplace_back(382+i,1);if(z)f.emplace_back(408+i,z);
              for(U tt=t&(t-1);tt;tt&=tt-1)f.emplace_back(ix[i][__builtin_ctz(tt)],1);
            }
            req(lookup.emplace(make_pair(s,near),int(cs.size())).second,"duplicate candidate key");cs.push_back(move(col));
          }
        }
     }
   }
 }
 void plain(vector<bool>const&seen){
    auto y=price(dim);target(b,y);for(int i=0;i<int(cs.size());i++)if(!seen[i]){req(dot(y,cs[i].f)>=0,"bad physical-column price");audited++;}
 }
 void pin(int i,vector<bool>const&seen){
    auto const&u=cs[i];Tab bb=b;for(auto [r,v]:u.f)bb[r]-=v;
    bb.resize(464);bb[434]=14-2*u.h-u.near;bb[435]=2+u.h+u.w-2*u.near;bb[436]=4-4*u.g-2*u.near;
    for(int t=0;t<n;t++){
       if(bit(u.s,t))bb[436]-=g[t];
       bb[437+t]=2-bit(u.s,t)-wt(A[t]&u.s);
    }
    bb[463]=2-u.near;
    bool bad=false;for(int t=0;t<464;t++)if((t<408||t==434||t==435||t>=437)&&bb[t]<0)bad=true;
    char k;cin>>k;if(k=='N'){req(bad,"bad negative claim");return;}
    req(k=='P'&&!bad,"invalid pin leaf");auto y=price(464);target(bb,y);
    for(int j=0;j<int(cs.size());j++)if(!seen[j]){
        auto const&v=cs[j];bool active=true;for(auto [r,a]:v.f)if(r<408&&bb[r]==0&&a){active=false;break;}if(!active)continue;
        int common=wt(v.s&u.s)+v.near*u.near;
        if(common>2)continue;
        L s=dot(y,v.f);req(s>=0,"bad nonneighbor column");audited++;
        if(common>1)continue;
        bool yes=true;for(int t=0;t<n;t++)if(wt(A[t]&v.s)+bit(v.s,t)+bit(u.s,t)>2){yes=false;break;}
        // At H, (K A)_H=0 and the two indicator bits never exceed two.
        if(!yes)continue;
        s+=y[434]+y[435]*(v.h==1)+y[436]*v.g+y[463]*v.near;
        for(U t=v.s;t;t&=t-1)s+=y[437+__builtin_ctz(t)];
        req(s>=0,"bad adjacent column");audited++;
    }
    pinned++;
 }
 void run(){
   char tag;cin>>tag;vector<bool>seen(cs.size());if(tag=='P'){plain(seen);return;}
   req(tag=='T',"invalid board type");int groups;cin>>groups;req(groups>=1&&groups<=100,"invalid groups");
   for(int g=0;g<groups;g++){int m;cin>>m;req(m>=1&&m<=2000,"invalid removed count");set<int>fresh;
       for(int j=0;j<m;j++){U s;int a;cin>>s>>a;auto f=lookup.find({s,a});req(f!=lookup.end()&&!seen[f->second]&&fresh.insert(f->second).second,"invalid excluded candidate");pin(f->second,seen);}
       for(int j:fresh)seen[j]=true;
   }
   plain(seen);
 }
};
int main(){try{
 int z=27;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)ix[i][j]=ix[j][i]=z++;req(z==352,"row indexing");
 int k;cin>>k;req(k==4869,"board census");
 for(int i=0;i<k;i++){Tab B(13);for(int&v:B){cin>>v;req(v>=0&&v<8192,"bad row");}Board q(B);q.run();}req(bool(cin)&&pinned==216,"bad final certificate");cout<<"PASS "<<k<<" full boards; "<<pinned<<" conditional physical vertices; "<<audited<<" weighted candidate columns.\n";return 0;
 }catch(exception const&e){cerr<<"FAIL: "<<e.what()<<"\n";return 1;}}
