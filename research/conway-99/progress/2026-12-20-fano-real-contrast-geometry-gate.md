# Opposite-label-free real eigenvalue saturation excludes 356 matching geometries

Research progress, 2026-12-20. Zhang, Yongxian.

In the norm-14 Fano field with binary rank-14 triple incidence, use W=P∪N∪Z0∪Y0 and notation as in [the Fano matching setup](https://github.com/mxym/math/commit/498916bcf291f5324b5fcc828de5e7129abdcd62). Let T=T0 be the 7×14 simple twofold triple design, π the paired fibers of the chosen signed shore, M the actual Y0 adjacency matching. The rows of the 7×14 matrix P sum entries across π pairs; on the opposite shore write N for the unknown analogous matrix. The 7×7 Fano incidence B between signed shores has row/column sum four and BBᵀ=2I+2J.

**Criterion.** No nonzero rational c may simultaneously satisfy
 (1) c=Tᵀz for z∈Q⁷, zᵀ1=0, and
 (2) c_i=c_j on every edge of M and of π.
This does not require assigning Fano labels to π or assigning any opposite pairs or labels. Equivalently the contrast differences of the Z0 triples across all M and π edges have rank six over Q.

Proof: If c exists, its seven common values on the π pairs give a vector b in the positive label ordering. Rescale so b has relatively prime integer entries; consequently c is integral. Put v=c on Y0, v=2b/3 on P, v=Tc/3 on Z0, and v=0 on all remaining sites. The sum of v vanishes since z is contrast and every block/point has constant size/replication. On the induced P,Z0,Y0 old graph we have A_old v=3v: the P and Z0 row equations hold by definition; on Y0, M c=c, PᵀP c=2c and TᵀTc=4c since TTᵀ=4I+2J. Thus vᵀ(27I−9A+J)v=0 on the full graph, whose negative-eigenprojector Gram D is positive semidefinite. Dv=0, and A v=3v globally. Its row at each omitted signed negative site requires 3(Nc)_n+2(Bᵀb)_n=0. Modulo three B is invertible (I+J has determinant 8, and 2 is a unit), forcing every b_p divisible by 3, contradiction. The test is invariant under both actual signed relabeling and design automorphisms; the norm-14 Fano field and its stated rank-14 binary incidence are assumed, but no rank of the full graph is assumed.

Enumerate the 23,412 physically admissible π matchings and their 612 design orbits. Exactly 40 of those π orbits have a nonzero T-contrast constant on π; in every such case that space is one-dimensional. Enumerate M under the stabilizer of π requiring no illegal double-Z edge and all shared M/π edges disjoint triples. Among all geometric orbits, 324 k=0 and 32 k=1 meet the criterion, none for k≥2. Comparing on the identical orbits with the earlier label-free [ternary geometry gate](https://github.com/mxym/math/commit/a799dba2d8f7c878d8054072ad2f787cf378081d) gives 302 and 26 strict additional exclusions respectively, i.e. union size 41,102 out of 6,514,892 k=0 and 2,226 out of 457,126 k=1 geometries. These are not all geometries, not labeled graph counts, not a new global bound or nonexistence claim. The k≥2 results of other arguments stand unchanged.

Reproduction: OPENBLAS_NUM_THREADS=1 python fano35-real-unlabelled-gate.py. The model below develops rational kernels with SymPy then tests M-invariance by integer elimination; the reported overlaps use the exact ternary principal determinant. All raw per-positive-orbit counts:

```
positive matching orbits {0: 572, 1: 40} active 40
pi 0 ((0, 3), (1, 2), (4, 6), (5, 13), (7, 10), (8, 12), (9, 11)) single-restriction dim 1 total {} new over label-free ternary {}
pi 1 ((0, 3), (1, 2), (4, 6), (5, 13), (7, 12), (8, 10), (9, 11)) single-restriction dim 1 total {} new over label-free ternary {}
pi 2 ((0, 3), (1, 2), (4, 7), (5, 11), (6, 13), (8, 10), (9, 12)) single-restriction dim 1 total {} new over label-free ternary {}
pi 3 ((0, 3), (1, 2), (4, 7), (5, 12), (6, 13), (8, 10), (9, 11)) single-restriction dim 1 total {0: 26} new over label-free ternary {0: 26}
pi 4 ((0, 3), (1, 2), (4, 8), (5, 13), (6, 10), (7, 12), (9, 11)) single-restriction dim 1 total {} new over label-free ternary {}
pi 5 ((0, 3), (1, 2), (4, 9), (5, 11), (6, 13), (7, 12), (8, 10)) single-restriction dim 1 total {0: 26} new over label-free ternary {0: 26}
pi 6 ((0, 3), (1, 2), (4, 10), (5, 8), (6, 13), (7, 12), (9, 11)) single-restriction dim 1 total {} new over label-free ternary {}
pi 7 ((0, 3), (1, 2), (4, 11), (5, 7), (6, 13), (8, 10), (9, 12)) single-restriction dim 1 total {0: 26} new over label-free ternary {0: 26}
pi 8 ((0, 3), (1, 2), (4, 13), (5, 8), (6, 10), (7, 12), (9, 11)) single-restriction dim 1 total {} new over label-free ternary {}
pi 9 ((0, 3), (1, 5), (2, 4), (6, 7), (8, 10), (9, 11), (12, 13)) single-restriction dim 1 total {0: 22} new over label-free ternary {0: 22}
pi 10 ((0, 3), (1, 5), (2, 4), (6, 7), (8, 10), (9, 12), (11, 13)) single-restriction dim 1 total {0: 16} new over label-free ternary {0: 16}
pi 11 ((0, 3), (1, 5), (2, 4), (6, 7), (8, 11), (9, 10), (12, 13)) single-restriction dim 1 total {0: 24, 1: 8} new over label-free ternary {0: 12, 1: 2}
pi 12 ((0, 3), (1, 5), (2, 4), (6, 7), (8, 11), (9, 13), (10, 12)) single-restriction dim 1 total {0: 20, 1: 8} new over label-free ternary {0: 20, 1: 8}
pi 13 ((0, 3), (1, 5), (2, 4), (6, 7), (8, 12), (9, 10), (11, 13)) single-restriction dim 1 total {0: 22} new over label-free ternary {0: 22}
pi 14 ((0, 3), (1, 5), (2, 4), (6, 9), (7, 10), (8, 11), (12, 13)) single-restriction dim 1 total {0: 20, 1: 8} new over label-free ternary {0: 20, 1: 8}
pi 15 ((0, 3), (1, 5), (2, 4), (6, 9), (7, 12), (8, 10), (11, 13)) single-restriction dim 1 total {0: 16} new over label-free ternary {0: 16}
pi 16 ((0, 3), (1, 5), (2, 4), (6, 9), (7, 13), (8, 11), (10, 12)) single-restriction dim 1 total {0: 20, 1: 8} new over label-free ternary {0: 20, 1: 8}
pi 17 ((0, 3), (1, 5), (2, 4), (6, 10), (7, 8), (9, 11), (12, 13)) single-restriction dim 1 total {0: 16} new over label-free ternary {0: 16}
pi 18 ((0, 3), (1, 5), (2, 4), (6, 10), (7, 13), (8, 12), (9, 11)) single-restriction dim 1 total {0: 22} new over label-free ternary {0: 12}
pi 19 ((0, 3), (1, 5), (2, 4), (6, 11), (7, 10), (8, 12), (9, 13)) single-restriction dim 1 total {0: 16} new over label-free ternary {0: 16}
pi 20 ((0, 3), (1, 5), (2, 4), (6, 11), (7, 13), (8, 12), (9, 10)) single-restriction dim 1 total {0: 16} new over label-free ternary {0: 16}
pi 21 ((0, 3), (1, 5), (2, 4), (6, 13), (7, 8), (9, 11), (10, 12)) single-restriction dim 1 total {0: 16} new over label-free ternary {0: 16}
pi 22 ((0, 3), (1, 5), (2, 12), (4, 7), (6, 13), (8, 10), (9, 11)) single-restriction dim 1 total {} new over label-free ternary {}
pi 23 ((0, 3), (1, 6), (2, 7), (4, 8), (5, 10), (9, 11), (12, 13)) single-restriction dim 1 total {} new over label-free ternary {}
pi 24 ((0, 3), (1, 6), (2, 7), (4, 8), (5, 11), (9, 10), (12, 13)) single-restriction dim 1 total {} new over label-free ternary {}
pi 25 ((0, 3), (1, 6), (2, 12), (4, 8), (5, 10), (7, 13), (9, 11)) single-restriction dim 1 total {} new over label-free ternary {}
pi 26 ((0, 3), (1, 6), (2, 12), (4, 8), (5, 11), (7, 13), (9, 10)) single-restriction dim 1 total {} new over label-free ternary {}
pi 27 ((0, 3), (1, 8), (2, 11), (4, 10), (5, 12), (6, 7), (9, 13)) single-restriction dim 1 total {} new over label-free ternary {}
pi 28 ((0, 3), (1, 8), (2, 12), (4, 10), (5, 11), (6, 7), (9, 13)) single-restriction dim 1 total {} new over label-free ternary {}
pi 29 ((0, 3), (1, 8), (2, 13), (4, 7), (5, 11), (6, 10), (9, 12)) single-restriction dim 1 total {} new over label-free ternary {}
pi 30 ((0, 3), (1, 10), (2, 11), (4, 8), (5, 6), (7, 13), (9, 12)) single-restriction dim 1 total {} new over label-free ternary {}
pi 31 ((0, 3), (1, 10), (2, 11), (4, 9), (5, 6), (7, 13), (8, 12)) single-restriction dim 1 total {} new over label-free ternary {}
pi 32 ((0, 3), (1, 11), (2, 8), (4, 6), (5, 13), (7, 12), (9, 10)) single-restriction dim 1 total {} new over label-free ternary {}
pi 33 ((0, 3), (1, 12), (2, 7), (4, 6), (5, 13), (8, 11), (9, 10)) single-restriction dim 1 total {} new over label-free ternary {}
pi 34 ((0, 3), (1, 12), (2, 8), (4, 6), (5, 11), (7, 13), (9, 10)) single-restriction dim 1 total {} new over label-free ternary {}
pi 35 ((0, 3), (1, 12), (2, 8), (4, 7), (5, 13), (6, 11), (9, 10)) single-restriction dim 1 total {} new over label-free ternary {}
pi 36 ((0, 3), (1, 13), (2, 8), (4, 7), (5, 11), (6, 10), (9, 12)) single-restriction dim 1 total {} new over label-free ternary {}
pi 37 ((0, 4), (1, 5), (2, 3), (6, 7), (8, 11), (9, 10), (12, 13)) single-restriction dim 1 total {} new over label-free ternary {}
pi 38 ((0, 4), (1, 5), (2, 7), (3, 9), (6, 10), (8, 11), (12, 13)) single-restriction dim 1 total {} new over label-free ternary {}
pi 39 ((0, 4), (1, 5), (2, 12), (3, 6), (7, 13), (8, 11), (9, 10)) single-restriction dim 1 total {} new over label-free ternary {}
TOTAL {0: 324, 1: 32} NET NEW {0: 302, 1: 26}
```

### fano35-real-unlabelled-gate.py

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
import sympy as sp,math
seen=set();hist=collections.Counter();ex=[]
for pi in P:
 if pi in seen:continue
 im=[image(w,pi)for w in H];orb=set(im);seen.update(orb)
 sig=sp.Matrix([[1]*7]+[list(Z[:,x]-Z[:,y])for x,y in pi]);basis=sig.nullspace();d=len(basis);hist[d]+=1
 if d:
  zz=np.array([[int(w[i]*math.lcm(*[int(v.q)for v in w]))for w in basis]for i in range(7)],np.int64)
  V=Z.T@zz;assert not np.any(V[np.array(pi)[:,0]]-V[np.array(pi)[:,1]]);ex.append((pi,len(orb),[w for w,o in zip(H,im)if o==pi],V))
print("positive matching orbits",dict(sorted(hist.items())),"active",len(ex),flush=True)
def positiveKernel(Y):
 # Each column integer, d<=4 here. Exact rank by integer test, committing only after all pivots.
 aa=[list(map(int,row))for row in Y];d=Y.shape[1];j0=0
 for j in range(d):
  i=next((i for i in range(j0,len(aa))if aa[i][j]),None)
  if i is None:continue
  aa[j0],aa[i]=aa[i],aa[j0];p=aa[j0][j]
  for i in range(j0+1,len(aa)):
   if aa[i][j]:
    v=aa[i][j];aa[i]=[p*x-v*y for x,y in zip(aa[i],aa[j0])]
  j0+=1
 return j0<d
allctr=collections.Counter();diffctr=collections.Counter()
for ei,(pi,os,stab,V)in enumerate(ex):
 ss=set(pi);skip=set();tot=collections.Counter();new=collections.Counter();joint=collections.Counter()
 R=X[np.array(pi)].sum(axis=1)%3;F=X@null(R[1:]-R[0]);a=F[np.array(pi)[0]].sum(axis=0)
 for ma in P:
  shared=ss&set(ma)
  if shared-Dset or ma in skip:continue
  skip.update(image(w,ma)for w in stab);mp=np.array(ma);dif=V[mp[:,0]]-V[mp[:,1]]
  if not positiveKernel(dif):continue
  k=len(shared);tot[k]+=1
  mt=[0]*14
  for x,y in ma:mt[x]=y;mt[y]=x
  mat=(-F.T@F[mt]-np.outer(a,a))%3;_,ix=rowred(mat);bad=len(ix)>3
  if len(ix)==3:
   aa,bb,cc=map(lambda z:list(map(int,z)),mat[np.ix_(ix,ix)]);det=aa[0]*(bb[1]*cc[2]-bb[2]*cc[1])-aa[1]*(bb[0]*cc[2]-bb[2]*cc[0])+aa[2]*(bb[0]*cc[1]-bb[1]*cc[0]);bad=det%3==2
  if not bad:new[k]+=1
 print("pi",ei,pi,"single-restriction dim",V.shape[1],"total",dict(sorted(tot.items())),"new over label-free ternary",dict(sorted(new.items())),flush=True);allctr.update(tot);diffctr.update(new)
print("TOTAL",dict(sorted(allctr.items())),"NET NEW",dict(sorted(diffctr.items())),flush=True)
```
