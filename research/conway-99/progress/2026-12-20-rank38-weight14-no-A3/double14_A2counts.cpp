#include<bits/stdc++.h>
using namespace std;using V=vector<int>;int pc(int m){return __builtin_popcount((unsigned)m);}struct Row{V ids,co;int low,hi;};
int main(int argc,char**av){int cl=argc>1?atoi(av[1]):-1,stop=argc>2?atoi(av[2]):1,limit=argc>3?atoi(av[3]):1000000;ifstream f("double14-A2forms.tsv");int id,C[21],G[21];while(f>>id){for(int&c:C)f>>c;for(int&g:G)f>>g;if(cl>=0&&id!=cl)continue;
 V m,hi;array<V,3>cost;ifstream e("double14-A2words-"+to_string(id)+".tsv");int h,u;while(e>>h>>u){m.push_back(h);hi.push_back(u);for(auto &v:cost){e>>u;v.push_back(u);}}int N=m.size();vector<Row> R;auto add=[&](int lo,int up,auto val){Row r;r.low=lo;r.hi=up;for(int j=0;j<N;j++)if(int a=val(j))r.ids.push_back(j),r.co.push_back(a);R.push_back(r);};
 add(78,78,[&](int a){return 1;});
 for(int a=0;a<21;a++)for(int b=a;b<21;b++){int cap=a==b?14-pc(G[a]):2-((G[a]>>b)&1)-pc(G[a]&G[b]);if(!cap)continue;
 add(cap,cap,[&](int j){return ((m[j]>>a)&(m[j]>>b)&1);});}
 for(int h=0;h<3;h++){int old=0;for(int j=0;j<21;j++)if(C[j]/2==h){int n=0;for(int k=0;k<21;k++)n+=int(C[k]/2!=h)*((G[j]>>k)&1);if(n==4)old|=1<<j;}int ep=0;for(int j=0;j<21;j++)if(old>>j&1)ep+=pc(G[j]&old);add(0,3-ep/2,[&](int j){return cost[h][j];});}
 vector<V>cn(N);for(int j=0;j<N;j++)for(int k=0;k<j;k++)if(pc(m[j]&m[k])>=3)cn[j].push_back(k),cn[k].push_back(j);
 long long nodes=0,sol=0;bool cut=false;V witness;
 auto dfs=[&](auto&&me,V lb,V ub)->bool{if(++nodes>limit){cut=1;return true;}bool ch=true;
 while(ch){ch=false;for(int j=0;j<N;j++)if(lb[j]>0)for(int k:cn[j])if(ub[k]>0){if(lb[k]>0)return false;ub[k]=0;ch=true;}
 for(auto &r:R){int l=0,h=0;for(int i=0;i<(int)r.ids.size();i++)l+=lb[r.ids[i]]*r.co[i],h+=ub[r.ids[i]]*r.co[i];if(l>r.hi||h<r.low)return false;
 int up=r.hi-l,lo=r.low-h;
 for(int i=0;i<(int)r.ids.size();i++){int j=r.ids[i],c=r.co[i];int mx=min(ub[j],lb[j]+up/c),mn=max(lb[j],ub[j]+((lo>=0)?(lo+c-1)/c:lo/c));if(mx<mn)return false;if(mx!=ub[j]||mn!=lb[j])ch=true;ub[j]=mx;lb[j]=mn;}}
 }
 int at=-1,nm=1000000;for(auto&r:R)if(r.low==r.hi){int n=0,j0=-1,need=r.low;for(int j:r.ids){if(lb[j]!=ub[j]){n++;if(j0<0||cn[j].size()>cn[j0].size())j0=j;}need-=lb[j];}if(!n)continue;if(n<nm){nm=n;at=j0;}}
 if(at<0){sol++;witness=lb;return sol==stop;}int a=lb[at],b=ub[at];for(int v=b;v>=a;v--){lb[at]=ub[at]=v;if(me(me,lb,ub))return true;}return false;};
 bool pass=dfs(dfs,V(N),hi);cout<<id<<" status "<<(cut?2:pass?1:0)<<" nodes "<<nodes<<" sols "<<sol<<" words "<<N<<endl;
 if(sol){ofstream o("double14-A2count-"+to_string(id)+".tsv");for(int i=0;i<N;i++)if(witness[i])o<<m[i]<<' '<<witness[i]<<'\n';}
 }}
