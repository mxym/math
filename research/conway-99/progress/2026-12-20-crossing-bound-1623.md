# A full uncovered-diagonal charge in Buchanan's identity; n≥1623

Research progress, 2026-12-20. Zhang, Yongxian.

For any strongly regular graph with parameters (99,14,1,2), with n the number of unordered disjoint triangle pairs joined by exactly two edges, g the grid count, U the uncovered squares, V the twice-covered nongrid squares, and h_cov the sum of the three-center motif counts at covered sites, we obtain the single-identity inequality
    h_cov + 12V + 2U ≤ 9(2n−2772−8g).
Combining it with [the covered-root packing inequality](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-covered-root-packing/README.md) and the [nonsingleton-line support bound](2026-12-20-crossing-bound-1620.md) excludes the equality n=1620. Thus **n≥1623, P≤845**, and the induced hexagon count is at least **210909**. This does not decide existence, and the inequality itself has no endpoint, Fano, rank or symmetry premise.

## One ledger, not a sum of two previously spent identities

Use [Buchanan note 7, §§6–7 and appendix](https://github.com/andrew-buchanan/Conway99/blob/abd188d6b1c6cdbf8f39d9c7a72859ca66d761f6/notes/crossings1602.html) with the independent [normalization and recurrence check](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-crossing-bound/check.py). Let D count triangular-root four-cell opposite-sign edges (the unlabelled seven-point H147) and F1 through F9 denote those nine templates, with unlabelled w=(2240,480,1120,800,640,2240,640,5760,4480). After n+3P=4158 the entire budget is the following equality:
    9(2n−2772−8g) = 9D + (9/6720) Σ_i w_i F_i.
We allocate **only this one positive identity**. F9=2V gives the reserved whole 12V term, never put into a diagonal table. F1 has total 3 units/copy. Its only three eligible pairs are its three nonadjacent pairs of centers. Let t of its three centers be covered. Allocate t to h_cov; every uncovered diagonal eligible for this F1 has both centers noncovered, hence there are at most choose(3−t,2)≤3−t of them, and each gets one. This prevents any overlap with the h_cov term. There is no second reserve of 3F1, no reused old 9-mask cost, and no additional positive fee from F9 or from former V-pair marks.

For Fi except i=2,9 use the same two-star eligibility predicate as the [uncovered-square reduction](https://github.com/mxym/math/blob/main/research/conway-99-involution/uncovered-squares/README.md): the named roots are nonadjacent, with two common neighbors in the template, two exclusive neighbors per wing, and one remaining site z. In each wing either an exclusive site is marked by a common neighbor, or both exclusives see z; this certifies the missing within-wing edge is absent. Divide each available mass equally among its eligible marks. The counts for F1,F3,F4,F5,F6,F7,F8 respectively are 3,1,3,3,3,5,10. The respective per-mark payments are
    1, 3/2, 5/14, 2/7, 1, 6/35, 27/35.
The per-mark payment on F1 is subject to the preceding noncoverage rule. The other six weights involve disjoint templates.

**F2 as an eight-core with a leaf.** Removing its unique leaf gives eight-site B, canonically isomorphic to mask 0xa669ea0, and the old neighbor t of its leaf in B has degree three with three neighbors of degree three. Fix an induced copy of B in the full graph. It has 14−3=11 exterior neighbors of t. Across j∈B−{t}, the total number of remaining common-neighbor slots for t,j is
    Σ(2−[t~j]−|N_B(t)∩N_B(j)|)=14−3−3(3−1)=5.
An exterior neighbor of t touching any other B vertex uses at least one of those slots, so at least six meet B only at t. Each gives a different induced F2. Conversely F2 has its unique leaf, which identifies the underlying B, so the guaranteed 6 extensions of different B's never spend the same F2. The t type is uniquely determined in B by the displayed degrees; an isomorphism alone would suffice to choose one t per B. F2 has mass 9/14 apiece. Thus each B can be assigned 27/7 total mass. Its four eligible 1-vs-2 wing marks are as in the extra-eight-core calculation: two common neighbors, three exclusives in parts of size one and two, a remaining z, with the same predicate on the two-side. Assign 27/28 per eligible mark. Selecting a side with one exclusive needs no same-side test. This uses F2's mass exactly once; direct 9-point F2 lookup is disabled.

**D redistribution on four physical pair types.** Label H147 as center 0, neighbor pairs 12,34; far endpoints 5 with parents 1,3 and 6 with 2,4 joined by 56. A copy has ten internal nonedges split into four sorts:
  05,06 (two center–far); 13,24 (two parent pairs sharing a listed far); 14,23 (two other pairs of parents); 16,25,36,45 (four parent–far).
Allocate at most 2, 1, 1/2, 1/2 per eligible physical pair of these respective sorts: 2·2+2·1+2·(1/2)+4·(1/2)=9. Only charge a copy at a true uncovered diagonal if that diagonal is the indicated pair and all seven incidences are already visible in its base star or in the addition of *one* chosen edge/trace column. That visibility condition can undercount but never overcharges. For a single D and a fixed physical H, if already in the base, it is charged only in the base constant. Otherwise it requires its specific missing exterior vertex or its specific missing same-wing edge, never both in a charged column. If multiple exterior points realize the same trace they are genuinely different points and give different H. Inside the same augmented chart copies are explicitly keyed by center and unordered far-edge endpoints (the two parents of either far are fixed in an SRG). Thus there is no duplicate within a diagonal, and global payment per H is at most its own nine units. No unspent old H147 reserve is then available to be added.

## The single-diagonal integer test

The root pair, recognized wing edges and 74 charts are exactly those in the existing two-star proof. A one-column augmentation either installs one matching edge between two as yet unmatched exclusive points of a single wing, or adds one exterior point with its candidate trace. The same 372 degree, pair/common-neighbor, matching and cardinality equalities, binary bounds and all original eligibility checks are used. **No switch or nonswitch is forced**; all 74 uncovered charts are retained. Use only the eight template weights and the seven-site redistribution above for each column. The replayer reconstructs all exact integer costs. The old constant h(D) is used only as a convenience in implementing the seven-site weights: a base H center–far mark already counted once in that constant receives 1 more to reach 2, not a third unit. For each augmentation only newly visible copies are counted. The separate F1 covered reserve is not part of the LP objective.

Scale=100000 and the unit cost denominator is 245700. For signed integer multipliers pi, integer M and residual right sides b, each box-constrained moment solution satisfies the standard direct inequality
    scale*c·z ≥ pi·b + Σ min{L_j(scale*c_j−(pi M)_j), H_j(scale*c_j−(pi M)_j)}.
Here c is in integer cost units; add scaled base costs on both sides. `OPENBLAS_NUM_THREADS=1 python3 buchanan8_replay.py` reads `buchanan8_cert.jsonl`, calculates this bound with integer arithmetic for every chart and checks all 74 claims. No LP solver executes in replay. The implementation independently reconstructs new H copies via the missing root, missing axial or missing far role; the discovery implementation used a center/far-vertex bitset routine. The exact least payment is **1**, at chart 15. Since every uncovered square has two distinct marked diagonals, this establishes the displayed universal inequality.

The companion `python3 check_buchanan8.py` explicitly recovers all eligible mark counts from the nine original edge-row templates, verifies the new leaf-core isomorphism and calculation, and replays n=1620 over the entire older admissible g,V domain. Save `check_nonsingleton_lines.py` from the linked 1,620 note alongside it. The call uses `strict=False`, i.e. the weak support bound, to reproduce the reported margin. The maximum residual budget per uncovered diagonal at that endpoint is 49/78 (g=52,V=30), strictly less than 1; the numerical endpoint is impossible. The n=1623 rows printed by that minimal script are outer conditions only; retaining the stronger negative t/ℓ refinements to the nonsingleton support further shrinks them. No global optimality or extendibility is claimed.

SHA-256: buchanan8_replay.py 686734de0cbfb0bf2249ddabdfa3b787ba21cdeb23fc929cc3b5ad1981bbefe9; buchanan8_cert.jsonl 3fb76683841e70a51e9a21aa2c211525cacde2da216d2cf078470658ccbc6145.


## `check_buchanan8.py`

```python
"""Verify template normalization, the six-pendant payment, and the final endpoint arithmetic.
Only uses the standard library. Run buchanan8_replay.py separately for the 74 exact star bounds.
"""
from itertools import combinations, permutations
from fractions import Fraction as F
from check_nonsingleton_lines import rows as support_rows

def rows(n):
    return support_rows(n, strict=False)

raw=[(2240,[0,0,0,0,0,0,15,51,60]),(480,[0,0,0,0,2,6,26,29,108]),(1120,[0,0,0,0,2,7,13,60,90]),(800,[0,0,0,0,2,7,26,29,108]),(640,[0,0,0,0,3,7,25,30,108]),(2240,[0,0,0,1,2,4,15,51,60]),(640,[0,0,0,1,2,7,25,30,116]),(5760,[0,0,0,1,6,7,26,29,108]),(4480,[0,0,2,1,2,12,25,58,116])]
def marked(G,small=False):
 n=len(G);out=[]
 for i,j in combinations(range(n),2):
  if j in G[i]:continue
  B=G[i]&G[j];X=G[i]-B;Y=G[j]-B
  if len(B)!=2 or sorted((len(X),len(Y)))!=([1,2]if small else[2,2]):continue
  f,=set(range(n))-{i,j}-B-X-Y
  if all((small and len(s)==1)or any(G[v]&B for v in s)or s<=G[f]for s in(X,Y)):out.append((i,j))
 return out
def getG(n,c):
 return [{j for j in range(n)if i!=j and c>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1}for i in range(n)]
def run():
 cnt=[];weights=[]
 for index,(w,r)in enumerate(raw):
  M=sum(b<<(j*(j-1)//2)for j,b in enumerate(r));G=getG(9,M)
  m=marked(G);cnt.append(len(m));weights.append(F(9*w,6720*len(m))if m else None)
  if index==1:
   leaf,=[i for i in range(9)if len(G[i])==1]; tip,=G[leaf]
   assert (leaf,tip)==(0,7)
   Q=[{j-1 for j in S if j}for S in G[1:]]
   k=tip-1
   assert len(Q[k])==3 and sum(len(Q[i])-1 for i in Q[k])==6
   assert 14-len(Q[k])==11
   assert sum(2-(i in Q[k])-len(Q[i]&Q[k])for i in range(8)if i!=k)==5
   B=getG(8,0xa669ea0)
   iso=next(p for p in permutations(range(8))if all({p[t]for t in Q[i]}==B[p[i]]for i in range(8)))
   assert len(marked(B,True))==4
 assert cnt==[3,0,1,3,3,3,5,10,6]
 assert [weights[i]for i in(0,2,3,4,5,6,7)]==[1,F(3,2),F(5,14),F(2,7),1,F(6,35),F(27,35)]
 print('eligible counts:',cnt,'; F2 core four marks and >=6 pendant extensions')
 ratios=[]
 for g,v,y,h in rows(1620):
  u=1620+9*g-2079+v
  assert u>0
  ratios.append((F(9*(3240-2772-8*g)-12*v-h,2*u),g,v))
 assert max(ratios)==(F(49,78),52,30)
 print('n=1620 maximum residue per uncovered diagonal:',max(ratios),'< 1')
 out=[(g,v)for g,v,y,h in rows(1623) if h+12*v+2*(1623+9*g-2079+v)<=9*(3246-2772-8*g)]
 for g in sorted({g for g,v in out}):print('1623 outer candidates',g,[v for gg,v in out if gg==g])
if __name__=='__main__':run()
```

## `buchanan8_replay.py`

```python
import numpy as np
from itertools import combinations,permutations,product
from scipy.sparse import coo_matrix

from concurrent.futures import ProcessPoolExecutor
import sys,os,json,time
X=tuple(range(12)); Y=tuple(range(12,24)); pts=tuple(range(26)); ar=tuple(combinations(pts,2)); pai={ab:26+i for i,ab in enumerate(ar)}; matchrow={v:351+i for i,v in enumerate(X[2:]+Y[2:])}; tot=371
TM=('3c6678000','5a7869c80','6c3ad1c80','6c3cc9cc0','3c6679088','743cc9c88','6c3ad1d88')
DEN=245700
WEI=[DEN,3*DEN//2,5*DEN//14,2*DEN//7,DEN,6*DEN//35,27*DEN//35]
def table():
  lookup=np.zeros(1<<18,np.int32)
  for h,wt in zip(TM,WEI):
    n=int(h,16); a=lambda i,j:int(i!=j and n>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1)
    for i,j in combinations(range(9),2):
      if a(i,j):continue
      both=[k for k in range(9) if a(i,k) and a(j,k)]; left=[k for k in range(9) if a(i,k) and not a(j,k)];right=[k for k in range(9) if a(j,k) and not a(i,k)]
      if (len(left),len(right),len(both))!=(2,2,2):continue
      z,=set(range(9))-{i,j,*both,*left,*right}
      if not all(any(a(x,y) for x in S for y in both) or all(a(x,z) for x in S) for S in (left,right)):continue
      for l,r in ((left,right),(right,left)):
        for ll,rr,bb in product(permutations(l),permutations(r),permutations(both)):
          four=ll+rr; bits=[a(x,y) for x in four for y in bb]+[a(x,y) for x in ll for y in rr]+[a(z,x) for x in bb+four]
          k=sum(v<<p for p,v in enumerate(bits)); assert lookup[k] in (0,wt);lookup[k]=wt
  return lookup
LOOK=table()
def partitions(n,lo=3):
  if not n:yield ()
  for h in range(lo,n+1):
    for s in partitions(n-h,h):yield(h,)+s
def charts():
  output=[]
  for kind,ends in enumerate([((0,1),(12,13)),((0,12),(1,13)),((0,13),(1,12))]):
    for a in range((2 if kind==0 else 1),22,2):
      for b in range(a,23-a,2):
        if kind==1 and a==1:continue
        for C in partitions((22-a-b)//2):
          if a+b>22:continue
          pool=[iter(X[2:]),iter(Y[2:])];edges=[]
          for (u,v),d in zip(ends,(a,b)):
            seq=[u]+[next(pool[(u//12+j)%2]) for j in range(1,d)]+[v]
            edges+=list(zip(seq,seq[1:]))
          for c in C:
            q=[next(pool[i%2])for i in range(2*c)];edges+=list(zip(q,q[1:]+q[:1]))
          output.append((kind,a,b,C,edges))
  return output
CH=charts()
def tab8(nx):
 mask=int("a669ea0",16)
 a=lambda i,j: int(i!=j and (mask>>(max(i,j)*(max(i,j)-1)//2+min(i,j))&1))
 tab=np.zeros(8192,np.int8); eligible=0
 for i,j in permutations(range(8),2):
  if a(i,j):continue
  both=[x for x in range(8) if a(i,x) and a(j,x)]
  left=[x for x in range(8) if a(i,x) and not a(j,x)]
  right=[x for x in range(8) if a(j,x) and not a(i,x)]
  if (len(left),len(right),len(both))!=(nx,3-nx,2):continue
  z,=set(range(8))-{i,j,*both,*left,*right}
  if not all(len(t)==1 or any(a(k,l) for k in t for l in both) or all(a(k,z) for k in t)for t in (left,right)):continue
  eligible+=1
  for ll,rr,bb in product(permutations(left),permutations(right),permutations(both)):
   vs=ll+rr;bits=[a(k,b)for k in vs for b in bb]+[a(k,l)for k in ll for l in rr]+[a(z,k)for k in bb+vs]
   tab[sum(u<<j for j,u in enumerate(bits))]=1
 assert eligible==4
 return tab
T8={n:tab8(n) for n in (1,2)}
def c8base(D,nx):
 lx=list(combinations(X,nx));ry=list(combinations(Y,3-nx))
 l=np.asarray(lx,dtype=np.int16);r=np.asarray(ry,dtype=np.int16)
 base=np.zeros((len(l),len(r)),dtype=np.int32)
 for a,u in enumerate(lx):
  for b,v in enumerate(ry):
   vs=u+v
   bits=[int(k in D[z])for z in vs for k in (24,25)]+[int(k in D[z]) for z in u for k in v]
   base[a,b]=sum(z<<j for j,z in enumerate(bits))
 return (l,r,base)
def cv8(mat,nx,l,r,base):
 kx=sum((mat[:,l[:,i]]<<i) for i in range(nx));ky=sum((mat[:,r[:,i]]<<i)for i in range(3-nx))
 valid=((kx==(1<<nx)-1)|(l[:,0]<2)|(nx==1))[...,None]&((ky==(1<<(3-nx))-1)|(r[:,0]<14)|(nx==2))[:,None,:]
 code=base[None,:,:]+((mat[:,24]+2*mat[:,25])[:,None,None]<<8)+(kx[:,:,None]<<10)+(ky[:,None,:]<<(10+nx))
 return np.sum(T8[nx][code]*valid,axis=(1,2))
def erows(D,T):
 return [(i,j)for i in T for j in D[i]&T if i<j]
def blocks(D,T):
 for (i,j),(k,l) in combinations(erows(D,T),2):
  if len({i,j,k,l})==4:yield i,j,k,l
def rec(obj,x,a,b,c,d,y,z):
 # Cost type within a *single* seven-site copy, by physical named roots 26,27.
 if len({x,a,b,c,d,y,z})!=7:return
 rr={26,27}
 if not rr<={x,a,b,c,d,y,z}:return
 if x in rr and rr&{y,z}:role=0
 elif rr<={a,b,c,d}:role=1 if rr<={a,c} or rr<={b,d} else 2
 elif rr&{a,b,c,d} and rr&{y,z}:role=3
 else:return
 key=(x,min(y,z),max(y,z))
 if key in obj:assert obj[key]==role
 obj[key]=role
def present(D):
 found={}
 for x,T in enumerate(D):
  for a,b,c,d in blocks(D,T):
   ex={x,a,b,c,d}
   for p,q in ((c,d),(d,c)):
    for y in (D[a]&D[p])-ex:
     for z in ((D[b]&D[q])-ex)&D[y]:rec(found,x,a,b,p,q,y,z)
 return found
def missing(D):
 # Tabulate each distinguishable copy of H minus the new vertex in each of its three orbits.
 needs={}
 def emit(S,x,a,b,c,d,y,z):
  rec(needs.setdefault(tuple(sorted(S)),{}),x,a,b,c,d,y,z)
 for a,b,c,d in blocks(D,set(range(len(D)))):
  ex={a,b,c,d}
  for p,q in ((c,d),(d,c)):
   for y in (D[a]&D[p])-ex:
    for z in ((D[b]&D[q])-ex)&D[y]:emit(ex,28,a,b,p,q,y,z)
 for x,T in enumerate(D):
  for a,b,c,d in blocks(D,T):
   ex={x,a,b,c,d}
   for i,j in ((a,b),(b,a)):
    for k,l in ((c,d),(d,c)):
     for y in (D[i]&D[k])-ex:emit((y,j,l),x,i,j,k,l,y,28)
  for a,b in erows(D,T):
   for m in T-{a,b}:
    ex={x,m,a,b}
    for i,j in ((a,b),(b,a)):
     for y in (D[m]&D[i])-ex:
      for z in (D[y]&D[j])-ex-{y}:emit((x,m,z),x,m,28,i,j,y,z)
 return needs
def count(st):
 return tuple(sum(v==i for v in st.values())for i in range(4))
# H charged on its old two diagonal marks in the builder's const. True new weights (2,1,1/2,1/2).
sh=(DEN,DEN,DEN//2,DEN//2)
def shift(a):return sum(i*j for i,j in zip(sh,a))

def problem(job,flags,cert):
  kind,a,b,C,edges=CH[job]
  if a==1 or b==1:return None
  D=[set()for _ in range(28)]
  def add(i,j):D[i].add(j);D[j].add(i)
  for i,j in edges:add(i,j)
  for i in X:add(i,26);add(i+12,27)
  for i in range(2):
    for j in [i,i+12,26,27]:add(24+i,j)
  bare=present(D);qbase=shift(count(bare));need=missing(D)
  def getmatches(i,j):
    trial=[t.copy()for t in D];trial[i].add(j);trial[j].add(i)
    return shift(count(present(trial)))-qbase
  def gettrace(K):
    key=tuple(sorted(K));found={}
    for ss in combinations(key,3):found.update(need.get(ss,{}))
    if len(key)==4:found.update(need.get(key,{}))
    return shift(count(found))
  residual=lambda i,j:2-int(j in D[i])-len(D[i]&D[j])
  rhs=[14-len(D[i])-int(i<24 and i%12>=2)for i in pts]+[residual(i,j)for i,j in ar]+[1]*20+[71]
  F0=[]; F1=[]; rows=[]; cols=[]; costs=[]; labels=[]
  xx=list(combinations(X,2)); yy=list(combinations(Y,2)); xp=np.array(xx,np.int32);yp=np.array(yy,np.int32)
  ux=[[next(iter(D[off+s]&set(Y if off==0 else X))) for s in (0,1)] for off in (0,12)]
  const=sum(1 for i in (0,1) if ux[i][0]==ux[i][1])
  forced=[frozenset([s,12+s,ux[0][s],ux[1][s]])for s in (0,1)]
  def col(rr,c,lab):k=len(costs);rows.extend(rr);cols.extend([k]*len(rr));costs.append(c);labels.append(lab);return k
  for S,op in [(X,ux[1]),(Y,ux[0])]:
    for i,j in combinations(S[2:],2):
      if residual(i,j)<=0:continue
      r=[matchrow[i],matchrow[j],pai[i,j]]
      for v,u in [(i,j),(j,i)]:
        r.extend(pai[min(u,w),max(u,w)] for w in D[v] if w<26 and w!=u)
      w=getmatches(i,j)
      col(r,w,('m',i,j))
  # fixed pattern portion of the 18-bit motif for two marked wings and common neighbors
  base=np.zeros((66,66),np.int32)
  for li,x in enumerate(xx):
    for ri,y in enumerate(yy):
      vs=x+y
      base[li,ri]=sum((bb in D[v])<<(2*h+b) for h,v in enumerate(vs) for b,bb in enumerate((24,25)))+sum((v in D[u])<<(8+2*q+t)for q,u in enumerate(x)for t,v in enumerate(y))
  traces=[]
  for side in [-1,24,25]:
    size=2 if side<0 else 1
    for x in combinations(X,size):
      for y in combinations(Y,size):
        H=tuple(x+y+(() if side<0 else(side,)));hs=set(H)
        if any(residual(i,j)<=0 for i,j in combinations(H,2)):continue
        if any(len(D[i]&hs)+(i in hs)>2 for i in pts):continue
        traces.append(H)
  bb8=[c8base(D,v)for v in (1,2)]
  place={}
  for start in range(0,len(traces),64):
    hs=traces[start:start+64]; mat=np.zeros((len(hs),26),np.int32)
    for i,HH in enumerate(hs):mat[i,list(HH)]=1
    lx=mat[:,xp[:,0]]+2*mat[:,xp[:,1]];ry=mat[:,yp[:,0]]+2*mat[:,yp[:,1]]
    code=base[None,:,:]+((mat[:,24]+2*mat[:,25])[:,None,None]<<12)+(lx[:,:,None]<<14)+(ry[:,None,:]<<16)
    valid=((lx==3)|(xp[:,0]<2))[...,None]&((ry==3)|(yp[:,0]<14))[:,None,:]
    cts=np.sum(LOOK[code]*valid,axis=(1,2)) + (DEN*27//28)*sum(cv8(mat,k,*bb8[k-1])for k in (1,2))
    for HH,c in zip(hs,cts):
      r=[tot,*HH]+[pai[i,j]for i,j in combinations(HH,2)]
      k=col(r,int(c)+gettrace(HH),('w',HH));place[frozenset(HH)]=k
  M=coo_matrix((np.ones(len(rows),np.int16),(rows,cols)),shape=(372,len(costs))).tocsc();cost=np.asarray(costs,dtype=float)/DEN
  opts=[]
  for f in flags:
    # bits 0,1: switches at X/Y roots; 2,3: switches at shared marked corners respectively
    if (f&1 and ux[0][0]==ux[0][1]) or (f&2 and ux[1][0]==ux[1][1]):opts.append(None);continue
    if any(f&(4<<i) and h not in place for i,h in enumerate(forced)):opts.append(None);continue
    lower=np.zeros(len(cost));upper=np.ones(len(cost))
    for s,h in enumerate(forced):
      if f&(4<<s):lower[place[h]]=1
    for k,lab in enumerate(labels):
      if lab[0]!='w':continue
      H=set(lab[1])
      for bit,marks,cross in [(1,{0,1},set(ux[0])|{12,13}),(2,{12,13},set(ux[1])|{0,1})]:
        if f&bit and marks<=H and H&cross:upper[k]=0
    if np.any(lower>upper):opts.append(None); continue
    rec=cert[len(opts)]
    assert rec is not None
    claimed,sparse_pi=rec
    pi=[0]*372
    for i,value in sparse_pi:
      assert 0<=i<372 and not pi[i] and type(value)==int
      pi[i]=value
    scale=100000
    assert count(bare)[0]==const
    exact=sum(int(b)*v for b,v in zip(rhs,pi))+(const*DEN+qbase)*scale
    for j,cj in enumerate(costs):
      value=int(cj)*scale
      for t in range(M.indptr[j],M.indptr[j+1]):
        value-=pi[M.indices[t]]*int(M.data[t])
      exact+=min(value*int(lower[j]),value*int(upper[j]))
    assert exact==claimed,(job,f,exact,claimed)
    opts.append(exact)
  return opts
if __name__=='__main__':
 from fractions import Fraction as F
 def read(path,flags):
  ss=open(path).read().splitlines()
  assert ss[0]=='charts: 94 uncov 74 flags '+str(list(flags))
  jobs={j:p for j,p in (json.loads(s) for s in ss[1:])}
  assert len(ss)==75 and len(CH)==94 and set(jobs)=={j for j,(_,a,b,_,_) in enumerate(CH) if a>1 and b>1}
  return jobs
 data=read('buchanan8_cert.jsonl',(0,))
 val=[]
 for j,c in data.items():
  q,=problem(j,(0,),c)
  val.append((F(q,DEN*100000),j))
 print('exact unconditional diagonal fees:',len(val),'charts; minimum',min(val))
 assert min(val)[0]>=1
```

## Certificate input

Save the line below as `buchanan8_cert.b64`. Rebuild the certificate with:

```sh
python3 -c 'import base64,gzip,pathlib; pathlib.Path("buchanan8_cert.jsonl").write_bytes(gzip.decompress(base64.b64decode(pathlib.Path("buchanan8_cert.b64").read_bytes())))'
```

```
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
```

