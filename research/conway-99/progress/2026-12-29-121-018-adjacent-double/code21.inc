#include <string>
#include <map>
#include <set>
using Bits=unsigned long long;
vector<int> keysA,keysB;set<vector<int>> codes;
int srcside=0,oroot=0;long long canonct=0;
void savecode(int* gv,int* yv){
 vector<int> o,t;int ym[18]={},lab[18]={};for(int i=0;i<18;i++)if(invv[i]<0){
  for(int j=0;j<21;j++)if(mp[j]>=0&&B[i][mp[j]])ym[i]|=1<<j;
  if(gv[i]){o.push_back(i);lab[i]=ym[i]+(((i<9)^srcside)?1<<21:0);} else t.push_back(i);
 }
 auto cmp=[&](int i,int j){return pair<int,int>(lab[i],i)<pair<int,int>(lab[j],j);};sort(o.begin(),o.end(),cmp);
 vector<int> starts={0};for(int i=1;i<(int)o.size();i++)if(lab[o[i-1]]!=lab[o[i]])starts.push_back(i);starts.push_back(o.size());
 vector<int> lo;
 auto can=[&](){
  vector<int> code;for(int j:o)code.push_back(lab[j]);for(int j:o){int w=0;for(int k=0;k<(int)o.size();k++)if(B[j][o[k]])w|=1<<k;code.push_back(w);}
  vector<int> v;for(int j:t){int w=ym[j];for(int k=0;k<(int)o.size();k++)if(B[j][o[k]])w|=1<<(21+k);v.push_back(w);}sort(v.begin(),v.end());code.insert(code.end(),v.begin(),v.end());if(lo.empty()||code<lo)lo=code;
 };
 auto perms=[&](auto&&rec,int k)->void{
  if(k+1==(int)starts.size()){can();return;}int l=starts[k],h=starts[k+1];
  do{rec(rec,k+1);}while(next_permutation(o.begin()+l,o.begin()+h));
 };
 perms(perms,0);codes.insert(lo);canonct++;
}
