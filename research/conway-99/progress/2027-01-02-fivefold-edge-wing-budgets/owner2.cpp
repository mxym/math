#include <array>
#include <vector>
#include <bitset>
#include <cassert>
#include <cstdio>
#include <set>
#include <algorithm>
using namespace std;
struct V{array<int,5> v;int z,s,h,mask;};vector<V> A;long long calls;int best=0;vector<int> bestc;bitset<1600>E[1600];
void expand(vector<int>P,vector<int>&R){calls++;vector<int>ord,b,avail;int k=0;
 while(!P.empty()){k++;bitset<1600> banned;avail.clear();for(int i:P){if(banned[i]){avail.push_back(i);continue;}ord.push_back(i);b.push_back(k);banned|=E[i];}P=avail;}
 for(int j=ord.size()-1;j>=0;j--){if(R.size()+b[j]<=best)return;int i=ord[j];vector<int>Q;for(int t=0;t<j;t++)if(E[i][ord[t]])Q.push_back(ord[t]);R.push_back(i);if(R.size()>best){best=R.size();bestc=R;}if(!Q.empty())expand(Q,R);R.pop_back();}}
int main(){for(int i=0;i<1024;i++){int x=i,s=0,h=0,hm=0,q=0;array<int,5>v{};for(int k=0;k<5;k++){int b=(x>>(2*k))%4;v[k]=b==3?4:b;if(b==3){hm|=1<<k;h++;}s+=v[k];q+=v[k]*v[k];}if(h!=2&&h!=3)continue;for(int z=0;z<7;z++)if((z*z+3*q+4*s*s)%7==2)for(int m=hm;;m=(m-1)&hm){int mask=h==2?1024:0;for(int j=0;j<5;j++)if(hm>>j&1)mask|=1<<(2*j+((m>>j)&1));A.push_back({v,z,s,h,mask});if(m==0)break;}}
assert(A.size()<=1600);set<array<int,5>> done;
for(int i=0;i<A.size();i++)for(int j=0;j<i;j++){auto&a=A[i],&b=A[j];int u=__builtin_popcount((unsigned)(a.mask&b.mask));if(u>=2)continue;int t=a.z*b.z+4*a.s*b.s;for(int k=0;k<5;k++)t+=3*a.v[k]*b.v[k];t%=7;if(u==1?t==4:t<=2){E[i].set(j);E[j].set(i);}}
printf("domain %zu\n",A.size());fflush(stdout);
for(int t=0;t<2;t++){
 vector<pair<int,int>> mate;
 // complete mate matching on 10 labelled wings; after contracting each source pair, a 5-cycle or a 3-cycle+2-cycle.
 vector<int>cyc=t==0?vector<int>{5}:vector<int>{3,2};int off=0;for(int n:cyc){for(int k=0;k<n;k++)mate.push_back({2*(off+k)+1,2*(off+(k+1)%n)});off+=n;}
 int mx[2][6]{},ct[2][6]{};for(int a=0;a<243;a++){int u=a,r=0,ban=0;for(int k=0;k<5;k++){int q=u%3;u/=3;if(q){r++;ban|=1<<(2*k+q-1);}}
 vector<int>P,R;for(int i=0;i<A.size();i++){auto z=A[i].mask;if(z&ban || !(z&192))continue;bool live=true;for(auto[x,y]:mate)if((z>>x&1)&&(z>>y&1))live=false;if(live)P.push_back(i);}
 sort(P.begin(),P.end(),[&](int a,int b){return E[a].count()>E[b].count();});int b=!!(ban&192);best=mx[b][r];calls=0;expand(P,R);mx[b][r]=max(mx[b][r],best);ct[b][r]++;}
 printf("mate %d:",t);for(int b=0;b<2;b++)for(int k=0;k<=5;k++)printf(" %d/%d",mx[b][k],ct[b][k]);puts("");fflush(stdout);}
}
