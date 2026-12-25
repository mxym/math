/* Exact terminal verification. No optimization package or other dependency. */
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
using namespace std; using U=unsigned;using ll=long long;
void demand(bool ok,const char*t){if(!ok)throw runtime_error(t);}
constexpr int n=26, D=354;
int pid[n][n];struct Col {U mask;int h;vector<int> rows;};
using Vec=array<int,D>;using Price=array<ll,D>;
struct Board{
 array<U,n>A{};array<int,n>g{};Vec rhs{};vector<Col>cols;long long tested=0;
 Board(vector<int>const&B){
   U E=255u|(255u<<13);for(int i=0;i<13;i++){A[i]=U(B[i])<<13;if(i<8){A[i]|=1u<<(i^1);A[13+i]|=1u<<(13+(i^1));}for(int j=0;j<13;j++)if(B[i]>>j&1)A[13+j]|=1u<<i;}
   rhs[0]=73;U pos=0,neg=0;U ban[n]={};
   for(int i=0;i<n;i++){rhs[i+1]=14-__builtin_popcount(A[i]);g[i]=3*int(E>>i&1)-__builtin_popcount(A[i]&E)+2;if(g[i]==2)pos|=1u<<i;if(g[i]==-2)neg|=1u<<i;}
   rhs[352]=1-__builtin_popcount(pos);rhs[353]=1-__builtin_popcount(neg);
   for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int t=2-int(A[i]>>j&1)-__builtin_popcount(A[i]&A[j]);demand(t>=0,"pair capacity");rhs[pid[i][j]]=t;if(!t){ban[i]|=1u<<j;ban[j]|=1u<<i;}}
   demand(*min_element(rhs.begin(),rhs.end())>=0,"initial rhs");
   vector<U>L[4],R[4];for(U x=0;x<(1u<<13);x++){
     int h=__builtin_popcount(x);if(h>3)continue;
     for(int side=0;side<2;side++){U s=x<<(13*side);bool good=true;for(U t=s;t;t&=t-1)if(ban[__builtin_ctz(t)]&s){good=false;break;}if(good)(side?R[h]:L[h]).push_back(s);}
   }
   for(int h=0;h<=3;h++)for(U a:L[h]){U excluded=0;for(U t=a;t;t&=t-1)excluded|=ban[__builtin_ctz(t)];
    for(U d:R[h]){if(d&excluded)continue;U s=a|d;int w=__builtin_popcount(s&E);if(w>4)continue;
     if(!w&&(pos||(neg&~s)))continue;if(w==4&&(neg||(pos&~s)))continue;
     bool ok=true;for(int i=0;i<n;i++)if(__builtin_popcount(s&A[i])+int(s>>i&1)>2){ok=false;break;}if(!ok)continue;
     Col c{s,h,{0}};for(U t=s;t;t&=t-1){int i=__builtin_ctz(t);c.rows.push_back(1+i);for(U t2=t&(t-1);t2;t2&=t2-1)c.rows.push_back(pid[i][__builtin_ctz(t2)]);}
     if(!w)c.rows.push_back(352);if(w==4)c.rows.push_back(353);cols.push_back(c);
    }
   }
   cols.push_back(Col{0,-1,{352}});cols.push_back(Col{0,-1,{353}});
 }
 static Price getprice(){Price y{};int k;cin>>k;demand(k>=1&&k<=D,"price length");for(int j=0;j<k;j++){int i;ll a;cin>>i>>a;demand(i>=0&&i<D&&a&&a<1000000000LL&&a> -1000000000LL&&!y[i],"invalid price");y[i]=a;}return y;}
 void test(Vec const&v,vector<Col const*>const&C,char typ){
  if(typ=='N'){demand(*min_element(v.begin(),v.end())<0,"not negative");return;}
  demand(*min_element(v.begin(),v.end())>=0,"negative unrecorded");
  if(typ=='M'){Vec cover{};for(auto c:C)for(int i:c->rows)cover[i]=1;bool ok=false;for(int i=0;i<D;i++)if(v[i]>0&&!cover[i])ok=true;demand(ok,"no missing row");return;}
  demand(typ=='P',"unknown price kind");Price y=getprice();ll target=0;for(int i=0;i<D;i++)target+=ll(v[i])*y[i];demand(target<0,"not strict on rhs");
  for(auto c:C){ll v=0;for(int i:c->rows)v+=y[i];demand(v>=0,"negative feasible-column price");}tested+=C.size();
 }
 void run(){
  char t;cin>>t;
  if(t=='U'){vector<Col const*>all;for(auto const&c:cols)all.push_back(&c);test(rhs,all,'P');return;}
  demand(t=='T',"unknown root");map<U,const Col*> ex;for(auto const&c:cols)if(c.h==0||c.h==3)demand(ex.emplace(c.mask,&c).second,"duplicate exceptional column");
  int k;cin>>k;demand(k==int(ex.size()),"bad branch coverage");
  for(int j=0;j<k;j++){U m;char typ;cin>>m>>typ;auto i=ex.find(m);demand(i!=ex.end(),"exceptional key absent");auto c=i->second;ex.erase(i);auto b=rhs;for(int i:c->rows)--b[i];
   vector<const Col*> rest;for(auto const&cc:cols)if(cc.h==-1||cc.h==1||cc.h==2){bool ok=true;for(int i:cc.rows)if(b[i]<=0)ok=false;if(ok)rest.push_back(&cc);}
   test(b,rest,typ);
  }
  demand(ex.empty(),"uncovered exceptional column");
 }
};
int main(){try{int j=27;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)pid[a][b]=pid[b][a]=j++; demand(j==352,"indexing");
 int N;cin>>N;demand(N>0&&N<=10000,"board count");ll v=0;for(int i=0;i<N;i++){vector<int>B(13);for(int&x:B){cin>>x;demand(x>=0&&x<8192,"binary board");}Board t(B);t.run();v+=t.tested;}demand(bool(cin),"truncated input");cout<<"Checked "<<N<<" exact full boards, "<<v<<" admissible-column integer prices.\n";return 0;
}catch(exception const&e){cerr<<"FAIL: "<<e.what()<<'\n';return 1;}}
