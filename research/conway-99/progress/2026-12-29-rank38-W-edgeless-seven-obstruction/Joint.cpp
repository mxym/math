#include<bits/stdc++.h>
using namespace std;using u=uint32_t;int pc(u x){return __builtin_popcount(x);}int lo(u x){return __builtin_ctz(x);}constexpr u A22=(1u<<22)-1;
int gram[7][7]={{22,-6,-6,-6,-6,-6,-6},{-6,22,6,6,6,-6,-6},{-6,6,22,6,-6,6,-6},{-6,6,6,22,-6,-6,6},{-6,6,-6,-6,22,6,6},{-6,-6,6,-6,6,22,6},{-6,-6,-6,6,6,6,22}};
u P,B[7],G[22];int msp[7];int cap[22][22],need[22],totneed;long visited;int unknown,firstFail;int bit(int v,int i){return i?(v>>(6-i))&1:1-(v>>6);}
vector<vector<u>> pick[14];vector<u> cur;int grpidx;bool over=false;
bool donecover(int n){auto t=cur;while(n--)t.push_back(0);sort(t.begin(),t.end());pick[grpidx].push_back(t);if(pick[grpidx].size()>5000)over=true;return over;}
bool cover(vector<u>avail,int slots,bool zero){if(++visited>2000000){unknown=over=true;return 1;}if(totneed>8*slots||totneed<0||(!zero&&totneed<2*slots))return 0;if(totneed==0)return (slots==0||zero)&&donecover(slots);if(slots<=0)return 0;
 int ns[22]={};for(u m:avail)for(u t=m;t;t&=t-1)ns[lo(t)]+=pc(m)==2?2:1;int pivot=-1;for(int j=0;j<22;j++)if(need[j]){if(need[j]>slots||ns[j]<need[j])return 0;if(pivot<0||ns[j]-need[j]<ns[pivot]-need[pivot])pivot=j;}if(pivot<0)return 0;
 for(unsigned I=0;I<avail.size();I++){u w=avail[I];if(!(w>>pivot&1))continue;bool ok=1;for(u t=w;t;t&=t-1){int a=lo(t);if(need[a]==0){ok=0;break;}for(u z=w&((1u<<a)-1);z;z&=z-1)if(!cap[a][lo(z)]){ok=0;break;}}if(!ok)continue;
 u banned=0;totneed-=pc(w);for(u t=w;t;t&=t-1){int a=lo(t);if(--need[a]==0)banned|=1u<<a;for(u z=w&((1u<<a)-1);z;z&=z-1)cap[a][lo(z)]--;}
 vector<u>next;for(unsigned it=0;it<avail.size();it++)if(!(banned&avail[it])&&!(it<I&&(avail[it]>>pivot&1))&&pc(w&avail[it])<=2)next.push_back(avail[it]);cur.push_back(w);bool found=cover(next,slots-1,zero);cur.pop_back();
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
 visited=0;cur.clear();cover(ww,n,zero);return !pick[grpidx].empty();}

int degTo(int i,u w,int j){
 if(i/2==j/2)return 4-pc(w)/2;int sg= (gram[i/2][j/2]>0) ? 1:-1;
 if(sg!=(i%2==j%2?1:-1))return 0;
 return abs(pc(w&P&B[j/2])-pc(w&(A22^P)&B[j/2]));}
bool flow(const vector<unsigned>&A, const vector<unsigned>&B, const vector<int>&aa,const vector<int>&bb){
 int n=A.size(),m=B.size(),V=2+n+m,S=V-2,T=V-1,K[18][18]={},tot=0;for(int i=0;i<n;i++){K[S][i]=aa[i];tot+=aa[i];for(int j=0;j<m;j++)if(pc(A[i]&B[j])<2)K[i][j+n]=1;}if(tot!=accumulate(bb.begin(),bb.end(),0))return 0;
 for(int j=0;j<m;j++)K[n+j][T]=bb[j];while(tot){int prev[18],q[18],l=0,r=0;fill(prev,prev+V,-1);prev[S]=S;q[r++]=S;while(l<r&&prev[T]<0){int i=q[l++];for(int j=0;j<V;j++)if(prev[j]<0&&K[i][j]>0){prev[j]=i;q[r++]=j;}}if(prev[T]<0)return 0;int v=T;while(v!=S){int u=prev[v];K[u][v]--;K[v][u]++;v=u;}tot--;}return true;}
bool compatible(int i,const vector<u>&a,int j,const vector<u>&b){for(u x:a)for(u y:b)if(pc(x&y)>2)return 0;
 vector<int>aa,bb;for(u w:a)aa.push_back(degTo(i,w,j));for(u w:b)bb.push_back(degTo(j,w,i));return flow(a,b,aa,bb);}
vector<int>order;vector<pair<int,const vector<u>*>> chosen;long nodes;int peak;
bool solveAll(int l){peak=max(peak,l);if(l==14)return 1;if(++nodes>3000000){unknown=1;return 1;}int k=order[l];
 for(auto&opt:pick[k]){bool ok=true;for(auto&v:chosen)if(!compatible(k,opt,v.first,*v.second)){ok=false;break;}if(!ok)continue;
 for(u w:opt)for(u t=w;t;t&=t-1){int a=lo(t);for(u y=w&((1u<<a)-1);y;y&=y-1)if(--cap[a][lo(y)]<0)ok=false;}
 chosen.push_back({k,&opt});bool found=ok&&solveAll(l+1);chosen.pop_back();
 for(u w:opt)for(u t=w;t;t&=t-1){int a=lo(t);for(u y=w&((1u<<a)-1);y;y&=y-1)cap[a][lo(y)]++;}
 if(found)return 1;}
 return false;}
int main(){string line;int idx=0;while(getline(cin,line)){stringstream s(line);char c;s>>c>>P;memset(B,0,sizeof B);for(int j=0,w;j<22;j++){s>>w;for(int i=0;i<7;i++)B[i]|=(u)bit(w,i)<<j;}for(u &x:G)s>>x;
 for(int k=0;k<7;k++)msp[k]=pc(P&B[k]);for(int i=0;i<22;i++)for(int j=0;j<i;j++)cap[i][j]=2-int(G[i]>>j&1)-pc(G[i]&G[j]);unknown=0;int p=0;int sizes=0;over=false;for(;p<14;p++){grpidx=p;pick[p].clear();bool good=group(p/2,p%2?1:-1);if(over||!good)break;sort(pick[p].begin(),pick[p].end());pick[p].erase(unique(pick[p].begin(),pick[p].end()),pick[p].end());sizes=max(sizes,(int)pick[p].size());}
 chosen.clear();nodes=0;peak=0;order.resize(14);iota(order.begin(),order.end(),0);bool ans=0;if(!over&&p==14){sort(order.begin(),order.end(),[](int a,int b){return pick[a].size()<pick[b].size();});ans=solveAll(0);}
 cout<<idx++<<" "<<(over?2:(unknown?3:ans))<<" "<<p<<" "<<sizes<<" "<<peak<<" "<<nodes<<endl;}}
