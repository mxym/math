# Full geometry count for the opposite-label-independent Fano obstruction (498916bc)

Research progress, 2026-12-20. Zhang, Yongxian.

No extra assumption besides the [previous note's](2026-12-20-fano-partial-geometry/README.md) norm-14 field and rank₂T=14. This is not a full k=0, k=1, or graph exclusion. From all 23,412 perfect matchings π on the fourteen twofold-triple-design sites having no edge with two shared Z0, take all 42-design-automorphism orbits. For Uπ={c:T0c=0, Pc constant}, the orbit count by dimension is 2:458,3:142,4:11,5:1. Only the twelve with dimension≥4 can trigger the rank>3 or saturated nonsquare gate, since the all-one radical is always in Uπ. For each of these twelve, enumerate every legal M matching with π∩M⊆δ up to the stabilizer of π (π and M ordered; no exchange). For each M compute H_U=−UᵀMU−aᵀa by simple F3 arithmetic. Geometric indices across k are disjoint according to k=|π∩M|. The same gate directly excludes 40,800 of 6,514,892 k=0 geometries; 2,200 of 457,126 k=1 geometries; the previously reported 24 of 19,039 k=2 geometries; zero new geometries at k≥3. These counts refer to geometric orbits, not labeled graphs and not globally distinct Conway graphs. The denominators agree by an independent Burnside count over all pairs of the 23,412 perfect matchings. The remaining two-shore labels and real continuation are NOT asserted impossible merely for belonging to the complement.

Self-contained Python + C++17 below, distinct computations of numerator and denominator; e.g. OPENBLAS_NUM_THREADS=1 python fano35-all-label-free-integer.py ; g++ -O3 -std=c++17 fano35-all-matching-geometries.cpp -o g ; ./g. The numerator needs no search over opposite signed labels. Candidate inverse basis uses the explicitly computed U coordinates and integer mod3 pivots. Raw output for all twelve special π and all eight k denominators:

```
all 23412 admissible pi / orbits by U dimension {2: 458, 3: 142, 4: 11, 5: 1} large pi orbits 12
pi 0 ((0, 3), (1, 5), (2, 4), (6, 7), (8, 11), (9, 10), (12, 13)) orbit 42 aligned delta 1 fixed dimension 4 all {0: 11656, 1: 1151} excluded {0: 3483, 1: 292}
pi 1 ((0, 3), (1, 5), (2, 4), (6, 10), (7, 13), (8, 12), (9, 11)) orbit 42 aligned delta 0 fixed dimension 4 all {0: 11677} excluded {0: 3894}
pi 2 ((0, 3), (1, 5), (2, 7), (4, 8), (6, 11), (9, 10), (12, 13)) orbit 42 aligned delta 1 fixed dimension 4 all {0: 11657, 1: 1150} excluded {0: 3902, 1: 318}
pi 3 ((0, 3), (1, 5), (2, 12), (4, 8), (6, 10), (7, 13), (9, 11)) orbit 42 aligned delta 0 fixed dimension 4 all {0: 11648} excluded {0: 3886}
pi 4 ((0, 3), (1, 6), (2, 12), (4, 8), (5, 10), (7, 13), (9, 11)) orbit 21 aligned delta 0 fixed dimension 4 all {0: 5914} excluded {0: 2467}
pi 5 ((0, 3), (1, 8), (2, 9), (4, 10), (5, 11), (6, 7), (12, 13)) orbit 42 aligned delta 1 fixed dimension 4 all {0: 11657, 1: 1150} excluded {0: 4058, 1: 384}
pi 6 ((0, 3), (1, 8), (2, 12), (4, 10), (5, 13), (6, 7), (9, 11)) orbit 42 aligned delta 1 fixed dimension 4 all {0: 11661, 1: 1154} excluded {0: 4122, 1: 350}
pi 7 ((0, 3), (1, 8), (2, 13), (4, 7), (5, 11), (6, 10), (9, 12)) orbit 42 aligned delta 0 fixed dimension 4 all {0: 11657} excluded {0: 4090}
pi 8 ((0, 3), (1, 12), (2, 8), (4, 7), (5, 13), (6, 11), (9, 10)) orbit 42 aligned delta 1 fixed dimension 4 all {0: 11660, 1: 1143} excluded {0: 4187, 1: 242}
pi 9 ((0, 4), (1, 5), (2, 3), (6, 7), (8, 11), (9, 10), (12, 13)) orbit 14 aligned delta 1 fixed dimension 5 all {0: 3876, 1: 391} excluded {0: 3155, 1: 295}
pi 10 ((0, 4), (1, 5), (2, 7), (3, 6), (8, 11), (9, 10), (12, 13)) orbit 21 aligned delta 2 fixed dimension 4 all {0: 5895, 1: 1156, 2: 72} excluded {0: 1776, 1: 319, 2: 24}
pi 11 ((0, 4), (1, 5), (2, 8), (3, 11), (6, 7), (9, 10), (12, 13)) orbit 21 aligned delta 0 fixed dimension 4 all {0: 5881} excluded {0: 1780}
all matching geometries ruled before either shore labelling {0: 40800, 1: 2200, 2: 24} unexcluded large-pi {0: 74039, 1: 5095, 2: 48}
0 labelled admissible physical matching couplings 273345336 geometric orbits 6514892
1 labelled admissible physical matching couplings 19160372 geometric orbits 457126
2 labelled admissible physical matching couplings 793674 geometric orbits 19039
3 labelled admissible physical matching couplings 27384 geometric orbits 688
4 labelled admissible physical matching couplings 868 geometric orbits 24
5 labelled admissible physical matching couplings 42 geometric orbits 2
6 labelled admissible physical matching couplings 0 geometric orbits 0
7 labelled admissible physical matching couplings 1 geometric orbits 1
```

### fano35-all-label-free-integer.py
```python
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
def pm(U):
 if not U:yield ();return
 a,*rest=U
 for j,b in enumerate(rest):
  if len(set(tt[a])&set(tt[b]))>1:continue
  for nxt in pm(rest[:j]+rest[j+1:]):yield ((a,b),)+nxt
P=list(pm(list(range(14))));Dset={tuple(k)for k in pairs}
H=[]
for q in itertools.permutations(range(7)):
 b=[tuple(sorted(q[k]for k in t))for t in tt]
 if set(b)==set(tt):H.append([tt.index(t)for t in b])
def image(w,pi):return tuple(sorted(tuple(sorted((w[i],w[j])))for i,j in pi))
seen=set();hist=collections.Counter();examples=[]
for pi in P:
 if pi in seen:continue
 im=[image(w,pi)for w in H];orb=set(im);seen.update(orb)
 r=X[np.array(pi)].sum(axis=1)%3;V=X@null(r[1:]-r[0]);dim=V.shape[1];hist[dim]+=1
 if dim>=4:
  g=[w for w,z in zip(H,im)if z==pi];examples.append((pi,len(orb),len(set(pi)&Dset),dim,g,V))
print("all",len(P),"admissible pi / orbits by U dimension",dict(sorted(hist.items())),"large pi orbits",len(examples),flush=True)
def det(M):
 a,b,c=map(lambda z:list(map(int,z)),M)
 return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
total=collections.Counter();live=collections.Counter()
for ei,(pi,os,dct,dim,G,V)in enumerate(examples):
 marks=set(pi);assigned=set();a=V[np.array(pi)[0]].sum(axis=0)
 ret=collections.Counter();allG=collections.Counter()
 for ma in P:
  common=marks&set(ma)
  if common-Dset or ma in assigned:continue
  oog=set(image(w,ma)for w in G);assigned.update(oog)
  j=[0]*14
  for x,y in ma:j[x]=y;j[y]=x
  M=(-V.T@V[j]-np.outer(a,a))%3;_,idx=rowred(M);n=len(idx);ds=det(M[np.ix_(idx,idx)])%3 if n==3 else 0;k=len(common);allG[k]+=1
  if n>3 or ds==2:ret[k]+=1
  else:live[k]+=1
 print("pi",ei,pi,"orbit",os,"aligned delta",dct,"fixed dimension",dim,"all",dict(sorted(allG.items())),"excluded",dict(sorted(ret.items())),flush=True)
 total.update(ret)
print("all matching geometries ruled before either shore labelling",dict(sorted(total.items())),"unexcluded large-pi",dict(sorted(live.items())))
```

### fano35-all-matching-geometries.cpp
```cpp
#include<bits/stdc++.h>
using namespace std;using U=uint64_t;struct Ma{U a=0,b=0;int delta=0;array<int,14>v;};
int main(){vector<int>t;std::uint64_t code=2908840579ULL;int z=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)for(int k=j+1;k<7;k++,z++)if(code>>z&1)t.push_back((1<<i)|(1<<j)|(1<<k));assert(z==35 && t.size()==14);int id[14][14]{},D[14][14]{},c=0;for(int i=0;i<14;i++)for(int j=i+1;j<14;j++){int ov=__builtin_popcount(t[i]&t[j]);if(ov==0)D[i][j]=1<<__builtin_ctz(127^(t[i]|t[j]));else if(ov==1)id[i][j]=++c;}assert(c==63);
vector<Ma>all;Ma f;auto rec=[&](auto&&self,int m)->void{if(!m){all.push_back(f);return;}int i=__builtin_ctz(m);for(int j=i+1;j<14;j++)if(m>>j&1){int a=D[i][j],b=id[i][j];if(!a&&!b)continue;f.v[i]=j;f.v[j]=i;f.delta^=a;if(b)f.a^=U(1)<<(b-1);self(self,m^(1<<i)^(1<<j));if(b)f.a^=U(1)<<(b-1);f.delta^=a;}};rec(rec,16383);assert(all.size()==23412);
int pi[7]={0,1,2,3,4,5,6};long long sum[8]{},base[8]{};int H=0;do{int perm[14];bool ok=1;for(int i=0;i<14;i++){int w=0;for(int j=0;j<7;j++)if(t[i]>>j&1)w|=1<<pi[j];auto it=find(t.begin(),t.end(),w);if(it==t.end()){ok=0;break;}perm[i]=it-t.begin();}if(!ok)continue;vector<const Ma*>v;for(auto &m:all){bool fix=1;for(int i=0;i<14;i++)if(perm[m.v[i]]!=m.v[perm[i]]){fix=0;break;}if(fix)v.push_back(&m);}long long ct[8]{};for(auto x:v)for(auto y:v)if(!(x->a&y->a))ct[__builtin_popcount((unsigned)(x->delta&y->delta))]++;for(int i=0;i<8;i++){sum[i]+=ct[i];if(!H)base[i]=ct[i];}H++;}while(next_permutation(pi,pi+7));assert(H==42);for(int k=0;k<=7;k++){assert(sum[k]%42==0);cout<<k<<" labelled admissible physical matching couplings "<<base[k]<<" geometric orbits "<<sum[k]/42<<"\n";}}
```

**Portable replay.** The inline C++ denominator generator now uses a 64-bit mask and asserts the size of the chosen triple list. Its eight count lines are unchanged byte-for-byte (SHA-256 `262a2e81278624b21be07237270ee0946dd5f96d4df1c2e939d94812ccf6b250`). The independent Python numerator sieve is unaffected.
