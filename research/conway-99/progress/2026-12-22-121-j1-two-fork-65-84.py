"""
# The transposed double-fork j=1 cores cannot occur

Scope: two genuine 121 directions on two edges of one host triangle, the same phase on their common wing X, and disjoint dark cycles C,D. Use the notation and 113-core numbering of the j=1 matched-gate census (869a1dbf). In particular there are no unlike-sign cross edges (1c6b785e), the opposite-sign joint far incidence outside the dark cores is one in each direction, and the three ordinary W’s of either mark with all three like-sign opposite darks crossed partition its signed active parent pools (869a1dbf; see also 89ae58b9 for the distinct two-gate case). No rank or absent-shell assumption is used here.

**Claim.** Cores 65 and 84 are excluded. They are transposes under exchange of the two marks and private wings. Orient as #65, with positive and negative antipodal labels 0,1,2 and 3,4,5 on each cycle. The C-to-D crosses are 00,01,12,33,43. The unique profiles in the j=1 census are C:(3,2,0,0) and D:(2,2,0,1), so all three positive-pair witnesses of either mark are ordinary. Here and below a W for a positive pair is its extra common neighbor, apart from the common in-cycle negative dark.

**Six X parents and the physically shared W.** Each C or D positive dark sees two of the six negative X seats. These pairs give two perfect matchings on six seats, with no repeated pair: a pair of X seats already shares the wing root. Number the seats so C has pairs 01,23,45. Each D pair connects two distinct C pairs; no two D edges connect the same C-pair indices (else the third C pair is isolated from the rest and must be an edge of D). Thus the label of the absent D edge at each C pair is a permutation. The independent swaps of the two seats in each C pair realize all assignments with this permutation, giving the six labeled matching representatives in the replay.

C’s three ordinary positive witnesses are D-blind by the saturated positive coverage of D and opposite joint budget one. Each uses a different pair of the three empty Z gates, and their X and Y pairs each partition the corresponding six seats (869a1dbf). For either mark, a witness indexed by omitted positive dark a has one of its two active parents on X in the parent pair of a: the standard 121 ordinary W has four active parents with dark labels a,a,b,c, one a in each active wing (2026-12-20-cost21-six-exceptional-dark-witnesses.md). In D’s witnesses, **the witness of D0,D1 is the old physical C0**, and its X parents are exactly the old C0 pair. D's other two witnesses are distinct exterior sites, each seeing only its named two D positives among D darks. The only C dark they may see is C2: they cannot see C0 or C1 (a neighbor with two D positives cannot see a site adjacent to any D positive), nor a C negative (that would use two of the single C−,D+ joint quota). C-W and these two D-W cannot coincide by C-W D-blindness. Thus there are **five**, not six, new witness sites. Enumerate their X-parent pairs, globally distinct from one another and from the original six dark pairs, plus which of the two new D-W sites see C2. Drop only over-codegree partial cores, remembering that any two X seats share p. This gives 116 labeled placements: 72 with neither incidence, 22 for each single incidence, none with both. The placeholder for D's old W in the preliminary codegree graph has no incidences and is not included in the physical station census.

**First necessary extension.** Start from the ordinary X,F single atoms and raw-type-matched Y,Z edge atoms, with the exact pair codegrees and three signed parent projections on the twelve darks, as in 869a1dbf/e567dc2a. Name the six X− seats and the five exterior witnesses, subtract their contributions from those old totals exactly once, but initially track only the incidences onto the darks and X−. An X− seat has one X mate, one Y and one Z neighbor, and ten F neighbors (one in each C and D, eight others). Every residual X+ has one X− mate. A remaining F has 1−x neighbors on X−, and Y_i,Z_k have one just when i=−1 or k=−1, respectively. No F uses a pair of X− parents already reserved by a dark or a named witness, as those parents already share p. For every pair of named stations impose the residual quota 2−A_uv−(A_core²)_uv; subtract p for two X−, and the five prescribed exterior witnesses from each applicable quota. For the incidence mask M of a remaining site, its known common-neighbor count with any named h, plus its adjacency to h, is at most two. Matched Y,Z endpoints share at most one core neighbor, and cannot overrun either endpoint’s codegree with h when the obligatory Y–Z adjacency is included. No uniform distribution or extent of completion is assumed.

**Second necessary extension.** For two placements the first chart fails to contradict. In both, only D-W0 sees C2. Now name all 23 distinct physical sites. Different C-W cannot be adjacent: they share a C dark and a Z empty gate. D-W0 and D-W1 share D2 and cannot be adjacent, since either ordinary positive W cannot touch a station having a positive dark neighbor of its own mark. Neither can D-W0 touch any C-W, because it sees C2. D-W1 can touch at most one of the three C-W, whose pairwise codegree is already filled. Thus exactly four edge options suffice, including no edge. All five named W have far half-sum x=−1, hence both X parents are already named, and two parents in each Y,Z; their D/C labels determine y,r. On Y, each seat with raw i=+1 sees exactly one C-W and the others none (active Y partition). On Z, each empty matched (−,−) gate sees exactly two C-W, all other Z none. D-W1, blind to C, likewise uses exactly two empty (−,−) gates on its passive Y. Each D-W uses only raw k=+1 on active Z. The no-positive-dark-neighbor rule stated above is also applied to potential F,Y neighbors of the homogeneous D-W (and to F for C-W). Two C-W cannot be jointly hit by a further F, since both common neighbors are already fixed geometrically. All remaining masks satisfy the same codegree and matched-edge tests. All named W obey the predecessor three projection identities for far stations, which are just A²=12I−A+2J applied to signed wing sums.

We also use, for each actual X− seat s, two projection equations. Give each near Y_i weight −i and other stations zero, calling this vector v. The full sum of v is zero, so (A²v)(s)=−(Av)(s). Writing this through its near neighbors and remaining F neighbors, the terms from the wing root cancel, the X mate and its Y neighbor each contribute the X sign of s, and the Z neighbor contributes minus the matched Y raw label. The resulting sum of y over all adjacent F is exactly 1 if its Z neighbor has mismatched raw labels and 0 otherwise. Equivalently, Av(s) equals the weight of the single Y neighbor, and each far vertex's Av equals 2y. Swapping Y,Z gives the corresponding r equation and the matched status of the Y neighbor. The checker subtracts all fixed F terms.

**Replay.** Run the companion Python 3 script directly, without an optimizer or data file. Its first 11 prices cover 114/116 placements. At each of the two remaining placements, 2/4 edge choices immediately exceed a physical codegree; the other two are rejected by explicitly listed integral prices. Each price has negative exact right-hand side, nonnegative price on every residual single column and paired Y–Z column, and nonnegative multipliers on upper bounds; the rows otherwise priced are equalities. For speed the verifier first computes each marginal column price; a negative-price sum needs the matched-pair compatibility test. The coefficients and all intermediate values are Python integers. This reduces the j=1 necessary list from 10 cores/43 profiles to 8/41. It does not exclude j=1 or the Conway graph.
Independent complete standard-library replay passed all 116 true-parent placements, 114 closed by prices and the last 2×4 fully covered. The old witness is identified with C0, never counted as an extra station.

"""
import itertools as I
from functools import lru_cache
from collections import Counter
import json
def model(j,eo=None):
 F=[]
 def poss(d,sg):return [2] if sg else ([abs(d)] if d else [0,2])
 for x,y,z in I.product((-1,0,1),repeat=3):
  for s,t in I.product((-1,0,1),repeat=2):
   if s*t or (s and not x==y==-s) or (t and not x==z==-t): continue
   l=-x-y-4*s;m=-x-z-4*t
   for a,b in I.product(poss(l,s),poss(m,t)):
    F.append((x,y,z,s,t,l,m,a,b))
 R=[]
 for typ,i,k in I.product(range(2),(-1,1),(-1,1)):
  # type0 Y_i; type1 R_{pi i}; s-dark at Y i, t-dark at R k
  l=(k-i)//2 if typ==0 else (i-k)//2
  for a in ([1,3] if l else [0,2]):R.append((typ,i,k,l,a))
 # Retain numbered coordinates for reproducibility; unused structural-shell rows are zero.
 n=len(F)+len(R);eq=[([0]*n,0) for _ in range(49)];le=[([0]*n,0) for _ in range(2)]
 for ind,(ax,ss,tt) in enumerate(I.product(range(2),(-1,1),(-1,1)),10):
  row=[0]*len(F)+[int((h,i,k)==(ax,ss,tt)) for h,i,k,L,a in R]
  eq[ind]=(row,j if ss!=tt else 6-j)
 return F,R,eq,le
@lru_cache(None)
def choose(sgn,n):return list(I.combinations(tuple(sgn),n))
def degrees(s,l,a):return [((a+l)//2,(a-l)//2)]
@lru_cache(None)
def masks(l,a,d):
 return [tuple(p+n) for p in choose(tuple(range(d,d+3)),(a+l)//2) for n in choose(tuple(range(d+3,d+6)),(a-l)//2)]

def exact(E,j,t,dual):
 F,R,eq,le=model(j,t)
 small=[[0]*12 for _ in range(12)]
 def link(i,k):small[i][k]=small[k][i]=1
 for off in (0,6):
  for i,k in I.product(range(3),repeat=2):
   if i!=k:link(off+i,off+3+k)
 assert all(sum(a)==2 for a in small) and sum(u*v for u,v in zip(small[0],small[1]))==1
 for i,k in E:link(i,6+k)
 assert all(small[i][k]==small[k][i] for i,k in I.product(range(12),repeat=2))
 cp={(i,k):2-small[i][k]-sum(a*b for a,b in zip(small[i],small[k])) for i,k in I.combinations(range(12),2)}
 if min(cp.values())<0:return 'core'
 fixed=[0]*(len(F)+len(R));a3=[]
 for h in range(12):
  sgn=1 if h%6<3 else -1;ct=6 if h<6 else 0;k=sum(small[h][ct:ct+3]);n=sum(small[h][ct+3:ct+6]);l=k-n
  v=(-sgn,-sgn,sgn-l,sgn,0,-2*sgn,l,2,k+n) if h<6 else (-sgn,sgn-l,-sgn,0,sgn,l,-2*sgn,k+n,2)
  assert v in F
  fixed[F.index(v)]+=1;a3.append(v[:3])
 args=[]
 def place(typ,u,v,cell):
  union=u+v
  if any(cp[tuple(sorted((h,k)))]==0 for h,k in I.combinations(union,2)):return
  if any(sum(small[i][k] for k in union)>1 for i in union):return # no two edges on same neighbor in row
  for sites,op in ((u,v),(v,u)):
   if not ('f'==typ and len(sites)==2 and (sites[0]%6<3)==(sites[1]%6<3)):continue
   sid=sites[0]%6<3
   if any(any(small[k][i] for i in range(sites[0]//6*6+(0 if sid else 3),sites[0]//6*6+(3 if sid else 6))) for k in op):return
  args.append((typ,cell,u,v))
 for i in range(6):
  for k in range(6):
   if (i<3)==(k<3):place('x',(i,),(k+6,),-1)
 for cell,(typ,i,k,l,a) in enumerate(R):
  active=i if typ==0 else k
  for dark in range((0 if active==1 else 3),(3 if active==1 else 6)):
   for pas in masks(l,a,6 if typ==0 else 0):
    place('y' if typ==0 else 'z',(dark,) if typ==0 else pas,pas if typ==0 else (dark+6,),len(F)+cell)
 for cell,(x,y,r,c,d,l,m,a,b) in enumerate(F):
  if c or d:continue
  for u in masks(l,a,0):
   for v in masks(m,b,6):place('f',u,v,cell)

 n=len(args);M=[];H=[];b=[];w=[]
 for rs,dst,rhs in [(eq,M,b),(le,H,w)]:
  for a,tgt in rs:
   dst.append([int(a[cell]) if cell>=0 else 0 for typ,cell,u,v in args]);rhs.append(int(tgt-sum(v*z for v,z in zip(a,fixed))))
 for h in range(12):
  for tt in 'xyz':
   M.append([int(ty==tt and h in u+v) for ty,cell,u,v in args]);b.append(2)
 for (h,k),need in cp.items():
  p=[int(h in u+v and k in u+v) for ty,cell,u,v in args];M.append(p);b.append(need)
  if need>=2:
   for tt in 'yz':
    v=[int(p[col] and arg[0]==tt) for col,arg in enumerate(args)]
    if any(v):H.append(v);w.append(1)
 for h in range(12):
  x,y,r=a3[h]
  for ax,tgt in enumerate((2*(y+r),2*x,2*x)):
   a=[0]*n
   for col,(tt,ce,u,v) in enumerate(args):
    if h not in u+v:continue
    if tt=='f':a[col]=2*F[ce][ax]
    if (tt,ax)==('z',1):a[col]=-R[ce-len(F)][1]
    if (tt,ax)==('y',2):a[col]=-R[ce-len(F)][2]
   M.append(a);b.append(tgt-2*sum(a3[k][ax]*small[h][k] for k in range(12)))
 for i,arg in enumerate(args):
  if arg[0]=='x':
   a=[0]*n;a[i]=1;H.append(a);w.append(1)
 return F,R,args,M,b,H,w

from collections import defaultdict
from itertools import *
P=range(3);sg6=range(6);Xs=range(6)
C=(3,12,48);univ=set(combinations(Xs,2))
def mm(v):return sum(1<<h for h in v)
def bit(v):return tuple(i for i in range(v.bit_length()) if v>>i&1)
def match(unused):
 if not unused:yield ();return
 i=unused[0]
 for j in unused[1:]:
  for rest in match([v for v in unused if v!=i and v!=j]):yield (mm((i,j)),)+rest
B={}
for D0 in match(list(Xs)):
 if set(C)&set(D0):continue
 for D in permutations(D0):
  key=tuple(next(j for j in P if D[j]&C[i]==0)for i in P);B.setdefault(key,D)
assert len(B)==6
def wpatterns(m,other,perfect):
 pat=[[]for a in P]
 for i in P:
  for e in univ:
   h=mm(e)
   if h in m+other or (h & m[i]).bit_count()!=1:continue
   pat[i].append(h)
 for w in product(*pat):
  if len(set(w))!=3:continue
  if perfect and len(set().union(*(set(bit(v)) for v in w)))<6:continue
  yield w
def parents(E):
 ct=Counter(); live=Counter(); witness={}
 for key,D in B.items():
  for x in wpatterns(C,D,True):
   for yt in product(*([h for h0 in univ if (h:=mm(h0)) not in C+D and (h&D[i]).bit_count()==1] if i!=2 else [C[0]] for i in P)):
    y=yt
    if len(set(y))!=3 or (C[0]&D[2]).bit_count()!=1:continue
    if set(x)&set(y):continue
    # Node order C and D, then their three W each, then 6 signed X seats.
    base=[0]*24
    def link(i,j):base[i]|=1<<j;base[j]|=1<<i
    for off in (0,6):
     for i,j in permutations(P,2):link(off+i,off+3+j)
    for i,j in E:link(i,6+j)
    for i,j in permutations(P,2):
     link(12+i,j)
     if i!=2:link(15+i,6+j)
    for n,h in list(enumerate(C))+list(enumerate(D,6))+list(enumerate(x+y,12)):
     if n!=17:
      for j in bit(h):link(n,18+j)
    # Any two X seats also share the common wing root p.
    def code(u):
     return all((u[i]&u[j]).bit_count()+int(i>=18)+((u[i]>>j)&1)<=2 for i,j in combinations(range(24),2))
    if not code(base):continue
    # K marks which WD sees the unique blind C+ dark, or is empty if none blind.
    blind=[h for h in P if not any(i==h for i,j in E)]
    assert len(blind)<=1
    for K in (range(4) if blind else (0,)):
     adj=base[:]
     for a in bit(K):
      h=blind[0];adj[h]|=1<<(15+a);adj[15+a]|=1<<h
     if not code(adj):continue
     yield D,x,y,K



E=((0,0),(0,1),(1,2),(3,3),(4,3));F,R,args,M,b,H,w=exact(E,1,0,None)
nx=sum(g=='x'for g,ce,u,v in args)
ids=list(range(10,18))+list(range(49,len(M)));M=[M[i]for i in ids];b=[b[i]for i in ids];H=H[2:-nx];w=w[2:-nx]
def sg(h):return 1 if h%6<3 else -1
def physical(p,cross,pr):
 D,CW,DW,K=p;deep=cross is not None
 S=[0]*(23 if deep else 18)
 def edge(i,j):S[i]|=1<<j;S[j]|=1<<i
 for off in(0,6):
  for i,j in permutations(P,2):edge(off+i,off+3+j)
 for h,k in E:edge(h,6+k)
 for h,mask in list(enumerate(C))+list(enumerate(D,6)):
  for v in bit(mask):edge(h,12+v)
 # Six negative X-ports and the five additional far stations represented by the witnesses.
 fi=[k for k,(g,ce,u,v)in enumerate(args)if g=='x'and u[0]<3 and C[u[0]]&D[v[0]%3]]
 assert len(fi)==6
 picked=[]
 for i in P:
  u0=tuple(h for h in P if h!=i)
  k=next(k for k,(t,ce,u,v)in enumerate(args)if t=='f'and u==u0 and not v and F[ce][:3]==(-1,-1,1))
  picked.append((k,CW[i]))
 for i in(0,1):
  u0=(2,) if K>>i&1 else ();v0=tuple(6+h for h in P if h!=i)
  k=next(k for k,(t,ce,u,v)in enumerate(args)if t=='f'and u==u0 and v==v0 and F[ce][:3]==(-1,0 if u0 else 1,-1))
  picked.append((k,DW[i]))
 fi+= [k for k,m in picked];oldw=[mm(args[k][2]+args[k][3])|(m<<12) for k,m in picked]
 used=set(C+D)|set(m for k,m in picked);wf={k for k,m in picked}
 def ca0(S,i,h):
  return 2-((S[i]>>h)&1)-(S[i]&S[h]).bit_count()-int(12<=h<18 and 12<=i<18)
 cap={(h,i):ca0(S,i,h)for i in range(18) for h in range(i)};assert min(cap.values())>=0
 if deep:
  assert K==1
  for i,m in enumerate(oldw):
   for v in bit(m):edge(18+i,v)
  if cross<3:edge(18+cross,22)
 capfull={(h,i):ca0(S,i,h)for i in range(len(S))for h in range(i)}
 if min(capfull.values())<0:
  assert pr=='small';return
 assert isinstance(pr,list)
 rows=[];rhs=[]
 def add(k,r):rows.append(k);rhs.append(r)
 for i,row in enumerate(M):add(('O',i),b[i]-sum(row[k]for k in fi))
 for i in range(12,18):
  for g in 'xyzf':add(('t',i,g),(8-sum(m>>i&1 for m in oldw))if g=='f'else 1)
  for h in range(i):add(('p',i,h),cap[h,i]-sum((m>>i&1)*(m>>h&1)for m in oldw))
 xyz=[]
 for h in range(12):
  s=sg(h);d=sum(sg(k)for k in bit(S[h]&4095)if k//6!=h//6)
  xyz.append((-s,-s,s-d)if h<6 else(-s,s-d,-s))
 xyz.extend([(0,0,0)]*6);xyz.extend(F[args[k][1]][:3]for k,m in picked)
 if deep:
  for i in range(12,18):
   for ax,wg in [(1,'z'),(2,'y')]:
    add(('projX',i,ax,wg),-sum(xyz[h][ax]for h in bit(S[i])if h<12 or h>=18))
  for i in range(18,23):
   for t in 'xyzf':add(('t',i,t),8-(S[i]&4095).bit_count()-(S[i]>>18).bit_count() if t=='f'else(0 if t=='x'else 2))
   for h in range(i):add(('p',i,h),capfull[h,i])
   x,y,z=xyz[i]
   for ax,r0 in enumerate((2*(y+z),2*x,2*x)):add(('projW',i,ax),r0-2*sum(xyz[h][ax] for h in bit(S[i])))
 for wg,prof in zip('zy',((3,2,0,0),(2,2,0,1))):
  for c0 in range(4):add(('profile',wg,c0),prof[c0])
 eq=len(rows)
 for i,row in enumerate(H):add(('B',i),w[i]-sum(row[k]for k in fi))
 for k,(g,ce,u,v)in enumerate(args):
  if g=='x'and u[0]>=3:add(('unit',k),1)
 assert all(0<=i<len(rows)and (i<eq or v>=0)for i,v in pr)
 assert sum(rhs[i]*v for i,v in pr)<0
 # Split stationary-column prices (function of the old atom alone) from incident-mask terms.
 old=[0]*len(args);terms=[]
 for i,v in pr:
  d=rows[i];ty=d[0]
  if ty=='O' or ty=='B': 
   rr=(M if ty=='O' else H)[d[1]]
   for k,a in enumerate(rr):old[k]+=v*a
  elif ty=='unit':old[d[1]]+=v
  elif ty=='profile':
   for k,(g,ce,u,u2)in enumerate(args):
    if g==d[1]:
     _,i0,k0,l,h=R[ce-len(F)]
     a=(i0==k0 and h==2 and d[2]==(0 if i0==1 else 1))or(i0!=k0 and h==3 and d[2]==(2 if l==1 else 3))
     old[k]+=v*a
  else:terms.append((d,v))
 def tight(mask):
  out=0
  for h,neighbors in enumerate(S):
   a=(mask&neighbors).bit_count()+(mask>>h&1)
   if a>2:return None
   if a==2:out|=1<<h
  return out
 banned=[0]*len(S)
 for (h,i),v in capfull.items():
  if v==0:banned[h]|=1<<i;banned[i]|=1<<h
 yz={'y':defaultdict(list),'z':defaultdict(list)}
 for k,(g,ce,u,v)in enumerate(args):
  raw=None
  if g=='x':
   if u[0]<3:continue
   num=1
  elif g=='f':
   if k in wf:continue
   num=1-F[ce][0]
  else:
   _,i0,k0,l,h=R[ce-len(F)];raw=(i0,k0);num=int((i0 if g=='y' else k0)==-1)
   if h==3 and not(g=='y' and l==-1):continue
  for xp in combinations(range(6),num):
   mask=mm(xp)
   if g=='f'and num==2 and mask in used:continue
   mask=(mask<<12)|mm(u+v)
   opts=(0,)if not deep else range(32)
   for wm in opts:
    if deep:
     wC=wm&7;wD=(wm>>3)&3
     if g=='x'and wm:continue
     if g=='f' and (wC.bit_count()>1 or (wC and any(h<3 for h in u))or(wD and any(h<9 for h in v))):continue
     if g=='y':
      if wC.bit_count()!=int(i0==1):continue
      if wD and any(h<9 for h in v):continue
      if wm&16 and not(i0==k0==-1 and h==0):continue
     if g=='z':
      if wC.bit_count()!=(2 if i0==k0==-1 and h==0 else 0):continue
      if wD and k0!=1:continue
    m=mask|(wm<<18)
    if any(banned[h]&m for h in bit(m)):continue
    tm=tight(m)
    if tm is None:continue
    cost=old[k]
    for d,cf in terms:
     if not (m>>d[1]&1):continue
     key=d[0]
     if key=='p':cost+=cf*(m>>d[2]&1)
     elif key=='t':cost+=cf*(g==d[2])
     elif key=='projX':
      z0=F[ce][d[2]] if g=='f'else (-int(raw[0]!=raw[1])if g==d[3]else 0);cost+=cf*z0
     elif key=='projW':
      ax=d[2];z0=2*F[ce][ax] if g=='f'else(-raw[0] if (g,ax)==('z',1)else(-raw[1]if(g,ax)==('y',2)else 0));cost+=cf*z0
    if g in 'xf':assert cost>=0
    else:yz[g][raw].append((cost,m,tm))
 for raw,YC in yz['y'].items():
  for a,m,t in YC:
   for d,n,r in yz['z'][raw]:
    if a+d<0:assert (m&n).bit_count()>1 or t&n or r&m
C1=[[[[3,12],[9,-20],[10,-14],[13,-4],[15,12],[16,-8],[19,-2],[22,-2],[23,-28],[24,14],[25,-2],[28,-10],[30,-20],[33,-20],[34,7],[36,-28],[51,14],[53,28],[59,4],[60,12],[61,-2],[63,16],[64,16],[65,28],[66,28],[69,20],[70,6],[76,8],[77,28],[83,8],[85,14],[89,8],[91,14],[92,28],[93,28],[94,28],[110,-14],[112,-14],[114,-6],[115,6],[116,4],[117,-14],[118,18],[125,-14],[127,-14],[128,-4],[129,-4],[131,6],[132,6],[134,-1],[135,13],[136,-14],[257,-12],[258,-4],[261,-8],[262,20],[264,-36],[282,8],[284,8]],[[9,-3],[10,-2],[33,-2],[34,-1],[42,4],[50,2],[53,6],[61,-2],[63,4],[70,6],[85,2],[91,2],[110,-3],[112,-3],[134,-1],[135,-1],[261,-4],[264,-12],[273,4],[282,4]],[[2,2],[9,-1],[13,2],[15,1],[16,-2],[19,-2],[22,-2],[23,-4],[24,2],[25,2],[28,-1],[31,1],[36,-2],[53,2],[59,-2],[60,2],[65,8],[66,8],[72,-2],[73,-2],[75,-8],[76,2],[77,2],[82,-8],[83,2],[85,2],[89,-2],[90,-2],[91,-2],[92,4],[93,4],[94,4],[110,-1],[112,-1],[116,-5],[117,-2],[118,1],[125,2],[127,-2],[128,-1],[129,-1],[131,1],[132,1],[151,8],[220,8],[240,8],[261,2],[264,-2]],[[1,1],[2,3],[9,-6],[12,1],[13,2],[15,3],[17,2],[18,-1],[21,2],[22,-2],[23,-2],[24,3],[30,-4],[31,1],[33,-6],[35,-2],[36,-2],[37,-9],[46,-4],[50,-2],[53,6],[59,-2],[60,4],[65,4],[66,4],[68,-2],[69,8],[70,6],[75,-4],[77,6],[80,-2],[81,-2],[82,-4],[83,2],[85,2],[86,2],[87,4],[88,4],[90,-2],[93,6],[94,6],[97,-8],[110,-1],[112,-5],[113,2],[115,2],[117,-2],[118,4],[119,1],[121,1],[122,-2],[124,-2],[125,-1],[127,-3],[128,3],[129,-1],[130,-2],[134,-1],[135,-1],[137,1],[138,1],[148,8],[150,8],[152,-4],[155,4],[156,12],[164,8],[168,-4],[171,4],[179,-4],[186,4],[192,8],[193,4],[197,-8],[199,-4],[202,4],[203,4],[204,4],[207,-4],[210,12],[211,4],[212,4],[218,4],[220,12],[226,8],[229,4],[236,-4],[240,4],[242,4],[243,4],[249,8],[258,-4],[264,-12],[296,4]],[[1,-1],[2,-5],[3,2],[15,3],[23,-4],[24,2],[28,1],[31,-1],[33,-2],[37,-2],[49,-2],[53,2],[59,-2],[60,2],[63,2],[64,2],[65,4],[66,4],[70,2],[85,2],[91,2],[93,4],[94,4],[100,8],[110,-3],[111,-2],[112,-1],[113,-3],[114,-2],[115,-1],[116,-2],[117,-4],[118,2],[125,-2],[127,-2],[131,2],[132,2],[134,3],[135,3],[137,2],[138,2],[209,4],[257,-4],[264,-4],[310,4]],[[9,-1],[53,2],[63,2],[68,2],[70,4],[110,-1],[112,-1],[261,-2],[264,-4],[273,2],[278,2]],[[1,-1],[3,2],[15,3],[23,-4],[24,2],[28,1],[31,-1],[33,-2],[37,-2],[49,-2],[53,2],[59,-2],[60,2],[63,2],[64,2],[65,4],[66,4],[70,2],[85,2],[91,2],[93,4],[94,4],[96,4],[100,8],[110,-3],[111,-2],[112,-1],[113,-3],[114,-2],[115,-1],[116,-2],[117,-4],[118,2],[125,-2],[127,-2],[131,2],[132,2],[134,3],[135,3],[137,2],[138,2],[257,-4],[264,-9],[310,4]],[[9,-3],[10,-2],[33,-2],[34,-1],[42,4],[53,6],[61,-2],[63,4],[70,6],[85,2],[91,2],[110,-3],[112,-3],[134,-1],[135,-1],[261,-4],[264,-12],[273,4],[282,4],[287,2]],[[1,-2],[3,2],[9,-1],[10,2],[15,4],[16,-2],[23,-8],[24,4],[28,2],[37,-4],[49,-2],[51,2],[53,2],[60,4],[65,8],[66,8],[93,8],[94,8],[100,4],[110,-1],[112,-1],[116,-2],[117,-6],[118,4],[125,-4],[127,-4],[131,2],[132,2],[134,2],[135,2],[137,4],[138,4],[209,8],[257,-4],[264,-8],[310,8]],[[1,-2],[3,2],[9,-1],[10,2],[15,4],[16,-2],[23,-8],[24,4],[28,2],[37,-4],[49,-2],[51,2],[53,2],[60,4],[65,8],[66,8],[93,8],[94,8],[96,8],[100,12],[110,-1],[112,-1],[116,-2],[117,-6],[118,4],[125,-4],[127,-4],[131,2],[132,2],[134,2],[135,2],[137,4],[138,4],[257,-4],[264,-8],[310,8]],[[2,36],[9,-116],[10,-118],[12,160],[13,-46],[15,250],[16,39],[17,160],[18,-80],[19,86],[22,-74],[23,-40],[24,20],[25,-34],[27,-58],[30,30],[33,-10],[36,-30],[38,-50],[40,25],[42,50],[49,-360],[51,8],[53,142],[58,80],[59,-112],[60,-80],[63,150],[64,120],[65,90],[66,90],[67,10],[68,148],[69,20],[70,100],[72,-50],[75,-80],[76,248],[77,120],[79,-160],[80,-110],[81,-160],[82,-80],[83,88],[85,40],[87,50],[89,48],[92,40],[93,90],[94,40],[110,-76],[112,-116],[117,-45],[118,90],[119,60],[121,60],[122,-20],[124,-20],[127,-40],[128,-64],[129,-64],[133,-40],[137,20],[138,20],[140,-5],[141,-5],[143,20],[144,20],[150,80],[152,-10],[157,80],[168,-10],[185,-10],[193,80],[220,160],[257,-80],[261,-140],[264,-620],[267,64],[273,140],[282,100]]],[0,1,0,1,0,1,1,0,0,1,0,1,0,1,0,1,0,0,1,0,1,0,0,1,0,0,1,0,0,0,1,0,1,0,1,0,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,2,0,3,0,0,2,0,4,5,6,6,7,6,7,5,6,7,4,5,6,6,6,7,6,7,6,7,6,7,6,7,6,6,4,5,6,6,4,5,4,7,4,7,4,7,4,5,6,6,6,5,6,6,6,5,8,9,9,-1,9,9,-1,8,10,9]]
C2=[[[[9,-1],[53,2],[63,2],[112,-1],[408,-2],[411,-4],[420,2]],[[9,-1],[53,2],[63,2],[112,-1],[275,2],[408,-2],[411,-4],[420,2]],[[9,-1],[10,-2],[33,-2],[34,-1],[49,2],[53,2],[70,-2],[85,2],[91,2],[112,-1],[135,-1]],[[9,-3],[15,6],[53,6],[63,6],[112,-3],[348,-3],[349,-1],[353,-2],[354,2],[355,2],[356,2],[361,-2],[362,-2],[373,-1],[374,1],[408,-6],[411,-12],[420,6]]],[[109,0,0],[109,1,"small"],[109,2,"small"],[109,3,1],[112,0,2],[112,1,"small"],[112,2,"small"],[112,3,3]]]
if __name__=='__main__':
 ps=list(parents(E));assert len(ps)==116
 d1,ix=C1;d2,js=C2
 assert len(ix)==116 and [i for i,q in enumerate(ix)if q<0]==[109,112]
 assert {(i,k)for i,k,v in js}==set(product((109,112),range(4)))and len(js)==8
 for i,p in enumerate(ps):
  if ix[i]>=0:physical(p,None,d1[ix[i]])
 for i,k,v in js:physical(ps[i],k,'small' if v=='small'else d2[v])
 print('PASS: 116 true-parent placements; 114 closed by integer prices; last 2 x 4 covered. Both j=1 cores 65 and 84 excluded.')
