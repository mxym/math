# A label-free ternary obstruction for the two-aligned Fano-matching geometry

Research progress, 2026-12-20. Zhang, Yongxian.

Scope: SRG(99,14,1,2) equipped with an integral norm-14 negative-eigenfield, rank₂ T=14, fixed choice of one signed shore, and exactly k=2 of its seven Y0-fibers internally adjacent. This note rules out 24 entire unlabelled geometries independently of opposite-shore labels. It does NOT rule out k=2, rank₂ T=14, or the 99 graph. The method also gives a stronger label-enumeration algorithm; efficiency is recorded with explicit non-equivalent denominators.

Notation. T0 (7×14) is incidence of the unique simple 2-(7,3,2) on Z0. M (14×14) is the actual adjacency matching within Y0, P,N (7×14) the two-label incidence matrices, each of their rows containing two ones. B is the signed Fano incidence (7×7) whose (p,n) entry is parity of binary dot product on 1, ...,7; every row and column sum is 4. Work in F₃. Let σ(c)=sum_i c_i. The [established secondary ternary Gram](../2026-12-20-fano-binary-fiber-matching-five-bound.md) H on ker(T0) is
 H(c,d)=σ(c)σ(d)−cᵀMd−(Pc)ᵀB(Nd)−(Nc)ᵀBᵀ(Pd).
Its rank is at most three; if a restriction has rank three, its regular determinant must be square (only 1 in F₃). The all-one vector is always in its radical on these 14 old Y0 sites: T0·1=6·1, P·1=N·1=2·1, M·1=1, and the resulting coefficient 14−1−8−8=−3 vanishes modulo three. So a seven-column complement of the all-one vector in the original 8-dimensional kernel suffices for the partial-label implementation; the standalone certificates below instead work with all eight.

Let Uπ={c:T0 c=0, Pc=a(c)·1}. This condition depends only on the seven unoriented π pairs (and is insensitive to permuting their labels). Because σ(c)=7a(c)=a(c) and Bᵀ1=4·1=1, for every c,d∈Uπ
   H(c,d)=−cᵀ M d−a(c)a(d).
This is exactly determined by (π,M) before either Fano labeling is chosen and before a single N pair is filled. Thus whenever this restricted form has rank three with nonsquare regular determinant, the entire geometric orbit is impossible.

Normalize the two common δ pairs to groups 0 and 1 using the 2-transitive 42-element group. The other ten points admit exactly 279 single matchings avoiding two-common-Z edges when these last δ pairs are fixed. Loop the two matchings over these, retain no further common edges, quotient by the order-two setwise stabilizer of {0,1}. This gives 19,039 geometric orbits covering 793,674 labelled couplings (Burnside directly over all 23,412 legal matchings gives the same counts). In 72 orbits Uπ has dimension four, all with the same normalized π; their fixed H ranks are 1:4, 2:21, 3-square:23, 3-nonsquare:24. The 24 excluded indices are 14649,14650,14652,14653,14663,14671,14672,14674,14676,14677,14682,14687,14689,14691,14693,14694,14697,14699,14700,14701,14702,14705,14708,14717. Each full Q array, its U basis, and its rank-3 principal indices and determinant appear in the [individual certificate manifest](24-certificates.txt). These certificates prove whole geometry orbits could not work; no exhaustive opposite label search is needed to trust them.

General partial-filling rule. Given a ker(T0)/⟨1⟩ basis with seven coordinates, write x_i for the row vector of Y0 site i and q_n for the functional c↦(BᵀPc)_n. For an opposite pair labeled n, let w_n=x_i+x_j. Take any reference unassigned label b. Then H=H_base−Σ_{n≠b}(w_n(q_n−q_b)ᵀ+(q_n−q_b)w_nᵀ), where H_base=A−s q_bᵀ−q_b sᵀ, A=s sᵀ−Xᵀ M X and s=Σ x_i. After partially assigning whole opposite pairs, restrict to the annihilator of all q_n−q_b for n still unassigned. On that subspace all missing terms vanish identically, regardless of the unknown endpoints. A nonsquare saturated rank-three restriction, or any rank>3, kills all completions of that partial state. An adapted change of basis turns these nested annihilators into trailing blocks of a seven-dimensional packed ternary matrix. This approach neither assumes a new graph symmetry nor counts internal search nodes as completed graphs.

Example necessary-condition regression. On normalized geometry zero, the unrestricted per-site enumerator visited 23,816,160 physical *fully assigned* labelings and retained 342 distinct arrays after the old 7/8-dimensional Gram gate. The partial-pair algorithm had only 38,429 nodes at recursion depth six (six complete opposite pairs assigned, last pair not yet checked); this number is not a same-denominator total of full assignments. The final output also retained 342, byte-for-byte equal after sorting complete labelled arrays. Integer node counts by depth 0–6: 30,756,12420,167559,621042,386794,38429. This is an algorithmic reduction and an exact regression, not 342 candidate graphs and not an additional exclusion of geometry zero.

Reproduction: python fano35-two-geometries.py ; OPENBLAS_NUM_THREADS=1 python fano35-line-free-certs.py two ; g++ -O3 -std=c++17 fano35-partial-gram.cpp -o part ; ./part fano35-mate-two-geometry.dat 0 1 >partial.txt ; g++ -O3 -std=c++17 fano35-mate-two-fast.cpp -o full ; ./full 0 1 >full.txt ; diff <(grep '^PASS ' partial.txt|sort) <(grep '^PASS ' full.txt|sort). The expected empty diff tests exact labelled configurations.

### fano35-two-geometries.py

```
import numpy as np,itertools,sys,hashlib,collections
from pathlib import Path
D=Path(__file__).resolve().parent
tr0=list(itertools.combinations(range(7),3));tt=[t for i,t in enumerate(tr0)if (2908840579>>i)&1];Z=np.array([[int(k in t)for t in tt]for k in range(7)],dtype=np.int64)
pairs=[next((i,j)for i,j in itertools.combinations(range(14),2)if len(set(tt[i])|set(tt[j]))==6 and s not in tt[i]and s not in tt[j])for s in range(7)]
F=np.array([[(i&j).bit_count()%2 for j in range(8)]for i in range(8)],np.int64);ptn=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
def perms(S):
 if not S:yield ();return
 a,*other=S
 for i,b in enumerate(other):
  for rest in perms(other[:i]+other[i+1:]):yield ((a,b),)+rest
ts=set(tuple(t)for t in tt);H=[]
for w in itertools.permutations(range(7)):
 gs=[tuple(sorted(w[i]for i in t))for t in tt]
 if set(gs)==ts:H.append([tt.index(t)for t in gs])
assert len(H)==42
def canon(ar):return tuple(sorted(tuple(sorted(t))for t in ar))
keep=pairs[:2]
free=sorted(k for e in pairs[2:]for k in e)
L=[p for p in perms(free) if all(len(set(tt[i])&set(tt[j]))<=1 for i,j in p)]
maps=[]
for h in H:
 if set(canon([(h[a],h[b])for a,b in keep]))==set(canon(keep)):
  maps.append([L.index(canon([(h[x],h[y])for x,y in p])) for p in L])
assert len(maps)==2
S=[set(p)for p in L]
R=[]
for a,pp in enumerate(L):
 for b,ma in enumerate(L):
  if S[a]&S[b] or min((w[a],w[b])for w in maps)!=(a,b):continue
  orb=len(set((w[a],w[b])for w in maps));ordered=list(pp)+list(keep)
  im=list(range(14))
  for x,y in list(ma)+list(keep):im[x]=y;im[y]=x
  R.append([21*orb,*[v for e in ordered for v in e],*im])
with open(D/"fano35-mate-two-geometry.dat","w")as f:
 for r in R:print(*r,file=f)
print("single alignment fiber",len(L),"aligned pair stabilizer",len(maps),"geometry orbits",len(R),"total",sum(g[0]for g in R));assert len(R)==19039 and sum(g[0]for g in R)==793674
```

### fano35-line-free-certs.py

```
import numpy as np,itertools,sys,hashlib,collections
from pathlib import Path
D=Path(__file__).resolve().parent
tr0=list(itertools.combinations(range(7),3));tt=[t for i,t in enumerate(tr0)if (2908840579>>i)&1];Z=np.array([[int(k in t)for t in tt]for k in range(7)],dtype=np.int64)
pairs=[next((i,j)for i,j in itertools.combinations(range(14),2)if len(set(tt[i])|set(tt[j]))==6 and s not in tt[i]and s not in tt[j])for s in range(7)]
F=np.array([[(i&j).bit_count()%2 for j in range(8)]for i in range(8)],np.int64);ptn=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
def rowred(M):
 A=M.copy()%3;r=0;I=[]
 for j in range(A.shape[1]):
  v=np.flatnonzero(A[r:,j])
  if not len(v):continue
  k=r+v[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3
  for i in range(len(A)):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%3
  r+=1;I.append(j)
 return A,I
def null(M):
 A,I=rowred(M);J=[j for j in range(A.shape[1])if j not in I];X=np.zeros((A.shape[1],len(J)),dtype=np.int64);X[J,np.arange(len(J))]=1;X[I]=-A[:len(I),J];return X
X=null(Z)
def det3(R):
 return (int(R[0,0])*(R[1,1]*R[2,2]-R[1,2]*R[2,1])-int(R[0,1])*(R[1,0]*R[2,2]-R[1,2]*R[2,0])+int(R[0,2])*(R[1,0]*R[2,1]-R[1,1]*R[2,0]))%3
for branch in sys.argv[1:] or ["three","two"]:
 G=collections.Counter();killed=[];r3use=[];f=D/f"fano35-mate-{branch}-geometry.dat"
 if not f.exists():continue
 for idx,l in enumerate(f.read_text().splitlines()):
  v=list(map(int,l.split()));pi=np.array(v[1:15]).reshape(7,2);ma=v[15:];R=X[pi].sum(axis=1)%3;K=X@null(R[1:]-R[0]);UV=K[pi[0]].sum(axis=0);s=K.sum(axis=0);B=(np.outer(s,s)-K.T@K[ma]-np.outer(UV,s)-np.outer(s,UV))%3;_,I=rowred(B);r=len(I);d=int(det3(B[np.ix_(I,I)]))if r==3 else 0;G[(K.shape[1],r,d)]+=1
  if branch=="two" and K.shape[1]>=4:print("SPECIAL",idx,K.shape[1],r,d,flush=True)
  if r>3 or(r==3 and d==2):
   killed.append(idx)
   if branch=="two": print("CERTIFICATE",idx,"pi",pi.tolist(),"M map",ma,"U columns",K.T.tolist(),"3-pivots",I,"fixed Gram",B.tolist(),"disc",d,flush=True)
  if r==3 and d==1:r3use.append(idx)
 print(branch,len(G),"stats",dict(sorted(G.items())),"killed",len(killed),killed[:100],"rank3 saturated",len(r3use),r3use[:50],flush=True)
```

### fano35-partial-gram.cpp

```
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;using V=array<int,7>;using Mat=array<V,7>;int md(int a){a%=3;return a<0?a+3:a;}int B(int p,int n){return __builtin_parity(p&n);}
int rr(vector<vector<int>>&a,int n,vector<int>&piv){int r=0,m=a.size();for(int j=0;j<n;j++){int t=r;while(t<m&&!a[t][j])t++;if(t==m)continue;swap(a[r],a[t]);int v=a[r][j];for(int k=j;k<(int)a[r].size();k++)a[r][k]=a[r][k]*v%3;for(int i=0;i<m;i++)if(i!=r&&a[i][j]){v=3-a[i][j];for(int k=j;k<(int)a[i].size();k++)a[i][k]=(a[i][k]+v*a[r][k])%3;}piv.push_back(j);r++;}return r;}
struct Cou{int m,a,b;array<U,7>add;};
int main(int ac,char**av){if(ac<4)return 2;ifstream fin(av[1]);assert(fin);int lo=atoi(av[2]),hi=atoi(av[3]),geo=-1,weight,pp[7][2],M[14],tr[14]{},c=0,jj=0,p[14]{},n[14]{},label[7]={1,2,3,4,5,6,7};
std::uint64_t msk=2908840579ULL;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)for(int k=j+1;k<7;k++,c++)if(msk>>c&1){assert(jj<14);tr[jj++]=(1<<i)|(1<<j)|(1<<k);}assert(jj==14);
vector<vector<int>> T(7,vector<int>(14));for(int i=0;i<7;i++)for(int j=0;j<14;j++)T[i][j]=(tr[j]>>i)&1;vector<int>I,J;assert(rr(T,14,I)==6);for(int j=0;j<14;j++)if(find(I.begin(),I.end(),j)==I.end())J.push_back(j);assert(J.size()==8);int X[14][7]{};
for(int j=0;j<7;j++){X[J[j]][j]=1;for(int a=0;a<6;a++)X[I[a]][j]=md(-T[a][J[j]]);} // omitted eighth free column is replaced by the everywhere-one radical
long long totalvis[8]{},failr[8]{},faild[8]{},complete=0,pass=0;int disc2=0;
while(fin>>weight){++geo;for(auto&z:pp)for(int &j:z)fin>>j;for(int &j:M)fin>>j;if(geo<lo||geo>=hi)continue;
 do{
  if(label[0]!=1||label[1]!=2||!(label[2]==3||label[2]==4)||(label[2]==3&&label[3]!=4))continue;
  for(int g=0;g<7;g++)for(int i:pp[g])p[i]=label[g];vector<Cou> allowed[8];
  for(int k=1;k<=7;k++)for(int i=0;i<14;i++)for(int j=i+1;j<14;j++){
   if(__builtin_popcount(tr[i]&tr[j])+(M[i]==j)+(p[i]==p[j])>=2)continue;
   if((p[i]==p[M[i]]&&B(p[i],k))||(p[j]==p[M[j]]&&B(p[j],k)))continue;
   if(p[i]==p[j]&&B(p[i],k))continue;if(M[i]==j&&(B(p[i],k)||B(p[j],k)))continue;
   allowed[k].push_back({(1<<i)|(1<<j),i,j,{}});
  }
  int ord[7]={1,2,3,4,5,6,7};stable_sort(ord,ord+7,[&](int i,int j){return allowed[i].size()<allowed[j].size();});int base=ord[6];int Q[8][7]{};
  for(int k=1;k<=7;k++)for(int j=0;j<7;j++){for(int i=0;i<14;i++)if(B(p[i],k))Q[k][j]+=X[i][j];Q[k][j]%=3;}
  // Choose an invertible change of coordinates C so all unassigned q-q_base are supported on their first suffixRank axes.
  vector<vector<int>>rows;int suffix[8]{};auto insert=[&](vector<int>v){auto A=rows;A.push_back(v);vector<int>o;int d=rr(A,7,o);if(d>(int)rows.size())rows.push_back(v);};
  for(int k=5;k>=0;k--){vector<int>v(7);for(int a=0;a<7;a++)v[a]=md(Q[ord[k]][a]-Q[base][a]);insert(v);suffix[k]=rows.size();}
  for(int a=0;a<7;a++){vector<int>v(7);v[a]=1;insert(v);}assert(rows.size()==7);for(int a=0;a<7;a++){rows[a].resize(14);rows[a][7+a]=1;}vector<int>zz;assert(rr(rows,7,zz)==7);
  int Y[14][7]{},qq[8][7]{};for(int i=0;i<14;i++)for(int a=0;a<7;a++){for(int j=0;j<7;j++)Y[i][a]+=X[i][j]*rows[j][7+a];Y[i][a]%=3;}
  for(int k=1;k<=7;k++)for(int a=0;a<7;a++){for(int j=0;j<7;j++)qq[k][a]+=Q[k][j]*rows[j][7+a];qq[k][a]%=3;}
  array<U,7>acc{};int sums[7]{};for(int a=0;a<7;a++)for(int i=0;i<14;i++)sums[a]+=Y[i][a];
  for(int a=0;a<7;a++)for(int b=0;b<7;b++){int v=sums[a]*sums[b]-sums[a]*qq[base][b]-qq[base][a]*sums[b];for(int i=0;i<14;i++)v-=Y[i][a]*Y[M[i]][b];acc[a]|=U(md(v))<<(8*b);}
  for(int k=0;k<6;k++)for(auto &z:allowed[ord[k]])for(int a=0;a<7;a++)for(int b=0;b<7;b++){
   int x=-(Y[z.a][a]+Y[z.b][a])*(qq[ord[k]][b]-qq[base][b])-(Y[z.a][b]+Y[z.b][b])*(qq[ord[k]][a]-qq[base][a]);z.add[a]|=U(md(x))<<(8*b);
  }
  struct Gate{int r,d;};auto gate=[&](int first){int V[7][7],ori[7][7],ii[7],r=0;for(int i=first;i<7;i++)for(int j=first;j<7;j++){ori[i][j]=V[i][j]=int((acc[i]>>(8*j))&255)%3;}
   for(int j=first;j<7;j++){int t=first+r;while(t<7&&!V[t][j])t++;if(t==7)continue;for(int h=j;h<7;h++)swap(V[t][h],V[first+r][h]);int v=V[first+r][j];for(int i=first+r+1;i<7;i++)if(V[i][j]){int mm=(3-V[i][j])*v%3;for(int h=j+1;h<7;h++)V[i][h]=(V[i][h]+mm*V[first+r][h])%3;}ii[r++]=j;if(r==4)return Gate{r,0};}
   int d=1;if(r==3){int a=ii[0],b=ii[1],c=ii[2];d=md(ori[a][a]*(ori[b][b]*ori[c][c]-ori[b][c]*ori[c][b])-ori[a][b]*(ori[b][a]*ori[c][c]-ori[b][c]*ori[c][a])+ori[a][c]*(ori[b][a]*ori[c][b]-ori[b][b]*ori[c][a]));assert(d);}
   return Gate{r,d};
  };
  bool baseOK[1<<14]{};for(auto&z:allowed[base])baseOK[z.m]=1;
  auto walk=[&](auto&& self,int k,int used)->void{++totalvis[k];if(k==6&&!baseOK[16383^used])return;
   if(k>0 || suffix[k]<=4){auto g=gate(suffix[k]);if(g.r>3){failr[k]++;return;}if(g.r==3&&g.d==2){faild[k]++;return;}if(k==6){int pair=16383^used;while(pair){int i=__builtin_ctz(pair);pair&=pair-1;n[i]=base;}pass++;cout<<"PASS "<<geo<<" 0 "<<g.r<<" "<<g.d<<" p";for(int x:p)cout<<" "<<x;cout<<" n";for(int x:n)cout<<" "<<x;cout<<'\n';return;}}
   for(auto&z:allowed[ord[k]])if(!(z.m&used)){n[z.a]=n[z.b]=ord[k];for(int a=0;a<7;a++)acc[a]+=z.add[a];self(self,k+1,used|z.m);for(int a=0;a<7;a++)acc[a]-=z.add[a];}
  };walk(walk,0,0);
 }while(next_permutation(label,label+7));
 cout<<"geometry finished "<<geo<<" 0 cumulative pass "<<pass<<endl;
}cout<<"FINAL pass "<<pass<<" nodes";for(auto q:totalvis)cout<<" "<<q;cout<<" reject-rank";for(auto q:failr)cout<<" "<<q;cout<<" reject-disc";for(auto q:faild)cout<<" "<<q;cout<<endl;}
```

### fano35-mate-two-fast.cpp

```
#include <bits/stdc++.h>
using namespace std;int md(int a){return(a%3+3)%3;}
int rg(int a[14][14],int m,int n,int*idx=nullptr){int r=0;for(int j=0;j<n;j++){int i=r;while(i<m&&!a[i][j])i++;if(i==m)continue;if(idx)idx[r]=j;for(int t=0;t<n;t++)swap(a[r][t],a[i][t]);int v=a[r][j];for(int t=j;t<n;t++)a[r][t]=a[r][t]*v%3;for(int k=0;k<m;k++)if(k!=r&&a[k][j]){int v=3-a[k][j];for(int t=j;t<n;t++)a[k][t]=(a[k][t]+v*a[r][t])%3;}r++;}return r;}
int main(int argc,char**argv){int start=argc>1?atoi(argv[1]):0;int end=argc>2?atoi(argv[2]):20000;ifstream file("fano35-mate-two-geometry.dat");assert(file);
 const int T[14][3]={{0,1,2},{0,1,3},{0,2,5},{0,3,4},{0,4,6},{0,5,6},{1,2,4},{1,3,6},{1,4,5},{1,5,6},{2,3,5},{2,3,6},{2,4,6},{3,4,5}};
 const int miss[7]={2,1,4,3,5,7,6};int tg[14]{},pairY[7][2]{},U[14][14]{},id[14]{},X[14][8]{},mate[14]{};
 for(int i=0;i<14;i++)for(int t:T[i]){tg[i]|=1<<t;U[t][i]=1;}for(int i=0;i<14;i++)for(int j=0;j<i;j++)if(!(tg[i]&tg[j])){int c=__builtin_ctz(127^(tg[i]|tg[j]));pairY[c][0]=j;pairY[c][1]=i;mate[i]=j;mate[j]=i;}
 int rr=rg(U,7,14,id);assert(rr==6);int n=0;for(int j=0;j<14;j++)if(find(id,id+rr,j)==id+rr){X[j][n]=1;for(int q=0;q<rr;q++)X[id[q]][n]=md(-U[q][j]);n++;}assert(n==8);

 int oldp[14]{},neg[14]{},nct[8]{},trueMate[14],xpair[7][2],code[4],classP[7],Q[8][8],A[8][8];long long base=0,phys=0,pass=0,allH[9]{},discs[3]{},stepno=0;
 int exceptional[4]={pairY[0][0],pairY[0][1],pairY[1][0],pairY[1][1]};const int pat[3][2][2]={{{0,1},{2,3}},{{0,2},{1,3}},{{0,3},{1,2}}};
 auto f=[](int p,int n){return __builtin_popcount(p&n)%2;};
 int orbit,pt=-1,mt=0;
 while(file>>orbit){++pt;for(auto &x:xpair)for(auto &v:x)file>>v;for(auto &v:trueMate)file>>v;if(pt<start||pt>=end)continue;
  // label-free capacity: no M edge can share two Z neighbors; no P pair can share two.
  bool allow=1;for(int i=0;i<14;i++)if(__builtin_popcount(tg[i]&tg[trueMate[i]])>1)allow=0;
  for(int g=0;g<7;g++)if(__builtin_popcount(tg[xpair[g][0]]&tg[xpair[g][1]])>1)allow=0;
  if(!allow){cout<<"geometry impossible "<<pt<<" "<<mt<<endl;continue;}
  int sum[8]{};for(int i=0;i<14;i++)for(int a=0;a<8;a++)sum[a]+=X[i][a];for(int a=0;a<8;a++)for(int b=0;b<8;b++){int v=sum[a]*sum[b];for(int i=0;i<14;i++)v-=X[i][a]*X[trueMate[i]][b];A[a][b]=md(v);}
  for(int third:{3,4})for(int fourth=3;fourth<=7;fourth++){if(fourth==third||(third==3&&fourth!=4))continue;int P[7]={1,2,third,fourth},k=4;for(int j=3;j<8;j++)if(j!=third&&j!=fourth)P[k++]=j;
  do{memset(Q,0,sizeof(Q));for(int g=0;g<7;g++)for(int t:xpair[g]){oldp[t]=P[g];for(int nn=1;nn<=7;nn++)if(f(P[g],nn))for(int a=0;a<8;a++)Q[nn][a]+=X[t][a];}for(int i=1;i<8;i++)for(int a=0;a<8;a++)Q[i][a]%=3;
  using B64=unsigned long long; B64 term[14][8][8]{},acc[8]{};
  for(int a=0;a<8;a++)for(int b=0;b<8;b++){
   acc[a]|=B64(A[a][b])<<(8*b);
   for(int i=0;i<14;i++)for(int nn=1;nn<=7;nn++)
    term[i][nn][a]|=B64(md(-X[i][a]*Q[nn][b]-Q[nn][a]*X[i][b]))<<(8*b);
  }
  static unsigned short lut[65536];static bool lutready=false;if(!lutready){for(int i=0;i<65536;i++){int v=(i%256)%3,w=(i/256)%3;lut[i]=(v==1)+2*(w==1)+256*(v==2)+512*(w==2);}lutready=true;}
  int forbidden[14]{};for(int i=0;i<14;i++)for(int j=0;j<i;j++)if(__builtin_popcount(tg[i]&tg[j])+int(trueMate[i]==j)+int(oldp[i]==oldp[j])>=2){forbidden[i]|=1<<j;forbidden[j]|=1<<i;}
  int occupied[8]{};auto set=[&](int v,int nn){if(nct[nn]==2||(forbidden[v]&occupied[nn]))return false;
   if(trueMate[v]>=0&&oldp[trueMate[v]]==oldp[v]&&f(oldp[v],nn))return false;
   if(f(oldp[v],nn)){for(int g=0;g<7;g++)if(P[g]==oldp[v]&&((occupied[nn]>>xpair[g][0]&1)||(occupied[nn]>>xpair[g][1]&1)))return false;}
   if((occupied[nn]>>trueMate[v]&1)&&(f(oldp[v],nn)||f(oldp[trueMate[v]],nn)))return false;
   for(int a=0;a<8;a++)acc[a]+=term[v][nn][a];neg[v]=nn;nct[nn]++;occupied[nn]|=1<<v;return true;};
  auto unset=[&](int v){for(int a=0;a<8;a++)acc[a]-=term[v][neg[v]][a];nct[neg[v]]--;occupied[neg[v]]^=1<<v;neg[v]=0;};
  int order[14];for(int g=0;g<2;g++){order[2*g]=xpair[g+5][0];order[2*g+1]=xpair[g+5][1];}for(int g=0;g<5;g++){order[4+2*g]=xpair[g][0];order[5+2*g]=xpair[g][1];}
  auto walk=[&](auto&&self,int k)->void{
   if(k<14){int v=order[k];for(int nn=1;nn<=7;nn++)if(set(v,nn)){self(self,k+1);unset(v);}return;}phys++;
   int ix[8],r=0,d=1;unsigned char one[8],two[8];
   for(int a=0;a<8;a++){B64 v=acc[a];unsigned t=lut[v&65535]|(lut[(v>>16)&65535]<<2)|(lut[(v>>32)&65535]<<4)|(lut[(v>>48)&65535]<<6);one[a]=t;two[a]=t>>8;}
   for(int j=0;j<8;j++){unsigned bit=1u<<j;int i=r;while(i<8&&!((one[i]|two[i])&bit))++i;if(i==8)continue;swap(one[i],one[r]);swap(two[i],two[r]);if(two[r]&bit)swap(one[r],two[r]);
    for(int t=r+1;t<8;t++)if((one[t]|two[t])&bit){unsigned a=one[t],b=two[t],c=one[r],e=two[r];if(a&bit)swap(c,e);unsigned f=~(a|b),z=~(c|e);one[t]=(a&z)|(f&c)|(b&e);two[t]=(b&z)|(f&e)|(a&c);}
    ix[r++]=j;
   }
   allH[r]++;if(r==3){int tt[3][3]{};for(int u=0;u<3;u++)for(int v=0;v<3;v++)tt[u][v]=((acc[ix[u]]>>(8*ix[v]))&255)%3;
    d=md(tt[0][0]*(tt[1][1]*tt[2][2]-tt[1][2]*tt[2][1])-tt[0][1]*(tt[1][0]*tt[2][2]-tt[1][2]*tt[2][0])+tt[0][2]*(tt[1][0]*tt[2][1]-tt[1][1]*tt[2][0]));assert(d);discs[d]++;}
   if(r<3||(r==3&&d==1)){pass++;cout<<"PASS "<<pt<<" "<<mt<<" "<<r<<" "<<d<<" p";for(int i:oldp)cout<<" "<<i;cout<<" n";for(int i:neg)cout<<" "<<i;cout<<endl;}
  };walk(walk,0);
  }while(next_permutation(P+4,P+7));}
  cout<<"geometry finished "<<pt<<" "<<mt<<" cumulative physical "<<phys<<" pass "<<pass<<endl;
 }
 cout<<"FINAL 2-aligned physical "<<phys<<" ranks";for(auto v:allH)cout<<" "<<v;cout<<" disc3 "<<discs[1]<<" "<<discs[2]<<" pass "<<pass<<endl;
}
```

**Portable replay.** The inline C++ decoder now uses a 64-bit mask for all 35 candidate positions and asserts the 14 output slots. The 342 PASS records and 38,429 final-pair unfilled-node count were replayed unchanged; all 344 output lines match byte-for-byte (SHA-256 `4baa4bd532c90f6180d5fcf766be7f41bb40914d89da00fbdf2bd81ebc248677`). The separate Python certificates are unaffected.
