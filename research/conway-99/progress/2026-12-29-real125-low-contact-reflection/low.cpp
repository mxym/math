#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using M=array<U,37>; int pc(U t){return __builtin_popcountll(t);}int I(U t){return __builtin_ctzll(t);}const U P=15|(7ull<<14),N=((1ull<<25)-1)^P;
struct Y{int id,e;array<int,13> b;M a;U G,F,H,PR,S;
 void make(int ee,int rev){
  e=ee;G=3ull<<(17+2*(1-e));F=3ull<<(2*(1-e));H=3ull<<(17+2*e);PR=7ull<<14;S=(1ull<<(5-e))|(3ull<<(21+2*(1-e)));
  int k=0;b[k++]=2*e;b[k++]=2*e+1;b[k++]=4+e;
  for(U m:{rev?G:F,rev?F:G,rev?S:PR,rev?PR:S})for(U s=m;s;s&=s-1)b[k++]=I(s);assert(k==13);
 }
 string sig(array<int,13> w)const{string s(13,0);for(int i=0;i<13;i++)for(int j=0;j<i;j++)if(a[w[i]]>>w[j]&1)s[(i*(i-1)/2+j)/8]|=1u<<((i*(i-1)/2+j)%8);return s;}
}; struct Mid{
 M a; U in[2]={},ps[2]={},ns[2]={}; int lft[37]={},rq[37][2]={},tx[37]={}; U bins[2][2]={}; int x[2];bool ready=true;int strict=1;long long nodes=0;
 int cost(int i,int j)const{return 2-int(a[i]>>j&1)-pc(a[i]&a[j]);}
 bool setup(const Y&o,const Y&q,const array<int,13>&w){a=o.a;int mp[25];fill(mp,mp+25,-1);for(int i=0;i<13;i++)mp[w[i]]=o.b[i];
  U known=0;int n=25;for(int i=0;i<25;i++){if(mp[i]<0)mp[i]=n++;else known|=1ull<<mp[i];}
  x[0]=o.b[0];x[1]=o.b[1];ps[0]=P;ns[0]=N;for(int i=0;i<25;i++){int ii=mp[i];if(P>>i&1)ps[1]|=1ull<<ii;else ns[1]|=1ull<<ii;for(U s=q.a[i];s;s&=s-1)a[ii]|=1ull<<mp[I(s)];}
  for(int p=0;p<2;p++){in[p]=(ps[p]|ns[p])&~known; for(U t=in[p];t;t&=t-1){int i=I(t);tx[i]=p;int side=(a[i]>>x[1])&1;if(pc(a[i]&((1ull<<x[0])|(1ull<<x[1])))!=1)return false;bins[p][side]|=1ull<<i;}}
  for(int i=0;i<37;i++)for(int j=0;j<i;j++)if(cost(i,j)<0)return false;
  for(int i=0;i<37;i++){if(known>>i&1){for(int k=0;k<2;k++)if(i!=x[k]&&cost(i,x[k])!=0)return false;}
   else {int k=tx[i];int need=2+pc(a[i]&ps[1-k])-pc(a[i]&ns[1-k]);for(int z=0;z<2;z++)rq[i][z]=cost(i,x[z]);if(need!=rq[i][0]+rq[i][1]||rq[i][0]>1||rq[i][1]>1)return false;}
  }
  for(int p=0;p<2;p++){int q=0;for(int i=0;i<37;i++)if(!(ps[p]>>i&1)&&!(ns[p]>>i&1)){int dp=pc(a[i]&ps[p]);if(dp>2)return false;if(dp==2)q++;}if(q>2)return false;}
  for(int k=0;k<2;k++)for(int l=0;l<2;l++){int n=0,m=0;for(U t=bins[0][k];t;t&=t-1)n+=rq[I(t)][l];for(U t=bins[1][l];t;t&=t-1)m+=rq[I(t)][k];if(n!=m)return false;}
  return true;
 }
 bool ad(int i,int j)const{if(pc(a[i]&a[j])>1)return false;for(U s=a[i];s;s&=s-1)if(cost(I(s),j)<=0)return false;for(U s=a[j];s;s&=s-1)if(cost(I(s),i)<=0)return false;return true;}
 bool rec(){nodes++;U best=0;int bi=-1,bj=-1,nn=99,ki=0;for(int k=0;k<2;k++)for(U t=bins[0][k];t;t&=t-1){int i=I(t);for(int l=0;l<2;l++)if(rq[i][l]){
    U cand=0;for(U r=bins[1][l];r;r&=r-1){int j=I(r);if(rq[j][k]&&ad(i,j))cand|=1ull<<j;}int s=pc(cand);if(!s)return false;if(s<nn){nn=s;bi=i;bj=l;best=cand;ki=k;}
  }}
  if(!best)return true;for(;best;best&=best-1){int j=I(best);rq[bi][bj]--;rq[j][ki]--;a[bi]|=1ull<<j;a[j]|=1ull<<bi;bool y=rec();a[bi]^=1ull<<j;a[j]^=1ull<<bi;rq[bi][bj]++;rq[j][ki]++;if(y)return true;}
  return false;
 }
};
int main(int c,char**v){
 int id;M a={};vector<Y> yy;map<string,vector<pair<int,array<int,13>>>>pool;
 while(cin>>id){for(int i=0;i<25;i++)cin>>a[i];int h=0,j=0;for(U t=N;t;t&=t-1){int i=I(t);if(pc(a[i]&N)>1)h++;for(U r=(t&(t-1))&a[i];r;r&=r-1)if(a[i]&a[I(r)]&P)j++;}
  for(int e=0;e<2;e++){U red=((a[2*e]|a[2*e+1])&N)&~(1ull<<(4+e));int b=0;for(U v=red;v;v&=v-1)b+=pc(a[I(v)]&red);if(b!=2)continue;Y y;y.a=a;y.id=id;y.make(e,1);auto w=y.b;int ii=yy.size();
   do{do{do{do{do{pool[y.sig(w)].push_back({ii,w});}while(next_permutation(w.begin()+10,w.end()));}while(next_permutation(w.begin()+7,w.begin()+10));}while(next_permutation(w.begin()+5,w.begin()+7));}while(next_permutation(w.begin()+3,w.begin()+5));}while(next_permutation(w.begin(),w.begin()+2));
   y.make(e,0);yy.push_back(y);}}
 int gl=0,co=0,pa=0;long long nodes=0;set<pair<int,int>>arcs;for(int ai=0;ai<int(yy.size());ai++){auto &o=yy[ai];auto &b=pool[o.sig(o.b)];int a0=0,a1=0,a2=0;
  for(auto &[idx,w]:b){auto&q=yy[idx];Mid m;gl++;a0++;if(!m.setup(o,q,w))continue;co++;a1++;bool pass=m.rec();nodes+=m.nodes;if(pass){arcs.insert({ai,idx^1});pa++;a2++;}}
  cout<<"R "<<ai<<" "<<o.id<<" "<<o.e<<" "<<a0<<" "<<a1<<" "<<a2<<"\n"<<flush;}
 cerr<<"TOTAL "<<yy.size()<<" "<<gl<<" "<<co<<" "<<pa<<" "<<nodes<<" arcs "<<arcs.size()<<endl;
 for(auto[i,j]:arcs)cout<<"E "<<i<<" "<<j<<'\n';
}
