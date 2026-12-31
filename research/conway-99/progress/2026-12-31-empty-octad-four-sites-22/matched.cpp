// Complete the b=22, eleven complementary pairs case.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
int p[11]={15,23}, degree_[11]={1,1}, both[256];
vector<int> rest;
long long counts[4];
int pc(int v){return __builtin_popcount((unsigned)v);}
void update(int s,int step){
 for(int a=s;a;a&=a-1)for(int b=a&(a-1);b;b&=b-1)
    both[(a&-a)|(b&-b)]+=step;
}
int supply(int s){
 int n=0;
 for(int a=s;a;a&=a-1)for(int b=a&(a-1);b;b&=b-1)
    n+=6-both[(a&-a)|(b&-b)];
 return n;
}
bool local(int s){
 // Neighbor multiplicities of the three perfect matchings of four labels.
 int a=s&-s,b=(s^a)&-(s^a),c=(s^a^b)&-(s^a^b),d=s^a^b^c;
 auto cap=[](int x,int y){return min(6-both[x],6-both[y]);};
 return cap(a|b,c|d)+cap(a|c,b|d)+cap(a|d,b|c)>=3;
}
void done(){
 counts[0]++;
 for(int i=0;i<8;++i)for(int j=0;j<i;j++)if(both[(1<<i)|(1<<j)]>6)return;
 counts[1]++;
 for(int i=0;i<11;i++)for(int j=0;j<i;j++){
  int allowance=2+(4-degree_[i])+(4-degree_[j]);
  for(int a:{p[i],p[i]^255}) for(int b:{p[j],p[j]^255})
    if(supply(a&b)>allowance)return;
 }
 counts[2]++;
 for(int i=0;i<11;i++)if(!local(p[i])||!local(p[i]^255))return;
 counts[3]++;
}
void dfs(int i,int start){
 if(i==11){done();return;}
 for(int k=start;k+11-i<=(int)rest.size();k++){
  int a=rest[k],d=0,delta[11]{};
  for(int j=0;j<i;j++)if(pc(a&p[j])&1){if(degree_[j]>=4){d=6;break;}d++;delta[j]=1;}
  if(d>4)continue;
  p[i]=a;degree_[i]=d;
  for(int j=0;j<i;j++)degree_[j]+=delta[j];
  update(a,1);update(a^255,1);dfs(i+1,k+1);update(a,-1);update(a^255,-1);
  for(int j=0;j<i;j++)degree_[j]-=delta[j];
 }
}
int main(){
 for(int i=1;i<128;i++) if(i!=15&&i!=23&&pc(i)==4)rest.push_back(i);
 for(int i:{15,23,240,232})update(i,1);
 dfs(2,0);
 for(auto n:counts)cout<<n<<" ";
 cout<<endl;
 return !(rest.size()==33 && counts[0]==23989 && counts[1]==17010 && counts[2]==1104 && counts[3]==0);
}
