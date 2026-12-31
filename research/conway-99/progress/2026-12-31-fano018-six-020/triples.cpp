#include "fn6merge.hpp"
typedef array<ul,38>A38;vector<Card>D;vector<vector<vector<ul>>> L;int limit=0;long long mst=0,all=0,valid=0,forms=0,both=0;
ul mk(int i){return 1ull<<i;}int br(ul x){return __builtin_popcountll(x);}
bool full(const A38&A,const array<int,3>&S){
 for(int i=0;i<38;i++)for(int j=0;j<i;j++)if(br(A[i]&A[j])>2-int((A[i]>>j)&1))return false;
 ul blinds[3]{},support[3]{},positive[3]{};for(int k=0;k<3;k++){int st=20+6*k;auto& t=D[S[k]];ul u=(t.mark&1023)|(7ull<<st),v=(t.mark&~1023u)|(56ull<<st),F=u|v,bl=0;
   for(int i=0;i<38;i++)if(!(mk(i)&F)){int h=br(A[i]&u);if(h!=br(A[i]&v)||h>1)return false;if(!h)bl|=mk(i);}
   blinds[k]=bl;support[k]=F;positive[k]=u;if(br(bl)>15)return false;
   for(int i=0;i<38;i++){if(mk(i)&F)continue;if(mk(i)&bl){if(A[i]&bl)return false;}else if(br(A[i]&bl)>3)return false;}
   u=((1023u<<10)&~t.mark)|(7ull<<st);v=(1023u&~t.mark)|(56ull<<st);ul B=u|v;int cnt[4]={};
   for(int i=0;i<38;i++)if(!(mk(i)&B)){int h=br(A[i]&u);if(h!=br(A[i]&v)||h>3)return false;cnt[h]++;}
   if(cnt[3]>1||cnt[0]+cnt[3]>9||cnt[2]+3*cnt[3]>18)return false;
 }for(int i=0;i<3;i++)for(int j=0;j<i;j++){
  int t=br(support[i]&support[j]),u=br(blinds[i]&support[j]),v=br(blinds[j]&support[i]);
  if(u!=v||u!=2*br(blinds[i]&positive[j])||v!=2*br(blinds[j]&positive[i]))return false;
  if((t==2&&u!=2)||u>2||2*br(blinds[i]&blinds[j])>3*t+5*u-12)return false;
 }return true;
}
void insert(A38&A,int i,int j,ul m){for(int x=0;x<6;x++){u w=(m>>(6*x))&63u;A[20+6*i+x]|=(ul(w)<<(20+6*j));for(int y=0;y<6;y++)if(w&(1u<<y))A[20+6*j+y]|=mk(20+6*i+x);}}
long long total_mothers=0;
void run_z(int z,const vector<Card>&cards){
 D.clear();L.clear();set<array<u,13>> seen;for(auto r:cards){
 array<u,13>key;key[0]=r.mark;copy(r.out,r.out+6,key.begin()+1);copy(r.inside,r.inside+6,key.begin()+7);if(seen.insert(key).second)D.push_back(r);}
 total_mothers+=D.size();
 int sz=D.size();L.resize(sz);for(int i=0;i<sz;i++){L[i].resize(i);for(int j=0;j<i;j++)if(roles(D[i],D[j])){Merge M(D[i],D[j]);if(M.ok()){M.outs=&L[i][j];M.dfs(0);forms+=L[i][j].size();}}}
 set<array<u,3>> packs;for(int i=0;i<sz;i++)for(int j=0;j<i;j++)if(!L[i][j].empty())for(int k=0;k<j;k++)if(!L[i][k].empty()&&!L[j][k].empty()){
 array<int,3>S{i,j,k};array<u,3>sig{D[i].mark,D[j].mark,D[k].mark};sort(sig.begin(),sig.end());A38 base{};for(int m=0;m<20;m++)base[m]=g[m];
 for(int vi=0;vi<3;vi++){int st=20+vi*6;auto&q=D[S[vi]];for(int y=0;y<6;y++){base[st+y]=q.out[y]|(ul(q.inside[y])<<st);for(u m=q.out[y];m;m&=m-1)base[ix(m)]|=mk(st+y);}}
 mst++;bool ok=false;for(auto a:L[i][j]){for(auto b:L[i][k]){for(auto c:L[j][k]){
 A38 GG=base;insert(GG,0,1,a);insert(GG,0,2,b);insert(GG,1,2,c);all++;if(full(GG,S)){ok=true;valid++;cout<<z<<" "<<D[i].id<<" "<<D[j].id<<" "<<D[k].id;for(auto t:sig)cout<<" "<<t;cout<<" :";for(auto t:GG)cout<<" "<<t;cout<<"\n";}}}}
 if(ok)packs.insert(sig);
 }
 
}

int main(){
 ifstream fx("fn6roles.bin",ios::binary),kf("fn6roles.bin.keys",ios::binary);
 if(!fx||!kf)return 3;Card r;map<int,vector<Card>>data;while(fx.read((char*)&r,sizeof(r)))data[r.z].push_back(r);
 int keys=0;while(kf.read((char*)g.data(),80)){if(!data.count(keys))return 4;run_z(keys,data.at(keys));keys++;}
 cout<<"keys "<<keys<<" physical roles "<<total_mothers<<" full pair lifts "<<forms<<" actual role triples "<<mst<<" concrete 38-site joins "<<all<<" open "<<valid<<"\n";
 if(keys!=551||data.size()!=551||!mst||!all||valid!=0)return 5;
}
