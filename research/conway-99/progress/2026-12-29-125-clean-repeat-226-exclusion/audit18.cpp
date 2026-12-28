#include "onecore.hpp"
int main(){
 int j,r,j0,v,p,q,m,xx[6],nrec,live=0,priced=0,light=0;long long cc=0;
 while(scanf("%d%d%d%d%d%d%d%d%d%d%d%d%d%d",&j,&r,&j0,&v,&p,&q,&m,&xx[0],&xx[1],&xx[2],&xx[3],&xx[4],&xx[5],&nrec)==14){
  Model a;auto z=a.build(r,v,p,q,xx);
  if(z!="live"){assert(nrec==0);light++;continue;}
  if(!nrec){printf("%d\n",j);live++;continue;}
  vector<__int128> y(a.nr);for(int k=0;k<nrec;k++){int c;long long t;assert(scanf("%d%lld",&c,&t)==2);assert(c>=0&&c<a.nr&&!y[c]);y[c]=t;}
  __int128 neg=0;for(int i=0;i<a.nr;i++)neg+=y[i]*a.b[i];assert(neg<0);
  for(auto &col:a.cols){__int128 cut=0;for(auto [key,w]:col)cut+=w*y[key];assert(cut>=0);}
  cc+=a.cols.size();priced++;
 }
 fprintf(stderr,"18: %d margins, %d exact-row contradictions (%lld admissible columns), %d expanded\n",light,priced,cc,live);
}
