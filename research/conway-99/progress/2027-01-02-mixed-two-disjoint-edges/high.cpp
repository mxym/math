#include<bits/stdc++.h>
using namespace std;using U=uint64_t;static U bit(int i){return 1ULL<<i;}static int lo(U v){return __builtin_ctzll(v);}static int pc(U v){return __builtin_popcountll(v);}

int main(int argc,char**argv){int cnt=0,last=argc>1?atoi(argv[1]):-1,begin=argc>2?atoi(argv[2]):0,mode=argc>3?atoi(argv[3]):0,bud=argc>4?atoi(argv[4]):100000000;int F[14],D[16];for(auto &v:F)cin>>v;for(auto &v:D)cin>>v;
 int typ,b0,key,host,w,ft[14],H[8];while(cin>>typ>>b0>>key>>host>>w){for(auto &m:ft)cin>>m;for(auto&m:H)cin>>m;int id=cnt++;if(id<begin||last>=0&&id>=last)continue;
 U g[46]{},fp=0,fm=0,hi=0;int idx[14],n=16;for(int i=0;i<16;i++)g[i]=D[i];auto edge=[&](int i,int j){g[i]|=bit(j);g[j]|=bit(i);};
 for(int i=0;i<14;i++){int m=ft[i],u=idx[i]=m<0?-1-m:n++;if(m>=0){for(U a=m;a;a&=a-1)edge(u,lo(a));if(pc(m)==4)hi|=bit(u);}
 (i<7?fp:fm)|=bit(u);}assert(n==26);U fs=fp|fm;
 for(int i=0;i<14;i++)for(int j=0;j<i;j++)if(F[i]>>j&1)edge(idx[i],idx[j]);
 int b=!b0,lim=0;int ht[2]{};for(int i=0;i<14;i++)if(ft[i]==0)ht[i>=7]++;
 int already=0;for(U s=hi;s;s&=s-1)if(!(g[lo(s)]&fs))already++;
 int maxH=(b?3:4)-max(ht[0],ht[1]),minH=b?0:3;
 long long complete=0,sum=0;bool any=false,over=false;long long hit[20]{};
 {vector<vector<U>>opts;
 for(int m:H){if(find(ft,ft+14,m)!=ft+14)continue;int u=n++;g[u]=m;for(U v=m;v;v&=v-1)g[lo(v)]|=bit(u);hi|=bit(u);}
 for(int u=26;u<n;u++){int m=g[u]&65535;vector<U>o;auto maybe=[&](U q){if((q&65535)!=(m&fs)||q&hi)return;U t=q|m;for(int i=0;i<26;i++)if(pc(g[i]&t)>2-int(t>>i&1))return;o.push_back(q&~65535ULL);};if(!(w&m))maybe(0);for(U pp=fp;pp;pp&=pp-1)for(U mm=fm;mm;mm&=mm-1)maybe((pp&-pp)|(mm&-mm));opts.push_back(o);}
 auto go=[&](auto&&self,int k,int blind)->void{if(over||mode==0&&any)return;if(++sum>bud){over=true;return;}
 if(blind>maxH||blind+n-k<minH)return;
 if(k==n){complete++;int res=0;hit[res]++;if(res==0){any=true;if(mode==2){cout<<"LIVE "<<id<<" "<<fp<<" "<<fm<<" "<<n;for(int i=0;i<n;i++)cout<<" "<<g[i];cout<<"\n";}}return;}
 U prev=g[k];for(U q:opts[k-26]){g[k]=prev|q;for(U s=q;s;s&=s-1)g[lo(s)]|=bit(k);bool ok=true;
 for(int i=0;i<n&&ok;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])>2-int(g[i]>>j&1)){ok=false;break;}
 if(ok)self(self,k+1,blind+!(g[k]&fs));for(U s=q;s;s&=s-1)g[lo(s)]^=bit(k);if(over||mode==0&&any)break;}
 g[k]=prev;};go(go,26,already);}
 cout<<"END "<<id<<" "<<typ<<" "<<b0<<" "<<key<<" "<<host<<" "<<sum<<" "<<complete<<" "<<any<<" "<<over<<"\n"<<flush;}
}
