using U128=__uint128_t;int p128(U128 a){return __builtin_popcountll((unsigned long long)a)+__builtin_popcountll((unsigned long long)(a>>64));}
vector<uint64_t> h2raw[8];
void h2init(){
 for(int i=0;i<8;++i){
 h2raw[i].clear();int m=M[i],q[16];for(int v=0;v<16;++v)q[v]=2-(m>>v&1)-pc(G[v]&m);
 vector<int>c[8];for(int j=8;j<72;++j){int b=M[j];if(pc(b&m)>1)continue;bool ok=1;for(int k=m&b;k;k&=k-1)if(G[__builtin_ctz(k)]&(m|b))ok=0;for(int k=b;k;k&=k-1)if(!q[__builtin_ctz(k)])ok=0;if(ok)c[__builtin_ctz(b&255)].push_back(j);}
 auto rec=[&](auto&&self,int v,uint64_t sel)->void{
  if(v==8){for(int j=8;j<16;++j)if(q[j])return;h2raw[i].push_back(sel);return;}
  if(!q[v]){self(self,v+1,sel);return;}
  for(int j:c[v]){int t=__builtin_ctz(M[j]&65280);if(!q[t])continue;--q[t];uint64_t p=sel|(1ull<<(j-8));
   if(q[v]==1)self(self,v+1,p);else{assert(q[v]==2);for(int k:c[v])if(k>j&&M[k]!=M[j]){int u=__builtin_ctz(M[k]&65280);if(!q[u])continue;--q[u];self(self,v+1,p|(1ull<<(k-8)));++q[u];}}
   ++q[t];
  }
 };rec(rec,0,0);
 }
}
map<array<int,6>,int> domain[8];
vector<int> keys[8];
int multi,half,job;
void initkeys(){for(int t=0;t<8;t++){keys[t].clear();domain[t].clear();
 for(auto bits:h2raw[t]){array<int,6> pat;int u=0;for(auto v=bits;v;v&=v-1)pat[u++]=M[8+__builtin_ctzll(v)];assert(u==6);sort(pat.begin(),pat.end());
 if(!domain[t].count(pat))domain[t][pat]=domain[t].size();keys[t].push_back(domain[t][pat]);}}}
int flags[8][4096]={};
bool h2good(int S,int T,const array<A,4>&V){
 int cc[83]={};U128 tp[4]={};
 for(int k=0;k<2*multi;++k)for(int m:V[k]){int j=0;for(;j<83;++j)if(!cc[j]&&((j<72?M[j]:0)==m))break;if(j==83)return false;cc[j]=1+k;tp[k]|=U128(1)<<j;}
 U128 blind[16];int bn=0;for(int j=72;j<83;++j)if(cc[j])blind[bn++]=U128(1)<<j;vector<U128>bs;
 for(int x=0;x<1<<bn;++x)if(pc(x)<=4&&4-pc(x)<=11-bn){U128 m=0;for(int l=x;l;l&=l-1)m|=blind[__builtin_ctz(l)];bs.push_back(m);}
 vector<int> bmasks[2];for(int ei=0;ei<2;ei++){int i=3+ei*4;int tar[2][2]={{10,13},{1,9}};int keyneed=tar[job][ei];int m=M[i];int aa=pc(m&T&255),bb=pc(m&S&65280),aa1=2-aa,bb1=2-bb;
 int kh=0;int flag=1<<((multi-1)*9+half);for(uint64_t hy:h2raw[i]){int key=keys[i][kh++];if(key!=keyneed)continue;U128 h=U128(hy)<<8;for(U128 b:bs){U128 z=h|b;bool good=1;int c[4];for(int k=0;k<4;++k)c[k]=p128(z&tp[k]);
  for(int t=0;t<multi;++t){int sign=cc[i]==2*t+1?1:cc[i]==2*t+2?-1:0;int a=aa+c[2*t],d=bb+c[2*t+1];
   if(a-d!=-4*sign){good=0;break;}
   if(sign){if((sign>0?a:d)!=0||(sign>0?d:a)!=4)good=0;}else if(a>3)good=0;
   if(aa1+c[2*t+1]-(bb1+c[2*t])!=4*sign)good=0;
   if(sign){if((sign<0?aa1+c[2*t+1]:bb1+c[2*t])!=0)good=0;}else if(aa1+c[2*t+1]>3)good=0;
  }
  if(good)bmasks[ei].push_back((unsigned)(b>>72));
 }}
 
 }
 for(int a:bmasks[0])for(int b:bmasks[1]){int n=2-pc(a&b);int t=4-pc(a),u=4-pc(b);if(n>=max(0,t+u-(11-bn))&&n<=min(t,u))return true;}return false;
}
