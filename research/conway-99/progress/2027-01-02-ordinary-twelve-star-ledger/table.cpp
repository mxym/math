#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
#include <map>
#include <tuple>
#include <cstring>
using namespace std; using U=unsigned long long; using V=vector<int>;using A=array<int,12>;
int fmod(int a){return (a%7+7)%7;}int pop(int a){return __builtin_popcount((unsigned)a);}
int pc(U a){return __builtin_popcountll(a);}int lo(int a){return __builtin_ctz((unsigned)a);}int G[12][12],S[12],idx[6],H[6][6],Z[6][12];int n=12;
bool base(int T){int c=0;for(int i=0;i<n;i++)if(T>>i&1)idx[c++]=i;
 int a[6][12]{},in[]={0,1,4,5,2,3,6};for(int i=0;i<6;i++){for(int j=0;j<6;j++)a[i][j]=fmod(G[idx[i]][idx[j]]);a[i][6+i]=1;}
 for(int i=0;i<6;i++){int j=i;while(j<6&&!a[j][i])j++;if(j==6)return false;
 for(int k=0;k<12;k++)swap(a[i][k],a[j][k]);int u=in[a[i][i]];
 for(int k=0;k<12;k++)a[i][k]=a[i][k]*u%7;
 for(int j=0;j<6;j++)if(j!=i){int u=a[j][i];for(int k=0;k<12;k++)a[j][k]=(a[j][k]+49-u*a[i][k])%7;}}
 for(int i=0;i<6;i++){for(int j=0;j<6;j++)H[i][j]=a[i][6+j];for(int j=0;j<n;j++){int v=0;for(int k=0;k<6;k++)v+=H[i][k]*G[idx[k]][j];Z[i][j]=v%7;}}
 return true;
}
bool pm(const A&m,int b=4095){if(!b)return true;int i=lo(b);b^=1<<i;
 for(int w=b&~m[i];w;w&=w-1)if(pm(m,b^(w&-w)))return true;return false;}
A add(A m,int b){b&=4095;for(int w=b;w;w&=w-1)m[lo(w)]|=b;return m;}
bool ok(int r,int v){return r==0?(v<=2||v==6):r==1?v<=2:r==2?v==4:false;}
struct C{int mask,vec;};struct F{array<int,6>x,y;array<int,12>w;};vector<C>Cs;vector<F>Fs;vector<vector<bool>>edge;int best,nodes;V bestV,chosen;
#include "keyledger.inc"
map<array<int,4>,pair<int,int>> hist;
void clique(V left,const A&m){nodes++;if(!ledger())return;
 int ar[18],n=0,mx[14]{},k=0,pay=0;L tot=0;for(int i=0;i<12;i++)ar[n++]=S[i]|8192;for(int i:chosen)ar[n++]=Cs[i].mask;
 for(int i=0;i<n;i++){k|=ar[i];tot|=bits[ar[i]];for(int j=0;j<i;j++)pay+=(pop(ar[i]&ar[j])==2);for(int b=ar[i]&8191;b;b&=b-1)mx[lo(b)]++;}
 array<int,4> key{n,pop(k),pp(tot)-n,*max_element(mx,mx+13)};
 if(!hist.count(key))hist[key]={1000,0};auto&t=hist[key];t.first=min(t.first,pay);t.second=max(t.second,pay);
 if(chosen.size()==5)return;
 if((int)chosen.size()>best){best=chosen.size();bestV=chosen;}
 V order,color,unused=left;int c=0;
 while(!unused.empty()){c++;V cur,rest;for(int i:unused){bool can=true;for(int j:cur)if(edge[i][j]){can=false;break;}if(can){cur.push_back(i);order.push_back(i);color.push_back(c);}else rest.push_back(i);}unused.swap(rest);}
 for(int t=int(order.size())-1;t>=0;t--){
  
  int i=order[t];auto m2=add(m,Cs[i].mask);if(!pm(m2))continue;
  V v;for(int k=0;k<t;k++)if(edge[i][order[k]])v.push_back(order[k]);
  chosen.push_back(i);clique(v,m2);chosen.pop_back();
 }
}
int solve(){
 bool six=false;for(int T=0;T<(1<<n);T++)if(pop(T)==6&&base(T)){six=true;break;}
 if(!six)return -1;
 A m{};for(int i=0;i<12;i++)m[i]=1<<i;for(int i=0;i<n;i++)m=add(m,S[i]);assert(pm(m));
 Fs.clear();Cs.clear();
 for(int l=0;l<117649;l++){F f;int u=l;for(auto&z:f.x){z=u%7;u/=7;}
 int q=0;for(int i=0;i<6;i++){int v=0;for(int j=0;j<6;j++)v+=H[i][j]*f.x[j];f.y[i]=v%7;q+=f.y[i]*f.x[i];}if(q%7!=2)continue;
 for(int i=0;i<n;i++){int v=0;for(int j=0;j<6;j++)v+=Z[j][i]*f.x[j];f.w[i]=v%7;}Fs.push_back(f);}
 for(int e=0;e<4096;e++){int k=pop(e);if(k!=3&&k!=4)continue;int r[12];bool valid=true;
 for(int i=0;i<n;i++){r[i]=pop(S[i]&e);if(r[i]>2){valid=false;break;}}
 if(!valid||!pm(add(m,e)))continue;
 int em=e|(k==3?4096:0);
 for(int j=0;j<(int)Fs.size();j++){bool a=true;int extra=0,both=0;for(int i=0;i<n;i++){int w=Fs[j].w[i];if(!ok(r[i],w)){a=false;break;}extra+=(r[i]==0&&w==2);both+=((r[i]==0&&w==6)||(r[i]==1&&w==0));}if(a&&extra<=4&&both<=7)Cs.push_back({em,j});}}
 int count=Cs.size();edge.assign(count,vector<bool>(count,false));
 for(int i=0;i<count;i++)for(int j=0;j<i;j++){int r=pop(Cs[i].mask&Cs[j].mask);if(r>=3)continue;int w=0;for(int k=0;k<6;k++)w+=Fs[Cs[i].vec].x[k]*Fs[Cs[j].vec].y[k];
 if(ok(r,w%7)&&pm(add(add(m,Cs[i].mask),Cs[j].mask)))edge[i][j]=edge[j][i]=true;}
 best=nodes=0;chosen.clear();V v(count);for(int i=0;i<count;i++)v[i]=i;clique(v,m);return best;
}
int main(int argc,char**argv){assert(argc>1);init();FILE*in=fopen(argv[1],"r");assert(in);vector<A> designs;A a;while(fscanf(in,"%d",&a[0])==1){for(int i=1;i<n;i++)assert(fscanf(in,"%d",&a[i])==1);designs.push_back(a);}fclose(in);
 char gs[128];int d,id=0;map<int,int>ht;while(scanf("%d %100s",&d,gs)==2){int c=0;
 for(int i=0;i<n;i++){S[i]=designs[d][i];G[i][i]=16;for(int j=0;j<i;j++)G[i][j]=G[j][i]=gs[c++]-'0';}assert((int)strlen(gs)==c);int b=solve();ht[b]++;printf("%d %d %d %d %d\n",id++,d,int(Cs.size()),b,nodes);fflush(stdout);}
 for(auto&t:hist)fprintf(stderr,"%d %d %d %d %d %d\n",t.first[0],t.first[1],t.first[2],t.first[3],t.second.first,t.second.second);}
