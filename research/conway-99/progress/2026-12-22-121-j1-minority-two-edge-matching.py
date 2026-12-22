"""
# Both minority cross edges must be disjoint in the remaining j=1 case

Rank free; same setup as the preceding j=1 reductions at 869a1dbf, 8a351e30 and beed318f. Two unit121 marks lie on different edges of one triangle, have the same active common-wing phase, and have disjoint signed dark cycles. The three positive cross edges already form a perfect matching after choosing the global sign. We rule out the two remaining templates in which the two negative cross edges share an endpoint. The proof depends on a single actual mismatched Y–Z edge, not on hypothesizing a simultaneous four-gate completion of a relaxed census.

By transposing the marks consider only old template 109: numbered C-to-D crosses 00,11,22,34,35 with antipodes paired mod 3 on both cycles. By the exact j=1 profile census its C passive positive/negative exceptions have counts (0,1); the passive counts of D lie in (0,0),(1,0),(0,1),(1,1). There is precisely one matched edge of raw type (−,+). Label its endpoints Y (raw −) and Z (raw +). The negative C passive exception is precisely Z. The genuine active C site on Y is C4 or C5, as verified in the four placements below. At Z the active D-positive dark has one cross edge. Consequently the sharp exceptional-gate budget a868a355 forces Z’s own-wing mate to be matched (not mismatched) and its six remaining F neighbors to be C-blind. The latter zero budget is not even needed to discard individual columns.

Construct all possible incidences of (Y,Z) with the 12 darks. Each is the old compulsory active dark plus the exact passive raw sign total. If g is exceptional with majority dark a,b, missing dark c, and a* its odd opposite dark, its two active parent dark labels are a and c (2026-12-20-cost21-six-exceptional-dark-witnesses.md). One parent is the other endpoint of the Y–Z edge, so its active label must be one of these and the dark label of the X parent is the other. Also the high-zero lemma precludes any further neutral neighbor of g touching a dark of its majority sign. Retain only Y–Z endpoint neighborhoods with at most one common dark and not overfilling either endpoint’s common neighbors with any dark. For each of the four profiles there are exactly four raw parent-mask choices before applying the own-wing-mate budget. This uses no symmetry pruning or integer guess. Including the two binary indicators of whether each own-wing mate is mismatched gives 64 cases; the 32 having Z mate mismatched are impossible by the hand budget.

For each remaining case the verifier names the two true near sites, subtracts them from the old single/matched station ledger once, and allows every possible mask into these 14 sites of a remaining X or F single station and every feasible Y–Z matched pair. A remaining X can hit only an anchor of its own raw sign and must obey any already-pinned dark label. A remaining Y or Z can hit a near anchor only as an opposite-raw-sign own-wing mate, with correct mismatch status. Each far site with y or r equal to the anchor's raw sign cannot touch it, since both its neighbors in that wing then have the opposite raw sign. Signed-neutral sites adjacent to a passive exceptional anchor cannot see a same-sign dark of that anchor's marking. Add the wing root, when present, in endpoint–anchor codegrees. The two ends of each remaining matched Y–Z edge contribute their columns together, checking the common-neighbor and adjacent-endpoint tests of 869a1dbf. The checker does not independently round either endpoint.

There are just two nine-term integral prices; they differ by exchanging labels 4 and 5. Explicitly start with the negative of the number of Z contacts at C3, minus 4 times the common-neighbor total at C3 and the active C dark of Y, and minus 2 times its other negative partner (C4 or C5) with C3. Add the two old doubled projections x,y at C3 (rows in e567dc2a), twice the number of C-positive passive exceptions (zero), and twice the residual codegree of Y with its other negative partner. Finally subtract twice the residual x and y projections on the ten F neighbors of Y, which before subtracting its named darks are −1 and +5 at this raw-negative mismatched Y (a868a355). In all of these totals remove fixed physical atoms from both sides identically. On each of the possible X/F singles and Y–Z pairs the resulting price is nonnegative. The fixed total is −2 in 24 cases and −4 in the other eight, contradiction. The verifier constructs every required original-coordinate row and uses Python integers; no dual search, data file or optimizer is used for the replay.

The transpose is template 112. Thus, at j=1 after simultaneous sign, the full dark cross graph consists of a perfect matching on three positive sites on each side and a two-edge matching on the negative sites. Four relative antipodal-label templates (107,108,110,111) with 31 old profiles remain in this relaxation. This does not yet exclude j=1 or the graph.
Independent full standard-library replay matched all 64 cases: 32 by exact gate budget, 24 with integer total −2, 8 with −4, leaving four j1 cores and 31 profiles.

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

from itertools import combinations,permutations,product
from collections import Counter
def mm(u):return sum(1<<h for h in u)
def bits(v):return [i for i in range(v.bit_length())if v>>i&1]
E=((0,0),(1,1),(2,2),(3,4),(3,5))
F,R,args,M,b,_,_=exact(E,1,0,None);kk=list(range(10,18))+list(range(49,len(M)));M=[M[i]for i in kk];b=[b[i]for i in kk]
profs=(((0,1),(0,0)),((0,1),(1,0)),((0,1),(0,1)),((0,1),(1,1)))
P1=range(3)
def shape():
 S=[0]*14
 def edge(i,j):S[i]|=1<<j;S[j]|=1<<i
 for o in (0,6):
  for i,j in permutations(P1,2):edge(o+i,o+j+3)
 for i,j in E:edge(i,6+j)
 return S
def choices(prof):
 S=shape();a0=[]
 for g in 'yz':
  ax=int(g=='y');lt=1 if g=='y'else -1;h=1+2*prof[ax][int(lt==-1)]
  a0.append([(n,mm(u+v))for n,(t,ce,u,v) in enumerate(args)if t==g and R[ce-len(F)][1:3]==(-1,1)and R[ce-len(F)][4]==h])
 for (a,u),(d,v) in product(*a0):
  if (u&v).bit_count()>1 or any((S[h]&u).bit_count()+(u>>h&1)+(v>>h&1)>2 or (S[h]&v).bit_count()+(v>>h&1)+(u>>h&1)>2 for h in range(12)):continue
  yield a,d
def run(prof,P0,by,bz):
 S=shape()
 def edge(i,j):S[i]|=1<<j;S[j]|=1<<i
 for t,a in enumerate(P0):
  _,_,u,v=args[a]
  for h in u+v:edge(h,t+12)
 edge(12,13)
 cp={(i,j):2-(S[i]>>j&1)-(S[i]&S[j]).bit_count()for i,j in combinations(range(14),2)}
 assert min(cp.values())>=0
 hat=[];rr=(-1,1)
 for t,a in enumerate(P0):
  g,ce,u,v=args[a];ax=int(g=='y');ch=(u,v)[ax];sgn=R[ce-len(F)][3]
  if len(ch)!=3:hat.append(None);continue
  many=tuple(h for h in ch if sg(h)==sgn);odd=next(h for h in ch if sg(h)!=sgn)
  miss=next(6*ax+j for j in range(6)if sg(j)==sgn and j+6*ax not in many)
  anti=6*ax+(odd%6+3)%6;assert anti in many
  buddy=args[P0[t^1]][2+ax][0];two={miss,anti}
  if buddy not in two:return 'parent'
  only=next(h for h in two if h!=buddy);oa=(u,v)[1-ax][0];cross=sum(j//6==ax for j in bits(S[oa]&4095))
  if (by,bz)[t] and cross>=1:return 'budget'
  hat.append((ax,sgn,only))
 # 9 nonzero equality multipliers, related by interchanging labels 1 and 2 on both cycles.
 yi=args[P0[0]][2][0];assert yi in(4,5);other=9-yi
 a,bp=(4,2)if yi==4 else(2,4)
 base=[(19,-1),(74,-a),(75,-bp),(119,1),(120,1)]
 def oc(k):return sum(v*M[h][k] for h,v in base)
 scalar=sum(v*b[h]for h,v in base)-sum(oc(k)for k in P0)
 # The C-positive passive exception count is zero. Projection at Y: sum(x,y)=(-1,5).
 xyz=[]
 for h in range(12):
  s=sg(h);z=sum(sg(j)for j in bits(S[h]&4095)if h//6!=j//6);xyz.append((-s,-s,s-z)if h<6 else(-s,s-z,-s))
 ydark=bits(S[12]&4095);rhs=scalar+2*cp[other,12]-2*(-1+5-sum(xyz[h][0]+xyz[h][1]for h in ydark))
 assert rhs<0
 forbid=[0]*14
 for (i,j),val in cp.items():
  if val==0:forbid[i]|=1<<j;forbid[j]|=1<<i
 yz=[{},{}]
 for k,(g,ce,u,v) in enumerate(args):
  rs=(0,0);ex=0
  if g in 'yz':
   _,i,j,li,hx=R[ce-len(F)];rs=(i,j)
   if rs==(-1,1):continue
   ex=int(g=='z'and li==1 and hx==3)
  for wm in range(4):
   if g=='x' and any(rr[t]!=-sg(u[0])for t in bits(wm)):continue
   if g in 'yz':
    t=int(g=='z')
    if any(tt!=t or rr[tt]!=-rs[t] for tt in bits(wm)):continue
    if wm and int(rs[0]!=rs[1])!=(by,bz)[t]:continue
   if g=='f' and any(F[ce][1+t]==rr[t]for t in bits(wm)):continue
   bad=0
   for t in bits(wm):
    if hat[t] is None:continue
    ax,hs,only=hat[t];ch=(u,v)[ax]
    if g=='x'and only not in ch:bad=1
    if (g=='f' or g=='yz'[t])and any(sg(h)==hs for h in ch):bad=1
   if bad:continue
   m=mm(u+v)+(wm<<12)
   if any(m&forbid[h]for h in bits(m)):continue
   cs=[(m&p).bit_count()+(m>>h&1)+int(h>=12 and g=='yz'[h-12])for h,p in enumerate(S)]
   if max(cs)>2:continue
   tight=mm(h for h,n in enumerate(cs)if n==2)
   cost=oc(k)+2*ex+2*(wm&1)*(m>>other&1)
   if g=='f':cost-=2*(wm&1)*sum(F[ce][:2])
   if g in 'xf':assert cost>=0
   else:yz[int(g=='z')].setdefault(rs,[]).append((cost,m,tight))
 for raw,ls in yz[0].items():
  for cost,m,tg in ls:
   for zc,n,tt in yz[1].get(raw,()):
    if cost+zc<0:assert (m&n).bit_count()>1 or m&tt or n&tg
 return rhs
def sg(h):return 1 if h%6<3 else -1
if __name__=='__main__':
 q=Counter()
 for f in profs:
  cand=list(choices(f));assert len(cand)==4
  for p in cand:
   for by,bz in product(range(2),repeat=2):
    r=run(f,p,by,bz);q[r]+=1
 print(q)
 assert q['budget']==32 and sum(v for h,v in q.items()if isinstance(h,int)and h<0)==32
 print('PASS: both transposed j=1 minority forks 109,112 excluded; 4 cores and 31 profiles remain.')
