# Rank-defective Fano field: on either shore at most three internal mate-pairs

Research progress, 2026-12-20. Zhang, Yongxian.

The existence of SRG(99,14,1,2) itself, the existence of an integral norm-14 (−4)-field, and its rank-15 triple-incidence case are not decided here. Conditional on such a field and rank₂ T=14, this calculation excludes exactly four internal matched pairs in the Y0-fibers on either p or n shore. Combined with the [preceding k≥5 exclusions](../2026-12-20-fano-binary-fiber-matching-four-bound.md), the new bound is k≤3. It imposes no restrictions on global Seidel rank. The 35/8/56 equitable partition by itself is prior; the present scope is a finite exclusion on the extra signed-Fano data.

Fix the canonical simple 2-(7,3,2) (14 triples/mask 2908840579); each triple has a unique disjoint mate, defining δ. Denote by M the adjacency perfect matching within Y0 and by π the two-fibers of the selected signed shore. Every common M,π edge lies in δ, because the shared signed neighbor uses the adjacent endpoints' whole λ=1 budget. Thus when k=4 exactly four δ groups are common; the remaining six endpoints are paired by π and M via disjoint perfect matchings. Enumerate C(7,3)·15·8=4,200 labelled couplings. The full explicitly enumerated 42-element triple design automorphism group reduces them to canonical representatives, pruning any case where an M or π pair shares two Z0 neighbors. Precisely 24 admissible geometries remain, with union of raw orbit sizes 868. There is no assumption that the two matchings' non-common edges are excluded from δ.

For each geometry order the three exceptional π pairs first. GL3(2) permits fixing their first two labels 1,2, then the third equals either 3 (dependent, sum) or 4 (independent); try both and every permutation of the remaining four positive labels. Assign every negative label exactly twice; reject only forced old-site common-neighbor violations as in the earlier k=5 enumeration. This leaves 35,226,080 normalized candidates. Evaluate the old eight-dimensional ternary triple-kernel Gram from the established local lattice. Its rank histogram for 0..8 is (0,0,2,590,53978,1407873,11239313,22524324,0), and of the 590 rank-three, 365 have square regular determinant. BOTH rank-two candidates are retained. The 367 labels fall in 252 verified orbits under the 42 design and 168 signed Fano relabelings that preserve the two shores, without assuming a graph automorphism. Orbit sizes 1:210, 2:13, 3:5, 4:19, 8:5. The two rank-two labels form a single orbit (representative 362).

For every representative set H=W∪Z1 with 43 vertices, W=P7∪N7∪Z0_7∪Y0_14 and the independent 8-set Z1 omitted from all W neighborhoods. A necessary Gram is D=27I−9A_H+J, the restriction of the global 63-scaled orthogonal projection to the negative eigenspace. For 61 cores it is NOT positive semidefinite, witnessed by a strictly negative diagonal after an explicit sequence of positive fraction-free Schur pivots. Specifically starting U=D, p=1, repeatedly select a positive pivot U_ii and put U'_jk=(U_ii U_jk−U_ji U_ik)/p, p←U_ii. Each active U is a positive factor times the rational Schur block. Thus the indicated negative diagonal means an integer negative bordered principal determinant after the listed positive pivots; the row indices are in the per-orbit manifest. All remaining 191 cores give positive rank 41 with zero final off-diagonal; lower rank and failed computations would be reported separately, not discarded. This includes the rank-two ternary representative.

For a rank-41 core use the reversed-order independent integer Schur argument of the [wider k=5 replay](../2026-12-20-fano-four-replay/README.md) (the particular choice of 41 old indices is immaterial; here positive pivots in ascending index). Candidate new vertices have their Z1 pair label and W foot (one signed label on each shore, one Z0 and two Y0 endpoints). A pair of twin sites, having the same edge in K8[Z1], have no adjacency and disjoint W footprints. Select every physically admissible separated twin anchor with psd 2×2 residual; NO ternary twin filter. The sum over the 191 cores is 81,668,607 real anchors. For each third vertex k, its template must attain a nonnegative perfect-square principal determinant at the old 41 sites and these 3 new sites (or determinant zero), for at least one Z1 overlap/adjacency choice. As in that replay, if any still-required H_{ij} quota of distinct W footprints cannot be filled, or if the 54/30/24 global topological quotas fail, the twin anchor cannot occur.

Crucial global count: the 8 Z1 sites are isolated in H. Thus each of the 28 pairs of them has exactly the SAME admissible twin-anchor list under S8 relabeling. Each needs two Y2 with those Z1 neighbors, and all 56 physical Y2 have pairwise DISTINCT W footprints: a coincident 5-neighbor W set alone exceeds the common-neighbor bound. Therefore a true extension requires a matching of size at least 28 in the graph of surviving footprint pairs, in particular at least 28 distinct anchors. No matching solver needed here: in 131 cores the list is empty, 44 cores have one, 14 cores have two, and 2 have three. All lie below 28, hence every k=4 core is excluded by a strict necessary condition. Interchanging the signed shores imposes the same bound on the other shore; the two counts need not be equal. The small lists are candidate anchors, not Conway subgraphs.

Reproduce using Python 3.10+ (NumPy + SymPy) and a standard C++17 compiler. Run the literal commands below without time cutoffs. The search never removes a case for a timeout/low rank.
```sh
python fano35-four-geometries.py
g++ -O3 -std=c++17 fano35-mate-four.cpp -o m4 && ./m4 > fano35-mate-four.txt
python fano35-four-orbits.py
OPENBLAS_NUM_THREADS=1 python fano35-four-recheck.py > fano35-four-export.txt
g++ -O3 -std=c++17 fano35-four-recheck.cpp -o fano35-four-recheck
mkdir -p fano_four_rechecks
for f in fano35-four-recheck[0-9]*.dat; do i=${f#fano35-four-recheck}; i=${i%.dat}; o=$(printf 'fano_four_rechecks/core%03d' "$i"); ./fano35-four-recheck "$f" > "$o.txt"; sha256sum "$o.txt" | cut -d' ' -f1 > "$o.ok"; done
python fano35-four-aggregate.py
```
The deterministic full manifest (61 explicit negative pivot chains and 191 per-core output digests/counts) SHA-256 is 46e14b4c096eb0992084d7823825abec071bd22222a882a07891b0888e6eb570. The [manifest](case-manifest.txt) records all 252 orbits. The checksum is over the rows below the summary. Recheck as reported on the actual fresh 252-orbit classification, not an extrapolation from k=5.

### fano35-four-geometries.py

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
seen=set();reps=[]
for xyz in itertools.combinations(range(7),3):
 free=sorted(sum((list(pairs[i]) for i in xyz),[]));common=[pairs[i]for i in range(7)if i not in xyz]
 for P in perms(free):
  for M in perms(free):
   if set(P)&set(M):continue
   pi=canon(P+tuple(common));ma=canon(M+tuple(common))
   if(pi,ma)in seen:continue
   orb=set((canon([(h[x],h[y])for x,y in pi]),canon([(h[x],h[y])for x,y in ma])) for h in H)
   seen.update(orb)
   if any(len(set(tt[i])&set(tt[j]))>1 for i,j in pi+ma):continue
   ordered=list(P)+common
   im=list(range(14))
   for a,b in ma:im[a]=b;im[b]=a
   reps.append([len(orb),*[v for t in ordered for v in t],*im])
with open(D/"fano35-mate-four-geometry.dat","w")as f:
 for r in reps:print(*r,file=f)
print("covered all labelled couplings",len(seen),"all 4200; canonical physical geometries",len(reps),"sum of orbit sizes",sum(r[0]for r in reps));assert len(seen)==4200
```

### fano35-mate-four.cpp

```
#include <bits/stdc++.h>
using namespace std;int md(int a){return(a%3+3)%3;}
int rg(int a[14][14],int m,int n,int*idx=nullptr){int r=0;for(int j=0;j<n;j++){int i=r;while(i<m&&!a[i][j])i++;if(i==m)continue;if(idx)idx[r]=j;for(int t=0;t<n;t++)swap(a[r][t],a[i][t]);int v=a[r][j];for(int t=j;t<n;t++)a[r][t]=a[r][t]*v%3;for(int k=0;k<m;k++)if(k!=r&&a[k][j]){int v=3-a[k][j];for(int t=j;t<n;t++)a[k][t]=(a[k][t]+v*a[r][t])%3;}r++;}return r;}
int main(int argc,char**argv){int start=argc>1?atoi(argv[1]):0;int end=argc>2?atoi(argv[2]):10000;ifstream file("fano35-mate-four-geometry.dat");assert(file);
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
  for(int third:{3,4}){int P[7]={1,2,third},k=3;for(int j=3;j<8;j++)if(j!=third)P[k++]=j;
  do{memset(Q,0,sizeof(Q));for(int g=0;g<7;g++)for(int t:xpair[g]){oldp[t]=P[g];for(int nn=1;nn<=7;nn++)if(f(P[g],nn))for(int a=0;a<8;a++)Q[nn][a]+=X[t][a];}for(int i=1;i<8;i++)for(int a=0;a<8;a++)Q[i][a]%=3;
  int forbidden[14]{};for(int i=0;i<14;i++)for(int j=0;j<i;j++)if(__builtin_popcount(tg[i]&tg[j])+int(trueMate[i]==j)+int(oldp[i]==oldp[j])>=2){forbidden[i]|=1<<j;forbidden[j]|=1<<i;}
  int occupied[8]{};auto set=[&](int v,int nn){if(nct[nn]==2||(forbidden[v]&occupied[nn]))return false;
   if(trueMate[v]>=0&&oldp[trueMate[v]]==oldp[v]&&f(oldp[v],nn))return false;
   if(f(oldp[v],nn)){for(int g=0;g<7;g++)if(P[g]==oldp[v]&&((occupied[nn]>>xpair[g][0]&1)||(occupied[nn]>>xpair[g][1]&1)))return false;}
   if((occupied[nn]>>trueMate[v]&1)&&(f(oldp[v],nn)||f(oldp[trueMate[v]],nn)))return false;
   neg[v]=nn;nct[nn]++;occupied[nn]|=1<<v;return true;};
  auto unset=[&](int v){nct[neg[v]]--;occupied[neg[v]]^=1<<v;neg[v]=0;};
  int order[14];for(int g=0;g<4;g++){order[2*g]=xpair[g+3][0];order[2*g+1]=xpair[g+3][1];}for(int g=0;g<3;g++){order[8+2*g]=xpair[g][0];order[9+2*g]=xpair[g][1];}
  auto walk=[&](auto&&self,int k)->void{
   if(k<14){int v=order[k];for(int nn=1;nn<=7;nn++)if(set(v,nn)){self(self,k+1);unset(v);}return;}phys++;
   int V[14][14]{},save[14][14],ix[14];for(int a=0;a<8;a++)for(int b=a;b<8;b++){int v=A[a][b];for(int i=0;i<14;i++)v-=X[i][a]*Q[neg[i]][b]+Q[neg[i]][a]*X[i][b];V[b][a]=V[a][b]=md(v);}memcpy(save,V,sizeof(V));int r=rg(V,8,8,ix);allH[r]++;int d=1;
   if(r==3){int a=ix[0],b=ix[1],c=ix[2];d=md(save[a][a]*(save[b][b]*save[c][c]-save[b][c]*save[c][b])-save[a][b]*(save[b][a]*save[c][c]-save[b][c]*save[c][a])+save[a][c]*(save[b][a]*save[c][b]-save[b][b]*save[c][a]));assert(d);discs[d]++;}
   if(r<3||(r==3&&d==1)){pass++;cout<<"PASS "<<pt<<" "<<mt<<" "<<r<<" "<<d<<" p";for(int i:oldp)cout<<" "<<i;cout<<" n";for(int i:neg)cout<<" "<<i;cout<<endl;}
  };walk(walk,0);
  }while(next_permutation(P+3,P+7));}
  cout<<"geometry finished "<<pt<<" "<<mt<<" cumulative physical "<<phys<<" pass "<<pass<<endl;
 }
 cout<<"FINAL 4-aligned physical "<<phys<<" ranks";for(auto v:allH)cout<<" "<<v;cout<<" disc3 "<<discs[1]<<" "<<discs[2]<<" pass "<<pass<<endl;
}
```

### fano35-four-orbits.py

```
import numpy as np,itertools,sys,hashlib,collections
from pathlib import Path
D=Path(__file__).resolve().parent
tr0=list(itertools.combinations(range(7),3));tt=[t for i,t in enumerate(tr0)if (2908840579>>i)&1];Z=np.array([[int(k in t)for t in tt]for k in range(7)],dtype=np.int64)
pairs=[next((i,j)for i,j in itertools.combinations(range(14),2)if len(set(tt[i])|set(tt[j]))==6 and s not in tt[i]and s not in tt[j])for s in range(7)]
F=np.array([[(i&j).bit_count()%2 for j in range(8)]for i in range(8)],np.int64);ptn=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
lines=[l for l in (D/"fano35-mate-four.txt").read_text().splitlines()if l.startswith("PASS")]
geos=[list(map(int,w.split())) for w in (D/"fano35-mate-four-geometry.dat").read_text().splitlines()]
def dataof(l):
 w=l.split();g=int(w[1]);p=tuple(map(int,w[6:20]));n=tuple(map(int,w[21:35]));ma=geos[g][15:29];return(g,p,n,tuple(ma))
data=[dataof(l)for l in lines];lookup={t:i for i,t in enumerate(data)};assert len(lookup)==len(lines);ids=set(range(len(lines)));clusters=[]
G=[]
for a,b,c in itertools.permutations(range(1,8),3):
 P=tuple((a if j&1 else 0)^(b if j&2 else 0)^(c if j&4 else 0)for j in range(8))
 if len(set(P))!=8:continue
 N=[next(i for i in range(8)if all(F[P[j],i]==F[j,k]for j in range(8)))for k in range(8)];G.append((P,N))
H=[]
for q in itertools.permutations(range(7)):
 w=[tuple(sorted(q[k]for k in t))for t in tt]
 if set(w)==set(tt):H.append([tt.index(t)for t in w])
while ids:
 i=min(ids);geo,p,n,ma=data[i];orb=set()
 for w in H:
  if any(ma[w[j]]!=w[ma[j]] for j in range(14)):continue
  img=[0]*14
  for j in range(14):img[w[j]]=p[j]
  if any(img[geos[geo][1+2*j]]!=img[geos[geo][2+2*j]]for j in range(7)):continue
  for v,u in G:
   if v[img[geos[geo][1]]]!=1 or v[img[geos[geo][3]]]!=2 or v[img[geos[geo][5]]]not in(3,4):continue
   pp=tuple(v[k]for k in img);nn=[0]*14
   for j in range(14):nn[w[j]]=u[n[j]]
   key=(geo,pp,tuple(nn),ma)
   if key in lookup:orb.add(lookup[key])
 assert i in orb and orb<=ids;ids-=orb;clusters.append(sorted(orb))
out=D/"fano35-four-orbits.dat";out.write_text("".join(" ".join(map(str,o))+"\n"for o in clusters))
print("input",len(data),"groups",len(H),len(G),"orbits",len(clusters),"orbitsize histogram",collections.Counter(map(len,clusters)),"ternary rank 2 orbits",[o[0]for o in clusters if lines[o[0]].split()[3]=="2"])
```

### fano35-four-recheck.py

```
from itertools import combinations,product
from functools import reduce
from math import lcm,gcd,prod, isqrt
import pathlib, sympy as sp,sys
root=pathlib.Path(__file__).parent
tr=[t for k,t in enumerate(combinations(range(7),3))if 2908840579>>k&1]
B=lambda i,j:(i&j).bit_count()%2
lines=[k for k in (root/"fano35-mate-four.txt").read_text().splitlines()if k.startswith("PASS")]
def main(idx):
 w=lines[idx].split();p=list(map(int,w[6:20]));n=list(map(int,w[21:35]))
 gd=[list(map(int,s.split())) for s in (root/"fano35-mate-four-geometry.dat").read_text().splitlines()];mm=gd[int(w[1])][15:29];ma=[(i,j) for i,j in enumerate(mm)if i<j]
 E=[set()for _ in range(43)]
 def edge(i,j):E[i].add(j);E[j].add(i)
 for a,b in product(range(7),range(7)):
  if B(a+1,b+1):edge(a,7+b)
 for i in range(14):
  for k in [p[i]-1,6+n[i],*[14+s for s in tr[i]]]:edge(29+i,k)
 for i,j in ma:edge(29+i,29+j)
 A=sp.Matrix(43,43,lambda i,j:int(j in E[i]));D=27*sp.eye(43)-9*A+sp.ones(43)
 # Fraction-free PSD certification; any negative diagonal of a Schur block is decisive.
 U=[list(map(int,row))for row in D.tolist()];arr=list(range(43));ids=[];prev=1
 while arr:
  if any(U[k][k]<0 for k in arr):print("REJECT_NEGATIVE_DIAGONAL",idx,len(ids),ids,next(k for k in arr if U[k][k]<0),flush=True);return
  i=next((k for k in arr if U[k][k]>0),None)
  if i is None:
   if any(U[k][j]for k in arr for j in arr):print("REJECT_ZERO_DIAGONAL_OFFDIAGONAL",idx,len(ids),flush=True);return
   break
  ids.append(i);arr.remove(i);piv=U[i][i]
  for k in arr:
   for j in arr:U[k][j]=(piv*U[k][j]-U[k][i]*U[i][j])//prev
  prev=piv
 if len(ids)!=41:print("LOWER_RANK",idx,len(ids),flush=True);return
 C=D.extract(ids,ids);inv=C.inv(method="DM");h=reduce(lcm,[int(a.q)for a in inv]);M=h*inv;assert h*sp.eye(41)==C*M
 det=prev;assert det==int(C.det(method="domain-ge"))
 g=gcd(det,h);q=prod(int(f)for f,e in sp.factorint((det//g)*(h//g)).items()if e%2)
 assert isqrt(det*h//q)**2*q==det*h
 import numpy as np
 if max(map(lambda a:abs(int(a)),M))*(41*41*81*28)>=2**62:print("SLOW_BIG_INTEGER",idx,flush=True);return
 dmat=np.asarray(M,dtype=np.int64);dm=np.array(D.extract(range(43),ids),dtype=np.int64)
 masks=[sum(1<<j for j in N)for N in E];bans=[sum(1<<j for j in range(43) if k!=j and len(E[k]&E[j])+int(k in E[j])>=2)for k in range(43)]
 rows=[];cols=[];full=[]
 for u,v in combinations(range(14),2):
  if (bans[29+u]>>(29+v))&1:continue
  for a,b,c in product(range(7),range(7),range(7)):
   W=[a,b+7,c+14,u+29,v+29];vi=W+[21,22];m=sum(1<<k for k in vi)
   if any(bans[j]&m for j in vi)or any((mm&m).bit_count()+((m>>j)&1)>2 for j,mm in enumerate(masks)):continue
   X=[1-9*((m>>j)&1)for j in range(43)];rows.append((a+1,b+1,c,u,v,m^(3<<21)));cols.append([X[k]for k in ids]);full.append(X)
 rr=np.array(cols,np.int64);rfull=np.array(full,np.int64);nm=rr@dmat;assert np.max(np.abs(nm))*41*28<2**62
 valid=(28*h>=(nm*rr).sum(axis=1))&((nm@dm.T==h*rfull).all(axis=1));rows=[r for r,ok in zip(rows,valid)if ok]
 fo=root/f"fano35-four-recheck{idx}.dat"
 with fo.open("w")as f:
  print(41,h,q,len(rows),0,file=f);print(*ids,file=f);print(*(sum(1<<j for j in Nei)for Nei in E),file=f)
  for i in range(41):print(*M[i,:],file=f)
  for row in rows:print(*row,file=f)
 print(idx,"PSD rank 41; denominator",h,"principal class",q,"footprints",len(rows),flush=True)
ids=[int(w.split()[0])for w in (root/"fano35-four-orbits.dat").read_text().splitlines()]
for idx in ids:main(idx)
```

### fano35-four-recheck.cpp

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
int main(int ac,char**av){assert(ac==2);FILE*f=fopen(av[1],"r");int d,q,n,t;Z h;assert(f);fscanf(f,"%d%lld%d%d%d",&d,&h,&q,&n,&t);assert(d==41 && n<30000);int J[43];U E[43];for(int i=0;i<d;i++)fscanf(f,"%d",J+i);for(auto &x:E)fscanf(f,"%llu",&x);Z M[43][43];for(int i=0;i<d;i++)for(int j=0;j<d;j++)fscanf(f,"%lld",&M[i][j]);vector<U> m(n);vector<vector<int>> xx(n,vector<int>(d));vector<vector<Z>> v(n,vector<Z>(d));vector<pair<int,int>>gate(n);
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
if(!ok){absent++;continue;}reviewed++;int a=0,u=0,v=0;for(int k=0;k<n;k++){int t=poss(k);a+=t!=0;u+=(t&1)!=0;v+=(t&2)!=0;}if(a<54||u<30||v<24){low++;continue;}any++;printf("UNRESOLVED %d %d %d %d %d\n",i,j,a,u,v);}
printf("real twin anchors %lld, absent H quota %lld, insufficient 54/30/24 %lld, unresolved %lld; nonprimitive scaling %lld, adjusted squareclass %lld\n",anchors,absent,low,any,scale,co);}
```

### fano35-four-aggregate.py

```
from pathlib import Path
from collections import Counter
from hashlib import sha256
import re,sys
root=Path(__file__).resolve().parent
F=(root/"fano35-four-export.txt").read_text().splitlines()
orbits=[list(map(int,t.split()))for t in(root/"fano35-four-orbits.dat").read_text().splitlines()];assert sorted(a for o in orbits for a in o)==list(range(367))
H=Counter();negative=0;anchors=0;digest=[]
for o,t in zip(orbits,F,strict=True):
 g=o[0]
 if t.startswith("REJECT_NEGATIVE_DIAGONAL"):
  assert g==int(t.split()[1]);negative+=1;digest.append(f"{g}:negative:{t}");continue
 assert t.startswith(str(g)+" PSD rank 41;")
 txt=root/"fano_four_rechecks"/f"core{g:03}.txt";raw=txt.read_bytes();hs=sha256(raw).hexdigest();assert hs==txt.with_suffix(".ok").read_text().strip();lines=raw.decode().splitlines();N=int(lines[-1].split()[3].rstrip(","));a=[tuple(map(int,s.split()[1:3]))for s in lines if s.startswith("UNRESOLVED ")];assert len(a)==int(re.search(r"unresolved (\d+)",lines[-1])[1]);assert len(a)<28;anchors+=N;H[len(a)]+=1;digest.append(f"{g}:r41:{N}:{len(a)}:{hs}")
print("normalized 367, orbits",len(orbits),"negative",negative,"rank41",sum(H.values()),"real anchors",anchors,"histogram",sorted(H.items()),"sha256",sha256(("\n".join(digest)+"\n").encode()).hexdigest())
for d in digest:print(d)
```
