#include <cstdio>
#include <cassert>
#include <array>
#include <vector>
#include <algorithm>
#include <map>
using namespace std;struct V{array<int,5> b;int r,mask,n;};vector<V>v;bool ok[1600][1600];vector<int>chosen;long long visits[8]{},leaves[5]{},matches[5]{};int targ=0,m=0;array<int,80>remote{};
bool pm(int*u,int Z){if(!Z)return true;int i=__builtin_ctz(Z);Z^=1<<i;for(int k=u[i]&Z;k;k&=k-1)if(pm(u,Z^(k&-k)))return true;return false;}
map<array<int,11>,int> profiles;
void done(){leaves[targ]++;int u[10];array<int,11>deg{};for(int i=0;i<10;i++){u[i]=1023^(3<<(2*(i/2)));deg[i]=1;}for(int i:chosen){int s=v[i].mask;for(int j=0;j<11;j++)if(s>>j&1){if(++deg[j]>4)return;if(j<10)u[j]&=~s;}}if(!pm(u,1023))return;matches[targ]++; int dr[12]{},nopp=0;for(int i=0;i<7;i++){auto&x=v[chosen[i]];for(int j=0;j<5;j++)if(x.b[j]!=4){int z=2-x.b[j];nopp+=z;dr[5+i]+=z;dr[j]+=z;}for(int j=0;j<i;j++){auto&y=v[chosen[j]];if(x.mask&y.mask)continue;int a=0,b=0,g=0;for(int k=0;k<5;k++){a+=x.b[k];b+=y.b[k];g+=x.b[k]*y.b[k];}int z=2-(3*g+4*a*b+x.r*y.r)%7;assert(z>=0);nopp+=z;dr[5+i]+=z;dr[5+j]+=z;}}assert(nopp<80);remote[nopp]++;sort(deg.begin(),deg.end());profiles[deg]++;}
void rec(int ne,int last, vector<int> const &P,vector<int>const&Q){int l=chosen.size();visits[l]++;if(l==7){done();return;}if((int)P.size()<targ-ne||(int)Q.size()<7-l-targ+ne)return;
 bool tw=ne<targ;auto&L=tw?P:Q;
 for(int i:L){if(i<=last)continue;vector<int>X,Y;for(int j:P)if(j>i && ok[i][j])X.push_back(j);for(int j:Q)if((tw||j>i)&&ok[i][j])Y.push_back(j);
 chosen.push_back(i);rec(ne+tw,tw && ne+1==targ?-1:i,X,Y);chosen.pop_back();}
}
int main(){for(int b=0;b<1024;b++){array<int,5>a{};int z=b,k=0,s=0,d=0,M=0;for(int t=0;t<5;t++){int p=z&3;z/=4;if(p==3)p=4;a[t]=p;k+=p==4;s+=p;d+=p*p;if(p==4)M|=1<<t;}if(k!=2&&k!=3)continue;for(int r=0;r<7;r++)if((3*d+4*s*s+r*r)%7==2){for(int h=M;;h=(h-1)&M){int mask=k==2?1024:0;for(int j=0;j<5;j++)if(M>>j&1)mask|=1<<(2*j+(h>>j&1));v.push_back({a,r,mask,k});if(!h)break;}}}
 int n=v.size();assert(n==1480);for(int i=0;i<n;i++)for(int j=0;j<i;j++){auto&x=v[i];auto&y=v[j];int a=0,b=0,p=0;for(int k=0;k<5;k++){a+=x.b[k];b+=y.b[k];p+=x.b[k]*y.b[k];}int h=__builtin_popcount(x.mask&y.mask);int t=(3*p+4*a*b+x.r*y.r)%7;ok[i][j]=ok[j][i]=h==1?t==4:h==0&&t<=2;}
 for(targ=0;targ<=4;targ++)for(int i=0;i<n;i++){auto &x=v[i];if(x.n!=(targ?2:3)||x.r>3||!is_sorted(x.b.begin(),x.b.end())||(x.mask&682))continue;
 vector<int>P,Q;for(int j=0;j<n;j++)if(ok[i][j]){if(v[j].n==2)P.push_back(j);else Q.push_back(j);}chosen={i};rec(int(targ>0),-1,P,Q);}
 assert(leaves[0]==40824 && leaves[1]==0 && leaves[2]==56 && leaves[3]==0 && leaves[4]==0);
 assert(matches[0]==0 && matches[1]==0 && matches[2]==56 && matches[3]==0 && matches[4]==0);
 int total=0;for(int i=0;i<80;i++)if(remote[i]){assert(i==13||i==15);printf("remote cancellations %d multiplicity %d\n",i,remote[i]);total+=remote[i];}assert(total==56);puts("PASS: every twelve-occupant ordinary edge avoids fivefold squares.");
}
