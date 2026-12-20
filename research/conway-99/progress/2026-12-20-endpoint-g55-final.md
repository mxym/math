# The n=1605, g=55 endpoint is impossible (no symmetry hypothesis)

Research progress, 2026-12-20. Zhang, Yongxian.

Retain the definitions of the [g=53](2026-12-20-endpoint-g53/README.md), [g=56](2026-12-20-endpoint-g56/README.md), [extra-eight](2026-12-20-endpoint-extra8/README.md) and [small-support](2026-12-20-endpoint-small-supports.md) notes. At n=1605, the positive mass is B=300/13. The earlier exact exclusions leave only V=0 at g=55, so U=21. The following eliminates this last slice, not the whole n=1605 endpoint and not the 99-graph itself.

**No H147 anywhere.** Each of the 42 uncovered diagonals receives at least c0=57/130 in the adjusted two-star accounting. With V=0, y<=U+floor(ell/2)<=26, since no U has two low sites and 2ell<=U. Hence Hcov>=99-26-floor(9*55/10)=24 and the separate covered-center reserve is at least 48/13. After both charges the remaining slack is at most 300/13-42(57/130)-48/13=63/65. Define the seven-site H147 by center x, two distinct mate axes (a,b) and (c,d) in N(x), far points p,q with respective parents (a,c),(b,d), and p adjacent q. Since a,b and c,d are pairs of mates, these seven edges and two triangles force the full induced motif by lambda=1,mu=2; equivalently use the opposite-sign-edge lemma in Endpoint56. That lemma shows all four squares at this cell are uncovered. Thus the two distinct diagonals (x,p),(x,q) each have adjusted charge at least 1-1/32: in the original chart the length-two same-side path contributes one, and C'=C+(q-h)/32 with q>=0 and C>=h. The combined excess over the two c0 already spent is at least 2(31/32-57/130)=1103/1040>63/65. The covered-center charge is a distinct allocation; hence no H147 can occur anywhere.

**Per-chart restrictions.** For each marked uncovered diagonal with roots A,C and common neighbors b,d, use the same 28 named sites A,C,b,d and 12 exclusive neighbors on either side, the same three path pairings, path lengths, cycle partitions, and the same 372 exact residual moment rows (degrees/overlaps/wing matchings and exterior cardinality 71) as Extra8LowSites. The 74 charts of an uncovered diagonal are unchanged before these tests. All edges of the two-star used by the checker are forced positives. Discard the chart if it already has H147. A prospective unmatched-wing edge or single extra exterior vertex with specified trace cannot occur if its addition displays H147. Those are the only new deletions of columns. This is sound for partially known adjacency: the seven vertices of a witness are distinct and the specified parent/mate/extra-edge incidences in any extendible graph give an actual copy; we do not use absent edges in the unfinished graph to assert inducedness. Independently, for each common corner b of the marked square set the upper bound to zero on the trace which would force a doubly covered square there. In detail, let X_b be the A-wing mate of b and Y_b its C-wing mate (the caps of Ab,Cb). Put v equal to the unique C-wing neighbor of X_b, w the unique A-wing neighbor of Y_b. In the axial four-cell of root b its respective signed positions are d for (A,C), v for (X_b,C), w for (A,Y_b), and the second common neighbor e of (X_b,Y_b) for the last position. If a far site's trace contains X_b,Y_b,v,w, it is this e. Edges e-v and e-w give both ordinary flips at its sign, so the square at e is doubly covered. It cannot be in a rook grid, since the original opposite sign d is uncovered; a grid would put flips around the whole cell. This contradicts V=0. Thus deleting exactly that candidate trace (if available) is necessary; repeat also at common corner d. No asserted converse, no prohibition on *covered* shared corners, and no assumption on other trace pairs are required.

**Exact replay.** Run `OPENBLAS_NUM_THREADS=1 python3 noH55_replay.py` with `noH55_cert.jsonl` in the working directory (NumPy/SciPy sparse matrices, no solver, data downloads or randomness). The original candidate finder used a C++ vertex-by-vertex detector. The supplied replayer independently enumerates pairs of distinct mate edges for a present H and precomputes the neighbor demands of a *missing* one of the seven H vertices in each of its three roles (center, axial, or far vertex). For each row block with integer matrix M, right side r, integer costs c and L<=z<=H, the signed integer multiplier pi certifies
  scale*cost >= scale*constant + pi*r + sum_j min( L_j*(scale*c_j-(pi M)_j), H_j*(scale*c_j-(pi M)_j) ).
The common denominator for costs is 245700; scale=100000. True graph completions satisfy every original moment row, binary bounds and the new necessary restrictions. H147 absent means the h,q redistribution terms are zero. The 26 base-chart rejections plus the 48 checked integer multipliers account for every one of the 74 charts. Minimum raw and adjusted charge is 26/45 (first chart 15). Even without reusing the covered-center reserve this time, 42*26/45=364/15 >300/13 by 232/195. Thus g=55,V=0 is impossible. Combined with the preceding disjoint cases, the n=1605 end could now only occur with g=54 (the branch count V=4 or 5 is from the [multi-patch](2026-12-20-endpoint-v2-v3-patch-closure.md) and [line profile](2026-12-20-endpoint-v6-lines.md) exclusions). Neither remaining branch is concluded here.

SHA-256: noH55_replay.py 761b53ebaf90e477157c222ce20ed2da53cbdc698b9af16905cf408629d7a65e; noH55_cert.jsonl cee96e3061d4a2d9717472026ff583ea487e491dffc5299f598f5bf2f32bcd40.

## `noH55_replay.py`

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
    for h in forced:
      if h in place:upper[place[h]]=0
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
 data=read('noH55_cert.jsonl',(0,))
 vals=[];rejected=0
 for j,claims in data.items():
  v,=problem(j,(0,),claims)
  if v is None:rejected+=1
  else:vals.append((F(v,DEN*100000),j))
 m,j=min(vals)
 print(len(data),'charts;',rejected,'H147 base obstructions;',len(vals),'exact rational certificates; minimum',m,'first at',j)
 assert m>F(6,13)
```


## Certificate data

Save the one-line base64 block as `noH55_cert.b64`. Decode via

```sh
python3 -c 'import base64,gzip,pathlib; pathlib.Path("noH55_cert.jsonl").write_bytes(gzip.decompress(base64.b64decode(pathlib.Path("noH55_cert.b64").read_bytes())))'
```

```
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
```

