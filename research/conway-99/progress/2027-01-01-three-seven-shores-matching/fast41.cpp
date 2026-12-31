#include <bits/stdc++.h>
using namespace std;typedef unsigned long long U;int pop(U v){return __builtin_popcountll(v);}int h,x,n[128],M[41][41];U a[41],nz[41];struct Sig {U v,zero,id;int tag; vector<int> pos;};
int one(){x+=21;memset(nz,0,sizeof(nz));for(int i=0;i<41;i++)for(int j=0;j<41;j++){M[i][j]=2+12*(i==j)-int(a[i]>>j&1)-pop(a[i]&a[j]);assert(M[i][j]>=0);if(M[i][j])nz[i]|=1ULL<<j;}
 vector<Sig> V;map<U,int> tags;for(int i=0;i<41;i++)if(a[x]>>i&1)for(int j=i+1;j<41;j++)if((a[x]>>j&1)&&M[i][j]){assert(M[i][j]==1);tags[(1ULL<<i)|(1ULL<<j)]=tags.size();}
 assert(tags.size()==58);
 vector<int>bs[12];for(int p=0;p<2048;p++)bs[pop(p)].push_back(p);
 U low=(1ULL<<21)-1,mask=(1ULL<<41)-1;
 for(int i=0;i<7;i++)for(int j=7;j<14;j++)for(int k=14;k<21;k++){int ct=(i==0)+(j==7)+(k==14);if(ct>1)continue;
 U q=(1ULL<<i)|(1ULL<<j)|(1ULL<<k);if(q==(a[39]&low)||q==(a[40]&low))continue;
 for(int d=0;d<128;d++)if(n[d]){U w=q|(U(d)<<21);U ok=mask;for(U v=w;v;v&=v-1)ok&=nz[__builtin_ctzll(v)];if(w&~ok)continue;
 for(int p:bs[1+ct+pop(d)]){U st=w|(U(p)<<28);if(st&~ok)continue;U avail=ok;for(int v=p;v;v&=v-1)avail&=nz[28+__builtin_ctz(v)];if(st&~avail)continue;
 for(int z=0;z<4;z++){U u=st|(U(z)<<39);if(u&~avail)continue;if(z==3&&!M[39][40])continue;U id=u&a[x];if(!tags.count(id))continue;U zero=0;bool yes=true;
 for(int l=0;l<41;l++){int r=2-int(u>>l&1)-pop(u&a[l]);if(r<0){yes=false;break;}if(!r)zero|=1ULL<<l;}
 if(yes){Sig v={u,zero,id,tags[id],{}};for(U s=u;s;s&=s-1)v.pos.push_back(__builtin_ctzll(s));V.push_back(v);}
 }} }}
 int orig=V.size();vector<int>L(orig);iota(L.begin(),L.end(),0);int rounds=0;
 while(L.size()){
 U any[41][41]={}, all[41][41]={},common[58],used=0,full=(1ULL<<58)-1;fill(common,common+58,mask);
 for(int t:L){auto&v=V[t];U tag=1ULL<<v.tag;used|=tag;common[v.tag]&=v.v;for(int i:v.pos)for(int j:v.pos)any[i][j]|=tag;}
 if(used!=full){L.clear();rounds++;break;}
 for(int t=0;t<58;t++)for(U v=common[t];v;v&=v-1)for(U u=common[t];u;u&=u-1)all[__builtin_ctzll(v)][__builtin_ctzll(u)]|=1ULL<<t;
 bool impossible=false;U force[58]={},ban[58][41]={};
 for(int i=0;i<41;i++)for(int j=0;j<=i;j++){
 int aa=pop(any[i][j]),bb=pop(all[i][j]);int m=M[i][j];if(aa<m||bb>m){impossible=true;break;}
 if(aa==m)for(U z=any[i][j];z;z&=z-1)force[__builtin_ctzll(z)]|=(1ULL<<i)|(1ULL<<j);
 if(bb==m)for(U z=any[i][j]&~all[i][j];z;z&=z-1)ban[__builtin_ctzll(z)][i]|=1ULL<<j;
 }if(impossible){L.clear();rounds++;break;}
 vector<int>tmp;for(int t:L){auto &v=V[t];if(force[v.tag]&~v.v)continue;bool yes=true;for(int i:v.pos)if(ban[v.tag][i]&v.v){yes=false;break;}if(yes)tmp.push_back(t);}
 if(tmp.size()!=L.size()){L.swap(tmp);rounds++;continue;}
 vector<int>nL;for(int t:L){auto &v=V[t];int co[41][41]={},r[41]={};U masktags=1ULL<<v.tag;
 for(int s:L){auto &w=V[s];if(w.id==v.id)continue;int sh=pop(w.v&v.v);if(sh>2)continue;masktags|=1ULL<<w.tag;
 auto &P=w.pos;for(int b:P)for(int c:P)co[b][c]++;
 if(sh<=1 && !(w.v&v.zero)&&!(v.v&w.zero))for(int b:P)r[b]++;
 }
 if(pop(masktags)!=58)continue;bool ok=true;for(int i=0;i<41&&ok;i++){if(r[i]<2-int((v.v>>i)&1)-pop(v.v&a[i]))ok=false;for(int j=0;j<=i;j++)if(co[i][j]<M[i][j]-int((v.v>>i)&(v.v>>j)&1LL)){ok=false;break;}}
 if(ok)nL.push_back(t);}if(nL.size()==L.size())break;L.swap(nL);rounds++;}
 cout<<h<<" "<<orig<<" "<<rounds<<" "<<L.size()<<"\n";return L.size();
}
int main(){while(cin>>h>>x){for(auto&v:a)cin>>v;for(auto&t:n)cin>>t; one();}}
