# No opposite-sign dark cross edge for a disjoint same-phase triangle pair of 121s

**Statement.** Let pq,pr be the distinct primary edges of two actual unit121 markings in a hypothetical SRG(99,14,1,2). Suppose their dark six-cycles C,D are disjoint, and orient the centered marks to agree on the twelve p-wing sites. Then *every* C–D edge joins two darks of the same sign. This is rank-independent, does not assume the absence of any other shell, and does not exclude the case of only like-signed cross edges, the other possible wing phases or a whole support.

Let j be the number of sign-reversing Y/Z matches in each orientation and t the number of opposite-sign C–D edges. The four signed common-neighbor balances give 3·max(e_+−,e_−+)+t≤j, so j≤3 implies t=0, j=4 allows at most 1 and j=5 at most 2. The entire j=6 case, j=4,t=1 and j=5,t=2 have already been excluded (2713d060, e567dc2a, d29fc91e). Remains j=5,t=1. Up to interchanging signs, let c∈C+ and d∈D− be the lone opposite-signed cross edge, with extra partners u∈D+ at c and b∈C− at d. The identity on signed cross edges gives exactly two other edges, one same-sign edge needed at each end of c–d, so the entire cross graph consists of u–c–d–b. The two endpoints c,b are antipodal in C, and d,u antipodal in D: if c~b then the edge c–d already has cap b, hence u misses d and meets both other D negatives d1,d2. c has two Z parents with positive D-active sign (c has x=y=−1, equal plus and minus D contacts force r=+1), so each attaches to a D-negative other than d. Their combined use exhausts the capacity of the two pairs (c,d1),(c,d2), which already share u. Both Y parents of c have raw i=+; when matched to k=− their signed D-contact sum is (k−i)/2=−1, so each would likewise need an unavailable D-negative contact. Both would therefore require i=k=+, which only *one* Y seat has at j=5. This excludes c~b, and symmetry excludes d~u.

**Unique residual core and exact arithmetic contradiction.** Index each cycle 0,1,2 positive and 3,4,5 negative with antipodes i and i+3, and add 6 to the second cycle's labels. With independent permutations the complete cross list is then (C0,D0), (C0,D3), (C3,D3), written using local indices. Fix the actual C0 and one unaffected D negative, here local D5/global site 11. Let m count Y or Z sites whose complete pair of dark neighbors is exactly {0,11}, and whose matched Y/Z raw labels satisfy (i,k)=(+,−). This is a count of physical host vertices, hence integer. In the j=4 projection model specialized to these twelve darks there are 821 admissible physical columns that include all possible sites. Exactly two qualify for m, one on either wing. The two explicit integer row prices give respectively

                         4 m ≤ 2,       −4 m ≤ −2.

For clarity, each price has nonnegative coefficients on every used upper bound and arbitrary integer coefficients on physical equalities. In the first price the left coefficient on every one of the 821 columns dominates 4 times the m-indicator and its right total is 2; in the second the coefficients dominate minus 4 times that same indicator and the right total is −2. Thus m=1/2, impossible. Both prices are replayed, with standard-library integers only, by conway99-121-commonphase-last-opposite-half-verify.py. The geometry/cell types and the three far signed-coordinate identities used in constructing this cone are exactly those of the j=4 note, including both possible passive double and triple contacts. Here duplicate Y/Z masks are never blindly treated as unique: if a wing mask has at least two darks, its two visible darks can share at most one site in that wing, because two such sites would already share the wing root in addition. Singleton dark masks are free to repeat. The actual certificate coefficients do not use any of the old average/dark inventory placeholder rows. The script reconstructs the physical cone and both row sums from the path core, not from a precomputed floating point matrix or an optimizer.

This finishes all opposite-sign edges without addressing the like-sign-only family.

Independent standard-library replay passed all 821 physical columns with two exact integer prices (33 and 36 nonzero entries, right totals +2 and −2, respectively). Their conjunction forces the integer vertex count m to equal 1/2. This proves the stated opposite-sign edge exclusion when combined with the earlier complete cases; like-sign-only cases remain.

```python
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
  if arg[0]=='x' or arg[0] in 'yz' and len(arg[2])+len(arg[3])>=2:
   a=[0]*n;a[i]=1;H.append(a);w.append(1)
 rows=M+H;rhs=b+w
 flags=[i for i,(ty,ce,u,v) in enumerate(args) if ty in 'yz' and (u,v)==((0,),(11,)) and R[ce-len(F)][1:3]==(1,-1)]
 assert len(args)==821 and flags==[73,175]
 assert len(rows)==443
 for rv,sign in zip(dual,(1,-1)):
  assert all(10<=i<18 or 49<=i<len(M) or i>=len(M)+2 for i,q in rv)
  assert all(q>=0 for i,q in rv if i>=len(M))
  col=[sum(q*rows[i][k] for i,q in rv) for k in range(n)]
  right=sum(q*rhs[i] for i,q in rv)
  assert min(v-4*sign*(i in flags) for i,v in enumerate(col))>=0 and right==2*sign
  print('cols',n,'nonnegative costs:',len(rv),'exact forced signed bound',right)
 print('integer m forced to 1/2: impossible')

if __name__=='__main__':
 exact(((0,0),(0,3),(3,3)),5,1,[[[14,3],[15,-12],[16,-9],[51,8],[54,8],[57,8],[58,8],[59,-6],[63,9],[66,9],[78,-1],[84,1],[95,4],[115,-12],[116,-12],[117,12],[118,12],[119,12],[120,-8],[121,-8],[122,-12],[123,-20],[160,6],[162,6],[163,3],[164,3],[166,3],[167,3],[178,-2],[179,-2],[181,-1],[182,-1],[246,4]],[[13,4],[14,3],[15,-10],[16,-11],[50,-4],[51,6],[54,10],[57,10],[58,6],[59,-5],[63,7],[66,7],[78,-1],[81,1],[93,4],[94,4],[115,-12],[116,-12],[117,10],[118,10],[119,10],[120,-6],[121,-10],[122,-6],[123,-20],[160,5],[162,5],[163,3],[164,3],[166,3],[167,3],[178,-2],[179,-2],[184,-1],[185,-1],[245,4]]])

```
