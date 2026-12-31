#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>
#include <unordered_set>
using namespace std;
using U64=uint64_t;
using Row=array<unsigned char,35>;
int bc(U64 m){return __builtin_popcountll(m);}
int ix(U64 m){return __builtin_ctzll(m);}
U64 bit(int q){return U64(1)<<q;}
vector<int> part,edge; int index_[256],u,k,rr[8],col[8];
U64 odds[35],cuts[28]; vector<Row> maps[35];
set<U64> shapes; unordered_set<U64> cached;
long long lexcount, balanced, ordinary, local, orient, solutions;

void perm_init(){
 for(int m=0;m<128;++m)if(bc(m)==4){index_[m]=index_[m^255]=part.size();part.push_back(m);}
 for(int m=0;m<256;m++)if(bc(m)==2)edge.push_back(m);
 for(int i=0;i<35;i++){
  for(int j=0;j<35;j++)if(bc(part[i]&part[j])%2)odds[i]|=bit(j);
  for(int j=0;j<28;j++)if(bc(part[i]&edge[j])==1)cuts[j]|=bit(i);
 }
 array<int,8> per{0,1,2,3,4,5,6,7};
 do{
  Row f{};int z=-1;
  for(int i=0;i<35;i++){
   int m=0;for(int j=0;j<8;j++)if(part[i]>>j&1)m|=1<<per[j];
   f[i]=index_[m];if(f[i]==0)z=i;
  } maps[z].push_back(f);
 }while(next_permutation(per.begin(),per.end()));
 for(auto &v:maps)assert(v.size()==1152);
}
void fullU(){
 U64 pack=0;for(int i=0;i<u;i++)pack|=bit(index_[rr[i]]);
 if(bc(pack)!=u)return;
 lexcount++;
 if(!cached.insert(pack).second)return;
 U64 canon=~U64(0);int ids[8],l=0;for(U64 a=pack;a;a&=a-1)ids[l++]=ix(a);
 for(int i=0;i<u;i++)for(const Row &f:maps[ids[i]]){
  U64 key=0;for(int j=0;j<u;j++)key|=bit(f[ids[j]]);canon=min(canon,key);
 }shapes.insert(canon);
}
void lex(int j,int prev){
 if(j==8){fullU();return;}
 // New column chooses a prefix in each block of tied previously ordered rows.
 for(int m=1;m<=prev;m++)if(bc(m)==u/2){
  bool okay=true;for(int i=0;i<u;i++){
   int x=m>>(u-1-i)&1;
   if(i&&rr[i]==rr[i-1]&&x&&!(m>>(u-i)&1))okay=false;
   int w=bc(rr[i])+x;if(w>4||w+(7-j)<4)okay=false;
  }if(!okay)continue;
  for(int i=0;i<u;i++)rr[i]=2*rr[i]+(m>>(u-1-i)&1);
  lex(j+1,m);for(int i=0;i<u;i++)rr[i]/=2;
 }
}
U64 small[28];
bool satisfy(vector<vector<U64>> d){
 for(;;){bool changed=false;
  for(int i=0;i<(int)d.size();i++){
   auto &v=d[i]; if(v.empty())return false;
   size_t n=v.size();v.erase(remove_if(v.begin(),v.end(),[&](U64 a){
    for(int j=0;j<(int)d.size();j++)if(i!=j){
     bool found=false;for(U64 b:d[j])if(bc(a&b)<=2){found=true;break;}
     if(!found)return true;
    }return false;
   }),v.end());
   if(v.empty())return false;changed|=(v.size()!=n);
  }if(!changed)break;
 }
 int h=-1;for(int i=0;i<(int)d.size();i++)if(d[i].size()>1&&(h<0||d[i].size()<d[h].size()))h=i;
 if(h<0)return true;
 for(U64 a:d[h]){auto t=d;t[h]={a};if(satisfy(t))return true;}return false;
}
vector<U64> choices(int om,int deg){
 U64 pool=0,bits[8];
 for(int a=om;a;a&=a-1){int j=ix(a);bits[j]=0;
 for(int e=0;e<28;e++)if((edge[e]&om)==edge[e]&&(edge[e]>>j&1))bits[j]|=small[e];
 pool|=bits[j];}
 vector<U64> out;
 for(U64 t=pool;;t=(t-1)&pool){
  bool ok=(bc(t)==2*deg);for(int a=om;ok&&a;a&=a-1)ok&=(bc(t&bits[ix(a)])==deg);
  if(ok)out.push_back(t);if(!t)break;
 }return out;
}
void leaf(U64 U,U64 P){
 int pos=0,n[28],zero=0;
 for(int e=0;e<28;e++){
  int E=bc(cuts[e]&U),D=bc(cuts[e]&P);
  if(E%2||2*E+3*D>24||2*E+3*D<26-k)return;
  n[e]=E/2+D-5;if(n[e]<0||n[e]>3)return;
  small[e]=((bit(n[e])-1)<<pos);pos+=n[e];zero+=(n[e]==0);
 }
 if(zero>k-7)return;assert(pos==36); ordinary++;
 vector<vector<U64>> stars;
 for(U64 a=P;a;a&=a-1)for(int side:{part[ix(a)],part[ix(a)]^255}){
    stars.push_back(choices(side,3));if(stars.back().empty())return;
 }
 // Unpaired marks are reconstructed in all balanced signs, not just a canonical sign.
 int ids[8],l=0;for(U64 a=U;a;a&=a-1)ids[l++]=ix(a);
 vector<U64> ustar[8][2];for(int i=0;i<u;i++)for(int b=0;b<2;b++)ustar[i][b]=choices(part[ids[i]]^(b*255),4);
 local++;
 for(int s=0;s<(1<<u);s++){
  int used[8]={};auto opt=stars;bool ok=true;
  for(int i=0;i<u;i++){
   int b=s>>i&1,m=part[ids[i]]^(255*b);
   opt.push_back(ustar[i][b]);if(opt.back().empty()){ok=false;break;}
   for(int j=0;j<8;j++)used[j]+=m>>j&1;
  }if(!ok||*min_element(used,used+8)!=u/2||*max_element(used,used+8)!=u/2)continue;
  orient++;if(satisfy(opt)){solutions++;cout<<"survivor "<<U<<" "<<P<<" "<<s<<endl;}
 }
}
int room[35];
void matches(U64 U,U64 P,U64 avail,int need){
 if(!need){leaf(U,P);return;}
 for(U64 a=U;a;a&=a-1){
  const int i=ix(a),d=bc(odds[i]&P);
  if(d==room[i])avail &= ~odds[i];
 }
 for(U64 a=P;a;a&=a-1){
  const int i=ix(a),d=bc(odds[i]&P);
  if(d==room[i])avail &= ~odds[i];
 }
 while(bc(avail)>=need){
  int i=ix(avail);U64 b=bit(i);avail^=b;if(bc(odds[i]&P)>room[i])continue;
  matches(U,P|b,avail,need-1);
 }
}
int main(int argc,char**argv){
 perm_init();for(k=7;k<=9;k++){if(argc==2&&k!=atoi(argv[1]))continue;u=22-2*k;
 shapes.clear();cached.clear();lexcount=ordinary=local=orient=solutions=0;
 lex(0,(1<<u)-1);
 cout<<"k "<<k<<" double-lex "<<lexcount<<" orientedless "<<cached.size()<<" shapes "<<shapes.size()<<endl;
 for(U64 U:shapes){
  U64 avail=(bit(35)-1)^U;
  for(int i=0;i<35;i++){
   int b=bc(odds[i]&U);
   if(U&bit(i))room[i]=(8-b)/2;
   else {room[i]=(12-2*b)/3;if(2*b>12)avail^=bit(i);}
  }
  matches(U,0,avail,k);
 }
 cout<<"remaining "<<ordinary<<" "<<local<<" "<<orient<<" "<<solutions<<endl;
 const array<long long,7> expected[3]={{2104,1996,26,10,10,0,0},{57,57,4,5,2,4,0},{3,3,1,18,2,4,0}};
 if(array<long long,7>{lexcount,(long long)cached.size(),(long long)shapes.size(),ordinary,local,orient,solutions}!=expected[k-7])return 1;
 }
}
