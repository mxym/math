# Closing the 1,605 endpoint: local visibility of a seven-point obstruction

Research progress, 2026-12-20. Zhang, Yongxian.

**Relation to the stronger bound.** The repository's separate [covered-root packing argument](https://github.com/mxym/math/blob/1a9b4bee63e909b91279afdec61204e0c131405b/research/conway-99/progress/2026-12-20-covered-root-packing/README.md) gives (n\ge1614) and (P\le848). The present note records a different endpoint proof, using H147 visibility and a flag-charge allocation; it does not claim a stronger numerical record.

In a putative strongly regular graph with parameters (99,14,1,2), let n count unordered pairs of disjoint triangles joined by exactly two edges, and P the induced triangular prisms. Subject to the preceding cited finite certificates, **n is at least 1608 and P is at most 850**. This is a sharper *conditional subgraph-count bound*, not a graph nonexistence proof. No graph automorphism hypothesis is used.

The [three-grid shell theorem](https://github.com/mxym/math/blob/main/research/conway-99-involution/uncovered-squares/three-grid-shell/Theorem.md#L3) gives n>=1605. The [square-direction count](https://github.com/mxym/math/blob/main/research/conway-99-involution/uncovered-squares/README.md#L19) gives n+3P=4158: the 2079 induced squares have 4158 orientations total; each absent orientation corresponds to one counted disjoint pair, and each prism supplies three present orientations. Write g,U,V for rook grids, uncovered squares and doubly covered nongrid squares as in the preceding endpoint papers. The preceding [g=53](2026-12-20-endpoint-g53/README.md), [g=56](2026-12-20-endpoint-g56/README.md) and [g=55](2026-12-20-endpoint-g55-final.md) exclusions, together with the g=54 [V=0,1](2026-12-20-endpoint-small-supports.md), [V=2,3](2026-12-20-endpoint-v2-v3-patch-closure.md), [V=6](2026-12-20-endpoint-v6-lines.md), and [V=7](2026-12-20-endpoint-v7.md) exclusions, and the original finite profile leave only (g,V)=(54,4),(54,5). Then U=12+V. At this endpoint the total available positive mass is B=300/13.

## A local certificate valid even when H147 occurs elsewhere

Use the published 28-point two-star chart of an uncovered nonedge D={A,C}: its vertices are both roots, their two common neighbors, and their twelve exclusive neighbors on each side. Denote these exclusive sets by X,Y. Its known edges are the root incidences, the two-wing links between X and Y, and links from the common neighbors to their exclusive mates. No edge with both endpoints in X, or both in Y, is placed into the chart. (Such actual matching edges are variables.) Its 372 row equations and the extra-eight-core costs are the same as the [extra-eight note](2026-12-20-endpoint-extra8/README.md). The complete original true graph gives a solution to these degree/common-neighbor/matching moments with variables from 0 to 1. A matching column adds one edge within a single exclusive wing, without adjoining any vertex. An exterior-trace column adds one exterior vertex and its known contacts to the chart, without adding **any** same-exclusive-wing edge.

Write H for the seven-point H147: its center is 0; its two neighbor axes are the mate edges 12 and 34; 5 meets the parents 1,3 and 6 meets 2,4; 5~6. These are the eleven edges (four center-neighbor, two mate, four parent-far, one far-far). No others can occur on these distinct vertices by the graph common-neighbor bounds. In the updated single-diagonal cost computation reject a chart already containing H, omit any individual matching column or exterior-trace column whose addition to that chart exposes H, but **do not omit any trace for a switch**, present or absent. If the graph contains H elsewhere this local restriction is still sound on a diagonal for which no actual H is visible in its chart or one of these one-column augmentations. Indeed in the actual solution all omitted columns have value zero. For such a diagonal, h(D)=0 as well: each of its charged H marks has both roots among the seven sites and is completely visible in the base chart (see below). Thus for this diagonal the old transfer C'=C+(q-h)/32 does not reduce its raw lower bound.

Solver-free integer replay: run `OPENBLAS_NUM_THREADS=1 python3 noH_local0_replay.py` with `noH_local0_cert.jsonl` alongside. Of 74 possible uncovered charts, 26 base charts already have H, and each of the other 48 has a signed integer multiplier proving raw cost at least theta=26/45 (exact minimum at chart 15). Generation and replay use different H-recognition algorithms. The replayer enumerates pairs of mate edges and explicitly all three roles of the missing vertex (root, neighbor, far). Its certificate inequality is the same as in the g55 theorem, from the nonnegative lower bounds on each term of (scale*c - pi*M)z. Only the f=0 *relaxation*, with no imposed switch state, is needed here. In particular the different file noH55_replay.py for V=0 is **not** this proof. For affected diagonals retain the established bounds c_0=57/130,c_1=1826/4095,c_2=809/1365 according to the number of switched common corners. For unaffected ones take the maximum of theta and their earlier c_j.

## Each H can affect at most ten uncovered diagonals

An outside graph site meets the seven sites of H in at most two; all possible exterior traces are among empty, seven singleton, and the seven pairs {23,14,15,35,26,46,56}. This list is directly replayable over the 128 subsets Q of H: for every i of H reject if |N_H(i) intersect Q|>2−[i in Q], and for i,j in Q reject if |N_H(i) intersect N_H(j)|+1>2−[i~j]. These are necessary codegree constraints, not a classification of extendible traces.

For trial nonadjacent roots x,y (inside H or exterior placeholders), set X0=N(x) intersect H, Y0=N(y) intersect H, R={x,y}; for inside roots use the actual seven-graph rows. Define
 m=|H minus (R union X0 union Y0)|,
 l=(X0 minus Y0) minus R, r=(Y0 minus X0) minus R,
 t=e_H(l)+e_H(r).
Seeing H in the base or augmented chart necessarily requires m+t<=1: a missing vertex costs one exterior column, and each same-exclusive-wing edge costs a separate matching column. Neither kind supplies the other. This is deliberately one-sided. Both-exterior roots have m>=3. Looping over all seven placements of one interior root and each permitted nonneighbor trace for the other, **none** satisfy m+t<=1. With two internal roots all ten nonedges satisfy it. This 10/0/0 check is the first output of endpoint1605_final_replay.py. Thus an upper bound on the bad diagonals of h unlabelled H occurrences is 10h, a union bound insensitive to overlaps. The two charged marks of each H are 05,06, both internal, and have m=t=0, so they lie in the conservative bad set. No potentially unspent H is presumed disjoint from another.

## Exact combined bill

The [existing profile program](2026-12-20-endpoint-v6-lines.md) `hist_lines.py` returns the 102 (V=4) and 144 (V=5) rows not already over budget. A row (z,w,a,b,p,q,E,L,y,Hcov,Fold) assigns the number of uncovered diagonals of types j=0,1,2 as
  N0=2z+w+b, N1=w+2a+p, N2=b+p+2q.
Let c be the multiset of those 2U baseline costs, and a=multiset max(theta−c_i,0). Let h now count actual unlabelled H147. A partner pair (two V sharing two U) has its own distinct H witness, so E<=h. Its previously reserved excess was omega E, omega=2(31/32−c2). Remove that amount from Fold **before** counting all H. Every H has exactly two unit marks on uncovered diagonals, as established in the [flag transfer proof](2026-12-20-endpoint-g56/README.md). If a diagonal has k>=1 such marks its adjusted cost is at least (31/32)k, since its original charge includes all k and the negative h-transfer is just k/32. Relative to c_i the lift is at least (31/32)k−c_i. The distinct marked diagonals are no more than 2h; hence their combined lift is at least 2h(31/32) minus the sum of the largest min(2h,2U) entries of c. Paying these extra subtractions in the event of overlapping marks weakens, never strengthens, the inequality. At least max(0,2U−10h) diagonals lie outside the conservative bad set. These are disjoint from the marked diagonals just used, and contribute at least the sum of that many smallest entries of a. All other old motif reserves are distinct; they remain in Fold. It is legitimate to minimize the two contributions separately: both are lower bounds on actual disjoint allocations, even if their separate worst cases cannot coexist. In particular no positive motif is used twice.

For h>=4 (V=4) or h>=2 (V=5), use the coarser monotone bound Fold+omega(h−E), since c_i<=c2. At smaller h use the full formula. The smallest exact excess over 300/13 is:

* V=4: h=0: 6862/4095; h=1: 1073/1008; h=2: 14849/32760; h=3: 5623/13104; h>=4: 5657/16380.
* V=5: h=0: 1901/585; h=1: 56971/21840; h>=2: 9101/32760.

Run `python3 endpoint1605_final_replay.py` alongside the previously published hist_lines.py and line_budgets.py for the seven-point trace check, complete profile replay and fractions. All are positive, so n=1605 cannot occur. Since n+3P=4158, n>=1608 and P<=850. This does not assert that equality occurs.

SHA-256: noH_local0_replay.py 01fa3649809277a79718642efdf0997d94070d38fe4ef1daea6cfaca53e89474; noH_local0_cert.jsonl 5a925c23f6d55e094c14662c34af67987c7ae06affc41c2a2b1828e01856c23f; endpoint1605_final_replay.py 933b4c12eebee5a6e2e154b1cf56284d670e2ffc05b3f31504e4a503719b7ab2.

## `endpoint1605_final_replay.py`

```python
"""Endpoint final arithmetic and direct seven-point visibility check, ordinary graphs only.
Requires the published hist_lines.py and line_budgets.py; no graph solver, third-party code or network.
Run noH_local0_replay.py separately for the conservative 26/45 per clean diagonal.
"""
from itertools import combinations
from fractions import Fraction as F
from hist_lines import calc,c

E={(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(1,5),(3,5),(2,6),(4,6),(5,6)}
S=[{b for a,b in E if a==i}|{a for a,b in E if b==i} for i in range(7)]
H=set(range(7))
def traces():
    # necessary tests from codegrees in the induced seven sites and at an exterior point
    legal=[]
    for m in range(128):
        Q={i for i in H if m>>i&1}
        if any(len(S[i]&Q)>2-int(i in Q) for i in H):continue
        if any(len(S[i]&S[j])+1>2-int(j in S[i]) for i,j in combinations(Q,2)):continue
        legal.append(Q)
    assert len(legal)==15 and max(map(len,legal))==2
    assert {tuple(sorted(t)) for t in legal if len(t)==2}=={(2,3),(1,4),(1,5),(3,5),(2,6),(4,6),(5,6)}
    return legal
def need(x,y,X,Y):
    # Roots x,y are either in H or distinct exterior placeholders. X,Y are their traces on H.
    # Each outside witness site of H costs one augmentation; so does each same-exclusive-wing edge.
    # A single candidate column can pay for at most one of those, not both.
    roots={x,y};l=X-Y-roots;r=Y-X-roots
    missing=len(H-roots-X-Y)
    own=sum({a,b}<=l or {a,b}<=r for a,b in E)
    return missing+own
def local():
    tr=traces()
    aa=[(i,j) for i,j in combinations(H,2) if j not in S[i] and need(i,j,S[i],S[j])<=1]
    one=[(i,q)for i in H for q in tr if i not in q and need(i,7,S[i],q)<=1]
    out=[(p,q)for p in tr for q in tr if need(7,8,p,q)<=1]
    assert len(aa)==10 and not one and not out
    print('traces',len(tr),'supported nonedges (both internal / one external / both external)',len(aa),len(one),len(out))
def visible(g,h):return 2*(12+g)-10*h
theta=F(26,45);w=2*(F(31,32)-c[2]);budget=F(300,13)
expected={4:[F(6862,4095),F(1073,1008),F(14849,32760),F(5623,13104)],
          5:[F(1901,585),F(56971,21840)]}
def audit(v):
    num,best,rows=calc(54,v)
    assert num=={4:102,5:144}[v]
    cut={4:4,5:2}[v]
    # For larger h use the same original marked-square charging and the mandatory h marked motifs.
    large=min(x[-1]+w*(cut-x[6])for x in rows)-budget
    assert large=={4:F(383657,16380)-budget,5:F(765101,32760)-budget}[v] and large>0
    gaps=[]
    for h in range(cut):
        best_gap=1000
        for z,x,a,b,p,q,e,L,y,hcov,old in rows:
            if e>h:continue   # each of the mutually distinct partner witnesses is an H147
            counts=(2*z+x+b,x+2*a+p,b+p+2*q)
            assert sum(counts)==2*(12+v)
            lower=[c[j]for j in range(3)for _ in range(counts[j])]
            # Reserve 2h marks of weight 31/32. At most 2h distinct baseline shares are replaced.
            reserve=2*h*F(31,32)-sum(sorted(lower,reverse=True)[:2*h])
            gain=sorted(max(theta-b,F(0)) for b in lower)
            # Noncontaminated diagonals are disjoint from the marked diagonals used in reserve.
            lift=sum(gain[:max(0,visible(v,h))])
            gap=old-e*w+reserve+lift-budget
            best_gap=min(best_gap,gap)
        gaps.append(best_gap)
    assert gaps==expected[v] and min(gaps)>0
    print('V',v,'original profiles',num,'charges beyond budget h<',cut,':',*(str(i)for i in gaps),'and h>=',cut,':',large)
if __name__=='__main__':
    local()
    audit(4);audit(5)
```

## `noH_local0_replay.py`

```python
import numpy as np
from itertools import combinations,permutations,product
from scipy.sparse import coo_matrix

from concurrent.futures import ProcessPoolExecutor
import sys,os,json,time
X=tuple(range(12)); Y=tuple(range(12,24)); pts=tuple(range(26)); ar=tuple(combinations(pts,2)); pai={ab:26+i for i,ab in enumerate(ar)}; matchrow={v:351+i for i,v in enumerate(X[2:]+Y[2:])}; tot=371
TM=('f67e0000','f67e1a00','1757e04a0','1757e44a0','1b5bb2b00','2b6af1a00','4baa65a00','4bcb16300','8ea5c2500','a63475200','c34b53380')
WEI=[37800,6370,37800,2436,5400,8330,3570,6405,3570,0,2940]
DEN=245700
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
def internal_edges(D,S):
 return [(i,j) for i in S for j in D[i]&S if i<j]
def disjoint_pairs(D,S):
 for (a,b),(c,d) in combinations(internal_edges(D,S),2):
  if len({a,b,c,d})==4:yield a,b,c,d
def completions(D,a,b,c,d,ex):
 P=(D[a]&D[c])-ex;Q=(D[b]&D[d])-ex
 return any(D[p]&Q for p in P)
def hasH_graph(D):
 for x,S in enumerate(D):
  for a,b,c,d in disjoint_pairs(D,S):
   ex={x,a,b,c,d}
   if completions(D,a,b,c,d,ex) or completions(D,a,b,d,c,ex):return True
 return False
def forbidden_neighbors(D):
 # Four mates beside a missing root, three contacts for missing axial or opposite point.
 ban=set()
 for a,b,c,d in disjoint_pairs(D,set(range(len(D)))):
  ex={a,b,c,d}
  if completions(D,a,b,c,d,ex) or completions(D,a,b,d,c,ex):ban.add(tuple(sorted(ex)))
 for x,S in enumerate(D):
  for a,b,c,d in disjoint_pairs(D,S):
   ex={x,a,b,c,d}
   for i,j in ((a,b),(b,a)):
    for k,l in ((c,d),(d,c)):
     for u in (D[i]&D[k])-ex:ban.add(tuple(sorted((u,j,l))))
  for a,b in internal_edges(D,S):
   for m in S-{a,b}:
    ex={x,m,a,b}
    for i,j in ((a,b),(b,a)):
     for u in (D[m]&D[i])-ex:
      for v in (D[u]&D[j])-ex-{u}:ban.add(tuple(sorted((x,m,v))))
 return ban

def problem(job,flags,cert):
  kind,a,b,C,edges=CH[job]
  if a==1 or b==1:return None
  D=[set()for _ in range(28)]
  def add(i,j):D[i].add(j);D[j].add(i)
  for i,j in edges:add(i,j)
  for i in X:add(i,26);add(i+12,27)
  for i in range(2):
    for j in [i,i+12,26,27]:add(24+i,j)
  if hasH_graph(D):
    assert cert==[None];return [None]
  forbidden=forbidden_neighbors(D)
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
      trial=[z.copy()for z in D];trial[i].add(j);trial[j].add(i)
      if hasH_graph(trial):continue
      r=[matchrow[i],matchrow[j],pai[i,j]]
      for v,u in [(i,j),(j,i)]:
        r.extend(pai[min(u,w),max(u,w)] for w in D[v] if w<26 and w!=u)
      w=88410 if set([i,j])==set(op) else 0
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
        if tuple(sorted(H)) in forbidden or any(tuple(sorted(c))in forbidden for c in combinations(H,3)):continue
        traces.append(H)
  bb8=[c8base(D,v)for v in (1,2)]
  place={}
  for start in range(0,len(traces),64):
    hs=traces[start:start+64]; mat=np.zeros((len(hs),26),np.int32)
    for i,HH in enumerate(hs):mat[i,list(HH)]=1
    lx=mat[:,xp[:,0]]+2*mat[:,xp[:,1]];ry=mat[:,yp[:,0]]+2*mat[:,yp[:,1]]
    code=base[None,:,:]+((mat[:,24]+2*mat[:,25])[:,None,None]<<12)+(lx[:,:,None]<<14)+(ry[:,None,:]<<16)
    valid=((lx==3)|(xp[:,0]<2))[...,None]&((ry==3)|(yp[:,0]<14))[:,None,:]
    cts=np.sum(LOOK[code]*valid,axis=(1,2)) + 40950*sum(cv8(mat,k,*bb8[k-1]) for k in (1,2))
    for HH,c in zip(hs,cts):
      r=[tot,*HH]+[pai[i,j]for i,j in combinations(HH,2)]
      k=col(r,int(c),('w',HH));place[frozenset(HH)]=k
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
    exact=sum(int(b)*v for b,v in zip(rhs,pi))+const*DEN*scale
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
 data=read('noH_local0_cert.jsonl',(0,))
 vals=[];rejected=0
 for j,claims in data.items():
  v,=problem(j,(0,),claims)
  if v is None:rejected+=1
  else:vals.append((F(v,DEN*100000),j))
 m,j=min(vals)
 print(len(data),'charts;',rejected,'H147 base obstructions;',len(vals),'exact rational certificates; minimum',m,'first at',j)
 assert m>F(6,13)
```

## Certificate input

Save the line below as `noH_local0_cert.b64`, then decode with:

```sh
python3 -c 'import base64,gzip,pathlib; pathlib.Path("noH_local0_cert.jsonl").write_bytes(gzip.decompress(base64.b64decode(pathlib.Path("noH_local0_cert.b64").read_bytes())))'
```

```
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
```
