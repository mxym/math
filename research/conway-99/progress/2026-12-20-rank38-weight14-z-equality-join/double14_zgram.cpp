#include<bits/stdc++.h>
using namespace std;using M=unsigned;int pc(M x){return __builtin_popcount(x);}int bt(int x,int j){return x>>j&1;}
using V=vector<int>; static const int I[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}},H[7][2]={{1,4},{1,5},{2,3},{2,6},{3,5},{4,6},{5,6}};

#include<bits/stdc++.h>
using namespace std;using U=uint64_t;
int pcu(U a){return __builtin_popcountll(a);}int ct(U a){return __builtin_ctzll(a);}
int m7(int x){x%=7;return x<0?x+7:x;}int iv(int x){const int a[]={0,1,4,5,2,3,6};return a[x];}
int gauss(int a[][80],int n,int m,vector<int>&p){
 int row=0,det=1;
 for(int j=0;j<m&&row<n;j++){int z=row;while(z<n&&!a[z][j])z++;if(z==n)continue;p.push_back(j);if(z!=row){swap_ranges(a[row],a[row]+80,a[z]);det=-det;}int c=a[row][j];det=m7(det*c);for(int k=0;k<80;k++)a[row][k]=a[row][k]*iv(c)%7;
  for(z=0;z<n;z++)if(z!=row&&a[z][j]){int c=a[z][j];for(int k=0;k<80;k++)a[z][k]=m7(a[z][k]-c*a[row][k]);}row++;}
 return m7(det);
}
struct Word{int id,c;uint64_t m;};
long long gram_nodes;int gram_depth;bool gramcheck(U *g,const vector<U>&ms){int NN=ms.size();
 int B[39][80]{},A[39][80]{},I[39][80]{};for(int i=0;i<38;i++)for(int j=0;j<38;j++)B[i][j]=m7(1-(i==j)-2*((g[i]>>j)&1));for(int i=0;i<38;i++)B[i][38]=B[38][i]=i<7?1:i<14?6:0;B[38][38]=6;memcpy(A,B,sizeof B);vector<int>p;gauss(A,39,39,p);int r=p.size();if(r>38)return false;if(r<30)return true;
 for(int i=0;i<r;i++)for(int j=0;j<r;j++)I[i][j]=B[p[i]][p[j]],I[i][r+j]=int(i==j);
 vector<int>p2;int d=gauss(I,r,r,p2);assert(int(p2.size())==r);
 int qc[38][38]{};for(int a=0;a<38;a++)for(int b=0;b<38;b++)qc[a][b]=a==b?14-pcu(g[a]):2-int((g[a]>>b)&1)-pcu(g[a]&g[b]);
 

 vector<array<signed char,39>> yi(NN);vector<int>ys(NN),norm(NN); vector<int> np;for(int j=0;j<39;j++)if(find(p.begin(),p.end(),j)==p.end())np.push_back(j);int dz=np.size();vector<array<int,12>>delta(NN);
 for(int a=0;a<NN;a++){U w=ms[a];int b[39];for(int i=0;i<39;i++)b[i]=i==38?0:1-2*int(w>>i&1);
  for(int j=0;j<r;j++){int s=0;for(int i=0;i<r;i++)s+=I[j][r+i]*b[p[i]];yi[a][p[j]]=m7(s);}
  int nn=0,sm=0;for(int j=0;j<r;j++)nn+=b[p[j]]*yi[a][p[j]],sm+=int(p[j]!=38)*yi[a][p[j]];norm[a]=m7(-nn);ys[a]=sm;
  for(int k=0;k<dz;k++){int j=np[k],z=0;for(int i=0;i<r;i++)z+=B[j][p[i]]*yi[a][p[i]];delta[a][k]=m7(b[j]-z);}
 }
 const int capdepth=7;const int maxnodes=100000;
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
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){q[i][j]=(i==j)?14-pcu(gg[i]):2-int(gg[i]>>j&1)-pcu(gg[i]&gg[j]);if(q[i][j]<0)return false;if(q[i][j]==0)fbd[i]|=1ull<<j;}
  vector<Word> cand;cand.reserve(wlist.size());int prev=-1;U cut=0;int co[64][64]{};int cnt=0;
  // Upper bound for each demand by distinct (38-mask,post-anchor incidence) choices.
  // Different colors yield same physical post-anchor mask; count once per mask (consecutive within a common old footprint unless order changes). An overcount can never exclude a true set.
  uint64_t last=~0ull;
  for(auto w:wlist){if(!valid(w))continue;bool ok=true;for(U x=w.m;x;x&=x-1){if(fbd[ct(x)]&w.m){ok=false;break;}}if(!ok)continue;
   for(int i=0;i<n;i++)if(pcu(gg[i]&w.m)+int(w.m>>i&1)>2){ok=false;break;}if(!ok)continue;cand.push_back(w);
   if(w.m==last)continue;last=w.m;cnt++;for(U z=w.m;z;z&=z-1)for(U t=z;t;t&=t-1)co[ct(z)][ct(t)]++;
  }
  if(cnt<99-n)return false;
  for(int i=0;i<n;i++)for(int j=i;j<n;j++)if(q[i][j]){int k=co[i][j];if(k<q[i][j])return false;if(k<sz)sz=k,key=i*64+j,need=q[i][j];}
  if(depth==capdepth||key<0){leaves++;path=choose;return true;}
  U needs=(1ull<<(key/64))|(1ull<<(key%64));
  for(auto a:cand)if((a.m&needs)==needs){

    vector<Word>st;st.reserve(cand.size());
    for(auto b:cand){if(a.id==b.id)continue;int both=pcu(a.m&b.m);if(both<=2)st.push_back(b);if(both<=1){b.m|=1ull<<n;st.push_back(b);}}
    choose.push_back(a.id);sel.push_back(int(a.m>>38));bool ok=rec(st,depth+1);choose.pop_back();sel.pop_back();if(ok)return true;
  }return false;
 };
 bool pass=rec(list,0); gram_nodes+=nodes;gram_depth=max(gram_depth,(int)deep);return pass;
}

using Col=vector<int>;
vector<U> zslots(int *g,int *v,int den,int *d,int *p,int *sel,bool dump,int ix,int id){
 U G[38]{};auto edge=[&](int i,int j){G[i]|=1ull<<j;G[j]|=1ull<<i;};
 for(auto &q:I){edge(q[0],q[1]);edge(q[0]+7,q[1]+7);}edge(0,7);
 for(int z=0;z<17;z++)G[14+z]|=U(g[z])<<14;
 for(int i=0;i<7;i++){for(auto z:H[i])edge(31+i,z);for(auto z:H[p[i]])edge(31+i,7+z);for(int z=0;z<17;z++)if(bt(sel[i],z))edge(31+i,14+z);G[31+i]|=U(d[i])<<31;}
 int ca[38][38]{};U forbid[38]{};for(int i=0;i<38;i++)for(int j=0;j<38;j++){
  ca[i][j]=(i==j)?14-__builtin_popcountll(G[i]):2-((G[i]>>j)&1)-__builtin_popcountll(G[i]&G[j]);if(ca[i][j]<0)return {};if(!ca[i][j])forbid[i]|=1ull<<j;
 }
 // Some true full zero-spectral equalities force fields independent of this D alignment.
 const int aw[]={7,4,4,4,4,3,3};
 int sup[38][38]{};vector<U>slots;static int cache_ix=-1;static map<pair<int,int>,Col> rxs;
 if(ix!=cache_ix){cache_ix=ix;rxs.clear();for(int zz=0;zz<(1<<17);zz++){int k=pc(zz);if(k<2||k>5)continue;int sm=0;bool ok=true;
 for(int i=0;i<17;i++){if(pc(zz&g[i])+bt(zz,i)>2){ok=false;break;}if(bt(zz,i)){sm+=v[i];for(int j=i+1;j<17;j++)if(bt(zz,j)&&pc(g[i]&g[j])+bt(g[i],j)>=2){ok=false;break;}}}
 if(ok)rxs[{k,sm}].push_back(zz);}}
 for(int i=0;i<7;i++)for(int j=0;j<7;j++){if(!ca[i][7+j])continue;U pm=(1ull<<i)|(1ull<<(7+j));int h=(!i)+(!j),w=(aw[i]+aw[j]-2)*den/2;
  for(int dd=-1;dd<7;dd++){U em=dd<0?0:1ull<<(31+dd);for(int zm:rxs[{2+h+(dd>=0),w}]){
   U m=pm|em|(U(zm)<<14);bool ok=true;for(U q=m;q;q&=q-1){if(forbid[__builtin_ctzll(q)]&m){ok=false;break;}}if(!ok)continue;
   for(int k=0;k<38;k++)if(__builtin_popcountll(m&G[k])+((m>>k)&1)>2){ok=false;break;}if(!ok)continue;
   slots.push_back(m);for(U a=m;a;a&=a-1)for(U b=a;b;b&=b-1)sup[__builtin_ctzll(a)][__builtin_ctzll(b)]++;
  }}
 }
 for(int i=0;i<38;i++)for(int j=i;j<38;j++)if(sup[i][j]<ca[i][j])return {};
 if(!gramcheck(G,slots)){return {};}if(dump){printf("goodslots %d %d %zu\n",ix,id,slots.size());char nm[160];sprintf(nm,"double14-zeqtrue-%d-%d.tsv",ix,id);auto*f=fopen(nm,"w");fprintf(f,"%d",id);for(U a:G)fprintf(f," %llx",(unsigned long long)a);fputs("\n",f);fclose(f);sprintf(nm,"double14-zeqtrue-%d-%d.lst",ix,id);f=fopen(nm,"w");fprintf(f,"%d %zu 0\n",id,slots.size());for(U a:slots)fprintf(f,"%llx ",(unsigned long long)a);fputs("\n",f);fclose(f);}
 return slots;
}

using Perm=array<unsigned char,17>;
vector<Perm> autos(int*g,int*v){vector<Perm> out;Perm p{};int ord[17];M in=0;
 for(int j=0;j<17;j++){int best=-1,score=-10000;for(int k=0;k<17;k++)if(!bt(in,k)){int classes=0;for(int z=0;z<17;z++)classes+=(v[z]==v[k]&&pc(g[z])==pc(g[k]));
  int a=100*pc(g[k]&in)-classes*2+pc(g[k]);if(a>score)score=a,best=k;}ord[j]=best;in|=1u<<best;}
 function<void(int,M)> rec=[&](int j,M used){if(j==17){out.push_back(p);return;}int x=ord[j];for(int y=0;y<17;y++)if(!bt(used,y)&&v[y]==v[x]&&pc(g[x])==pc(g[y])){
  bool o=true;for(int i=0;i<j;i++)if(bt(g[x],ord[i])!=bt(g[y],p[ord[i]])){o=false;break;}if(o){p[x]=y;rec(j+1,used|(1u<<y));}
 }};rec(0,0);return out;}
M permute(M m,const Perm&p){M out=0;for(;m;m&=m-1)out|=1u<<p[__builtin_ctz(m)];return out;}
int main(int argc,char**av){int lim=argc>1?atoi(av[1]):100000,zlo=argc>2?atoi(av[2]):0,zhi=argc>3?atoi(av[3]):15;ifstream ma("double14-accepted.tsv"),zb("double14-zero-list.tsv");int p1;vector<array<int,15>>all;while(ma>>p1){array<int,15> a;a[0]=p1;for(int j=1;j<15;j++)ma>>a[j];all.push_back(a);}
 int ix,den;while(zb>>ix>>den){int v[17],g[17];for(auto&c:v)zb>>c;for(auto&c:g)zb>>c;if(den!=2||ix<zlo||ix>=zhi)continue;
  int zpair[17][17]{};for(int i=0;i<17;i++)for(int j=0;j<17;j++)zpair[i][j]=(i==j)?pc(g[i]):2-bt(g[i],j)-pc(g[i]&g[j]);
  auto aut=autos(g,v);cerr<<"aut "<<ix<<" "<<aut.size()<<endl;V initial(aut.size());iota(initial.begin(),initial.end(),0);map<pair<int,int>,V> M0;for(int a=0;a<(1<<17);a++){int d=pc(a);if(d!=4&&d!=5)continue;bool ok=true;int w=0;
   for(int i=0;i<17;i++){if(pc(g[i]&a)+bt(a,i)>2)ok=false;if(!bt(a,i))continue;w+=v[i];for(int j=i+1;j<17;j++)if(bt(a,j)&&!zpair[i][j])ok=false;}
   if(ok)M0[{d,w}].push_back(a);}
  for(int id=0;id<(int)all.size();id++){int p[7],a[7],sp[7],ee=0;auto raw=all[id]; int selids[]={1379,1398,1440,1473,1475,1541,1592,1734,1930,2014,2018,2272,2298,2341};if(!count(selids,selids+14,id))continue;for(int i=0;i<7;i++)p[i]=raw[i],a[i]=raw[i+7],ee+=pc(a[i]);if(ee!=6)continue;
   int C[7][7]{},dem[7],zq[17][17];memcpy(zq,zpair,sizeof zq);vector<V> dom(7);int ord[7],sel[7]{};
   for(int i=0;i<7;i++){int q=0,wt=-2;for(auto h:H[i])q|=1<<h,wt+=(h>=5?3:4);for(auto h:H[p[i]])q|=1<<(7+h),wt+=(h>=5?3:4);sp[i]=q;dem[i]=4+pc(a[i]);dom[i]=M0[{dem[i],wt}];ord[i]=i;}
   for(int i=0;i<7;i++)for(int j=0;j<7;j++)C[i][j]=2-bt(a[i],j)-pc(a[i]&a[j])-pc(sp[i]&sp[j]);
   sort(ord,ord+7,[&](int i,int j){return pair<int,int>(dom[i].size(),i)<pair<int,int>(dom[j].size(),j);});
   gram_nodes=gram_depth=0;int nodes=0;long long trials=0;int leaf=0;bool cutoff=false;
   function<bool(int,const V&)>dfs=[&](int n,const V&stab){if(++nodes>lim){cutoff=true;return true;}if(n==7){leaf++;return !zslots(g,v,den,a,p,sel,true,ix,id).empty();}int k=ord[n];set<unsigned> seen;
    for(int m:dom[k]){if(seen.count(m))continue;trials++;bool enough=true;for(int z=0;z<17;z++)if(zq[z][z]-bt(m,z)>6-n){enough=false;break;}if(!enough)continue;bool ok=true;for(int q=0;q<n;q++){int j=ord[q];if(pc(m&sel[j])!=C[k][j]){ok=false;break;}
      if(bt(a[k],j))for(int z=0;z<17&&ok;z++)if(bt(m,z)+bt(sel[j],z)+max(pc(m&g[z]),pc(sel[j]&g[z]))>2)ok=false;
    }if(!ok)continue;
    for(int zz=m;zz&&ok;zz&=zz-1){int z=__builtin_ctz(zz);if(zq[z][z]<=0){ok=false;break;}for(int zzz=zz&(zz-1);zzz;zzz&=zzz-1)if(!zq[z][__builtin_ctz(zzz)]){ok=false;break;}
     int used=sp[k];for(int q=0;q<n;q++)if(bt(sel[ord[q]],z)){if(pc(sp[k]&sp[ord[q]])>2){ok=false;break;}}
     for(int h=0;h<14&&ok;h++)if(bt(sp[k],h)){int cnt=1;for(int q=0;q<n;q++)cnt+=bt(sel[ord[q]],z)*bt(sp[ord[q]],h);if(cnt>2)ok=false;}
    }if(!ok)continue;
    V st;for(int ix:stab){M a=permute(m,aut[ix]);seen.insert(a);if(a==(M)m)st.push_back(ix);}auto upd=[&](int dz){for(int zz=m;zz;zz&=zz-1)for(int zzz=zz;zzz;zzz&=zzz-1)zq[__builtin_ctz(zz)][__builtin_ctz(zzz)]+=dz;};upd(-1);sel[k]=m;bool r=dfs(n+1,st);upd(1);if(r)return true;
    }return false;};bool b=dfs(0,initial);cout<<ix<<" "<<id<<" "<<(cutoff?2:b?1:0)<<" "<<nodes<<" "<<trials<<" leaves "<<leaf<<" gram "<<gram_nodes<<" depth "<<gram_depth<<endl;
  }
 }
}
