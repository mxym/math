#include<bits/stdc++.h>
using namespace std;using U=uint64_t;
int pc(U a){return __builtin_popcountll(a);}int ct(U a){return __builtin_ctzll(a);}
int m7(int x){x%=7;return x<0?x+7:x;}int iv(int x){const int a[]={0,1,4,5,2,3,6};return a[x];}
int gauss(int a[][80],int n,int m,vector<int>&p){
 int row=0,det=1;
 for(int j=0;j<m&&row<n;j++){int z=row;while(z<n&&!a[z][j])z++;if(z==n)continue;p.push_back(j);if(z!=row){swap_ranges(a[row],a[row]+80,a[z]);det=-det;}int c=a[row][j];det=m7(det*c);for(int k=0;k<80;k++)a[row][k]=a[row][k]*iv(c)%7;
  for(z=0;z<n;z++)if(z!=row&&a[z][j]){int c=a[z][j];for(int k=0;k<80;k++)a[z][k]=m7(a[z][k]-c*a[row][k]);}row++;}
 return m7(det);
}
struct Word{int id,c;uint64_t m;};
int main(int argc,char**av){if(argc<3)return 1;ifstream fi(av[1]),wi(av[2]);int ix,ix2,NN,safety;
while(fi>>ix){U g[38];for(U &v:g)fi>>hex>>v;fi>>dec;wi>>ix2>>NN>>safety;assert(ix==ix2);vector<U>ms(NN);for(auto&w:ms)wi>>hex>>w;wi>>dec;
 int B[39][80]{},A[39][80]{},I[39][80]{};for(int i=0;i<38;i++)for(int j=0;j<38;j++)B[i][j]=m7(1-(i==j)-2*((g[i]>>j)&1));for(int i=0;i<38;i++)B[i][38]=B[38][i]=i<7?1:i<14?6:0;B[38][38]=6;memcpy(A,B,sizeof B);vector<int>p;gauss(A,39,39,p);int r=p.size();if(r<30||r>38){cout<<ix<<" rank "<<r<<endl;continue;}
 for(int i=0;i<r;i++)for(int j=0;j<r;j++)I[i][j]=B[p[i]][p[j]],I[i][r+j]=int(i==j);
 vector<int>p2;int d=gauss(I,r,r,p2);assert(int(p2.size())==r);
 int qc[38][38]{};for(int a=0;a<38;a++)for(int b=0;b<38;b++)qc[a][b]=a==b?14-pc(g[a]):2-int((g[a]>>b)&1)-pc(g[a]&g[b]);
 

 vector<array<signed char,39>> yi(NN);vector<int>ys(NN),norm(NN); vector<int> np;for(int j=0;j<39;j++)if(find(p.begin(),p.end(),j)==p.end())np.push_back(j);int dz=np.size();vector<array<int,12>>delta(NN);
 for(int a=0;a<NN;a++){U w=ms[a];int b[39];for(int i=0;i<39;i++)b[i]=i==38?0:1-2*int(w>>i&1);
  for(int j=0;j<r;j++){int s=0;for(int i=0;i<r;i++)s+=I[j][r+i]*b[p[i]];yi[a][p[j]]=m7(s);}
  int nn=0,sm=0;for(int j=0;j<r;j++)nn+=b[p[j]]*yi[a][p[j]],sm+=int(p[j]!=38)*yi[a][p[j]];norm[a]=m7(-nn);ys[a]=sm;
  for(int k=0;k<dz;k++){int j=np[k],z=0;for(int i=0;i<r;i++)z+=B[j][p[i]]*yi[a][p[i]];delta[a][k]=m7(b[j]-z);}
 }
 const int capdepth=argc>3?atoi(av[3]):7;const int maxnodes=argc>4?atoi(av[4]):99999999;
 vector<Word>list;for(int j=0;j<NN;j++)list.push_back({j,0,ms[j]});
 vector<int> choose,sel;unsigned long long nodes=0,visits[32]{},leaves=0,deep=0;bool limit=false;vector<int> path;
 function<bool(vector<Word>&,int)> rec=[&](vector<Word>&wlist,int depth)->bool{
  nodes++;visits[depth]++;if(nodes>(unsigned long long)maxnodes){limit=true;return true;}deep=max(deep,(unsigned long long)depth);

  int n=38+depth;assert(n<63);U gg[65]{};copy(g,g+38,gg);int dim=dz+depth;int hb[39][80]{},hh[39][80]{},hj[39][80]{};
  for(int j=0;j<depth;j++){int id=choose[j];for(int k=0;k<dz;k++)hb[k][dz+j]=hb[dz+j][k]=delta[id][k];hb[dz+j][dz+j]=norm[id];
   U aa=ms[id];for(int k=0;k<j;k++){int e=(sel[j]>>k)&1;aa|=U(e)<<(38+k);int s=ys[id];for(U t=ms[choose[k]];t;t&=t-1)s-=2*yi[id][ct(t)];hb[dz+k][dz+j]=hb[dz+j][dz+k]=m7(1-2*e-s);}
   for(U t=aa;t;t&=t-1)gg[ct(t)]|=1ull<<(38+j);gg[38+j]=aa;
  }
  memcpy(hh,hb,sizeof hh);vector<int>P;gauss(hh,dim,dim,P);int rr=P.size();if(r+rr>38)return false;
  vector<int>non;for(int j=0;j<dim;j++)if(find(P.begin(),P.end(),j)==P.end())non.push_back(j);
  for(int i=0;i<rr;i++)for(int j=0;j<rr;j++)hj[i][j]=hb[P[i]][P[j]],hj[i][rr+j]=(i==j);
  vector<int>tmp;int dr=gauss(hj,rr,rr,tmp);assert(int(tmp.size())==rr);
  auto valid=[&](const Word&w)->bool{
   int b[65]{},c[65]{};for(int k=0;k<dz;k++)b[k]=delta[w.id][k];for(int j=0;j<depth;j++){
    int id=choose[j],ss=ys[id];for(U t=ms[w.id];t;t&=t-1)ss-=2*yi[id][ct(t)];b[dz+j]=m7(1-2*int(w.m>>(38+j)&1)-ss);}
   for(int i=0;i<rr;i++){int z=0;for(int j=0;j<rr;j++)z+=hj[i][rr+j]*b[P[j]];c[i]=m7(z);}
   bool ex=false;for(int k:non){int z=0;for(int i=0;i<rr;i++)z+=hb[k][P[i]]*c[i];if(m7(b[k]-z)){ex=true;break;}}
   int rn=r+rr,de=d*dr;if(ex){rn+=2;de=m7(-de);}else{int a=norm[w.id];for(int i=0;i<rr;i++)a-=c[i]*b[P[i]];a=m7(a);if(a){rn++;de=m7(de*a);}}
   de=m7(de);return rn<38||(rn==38&&(de==1||de==2||de==4));
  };
  int q[64][64]{},need=0,sz=2147483647,key=-1;U fbd[64]{};
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){q[i][j]=(i==j)?14-pc(gg[i]):2-int(gg[i]>>j&1)-pc(gg[i]&gg[j]);if(q[i][j]<0)return false;if(q[i][j]==0)fbd[i]|=1ull<<j;}
  vector<Word> cand;cand.reserve(wlist.size());int prev=-1;U cut=0;int co[64][64]{};int cnt=0;
  // Upper bound for each demand by distinct (38-mask,post-anchor incidence) choices.
  // Different colors yield same physical post-anchor mask; count once per mask (consecutive within a common old footprint unless order changes). An overcount can never exclude a true set.
  uint64_t last=~0ull;
  for(auto w:wlist){if(!valid(w))continue;bool ok=true;for(U x=w.m;x;x&=x-1){if(fbd[ct(x)]&w.m){ok=false;break;}}if(!ok)continue;
   for(int i=0;i<n;i++)if(pc(gg[i]&w.m)+int(w.m>>i&1)>2){ok=false;break;}if(!ok)continue;cand.push_back(w);
   if(w.m==last)continue;last=w.m;cnt++;for(U z=w.m;z;z&=z-1)for(U t=z;t;t&=t-1)co[ct(z)][ct(t)]++;
  }
  if(cnt<99-n)return false;
  for(int i=0;i<n;i++)for(int j=i;j<n;j++)if(q[i][j]){int k=co[i][j];if(k<q[i][j])return false;if(k<sz)sz=k,key=i*64+j,need=q[i][j];}
  if(depth==capdepth||key<0){leaves++;path=choose;return true;}
  U needs=(1ull<<(key/64))|(1ull<<(key%64));
  for(auto a:cand)if((a.m&needs)==needs){

    vector<Word>st;st.reserve(cand.size());
    for(auto b:cand){if(a.id==b.id)continue;int both=pc(a.m&b.m);if(both<=2)st.push_back(b);if(both<=1){b.m|=1ull<<n;st.push_back(b);}}
    choose.push_back(a.id);sel.push_back(int(a.m>>38));bool ok=rec(st,depth+1);choose.pop_back();sel.pop_back();if(ok)return true;
  }return false;
 };
 bool pass=rec(list,0);
 cout<<ix<<" r"<<r<<" "<<d<<" nn "<<NN<<" nodes "<<nodes<<" depth "<<deep<<" status "<<(limit?2:pass?1:0)<<" cnt";for(int i=0;i<=int(deep);i++)cout<<" "<<visits[i];cout<<" path";for(int t:path)cout<<" "<<t;cout<<endl;
 }
}
