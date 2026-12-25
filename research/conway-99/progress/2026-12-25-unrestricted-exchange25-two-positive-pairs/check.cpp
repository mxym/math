#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using U=uint32_t;using L=int64_t;using P=vector<pair<int,L>>;using Triple=array<int,3>;
U B[26],root=0;int bs[26],T[26],nu[26],nn[26],due[437],rq[26][26];int weight(U a){return __builtin_popcount(a);}int bit(U a,int i){return a>>i&1;}U seats(vector<int> a){U v=0;for(int i:a)v|=1u<<i;return v;}
void ck(bool t,const string& s){if(!t){cerr<<"audit: "<<s<<"\n";exit(1);}}
struct C {U mask;int cell, h;Triple N;};
long long total=0,pricedpins=0;
P read(){int n;cin>>n;ck(n>=0&&n<=437,"price length");P p;int old=-1;for(int j=0;j<n;j++){int i;L v;cin>>i>>v;ck(i>old&&v!=0&&i>=0&&i<437&&abs(v)<100000000000LL,"price entry");old=i;p.emplace_back(i,v);}return p;}
L dotp(const P&p,const int *a){L t=0;for(auto [i,v]:p)t+=a[i]*v;return t;}
vector<C> create(bool color){
 vector<vector<U>> groups(3);
 for(int i=0;i<4;i++){groups[0].push_back(1u<<i);groups[1].push_back(1u<<(i+4));}
 groups[2].push_back(0);
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)groups[2].push_back((1u<<i)|(1u<<(j+4)));
 vector<C> out;
 for(auto &gr:groups)for(U x:gr)for(U y:gr)for(U z:gr)for(U t=0;t<4;t++){
  U a=x|(y<<8)|(z<<16)|(t<<24);int sums=0,sz=weight(a);bool ok=true;int comp[26];
  for(int i=0;i<26;i++){int ai=bit(a,i);comp[i]=weight(a&B[i]);if(comp[i]+ai>2)ok=false;if(ai){sums+=bs[i];for(int j=0;j<i;j++)if(bit(a,j)&&rq[i][j]==0)ok=false;}}if(!ok)continue;
  for(int cell=0;cell<=(color?2:1);cell++){int u=cell>0;int hu=12+2*sums-4*u;int hz=14-sz-hu;if(hu<4*u||hz<0)continue;
   Triple n{hz,hu/2+(cell==2?2:(cell==1?-2:0)),hu/2+(cell==1?2:(cell==2?-2:0))};bool good=true;
   for(int i=0;i<26;i++)if(bit(a,i)&&((u&&nu[i]==0)||(!u&&nn[i]==0)))good=false;
   if(!good)continue;
   if(color)for(int i=0;i<26;i++){int ad=bit(a,i),lo=0,hi=0,cc=2-ad-comp[i];Triple core{nn[i],nu[i]/2,nu[i]/2};core[cell]-=ad;
    for(int h=0;h<3;h++){if(core[h]<0)good=false;int low=max(0,core[h]+n[h]-((h?25:23)-(h==cell)));int high=min(core[h],n[h]);if(low>high)good=false;lo+=low;hi+=high;}if(lo>cc||hi<cc)good=false;
   }if(good)out.push_back({a,cell,hu,n});
  }
 }return out;
}
void rows(const C&c,int *a,bool col){
 fill(a,a+437,0);a[c.cell?1:0]=1;for(int i=0;i<26;i++)a[(c.cell?28:2)+i]=bit(c.mask,i);
 int p=54;for(int i=0;i<26;i++)for(int j=i+1;j<26;j++)a[p++]=bit(c.mask,i)&bit(c.mask,j);
 a[c.cell?379:380]=c.h;if(col){a[381]=c.cell==1;for(int i=0;i<26;i++)a[382+i]=c.cell==1&&bit(c.mask,i);}
}
bool pairc(const C&v,const C&c,int e,const int*lr){
 int co=weight(v.mask&c.mask);if(co>2-e)return false;
 for(int i=0;i<26;i++){if(weight(c.mask&B[i])+bit(c.mask,i)+e*bit(v.mask,i)>2)return false;if(e&&bit(c.mask,i)&&lr[i]==0)return false;}
 // Same-sign adjacent exterior neighbors of a shared positive root ARE ALLOWED.
 int lo=0,hi=0;
 for(int h=0;h<3;h++){int x=c.N[h]-e*(h==v.cell),y=v.N[h]-e*(h==c.cell);if(x<0||y<0)return false;int l=max(0,x+y-((h?25:23)-(h==v.cell)-(h==c.cell))),u=min(x,y);if(l>u)return false;lo+=l;hi+=u;}
 return lo<=2-e-co&&2-e-co<=hi;
}
void pricebase(const vector<C>&K,bool col,const P&p){
 int r[437];if(p.empty()){ck(K.empty(),"empty base");return;}ck(dotp(p,due)<0,"base sign");for(auto& c:K){rows(c,r,col);ck(dotp(p,r)>=0,"base column");total++;}
}
void pricepin(const vector<C>&K,int j,const P&p){
 int d[437],r[437],lr[26];auto v=K[j];rows(v,r,true);for(int h=0;h<408;h++)d[h]=due[h]-r[h];for(int h=0;h<3;h++)d[408+h]=v.N[h];
 for(int i=0;i<26;i++)d[411+i]=lr[i]=2-bit(v.mask,i)-weight(v.mask&B[i]);
 if(!p.empty())ck(dotp(p,d)<0,"pinned sign");
 for(auto& c:K)for(int e=0;e<2;e++)if(pairc(v,c,e,lr)){
  ck(!p.empty(),"nonempty pin");rows(c,r,true);r[408+c.cell]=e;for(int i=0;i<26;i++)r[411+i]=e*bit(c.mask,i);ck(dotp(p,r)>=0,"pin column");total++;
 }pricedpins++;
}
int main(){
 int boards;cin>>boards;
 for(int k=0;k<boards;k++){for(int i=0;i<26;i++)cin>>B[i];cin>>root;
  for(int i=0;i<26;i++){bs[i]=i>=24?-1:i<8?(i<4?bit(root,i):-1):(i%8<4&&!bit(root,i)?-1:0);}
  fill(due,due+437,0);due[0]=23;due[1]=50;int eum=0,sum=0;
  for(int i=0;i<26;i++){int g=0;for(int j=0;j<26;j++)if(bit(B[i],j)){g+=bs[j];if(bs[i]==-1&&bs[j]==-1)eum++;}
   nu[i]=12+8*bs[i]+2*g;nn[i]=14-weight(B[i])-nu[i];ck(nu[i]>=0&&nu[i]%2==0&&nn[i]>=0,"core inventory");sum+=nu[i];due[2+i]=nn[i];due[28+i]=nu[i];due[382+i]=nu[i]/2;
  }int p=54;for(int i=0;i<26;i++)for(int j=i+1;j<26;j++)due[p++]=rq[i][j]=rq[j][i]=2-bit(B[i],j)-weight(B[i]&B[j]);
  int e=13+eum/2;due[379]=200+8*e;due[380]=700-sum-due[379];due[381]=25;
  char mode;cin>>mode;
  if(mode=='I'){auto K=create(false);pricebase(K,false,read());continue;}
  ck(mode=='P',"mode");auto K=create(true);int rounds;cin>>rounds;ck(rounds>=0&&rounds<100,"rounds");
  for(int rr=0;rr<rounds;rr++){int n;cin>>n;set<pair<U,int>> del;
   for(int h=0;h<n;h++){U m;int c;cin>>m>>c;int j=0;while(j<int(K.size())&&(K[j].mask!=m||K[j].cell!=c))j++;ck(j<int(K.size()),"actual removed type");pricepin(K,j,read());del.insert({m,c});del.insert({m,c==0?0:3-c});}
   K.erase(remove_if(K.begin(),K.end(),[&](const C&v){return del.count({v.mask,v.cell});}),K.end());
  }pricebase(K,true,read());
 }
 ck(boards==589 && pricedpins==10900 && total==20141217,"full unrestricted domain counts");string trailing;ck(!(cin>>trailing),"trailing");cout<<"PASS "<<boards<<" marked cores, "<<pricedpins<<" pinned physical color types, "<<total<<" integer-priced columns.\n";
}
