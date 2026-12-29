#include<bits/stdc++.h>
using namespace std;using u=uint32_t;int pc(u x){return __builtin_popcount(x);}int lo(u x){return __builtin_ctz(x);}constexpr u A22=(1u<<22)-1;
int gram[7][7]={{22,-6,-6,-6,-6,-6,-6},{-6,22,6,6,6,-6,-6},{-6,6,22,6,-6,6,-6},{-6,6,6,22,-6,-6,6},{-6,6,-6,-6,22,6,6},{-6,-6,6,-6,6,22,6},{-6,-6,-6,6,6,6,22}};
u P,B[7],G[22];int msp[7];int cap[22][22],need[22],totneed;long visited;int unknown,firstFail;int bit(int v,int i){return i?(v>>(6-i))&1:1-(v>>6);}
bool cover(vector<u>avail,int slots,bool zero){if(++visited>200000){unknown=1;return 1;}if(totneed>8*slots||totneed<0||(!zero&&totneed<2*slots))return 0;if(totneed==0)return slots==0||zero;if(slots<=0)return 0;
 int ns[22]={};for(u m:avail)for(u t=m;t;t&=t-1)ns[lo(t)]+=pc(m)==2?2:1;int pivot=-1;for(int j=0;j<22;j++)if(need[j]){if(need[j]>slots||ns[j]<need[j])return 0;if(pivot<0||ns[j]-need[j]<ns[pivot]-need[pivot])pivot=j;}if(pivot<0)return 0;
 for(unsigned I=0;I<avail.size();I++){u w=avail[I];if(!(w>>pivot&1))continue;bool ok=1;for(u t=w;t;t&=t-1){int a=lo(t);if(need[a]==0){ok=0;break;}for(u z=w&((1u<<a)-1);z;z&=z-1)if(!cap[a][lo(z)]){ok=0;break;}}if(!ok)continue;
 u banned=0;totneed-=pc(w);for(u t=w;t;t&=t-1){int a=lo(t);if(--need[a]==0)banned|=1u<<a;for(u z=w&((1u<<a)-1);z;z&=z-1)cap[a][lo(z)]--;}
 vector<u>next;for(unsigned it=0;it<avail.size();it++)if(!(banned&avail[it])&&!(it<I&&(avail[it]>>pivot&1))&&pc(w&avail[it])<=2)next.push_back(avail[it]);bool found=cover(next,slots-1,zero);
 for(u t=w;t;t&=t-1){int a=lo(t);need[a]++;for(u z=w&((1u<<a)-1);z;z&=z-1)cap[a][lo(z)]++;}totneed+=pc(w);if(found)return true;}
 return false;}
bool group(int i,int sig){u U=P&(sig<0?B[i]:~B[i]),V=(A22^P)&(sig>0?B[i]:~B[i]);int n=sig>0?9-msp[i]:msp[i]-2; // eligible q*s_i = -sig
 totneed=0;for(int j=0;j<22;j++){need[j]=((U|V)>>j&1)?pc(G[j]&((B[i]>>j&1)?(A22^B[i]):B[i])):0;totneed+=need[j];if(!need[j]){U&=~(1u<<j);V&=~(1u<<j);}}
 if(totneed>8*n)return 0;bool zero=7-n>=4;
 vector<u>ww;for(u x=U;x;x=(x-1)&U){int h=pc(x);if(h>4||4-h>7-n)continue;
 for(u y=V;y;y=(y-1)&V){if(pc(y)!=h)continue;u w=x|y;bool ok=1;for(int v=0;v<22;v++)if(pc(w&G[v])>2-int(w>>v&1)){ok=0;break;}if(!ok)continue;
 for(u t=w;t;t&=t-1){int a=lo(t);for(u z=w&((1u<<a)-1);z;z&=z-1)if(!cap[a][lo(z)]){ok=0;break;}if(!ok)break;}if(!ok)continue;
 int d=4+h;for(int k=0;k<7;k++)if(k!=i){int val=pc(x&B[k])-pc(y&B[k]);int gs=(gram[i][k]>0?1:-1)*sig;if(val*gs>0||abs(val)>(gs>0?9-msp[k]:msp[k]-2)){ok=0;break;}d+=abs(val);}if(!ok||d>14)continue;
 ww.push_back(w);}}
 visited=0;return cover(ww,n,zero);}
int main(){string line;int idx=0;while(getline(cin,line)){stringstream s(line);char c;s>>c>>P;memset(B,0,sizeof B);for(int j=0,w;j<22;j++){s>>w;for(int i=0;i<7;i++)B[i]|=(u)bit(w,i)<<j;}for(u &x:G)s>>x;
 for(int k=0;k<7;k++)msp[k]=pc(P&B[k]);for(int i=0;i<22;i++)for(int j=0;j<i;j++)cap[i][j]=2-int(G[i]>>j&1)-pc(G[i]&G[j]);unknown=0;int p=0;for(;p<14;p++)if(!group(p/2,p%2?1:-1))break;
 cout<<idx++<<" "<<p<<" "<<unknown<<"\n";if(idx%256==0)cout<<flush;}}
