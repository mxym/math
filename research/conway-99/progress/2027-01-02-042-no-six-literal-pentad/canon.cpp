#include "front.inc"
using P=array<int,5>;
int idx[32];
vector<P> action;
string relabel(P p,int r){
 string out;
 int val[5][3]={},used[5]={};
 for(auto &t:ts){
  int j=idx[(1<<p[uv[t.e][0]])|(1<<p[uv[t.e][1]])];
  assert(lit[j]);auto &f=ts[lit[j]-5];
  int A[3][3];
  for(int k=0;k<3;k++){
   int h=0;while(f.a[h]!=p[t.a[k]])h++;
   for(int a=0;a<3;a++)A[k][a]=f.p[h][a];
  }
  int fixed=0;while(fixed<3&&!used[t.a[fixed]])fixed++;
  int U[3]={};
  if(fixed==3)for(int a=0;a<3;a++)U[a]=pm[r][a];
  else for(int a=0;a<3;a++)U[val[t.a[fixed]][A[fixed][a]]]=a;
  out.push_back('0'+t.e);
  for(int k=0;k<3;k++){
   int i=t.a[k];if(!used[i]){used[i]=1;for(int a=0;a<3;a++)val[i][A[k][U[a]]]=a;}
   int row[3];for(int a=0;a<3;a++)row[a]=val[i][A[k][U[a]]];
   int b=0;while(!equal(row,row+3,pm[b]))b++;
   out.push_back('0'+b);
  }
 }
 return out;
}
int main(int argc,char**argv){
 setup(atoi(argv[1]));
 for(int i=0;i<10;i++)idx[dmask[i]]=i;
 P p={0,1,2,3,4};
 do{
   int m=0;for(int i=0;i<10;i++)if(mask0>>i&1)m|=1<<idx[(1<<p[uv[i][0]])|(1<<p[uv[i][1]])];
   if(m==mask0)action.push_back(p);
 }while(next_permutation(p.begin(),p.end()));
 set<string> S;string a;while(cin>>a)assert(S.insert(a).second);
 int nr=0,total=S.size();while(!S.empty()){
   string u=*S.begin();parse(u);set<string> O;
   for(P p:action)for(int r=0;r<6;r++)O.insert(relabel(p,r));
   assert(O.count(u));
   for(auto &v:O)assert(S.erase(v)==1);
   cout<<u<<"\n";nr++;
 }
 cerr<<"labelled "<<total<<" aut "<<action.size()<<" orbits "<<nr<<endl;
}
