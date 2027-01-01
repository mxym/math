#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using namespace std;using A=array<int,12>;using V=vector<int>;int N[24];A input;int pc(int x){return __builtin_popcount((unsigned)x);}int lo(int x){return __builtin_ctz((unsigned)x);}
A key(V part){
 for(;;){V q;
  for(int C:part){
   vector<pair<array<unsigned char,24>,int>> tx;
   for(int b=C;b;b&=b-1){int i=lo(b);array<unsigned char,24> sig{};for(int j=0;j<(int)part.size();j++)sig[j]=pc(part[j]&N[i]);tx.push_back({sig,i});}
   sort(tx.begin(),tx.end());int n=0;array<unsigned char,24>last{};
   for(auto&kv:tx){if(!n||last!=kv.first){q.push_back(0);last=kv.first;}q.back()|=1<<kv.second;n++;}
  }bool same=q.size()==part.size();part.swap(q);if(same)break;
 }
 int k=-1;for(int i=0;i<(int)part.size();i++)if((part[i]&4095)&&pc(part[i])>1&&(k<0||pc(part[i])<pc(part[k])))k=i;
 if(k<0){A R{};int j=0;for(int c:part)if(c&4095){int f=lo(c);for(int l=0;l<12;l++)R[l]|=((input[l]>>f)&1)<<j;j++;}assert(j==12);sort(R.begin(),R.end());return R;}
 A best;best.fill(4096);for(int b=part[k];b;b&=b-1){int i=lo(b);V q=part;q[k]^=1<<i;q.insert(q.begin()+k,1<<i);best=min(best,key(q));}return best;
}
int main(){set<A>out;for(int z;cin>>z;){input[0]=z;for(int i=1;i<12;i++)assert(cin>>input[i]);fill(N,N+24,0);for(int i=0;i<12;i++){assert(pc(input[i])==3);N[i+12]=input[i];for(int b=input[i];b;b&=b-1)N[lo(b)]|=1<<(12+i);}out.insert(key({4095,4095<<12}));}for(auto&r:out){for(int i=0;i<12;i++)cout<<(i?" ":"")<<r[i];cout<<"\n";}}
