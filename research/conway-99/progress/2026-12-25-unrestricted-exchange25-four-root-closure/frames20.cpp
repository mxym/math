#define MAIN_OVERRIDE
#include "core20.cpp"
#include <iomanip>
#include <set>
#include "canon.h"
set<Key> seen;
struct Pair{U a,b,v,h;};
bool caps(const Core&B,const U*l,int n){
 U all=0;for(int j=0;j<n;j++)all|=l[j];for(U z=all;z;z&=z-1){int i=lsb(z),d=0;U one=0,two=0;
  for(int j=0;j<n;j++)if(l[j]>>i&1){d++;if((two&l[j]&~(1u<<i))||(one&l[j]&B.cap[1][i])||(l[j]&B.cap[0][i]))return false;two|=one&l[j];one|=l[j];}
  if(d>B.cz[i])return false;
 }return true;
}
vector<U> roots(const Core&B){
 vector<U> R;U p=(255u&~B.R),m=((255u<<8)&~B.R);
 for(U f=0;f<16;f++){
  int k=2-wt(f);if(k<0)continue;
  for(U a=p;;a=(a-1)&p){if(wt(a)==k)for(U b=m;;b=(b-1)&m){
    if(wt(b)==k){U z=a|b|(f<<16);bool ok=true;for(int i=0;i<20;i++)if(wt(z&B.a[i])+int(z>>i&1)>2)ok=false;if(ok&&caps(B,&z,1))R.push_back(z);}
    if(!b)break;
   }if(!a)break;
  }
 }return R;
}
bool agreement(const Core&B,U v,U h,U a,U b,int p){
 U F=v&B.C[p];if(wt(F)!=4)return false;U exclusive=v^B.C[p];
 for(U z=exclusive;z;z&=z-1){int i=lsb(z);int d=wt(B.a[i]&B.pr[p])+int(a>>i&1)+int(b>>i&1);
  if(2+d-B.nU[i]/2!=wt(B.a[i]&F))return false;
 }
 for(U z=F;z;z&=z-1){int i=lsb(z);int ht=4-B.nU[i]/2-wt(B.a[i]&F);if(ht<1||ht>2)return false;}
 return true;
}
vector<Pair> extpair(const Core&B,const vector<U>&L,int match){
 vector<Pair> pp;for(size_t i=0;i<L.size();i++)for(size_t j=i;j<L.size();j++){
  U ls[2]={L[i],L[j]};U a=ls[0],b=ls[1],v=a|b,h=a&b;if(wt(h)>2||!caps(B,ls,2))continue;
  bool ok=true;for(int p=0;p<2;p++){int red=p!=match&&match!=2;if(wt(h&B.C[p])!=red||wt(v&B.hh[p])!=red)ok=false;}
  if(!ok)continue;
  // every core station has a fixed number of stationary C_new neighbors and at most 10-|V| are missing.
  for(int k=0;k<20;k++){int actual=6+int(a>>k&1)+int(b>>k&1)-4*int(v>>k&1)-B.nU[k]/2;int lo=wt(B.a[k]&v);
   if(actual<lo||actual>lo+10-wt(v))ok=false;}
  if(!ok)continue;
  if(match>=0&&match!=2&&!agreement(B,v,h,a,b,match))continue; if(match==2&&(!agreement(B,v,h,a,b,0)||!agreement(B,v,h,a,b,1)))continue;
  pp.push_back({a,b,v,h});
 }
 return pp;
}
bool two(const Core&B,const Pair&x,const Pair&y,bool green){
 int goal=green?4:3;U F=x.v&y.v;int rem=goal-wt(F);if(rem<0)return false;
 if(wt(x.h&y.v)>(!green)||wt(y.h&x.v)>(!green))return false;U roots[4]={x.a,x.b,y.a,y.b};if(!caps(B,roots,4))return false;
 if(green){for(U zz=x.v^y.v;zz;zz&=zz-1){int i=lsb(zz);int d=0;for(U q:roots)d+=q>>i&1;d+=2-B.nU[i]/2;int b=wt(B.a[i]&F);if(d<b||d>b+rem)return false;}}
 return true;
}
LL tally[5][8]{}; vector<Core> catalogue;
struct Rec{int i; U a,b,c,d;}; vector<Rec> recs;

void oncore(const Core&B){
 auto key=canon(B);if(!seen.insert(key).second)return;
 int cid=catalogue.size();catalogue.push_back(B);auto L=roots(B);
 vector<Pair> PP[4]; for(int j=0;j<4;j++)PP[j]=extpair(B,L,j-1);
 // two-matching; P4; C4; green triangle + isolated; paw (base edge is tip).
 int c[5][3]={{0,0,1},{1,2,0},{1,2,1},{0,3,0},{1,1,1}};
 for(int family=0;family<5;family++){
  int a=c[family][0],b=c[family][1];bool g=c[family][2];
  for(size_t i=0;i<PP[a].size();i++)for(size_t j=a==b?i:0;j<PP[b].size();j++){
   auto&x=PP[a][i];auto&y=PP[b][j];
   if(!two(B,x,y,g))continue;tally[family][0]++;
   U A[24]{},R[4]={B.pr[0],B.pr[1],3u<<20,3u<<22},C[4]; for(int v=0;v<20;v++)A[v]=B.a[v];
   U l[4]={x.a,x.b,y.a,y.b};
   for(int s=0;s<4;s++){A[20+s]=l[s];for(U v=l[s];v;v&=v-1)A[lsb(v)]|=1u<<(20+s);}
   for(int s=0;s<4;s++)C[s]=A[lsb(R[s])]|A[lsb(R[s]&(R[s]-1))];
   int cc[4];for(int s=0;s<4;s++)cc[s]=10-wt(C[s]); assert(!cc[0]&&!cc[1]);
   int ij=(g?4:3)-wt(C[2]&C[3]);assert(ij>=0);
   int cell[4]={25-cc[2]-cc[3]+ij,cc[2]-ij,cc[3]-ij,ij}; if(*min_element(cell,cell+4)<0)continue;tally[family][1]++;
   bool ok=true,joint=true;
   for(int s=0;s<24;s++){
    int nu=12+8*(int(R[0]>>s&1)-int(C[0]>>s&1))+2*(wt(A[s]&R[0])-wt(A[s]&C[0]));
    int z=14-wt(A[s])-nu, h[4];
    for(int k=0;k<4;k++){h[k]=6+wt(A[s]&R[k])+4*(int(R[k]>>s&1)-int(C[k]>>s&1))-nu/2-wt(A[s]&C[k]);if(k<2)assert(!h[k]); if(h[k]<max(0,cc[k]+z-25)||h[k]>min(cc[k],z))ok=false;}
    int a=h[2],b=h[3],lo=max({0,a-cell[1],b-cell[2],a+b-z}),hi=min({cell[3],a,b,cell[0]-z+a+b});
    if(lo>hi)joint=false;
   }
   if(!ok)continue;tally[family][2]++;if(!joint)continue;tally[family][3]++;if(family==0)recs.push_back({cid,x.a,x.b,y.a,y.b});
  }
 }
}

struct K{
 int count[16][15]{},sign[20]{},nr[4]{};
};
K data(const Core&B,int s){
 K k;for(int i=0;i<2;i++){int a=lsb(B.pr[i]),b=lsb(B.pr[i]&(B.pr[i]-1));if(s>>(i)&1)swap(a,b);k.nr[2*i]=a;k.nr[2*i+1]=b;}
 for(int i=0;i<20;i++){int y=0;for(int j=0;j<4;j++)if(B.a[i]>>k.nr[j]&1)y|=1<<j;k.sign[i]=y;if(y)k.count[y][B.nU[i]]++;}
 return k;
}
LL cntpair[8]{},ncounts[3]{};
void analyze(){
 vector<array<K,4>> all(catalogue.size()); for(int m=0;m<(int)all.size();m++)for(int s=0;s<4;s++)all[m][s]=data(catalogue[m],s);
 for(const auto&q:recs){
  auto&a=catalogue[q.i];U l[4]={q.a,q.b,q.c,q.d};int sign[20]{},need[16][15]{};vector<int> shared;
  for(int i=0;i<20;i++){for(int j=0;j<4;j++)if(l[j]>>i&1)sign[i]|=1<<j;if(sign[i])shared.push_back(i),need[sign[i]][a.nU[i]]++;}
  bool alive=false,c1=false,c2=false,c3=false,c4=false,c5=false;
  for(int bi=0;bi<(int)catalogue.size()&&!alive;bi++)for(int s=0;s<4&&!alive;s++){
   auto &b=catalogue[bi];auto &k=all[bi][s];bool ok=true;vector<pair<int,U>> dom;
   for(int i:shared){if(need[sign[i]][a.nU[i]]>k.count[sign[i]][a.nU[i]]){ok=false;break;}
    U can=0;for(int j=0;j<20;j++)if(sign[i]==k.sign[j]&&a.nU[i]==b.nU[j])can|=1u<<j;dom.emplace_back(i,can);
   }if(!ok)continue;c1=true;
   sort(dom.begin(),dom.end(),[](auto x,auto y){return wt(x.second)<wt(y.second);});int im[20];
   auto go=[&](auto&&self,int pos,U used)->bool{
    if(pos==(int)dom.size()){
     c2=true;int map[20],next=20;for(int j=0;j<20;j++)map[j]=-1;for(int i:shared)map[im[i]]=i;for(int j=0;j<20;j++)if(map[j]<0)map[j]=next++;
     uint64_t ad[40]{};int nu[40]{};
     for(int i=0;i<20;i++){ad[i]=a.a[i];nu[i]=a.nU[i];}
     for(int j=0;j<20;j++){nu[map[j]]=b.nU[j];for(U t=b.a[j];t;t&=t-1)ad[map[j]]|=1ull<<map[lsb(t)];}
     for(int i=0;i<next;i++){
      if(__builtin_popcountll(ad[i])+nu[i]>14)return false;
      for(int j=0;j<i;j++)if(__builtin_popcountll(ad[i]&ad[j])>2-int(ad[i]>>j&1))return false;
     }
     c3=true;
     uint64_t W[2]={((1ull<<20)-1),0},R4[4]={a.pr[0],a.pr[1],0,0},C4[4]={a.C[0],a.C[1],0,0};
     for(int j=0;j<20;j++){W[1]|=1ull<<map[j];for(int p=0;p<2;p++){
       if(b.pr[p]>>j&1)R4[2+p]|=1ull<<map[j];
       if(b.C[p]>>j&1)C4[2+p]|=1ull<<map[j];
     }}
     uint64_t allroots=R4[0]|R4[1]|R4[2]|R4[3],can[40]{}; int d[40][4]{};
     auto count=[](uint64_t v){return __builtin_popcountll(v);};
     for(int u=0;u<next;u++)for(int v=0;v<u;v++){
      uint64_t um=1ull<<u,vm=1ull<<v,uv=um|vm;
      if((uv&allroots)||(W[0]&uv)==uv||(W[1]&uv)==uv)continue;
      if(count(ad[u]&ad[v])>1||count(ad[u])+nu[u]>=14||count(ad[v])+nu[v]>=14)continue;
      bool ok=true;for(int w=0;w<next;w++)if(w!=u&&w!=v){
       if((ad[w]&um)&&count(ad[v]&ad[w])>=2-int(ad[v]>>w&1))ok=false;
       if((ad[w]&vm)&&count(ad[u]&ad[w])>=2-int(ad[u]>>w&1))ok=false;
      }
      if(ok){can[u]|=vm;can[v]|=um;}
     }
     for(int u=0;u<next;u++)for(int p=0;p<4;p++){
       d[u][p]=6+count(ad[u]&R4[p])+4*(int(R4[p]>>u&1)-int(C4[p]>>u&1))-nu[u]/2-count(ad[u]&C4[p]);
       if(d[u][p]<0||d[u][p]>count(can[u]&C4[p]))return false;
     }
     c4=true;
     for(int u=0;u<next;u++){
       auto cand=can[u];bool ok=false;
       for(auto z=cand;;z=(z-1)&cand){ bool good=count(z)+count(ad[u])+nu[u]<=14;for(int p=0;p<4;p++)if(count(z&C4[p])!=d[u][p])good=false;if(good){ok=true;break;}if(!z)break;}
       if(!ok)return false;
     }

     c5=true;
     vector<pair<int,vector<uint64_t>>> opts;int md[40][4]{};
     for(int u=0;u<20;u++)if((W[0]&(1ull<<u))&&!(W[1]&(1ull<<u))){
       vector<uint64_t> list;
       for(uint64_t z=can[u];;z=(z-1)&can[u]){
        bool good=count(z)+count(ad[u])+nu[u]<=14;
        for(int p=0;p<4;p++)if(count(z&C4[p])!=d[u][p])good=false;
        if(good)list.push_back(z);
        if(!z)break;
       }
       opts.emplace_back(u,list);
     }
     sort(opts.begin(),opts.end(),[](auto&a,auto&b){return a.second.size()<b.second.size();});
     auto complete=[&](auto&&self,int k)->void{
       if(k==(int)opts.size()){
         for(int v=20;v<next;v++)for(int p=0;p<4;p++)if(md[v][p]!=d[v][p])return;
         for(int u=0;u<next;u++){if(count(ad[u])+nu[u]>14)return;for(int v=0;v<u;v++)if(count(ad[u]&ad[v])>2-int(ad[u]>>v&1))return;}
         ncounts[1]++;cout<<next;
         for(int i=0;i<4;i++)cout<<" "<<R4[i];for(int i=0;i<next;i++)cout<<" "<<ad[i];cout<<'\n';
         return;
       }
       auto &row=opts[k];int u=row.first;
       for(uint64_t z:row.second){
        bool good=true;
        for(uint64_t t=z;t;t&=t-1){int v=__builtin_ctzll(t);if(count(ad[v])+nu[v]>=14)good=false;
         for(int p=0;p<4;p++)if(((C4[p]>>u)&1)&&md[v][p]>=d[v][p])good=false;}
        if(!good)continue;
        for(uint64_t t=z;t;t&=t-1){int v=__builtin_ctzll(t);ad[v]|=1ull<<u;for(int p=0;p<4;p++)md[v][p]+=(C4[p]>>u)&1;}ad[u]|=z;
        self(self,k+1);ad[u]^=z;
        for(uint64_t t=z;t;t&=t-1){int v=__builtin_ctzll(t);ad[v]^=1ull<<u;for(int p=0;p<4;p++)md[v][p]-=(C4[p]>>u)&1;}
       }
     };
     ncounts[0]++;complete(complete,0);return false;
    }
    int i=dom[pos].first;
    for(U cand=dom[pos].second&~used;cand;cand&=cand-1){int j=lsb(cand);bool valid=true;
     for(int u=0;u<pos;u++){int d=dom[u].first;if((a.a[i]>>d&1)!=(b.a[j]>>im[d]&1)){valid=false;break;}}
     if(valid){im[i]=j;if(self(self,pos+1,used|(1u<<j)))return true;}
    } return false;
   };if(go(go,0,0))alive=true;
  }
  cntpair[0]++;cntpair[1]+=c1;cntpair[2]+=c2;cntpair[3]+=c3;cntpair[4]+=c4;cntpair[5]+=c5;
 }
}
int main(){gen(-1,-1,-1);assert(orientations==40&&cnt[0]==16720&&cnt[1]==6968&&cnt[2]==48504&&seen.size()==2915);
 analyze();
 LL expected[5][4]={{6856,6856,2422,1673},{35483,35483,0,0},{35483,35483,0,0},{94996,94996,43017,21004},{6150,6150,0,0}};
 LL ov[6]={1673,604,252,188,14,14};for(int i=0;i<6;i++)assert(cntpair[i]==ov[i]);
 for(int i=0;i<5;i++)for(int j=0;j<4;j++)assert(tally[i][j]==expected[i][j]);
 assert(ncounts[0]==138&&ncounts[1]==0);cerr<<"reps "<<seen.size()<<'\n';for(int k=0;k<5;k++){cerr<<k;for(auto x:tally[k])cerr<<" "<<x;cerr<<'\n';}cerr<<"overlap";for(auto v:cntpair)cerr<<" "<<v;cerr<<" maps/completions "<<ncounts[0]<<" "<<ncounts[1];cerr<<'\n';}
