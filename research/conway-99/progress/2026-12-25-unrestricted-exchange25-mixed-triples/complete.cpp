#include <cstdio>
#include <cstdint>
#include <cassert>
#include <iostream>
#include <algorithm>
#include <array>
#include <vector>
using namespace std;using U=uint32_t;
int wt(U x){return __builtin_popcount(x);}int bit(U x){return __builtin_ctz(x);}long long all[4][6]{};
int main(){int idx,j;U a,b;while(cin>>idx>>j>>a>>b){
 int mode=j+1;U A[22]{},R[3]{0,0,3u<<20},C[3];for(int i=0;i<20;i++)cin>>A[i];cin>>R[0]>>R[1];A[20]=a;A[21]=b;
 for(int i=0;i<20;i++)A[i]|=((a>>i&1)<<20)|((b>>i&1)<<21);
 for(int k=0;k<3;k++)C[k]=A[bit(R[k])]|A[bit(R[k]&(R[k]-1))];
 U cp[3][22]{};for(int i=0;i<22;i++)for(int k=0;k<i;k++){
  int lim=2-int(A[i]>>k&1)-wt(A[i]&A[k]);assert(lim>=0);
  cp[lim][i]|=1u<<k;cp[lim][k]|=1u<<i;
 }
 int H[22],nu[22];U active=0;int n=10-wt(C[2]),h=2-wt(a&b),stock[3]={6-wt(a)-h,6-wt(b)-h,h};
 for(int i=0;i<22;i++){nu[i]=12+8*(int(R[0]>>i&1)-int(C[0]>>i&1))+2*(wt(A[i]&R[0])-wt(A[i]&C[0]));H[i]=6+wt(A[i]&R[2])+4*(int(R[2]>>i&1)-int(C[2]>>i&1))-nu[i]/2-wt(A[i]&C[2]);assert(H[i]>=0);if(H[i])active|=1u<<i;}
 assert(stock[0]+stock[1]+stock[2]==n);
 U ban=R[0]|R[1]|(C[2]&~(C[0]&C[1]));U can=active&~ban&((1u<<20)-1);
 vector<pair<U,int>> lists[3];bool ok=true;
 for(int type=0;type<3;type++)if(stock[type]){
  U roots=(type+1)<<20;int k=wt(roots);if(roots&~active){ok=false;continue;}
  for(U t=can;;t=(t-1)&can){
   U q=t|roots;int ca=wt(t&C[0]),cb=wt(t&C[1]),uz=12-2*ca;bool good=ca==cb && uz>=0 && uz+wt(q)<=14;
   for(int p=0;p<2;p++)if(wt(t&(C[p]&~C[2]))+k!=4)good=false;
   for(U z=q;z&&good;z&=z-1){int i=bit(z);if(q&cp[0][i])good=false;}
   for(int i=0;i<22&&good;i++)if(wt(A[i]&q)+int(q>>i&1)>2)good=false;
   if(good)lists[type].push_back({q,uz});if(t==0)break;
  }if(lists[type].empty())ok=false;
 }
 all[mode][0]++;if(!ok)continue;all[mode][1]++;
 vector<int> order;for(int k=0;k<3;k++)for(int m=0;m<stock[k];m++)order.push_back(k);
 sort(order.begin(),order.end(),[&](int a,int b){if(lists[a].size()!=lists[b].size())return lists[a].size()<lists[b].size();return a<b;});
 int rem[22];copy(H,H+22,rem);U selected[10];int ulist[10],capacity[22][22]{};for(int i=0;i<22;i++)for(int f=0;f<22;f++)if(i!=f)capacity[i][f]=2-(A[i]>>f&1)-wt(A[i]&A[f]);
 bool hit=false;
 auto recur=[&](auto&&self,int pos,int ix)->void{
  if(pos==n){for(int i=0;i<22;i++)if(rem[i]!=0)return;hit=true;all[mode][3]++;
   cout<<idx<<" "<<j<<" "<<22+n;for(int k=0;k<3;k++)cout<<" "<<R[k];
   U rows[32]{};copy(A,A+22,rows);for(int k=0;k<n;k++){rows[22+k]=selected[k];for(U z=selected[k];z;z&=z-1)rows[bit(z)]|=1u<<(22+k);}
   for(int k=0;k<22+n;k++)cout<<" "<<rows[k];cout<<'\n';return;
  }
  int type=order[pos];for(int r=ix;r<(int)lists[type].size();r++){auto [q,uz]=lists[type][r];bool good=true;
   for(int i=0;i<22&&good;i++){
    int has=q>>i&1;if(rem[i]-has<0||rem[i]-has>n-pos-1)good=false;
    if(has)for(U z=q&((1u<<i)-1);z;z&=z-1)if(capacity[i][bit(z)]<1)good=false;
   }
   if(!good)continue;
   for(int k=0;k<pos;k++)if(wt(q&selected[k])>2)good=false;if(!good)continue;
   selected[pos]=q;ulist[pos]=uz;for(U z=q;z;z&=z-1){int x=bit(z);rem[x]--;for(U w=q&((1u<<x)-1);w;w&=w-1)capacity[x][bit(w)]--;}
   self(self,pos+1,pos+1<n&&order[pos+1]==type?r:0);
   for(U z=q;z;z&=z-1){int x=bit(z);rem[x]++;for(U w=q&((1u<<x)-1);w;w&=w-1)capacity[x][bit(w)]++;}
  }
 };recur(recur,0,0);all[mode][2]+=hit;
 }long long ex[3][4]={{98,98,31,226},{1976,1976,0,0},{1976,1976,0,0}};
 for(int i=0;i<3;i++)for(int j=0;j<4;j++)assert(all[i][j]==ex[i][j]);for(int k=0;k<4;k++){cerr<<k;for(auto x:all[k])cerr<<" "<<x;cerr<<'\n';}}
