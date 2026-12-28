#include "treecore.hpp"
struct Cert{char type;vector<pair<int,long long>>w;vector<Cert>ch;};Cert get(){
 char mode;assert(scanf(" %c",&mode)==1);Cert a;a.type=mode;
 if(mode=='C')return a;
 int n;assert(scanf("%d",&n)==1&&n>=1);
 if(mode=='B'){for(int i=0;i<n;i++)a.ch.push_back(get());}
 else{assert(mode=='P');for(int j=0;j<n;j++){int k;long long t;assert(scanf("%d%lld",&k,&t)==2);a.w.push_back({k,t});}}
 return a;
}
long long raw=0,nbase[4]={},leaves=0,treeNum=0,pricing=0,nn=0,cs=0;int deep=0;long long mindeb=LLONG_MAX;
void price(const Cert& c,int nr,const int *b,const vector<vector<term>>&cl,const vector<int>*allow){
 vector<__int128>w(nr);for(auto [k,t]:c.w){assert(k>=0&&k<nr&&t!=0&&!w[k]);w[k]=t;}
 __int128 score=0;for(int i=0;i<nr;i++)score+=w[i]*b[i];assert(score<0);
 if(-score<mindeb)mindeb=(long long)(-score);
 for(int j=0;j<(int)cl.size();j++)if(!allow||(*allow)[j]){score=0;for(auto [k,x]:cl[j])score+=w[k]*x;assert(score>=0);cs++;}
 pricing++;
}
void validate(Node &n,const Cert&c){vector<int>br;bool closed=n.close(br);nn++;deep=max(deep,n.K);
 if(closed){assert(c.type=='C');return;}
 if(c.type=='P'){price(c,n.nr,n.b.data(),n.cols,&n.hi);return;}
 assert(c.type=='B'&&br.size()==c.ch.size());for(int i=0;i<(int)br.size();i++){Node t(n,br[i]);validate(t,c.ch[i]);}
}
int main(){
 int idx,r,ci,v,p,q,m,xx[6],n;int count=0;
 while(scanf("%d%d%d%d%d%d%d%d%d%d%d%d%d%d",&idx,&r,&ci,&v,&p,&q,&m,&xx[0],&xx[1],&xx[2],&xx[3],&xx[4],&xx[5],&n)==14){
  Model a;assert(a.build(r,v,p,q,xx)=="live");map<int,pair<char,Cert>> tail;
  for(int i=0;i<n;i++){int z;char mode;assert(scanf("%d %c",&z,&mode)==2);assert(mode=='N'||mode=='T');assert(!tail.count(z));tail[z]={mode,get()};}
  Branch br;br.init(a);int num=0,got=0;br.emit=[&](ui *bm){
   Full f;auto b=f.build(a,bm);if(b=="live"){
    assert(tail.count(num));got++;const auto &[mode,cert]=tail[num];
    if(mode=='N'){assert(cert.type=='P');price(cert,f.nr,f.b,f.cols,nullptr);leaves++;}
    else{Node z(f);validate(z,cert);treeNum++;}
   }else{
    assert(!tail.count(num));if(b=="missing")nbase[0]++;else if(b=="interval")nbase[1]++;else if(b=="star")nbase[2]++;else nbase[3]++;
   }num++;
  };br.rec(0);raw+=num;assert(got==n);count++;
 }
 printf("24: %d parents, %lld full physical signed boards; %lld missing, %lld interval, %lld star, %lld other margins; %lld strict prices, %lld actual extension trees.\n",count,raw,nbase[0],nbase[1],nbase[2],nbase[3],leaves,treeNum);
 printf("Extensions: %lld exact integer nodes; deepest %d actual points. Price replay %lld rows, %lld columns; least debit %lld.\n",nn,deep,pricing,cs,mindeb);
 assert(count==273);
}
