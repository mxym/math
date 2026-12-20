# Independent wider replay of the k=5 exclusion

Research progress, 2026-12-20. Zhang, Yongxian.

Use the five normalized core representatives in the [k≤4 note](../2026-12-20-fano-binary-fiber-matching-four-bound.md). Reconstruct the old 43-site adjacency, choose a different rank-41 principal basis (descending previous physical indices, not ascending), form its actual rational inverse, and independently regenerate legal new-vertex footprints by directly checking old-pair and candidate-vertex upper bounds. Enumerate all disjoint W-footprint pairs passing the real 2×2 Schur condition; DO NOT use the first search's ternary twin filter. This gives 5,102,508 anchors rather than 20,742. For each required H endpoint pair c=(i,j), any realization must have H_c less its anchor usage many physically distinct W-footprints above c; compute the entire permitted set (or stop when H_c witnesses exist), using the old 41+3 principal determinant square condition for either Z1 overlap and each possible adjacency pair. This more elementary quota excludes 5,102,505 of the 5,102,508 anchors on its own, leaving exactly one each in orbit reps 0,10,11. For these three construct directly the 16×16 block of L using fourteen old Y0 and the two new Y2, reconstruct its 15×16 (only nine nonzero rows) triple incidence; take the literal 9-dimensional kernel modulo three; evaluate XᵀLX/3 modulo three. Each of the three ranks is five, contradicting the necessary ≤3. There is also a simpler way to finish from the reported zero-or-one counts. The eight old Z₁ sites are all isolated in the 43-site scaffold, so their relabeling identifies the same feasible W-footprint-pair graph for every edge label in K₈. In an actual extension its 28 distinct edge labels would require 28 disjoint footprint pairs: repeating even one footprint would give two Y₂ sites five common W neighbors. A scaffold with at most one surviving unordered pair therefore already fails. The literal secondary ternary check above gives an additional witness, but is not required for this argument.

This alternate replay verifies the same k≤4 ceiling without using any earlier twin-difference/fingerprint formula. It still uses the existing 35-site classifier/theoretical input for the list of five, and is not an independently discovered proof of the full graph.

Reproduce after generating fano35-mate-five.txt as in that note: OPENBLAS_NUM_THREADS=1 python fano35-five-recheck.py ; g++ -std=c++17 -O3 fano35-five-recheck.cpp -o fivecheck ; for k in 0 1 10 11 32; do echo CORE "$k"; ./fivecheck "fano35-five-recheck${k}.dat"; done > fano35-five-recheck-anchors.txt ; python fano35-five-last-three.py.

Primary first-run exhaustive 20,742 anchor-level receipts also exist, archive gzip tar SHA256 7d2670480c9c59d5d14f284a00a7068bc7d85f078afae88aee546f6680e506bc, length 147372. It contains five files with fields anchor index, normalized row pair, remaining distinct footprints, disjoint count, overlap count, rejection code (1=all<54, 2=overlap<24, 3=disjoint<30, 4=missing H quota), endpoint i,j of the missing H cell when applicable; and a C++ source regenerating them. The [primary receipt archive](primary-anchor-receipts.tar.gz.b64) is base64-encoded. Decode and verify SHA-256 before extracting (e.g. `base64 -d primary-anchor-receipts.tar.gz.b64 > primary-anchor-receipts.tar.gz`). These receipts are supporting evidence, not new cases.

### fano35-five-recheck.py

```
from itertools import combinations,product
from functools import reduce
from math import lcm,gcd,prod, isqrt
import pathlib, sympy as sp,sys
root=pathlib.Path(__file__).parent
tr=[t for k,t in enumerate(combinations(range(7),3))if 2908840579>>k&1]
B=lambda i,j:(i&j).bit_count()%2
lines=[k for k in (root/"fano35-mate-five.txt").read_text().splitlines()if k.startswith("PASS")]
def main(idx):
 w=lines[idx].split();p=list(map(int,w[6:20]));n=list(map(int,w[21:35]))
 dp=sorted([(next(iter(set(range(7))-set(tr[i])-set(tr[j]))),i,j)for i,j in combinations(range(14),2)if not set(tr[i])&set(tr[j])])
 four=[h for a,b,c in dp[:2]for h in (b,c)]
 mt=list(combinations(range(4),2))[int(w[2])][1];others=[i for i in (1,2,3)if i!=mt];ma=[(four[0],four[mt]),tuple(four[i]for i in others)]+[(a,b)for _,a,b in dp[2:]]
 E=[set()for _ in range(43)]
 def edge(i,j):E[i].add(j);E[j].add(i)
 for a,b in product(range(7),range(7)):
  if B(a+1,b+1):edge(a,7+b)
 for i in range(14):
  for k in [p[i]-1,6+n[i],*[14+s for s in tr[i]]]:edge(29+i,k)
 for i,j in ma:edge(29+i,29+j)
 A=sp.Matrix(43,43,lambda i,j:int(j in E[i]));D=27*sp.eye(43)-9*A+sp.ones(43)
 perm=list(range(42,-1,-1));ids=[perm[i]for i in D[:,perm].rref()[1]];assert len(ids)==41;C=D.extract(ids,ids);inv=C.inv(method="DM");h=reduce(lcm,[int(a.q)for a in inv]);M=h*inv;assert h*sp.eye(41)==C*M
 det=int(C.det(method="domain-ge"));q=prod(int(f)for f,e in sp.factorint(det*h).items()if e%2);assert isqrt(det*h//q)**2*q==det*h
 import numpy as np
 dmat=np.asarray(M,dtype=np.int64)
 assert 41*64*int(np.abs(dmat).sum())<2**62
 rows=[]; hits=0
 for u,v in combinations(range(14),2):
  for a,b,c in product(range(7),range(7),range(7)):
   W={a,b+7,c+14,u+29,v+29};V=W|{21,22}
   if any(len(E[j]&E[k])+int(k in E[j])>=2 for j,k in combinations(V,2)):continue
   if any(len(N&V)+int(j in V)>2 for j,N in enumerate(E)):continue
   X=np.asarray([1-9*int(j in V)for j in ids],dtype=np.int64)
   if 28*h<int(X@dmat@X):continue
   rows.append((a+1,b+1,c,u,v,sum(1<<j for j in W)))
 fo=root/f"fano35-five-recheck{idx}.dat"
 with fo.open("w")as f:
  print(41,h,q,len(rows),0,file=f);print(*ids,file=f);print(*(sum(1<<j for j in Nei)for Nei in E),file=f)
  for i in range(41):print(*M[i,:],file=f)
  for row in rows:print(*row,file=f)
 print(idx,"alternate reversed 41-index basis; denominator",h,"principal class",q,"footprints",len(rows),flush=True)
for idx in (0,1,10,11,32):main(idx)
```

### fano35-five-recheck.cpp

```
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <cmath>
#include <cassert>
#include <numeric>
#include <cstdint>
#include <set>
using namespace std; using Z=long long; using U=unsigned long long;using T=__int128_t;
static int pc(U x){return __builtin_popcountll(x);}
static bool sq(T x,int q){if(x<0||x%q)return false;x/=q;if((0x0202021202030213ULL>>(int(x&63))&1)==0){int z=(int)(x%64);bool yes=false;for(int i=0;i<32;i++)if(i*i%64==z)yes=true;if(!yes)return false;}auto v=(unsigned long long)sqrtl((long double)x);while(T(v)*v>x)--v;while(T(v+1)*(v+1)<=x)++v;return T(v)*v==x;}
int main(int ac,char**av){assert(ac==2);FILE*f=fopen(av[1],"r");int d,q,n,t;Z h;assert(f);fscanf(f,"%d%lld%d%d%d",&d,&h,&q,&n,&t);assert(d==41 && n<6000);int J[43];U E[43];for(int i=0;i<d;i++)fscanf(f,"%d",J+i);for(auto &x:E)fscanf(f,"%llu",&x);Z M[43][43];for(int i=0;i<d;i++)for(int j=0;j<d;j++)fscanf(f,"%lld",&M[i][j]);vector<U> m(n);vector<vector<int>> xx(n,vector<int>(d));vector<vector<Z>> v(n,vector<Z>(d));vector<pair<int,int>>gate(n);
for(int i=0;i<n;i++){int a,b,c,u,w;fscanf(f,"%d%d%d%d%d%llu",&a,&b,&c,&u,&w,&m[i]);gate[i]={u,w};U mm=m[i]|(3ULL<<21);for(int j=0;j<d;j++)xx[i][j]=1-9*((mm>>J[j])&1);for(int j=0;j<d;j++)for(int k=0;k<d;k++)v[i][j]+=xx[i][k]*M[k][j];}
vector<pair<int,int>> twins(t);for(auto& [u,w]:twins)fscanf(f,"%d%d",&u,&w);fclose(f);
vector<Z> b(n*n); vector<Z> diag(n);for(int i=0;i<n;i++)for(int j=0;j<=i;j++){Z s=h;for(int k=0;k<d;k++)s-=v[i][k]*xx[j][k];b[i*n+j]=b[j*n+i]=s;if(i==j)diag[i]=s+27*h;}

Z scale=3*h;for(auto w:b)scale=gcd(scale,llabs(w));for(auto w:diag)scale=gcd(scale,w);
Z factor=scale,co=q;for(Z p=2;p*p<=factor;p++)while(factor%p==0){factor/=p;if(co%p==0)co/=p;else co*=p;}if(factor>1){if(co%factor==0)co/=factor;else co*=factor;}assert(co<2147483647);
for(auto &z:b)z/=scale;for(auto &z:diag)z/=scale;Z sh=3*h/scale;
vector<vector<int>>cell(196);vector<int> tar(196);for(int k=0;k<n;k++){auto [u,v]=gate[k];cell[14*u+v].push_back(k);}vector<int>order;for(int u=0;u<14;u++)for(int v=u+1;v<14;v++){int a=14*u+v;tar[a]=2-((E[29+u]>>(29+v))&1)-pc(E[29+u]&E[29+v]);if(tar[a]>0)order.push_back(a);}sort(order.begin(),order.end(),[&](int a,int b){return cell[a].size()<cell[b].size();});long long anchors=0,absent=0,low=0,any=0;long long reviewed=0;
for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(m[i]&m[j])continue;Z x=diag[i],y=diag[j],z=b[i*n+j];T e=T(x)*y-T(z)*z;if(e<0)continue;anchors++;
int gi=14*gate[i].first+gate[i].second,gj=14*gate[j].first+gate[j].second;
auto poss=[&](int k){if(k==i||k==j)return 0;int a=pc(m[i]&m[k]),b0=pc(m[j]&m[k]);if(a>2||b0>2)return 0;int out=0;Z w=diag[k];for(int o=1;o>=0;o--){if(a+o>2||b0+o>2)continue;for(int v=0;v<3;v++){int ca=v==1,cb=v==2;if(a+o+ca>2||b0+o+cb>2)continue;Z r=b[i*n+k]+sh*(2-o-3*ca),s=b[j*n+k]+sh*(2-o-3*cb);if(T(x)*w<T(r)*r||T(y)*w<T(s)*s)continue;T det=e*w-T(y)*r*r+2*T(z)*r*s-T(x)*s*s;if(sq(det,(int)co)){out|=1<<o;break;}}}return out;};
bool ok=1;for(int c:order){int need=tar[c]-(gi==c)-(gj==c);if(need<=0)continue;int count=0;for(int k:cell[c])if(poss(k)&&++count>=need)break;if(count<need){ok=0;break;}}
if(!ok){absent++;continue;}reviewed++;int a=0,u=0,v=0;for(int k=0;k<n;k++){int t=poss(k);a+=t!=0;u+=(t&1)!=0;v+=(t&2)!=0;}if(a<54||u<30||v<24){low++;continue;}any++;if(any<=6)printf("UNRESOLVED %d %d %d %d %d\n",i,j,a,u,v);}
printf("real twin anchors %lld, absent H quota %lld, insufficient 54/30/24 %lld, unresolved %lld; nonprimitive scaling %lld, adjusted squareclass %lld\n",anchors,absent,low,any,scale,co);}
```

### fano35-five-last-three.py

```
from pathlib import Path
import itertools,sys, numpy as np
root=Path(__file__).parent;trlist=list(itertools.combinations(range(7),3));tr=[set(t)for k,t in enumerate(trlist)if (2908840579>>k)&1]
old=[s for s in (root/"fano35-mate-five.txt").read_text().splitlines()if s.startswith("PASS")]
def reduce3(X):
 X=X.copy()%3; piv=[];i=0
 for j in range(X.shape[1]):
  nz=np.flatnonzero(X[i:,j])
  if not len(nz):continue
  k=i+nz[0];X[[i,k]]=X[[k,i]]
  if X[i,j]==2:X[i]=2*X[i]%3
  for a in range(X.shape[0]):
   if a!=i:X[a]=(X[a]-X[a,j]*X[i])%3
  piv.append(j);i+=1
 return X,piv
for line in (root/"fano35-five-recheck-anchors.txt").read_text().splitlines():
 if line.startswith("CORE"):g=int(line.split()[1]);dat=[*map(str.split,(root/f"fano35-five-recheck{g}.dat").read_text().splitlines())];oldgraph=list(map(int,dat[2]));oldp=list(map(int,old[g].split()[6:20]));oldn=list(map(int,old[g].split()[21:35]))
 if not line.startswith("UNRESOLVED"):continue
 i,j=map(int,line.split()[1:3]);R=[list(map(int,dat[3+41+k]))for k in (i,j)]
 Z=tr+[{7,8,r[2]}for r in R];P=oldp+[r[0]for r in R];N=oldn+[r[1]for r in R];A=np.zeros((16,16),np.int64)
 for u,v in itertools.combinations(range(14),2):A[u,v]=A[v,u]=(oldgraph[29+u]>>(29+v))&1
 for k,r in enumerate(R):
  for z in r[3:5]:A[14+k,z]=A[z,14+k]=1
 T=np.array([[(k in z)for z in Z]for k in range(15)],np.int64);L=np.array([[63*(a==b)-21*A[a,b]+12-7*len(Z[a]&Z[b])-9*((P[a]==P[b])+(N[a]==N[b]))-3*((P[a]&N[b]).bit_count()%2+(P[b]&N[a]).bit_count()%2)for b in range(16)]for a in range(16)])
 U,I=reduce3(T);J=[j for j in range(16)if j not in I];X=np.zeros((16,len(J)),np.int64);X[J,np.arange(len(J))]=1;X[I]=-U[:len(I),J];G=X.T@L@X;assert not(G%3).any()
 G=G//3%3;_,I=reduce3(G);print("core",g,"actual enlarged triple-kernel",len(J),"secondary rank",len(I),"physical rows",R,flush=True);assert len(I)>3 or (len(I)==3 and round(np.linalg.det(G[np.ix_(I,I)]))%3==2)
```

### fano35-five-recheck.txt

```
0 alternate reversed 41-index basis; denominator 6475799232 principal class 1 footprints 2329
1 alternate reversed 41-index basis; denominator 760619160 principal class 1 footprints 1702
10 alternate reversed 41-index basis; denominator 10783529568 principal class 1 footprints 2952
11 alternate reversed 41-index basis; denominator 2005512264 principal class 7 footprints 3178
32 alternate reversed 41-index basis; denominator 52785879552 principal class 1 footprints 3125
```

### fano35-five-recheck-anchors.txt

```
CORE 0
UNRESOLVED 46 1582 262 147 117
real twin anchors 738461, absent H quota 738460, insufficient 54/30/24 0, unresolved 1; nonprimitive scaling 63504, adjusted squareclass 1
CORE 1
real twin anchors 400609, absent H quota 400609, insufficient 54/30/24 0, unresolved 0; nonprimitive scaling 15876, adjusted squareclass 1
CORE 10
UNRESOLVED 1486 1950 451 264 187
real twin anchors 1200988, absent H quota 1200987, insufficient 54/30/24 0, unresolved 1; nonprimitive scaling 63504, adjusted squareclass 1
CORE 11
UNRESOLVED 1239 2552 841 463 378
real twin anchors 1441534, absent H quota 1441533, insufficient 54/30/24 0, unresolved 1; nonprimitive scaling 2268, adjusted squareclass 1
CORE 32
real twin anchors 1320916, absent H quota 1320916, insufficient 54/30/24 0, unresolved 0; nonprimitive scaling 63504, adjusted squareclass 1
```

### fano35-five-last-three.txt

```
core 0 actual enlarged triple-kernel 9 secondary rank 5 physical rows [[2, 1, 1, 0, 4, 9126838402], [3, 4, 3, 5, 12, 2216203256836]]
core 10 actual enlarged triple-kernel 9 secondary rank 5 physical rows [[5, 3, 3, 3, 12, 2203318354448], [7, 6, 2, 5, 11, 1116691566656]]
core 11 actual enlarged triple-kernel 9 secondary rank 5 physical rows [[6, 3, 6, 2, 12, 2201171788320], [4, 5, 2, 7, 10, 618475358216]]
```
