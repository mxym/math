#include<cstdint>
#include<cstdio>
#include<algorithm>
#include<cassert>
#include<cstdlib>
#include<vector>
using namespace std;using U=uint64_t;int pc(U v){return __builtin_popcountll(v);}
int main(int argc,char**av){assert(argc==3);FILE*f=fopen(av[1],"r"),*o=fopen(av[2],"w");assert(f&&o);int ix;
 while(fscanf(f,"%d",&ix)==1){U g[38]{};for(auto &r:g){unsigned long long q;assert(fscanf(f,"%llx",&q)==1);r=q;}
  int cap[38][38]{};U bad[38]{};int degs[7]{};for(int i=0;i<38;i++)for(int j=0;j<38;j++){cap[i][j]=(i==j?14-pc(g[i]):2-((g[i]>>j)&1)-pc(g[i]&g[j]));assert(cap[i][j]>=0);if(i!=j&&!cap[i][j])bad[i]|=1ull<<j;}
  int ee=0,ell=0;for(int i=0;i<7;i++){int d=pc(g[31+i]>>31);ee+=d;ell+=d*(d-1)/2;}ee/=2;int spent=0;for(int i=14;i<=30;i++){int b=pc(g[i]>>31);spent+=b*(b-1)/2;}int sl=11-3*ee-ell-spent;assert(sl>=0);
  vector<U> out;int rows=0,low=999;for(int p=-1;p<7;p++)for(int n=-1;n<7;n++){
   if(min(p,n)<0&&p!=n)continue;int req=p<0?17:cap[p][7+n];if(!req)continue;
   U ss=p<0?0:(1ull<<p)|(1ull<<(7+n));int cnt=0;
   for(int tm=0;tm<2;tm++){int a=2-pc(ss&g[0])-tm,b=2-pc(ss&g[7])-tm;
    if(min(a,b)<0)continue;
    for(int x=0;x<256;x++)if(pc(x)==a)for(int y=0;y<256;y++)if(pc(y)==b){
     U w=ss|(U(tm)<<14)|(U(x)<<15)|(U(y)<<23);bool ok=1;
     for(U r=w;r;r&=r-1)if(bad[__builtin_ctzll(r)]&w){ok=0;break;}
     if(!ok)continue;for(int k=0;k<38;k++)if(pc(w&g[k])+((w>>k)&1)>2){ok=0;break;}if(!ok)continue;
     for(int d=0;d<128;d++){int de=pc(d);int fee=p<0?((de-1)*(de-2)/2):(de*(de-1)/2);if(fee>sl)continue;
      U m=w|(U(d)<<31);for(U r=U(d)<<31;r;r&=r-1)if(bad[__builtin_ctzll(r)]&m){ok=0;break;}
      if(!ok){ok=true;continue;}for(int k=0;k<38;k++)if(pc(m&g[k])+((m>>k)&1)>2){ok=0;break;}
      if(!ok){ok=true;continue;}out.push_back(m);cnt++;
     }}
   }rows++;low=min(low,cnt-req);
  }fprintf(o,"%d %zu %d\n",ix,out.size(),low);for(auto m:out)fprintf(o,"%llx ",(unsigned long long)m);fputs("\n",o);fflush(o);
 }
}
