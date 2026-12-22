"""
# Exact passive profiles on all balanced j=4 cores

Continue the common-phase, dark-disjoint same-triangle 121 problem at j=4, after the unipolar exclusion feb73d66. A positive and a negative C–D edge remain; normalize them to C0D0 and C_hD_k for h,k in {3,4}. On the passive wing of each dark hexagon count the four integers (o_+,o_−,e_+,e_−). Here o_i counts matched raw-sign gates (++ or −−) occupied by an opposite pair of darks; e_s counts mismatched gates whose passive site has three dark neighbors, two of sign s. In a particular passive wing the four matched gates each have 0 or 2 darks; the eight mismatched gates each have 1 or 3. The total number of dark contacts is 12 since each of the six darks has two passive-wing parents. Hence 8+2(o_++o_−+e_++e_−)=12: the four numbers are nonnegative and sum to two. Each marking therefore has ten possible profiles, not just the marginal separate square bounds.

For sign s, the number of available passive sign-s sites that might receive an ordinary W^s neighbor is at most g_s=2−o_{−s}. This is exactly the one-gate visibility lemma: these sites must be on i=k=−s *and empty of all darks*. A W^s all of whose two passive parents have sign s determines two of those g_s distinct sites. No two distinct ordinary witnesses (indeed no two far vertices) can use the same pair, since the two passive sites already share their own wing root. Thus H_s, the number of such fully sign-s witnesses, is bounded by binom(g_s,2). Apply the two signs separately to both marks.

The verifier 2026-12-22-121-j4-balanced-391-of-400.py rebuilds the existing j4 projection cells plus their eight profile incidences and these four at-most-binomial rows. For a fixed literal core the left sides of every inequality are independent of the two integer profiles; only the eight inventory totals and four upper bounds change. The 7,8,6,6 sparse integer prices for the respective cores are nonnegative on every individual column (free sign on true equalities, nonnegative on upper bounds). For the 100 ordered profiles on each core the checker evaluates the right totals. A strictly negative one excludes that physical profile. All arithmetic uses the Python standard library; no optimizer or numerical bound is needed. The allowed totals left by these certificates are:
• (h,k)=(3,3): zero.
• (3,4): (B,A), (C,A).
• (4,3): (A,B), (A,C).
• (4,4): (A,A), (A,B), (A,C), (B,A), (C,A).
Here A=(0,0,1,1), B=(0,1,0,1), C=(1,0,1,0); the first tuple in an ordered pair is for the C darks on Z, the second for D darks on Y. Thus 391 of 400 labelled integer cases are rigorously excluded, and the entirely antipodal cross-edge arrangement (3,3) is impossible. Every remaining j4 pair forces the A profile on at least one passive wing. Neither profile feasibility nor existence of a graph is asserted. There are no field-rank, automorphism, or missing-shell conditions in this result.
Independent complete replay passed all expected totals, with standard-library integer checks only.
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
DUAL=[[[[17,2],[18,-1],[19,-2],[76,2],[77,2],[78,2],[79,-2],[80,-2],[81,-2],[119,1],[121,1],[147,4],[148,4]],[[35,2],[36,-2],[37,-1],[52,2],[62,2],[71,2],[79,-2],[86,-2],[92,-2],[137,1],[138,1],[151,4],[152,4]],[[8,2],[9,-1],[10,-2],[17,2],[18,-1],[19,-2],[49,-2],[50,-2],[51,-2],[52,2],[53,2],[54,2],[76,2],[77,2],[78,2],[79,-2],[80,-2],[81,-2],[110,-1],[112,-1],[119,1],[121,1],[146,4],[147,4],[154,4]],[[26,2],[27,-2],[28,-1],[35,2],[36,-2],[37,-1],[49,-2],[52,2],[59,-2],[62,2],[68,-2],[71,2],[76,2],[79,-2],[83,2],[86,-2],[89,2],[92,-2],[128,-1],[129,-1],[137,1],[138,1],[150,4],[151,4],[209,4]],[[11,-1],[14,-1],[29,-1],[32,-1],[44,-3],[45,-3],[50,1],[51,1],[55,-4],[59,1],[60,2],[61,2],[68,1],[69,2],[70,2],[95,-3],[96,-3],[100,-4],[148,4],[149,-1],[152,4],[153,-1],[213,4],[215,4]],[[0,-1],[3,-7],[4,-7],[7,-1],[9,-7],[10,-8],[11,-14],[13,6],[14,-14],[16,6],[18,1],[19,9],[20,-10],[23,-10],[26,10],[27,9],[28,1],[35,10],[36,-8],[37,-7],[38,-4],[39,6],[41,-4],[42,6],[44,-182],[45,-182],[49,-10],[52,20],[53,6],[54,6],[55,-182],[59,4],[60,14],[61,14],[62,6],[63,-8],[64,-8],[68,4],[69,14],[70,14],[71,6],[72,-8],[73,-8],[74,-118],[75,-118],[79,-10],[80,4],[81,4],[82,-146],[87,14],[88,14],[93,14],[94,14],[95,-118],[96,-118],[100,-146],[107,-182],[108,-182],[109,-182],[110,-23],[111,-9],[112,-14],[113,-16],[114,-9],[115,-7],[116,-16],[117,-9],[118,-7],[122,18],[123,9],[124,9],[125,18],[126,9],[127,9],[131,-18],[132,-9],[133,-9],[134,-18],[135,-9],[136,-9],[137,23],[138,14],[139,9],[140,16],[141,7],[142,9],[143,16],[144,7],[145,9],[147,-2],[148,170],[149,126],[150,-2],[152,126],[153,170],[212,82],[213,110],[214,110],[215,82]],[[0,-7],[3,-1],[4,-1],[7,-7],[9,1],[10,9],[11,-10],[14,-10],[18,-7],[19,-8],[20,-14],[22,6],[23,-14],[25,6],[26,10],[27,-8],[28,-7],[29,-4],[30,6],[32,-4],[33,6],[35,10],[36,9],[37,1],[44,-118],[45,-118],[49,-10],[50,4],[51,4],[55,-146],[60,14],[61,14],[69,14],[70,14],[74,-182],[75,-182],[76,20],[77,6],[78,6],[79,-10],[82,-182],[83,6],[84,-8],[85,-8],[86,4],[87,14],[88,14],[89,6],[90,-8],[91,-8],[92,4],[93,14],[94,14],[95,-182],[96,-182],[100,-182],[107,-118],[108,-118],[109,-146],[113,-18],[114,-9],[115,-9],[116,-18],[117,-9],[118,-9],[119,23],[120,9],[121,14],[122,16],[123,9],[124,7],[125,16],[126,9],[127,7],[128,-23],[129,-14],[130,-9],[131,-16],[132,-7],[133,-9],[134,-16],[135,-7],[136,-9],[140,18],[141,9],[142,9],[143,18],[144,9],[145,9],[146,-2],[148,126],[149,170],[151,-2],[152,170],[153,126],[212,110],[213,82],[214,82],[215,110]]],[[[17,2],[18,-1],[19,-2],[76,2],[77,2],[78,2],[79,-2],[80,-2],[81,-2],[119,1],[121,1],[147,4],[148,4]],[[38,2],[39,-2],[40,-1],[53,2],[63,2],[72,2],[80,-2],[87,-2],[93,-2],[140,1],[141,1],[151,4],[152,4]],[[8,2],[9,-1],[10,-2],[17,2],[18,-1],[19,-2],[49,-2],[50,-2],[51,-2],[52,2],[53,2],[54,2],[76,2],[77,2],[78,2],[79,-2],[80,-2],[81,-2],[110,-1],[112,-1],[119,1],[121,1],[146,4],[147,4],[154,4]],[[26,2],[27,-2],[28,-1],[49,-2],[59,-2],[68,-2],[76,2],[83,2],[89,2],[128,-1],[129,-1],[150,4],[153,4]],[[11,-1],[14,-1],[29,-1],[32,-1],[44,-3],[45,-3],[50,1],[51,1],[55,-4],[59,1],[60,2],[61,2],[68,1],[69,2],[70,2],[95,-3],[96,-3],[100,-4],[148,4],[149,-1],[152,4],[153,-1],[213,4],[215,4]],[[1,-3],[4,-3],[19,3],[22,3],[25,3],[27,2],[28,-1],[44,-42],[45,-42],[55,-42],[74,-12],[75,-12],[82,-12],[95,-30],[96,-30],[100,-30],[107,-12],[108,-12],[109,-12],[110,-3],[111,-3],[113,-3],[114,-3],[116,-3],[117,-3],[128,-2],[129,-1],[130,-1],[131,-6],[132,-3],[133,-3],[134,-6],[135,-3],[136,-3],[137,3],[138,3],[140,3],[141,3],[143,3],[144,3],[148,36],[149,12],[150,-3],[151,3],[152,27],[153,15],[212,12],[213,18],[214,12],[215,14]],[[8,2],[9,-1],[10,-2],[49,-2],[50,-2],[51,-2],[52,2],[53,2],[54,2],[110,-1],[112,-1],[146,4],[149,4]],[[2,-3],[7,-3],[10,3],[13,3],[16,3],[39,2],[40,-1],[44,-12],[45,-12],[55,-12],[74,-42],[75,-42],[82,-42],[95,-12],[96,-12],[100,-12],[107,-30],[108,-30],[109,-30],[119,3],[120,3],[122,3],[123,3],[125,3],[126,3],[128,-3],[129,-3],[131,-3],[132,-3],[134,-3],[135,-3],[137,6],[138,3],[139,3],[140,2],[141,1],[142,1],[143,6],[144,3],[145,3],[148,12],[149,36],[150,3],[151,-3],[152,15],[153,27],[212,18],[213,12],[214,14],[215,12]]],[[[20,2],[21,-1],[22,-2],[83,2],[84,2],[85,2],[86,-2],[87,-2],[88,-2],[122,1],[124,1],[147,4],[148,4]],[[35,2],[36,-2],[37,-1],[52,2],[62,2],[71,2],[79,-2],[86,-2],[92,-2],[137,1],[138,1],[151,4],[152,4]],[[26,2],[27,-2],[28,-1],[35,2],[36,-2],[37,-1],[49,-2],[52,2],[59,-2],[62,2],[68,-2],[71,2],[76,2],[79,-2],[83,2],[86,-2],[89,2],[92,-2],[128,-1],[129,-1],[137,1],[138,1],[150,4],[151,4],[209,4]],[[26,2],[27,-2],[28,-1],[49,-2],[59,-2],[68,-2],[76,2],[83,2],[89,2],[128,-1],[129,-1],[150,4],[153,4]],[[0,-1],[3,-1],[44,-4],[45,-4],[55,-4],[74,-4],[75,-4],[82,-4],[95,-8],[96,-8],[100,-8],[107,-8],[108,-8],[109,-8],[110,-1],[112,-1],[113,-1],[115,-1],[116,-1],[118,-1],[119,1],[121,1],[122,1],[124,1],[125,1],[127,1],[130,-1],[133,-1],[136,-1],[139,1],[142,1],[145,1],[148,4],[149,4],[152,8],[153,8],[212,4],[213,4],[214,4],[215,4]],[[8,2],[9,-1],[10,-2],[49,-2],[50,-2],[51,-2],[52,2],[53,2],[54,2],[110,-1],[112,-1],[146,4],[149,4]]],[[[20,2],[21,-1],[22,-2],[84,2],[85,2],[86,-2],[87,-2],[88,-2],[122,1],[124,1],[147,4],[148,4]],[[38,2],[39,-2],[40,-1],[63,2],[72,2],[80,-2],[87,-2],[93,-2],[140,1],[141,1],[151,4],[152,4]],[[26,2],[27,-2],[28,-1],[49,-2],[59,-2],[68,-2],[76,2],[89,2],[128,-1],[129,-1],[150,4],[153,4]],[[0,-1],[3,-1],[44,-4],[45,-4],[55,-4],[74,-4],[75,-4],[82,-4],[95,-8],[96,-8],[100,-8],[107,-8],[108,-8],[109,-8],[110,-1],[112,-1],[113,-1],[115,-1],[116,-1],[118,-1],[119,1],[121,1],[122,1],[124,1],[125,1],[127,1],[130,-1],[133,-1],[136,-1],[139,1],[142,1],[145,1],[148,4],[149,4],[152,8],[153,8],[216,4],[217,4],[218,4],[219,4]],[[8,2],[9,-1],[10,-2],[49,-2],[50,-2],[51,-2],[52,2],[54,2],[110,-1],[112,-1],[146,4],[149,4]],[[4,-1],[7,-1],[44,-8],[45,-8],[55,-8],[74,-8],[75,-8],[82,-8],[95,-4],[96,-4],[100,-4],[107,-4],[108,-4],[109,-4],[111,-1],[114,-1],[117,-1],[120,1],[123,1],[126,1],[128,-1],[129,-1],[131,-1],[132,-1],[134,-1],[135,-1],[137,1],[138,1],[140,1],[141,1],[143,1],[144,1],[148,8],[149,8],[152,4],[153,4],[216,4],[217,4],[218,4],[219,4]]]]
def profile(E,dual):
 F,R,args,M,b,H,w=exact(E,4,0,None)
 ids=list(range(10,18))+list(range(49,len(M)));aa=[M[k]for k in ids];bb=[b[k]for k in ids]
 assert all((k<18)==(v[0]=='x')for k,v in enumerate(args))
 assert H[-18:]==[[int(i==k) for i in range(len(args))]for k in range(18)]
 extra=[];homo=[]
 for ty,wing in enumerate(('z','y')):
  for cls in range(4):
   row=[]
   for g,ce,u,v in args:
    flag=0
    if g==wing:
     _,i,k,l,a=R[ce-len(F)]
     flag=(i==k and a==2 and cls==(0 if i>0 else 1))or(i!=k and a==3 and cls==(2 if l>0 else 3))
    row.append(int(flag))
   extra.append(row)
  for s in [-1,1]:
   homo.append([int(g=='f' and sum((1 if h%6<3 else -1)==s for h in (u,v)[ty])==2 and F[ce][(2,1)[ty]]==s) for g,ce,u,v in args])
 eql=aa+extra;rows=eql+H[2:-18]+homo+H[-18:];nr=len(eql)
 for price in dual:
  assert all(0<=i<len(rows)and (i<nr or q>=0)for i,q in price)
  assert all(sum(q*rows[i][v]for i,q in price)>=0 for v in range(len(args)))
 profiles=[t for t in I.product(range(3),repeat=4)if sum(t)==2];surv=[]
 for t,u in I.product(profiles,repeat=2):
  h=[2-t[0],2-t[1],2-u[0],2-u[1]]
  rhs=bb+list(t+u)+w[2:-18]+[k*(k-1)//2 for k in h]+w[-18:]
  if all(sum(rhs[i]*q for i,q in price)>=0 for price in dual):surv.append((t,u))
 return set(surv)
if __name__=='__main__':
 A=(0,0,1,1); B=(0,1,0,1); C=(1,0,1,0)
 sums=0
 for i,((h,k),need)in enumerate(zip(((3,3),(3,4),(4,3),(4,4)),[set(),{(B,A),(C,A)},{(A,B),(A,C)},{(A,A),(B,A),(C,A),(A,B),(A,C)}])):
  remaining=profile(((0,0),(h,k)),DUAL[i]);assert remaining==need
  sums+=100-len(remaining);print((h,k),'prices',len(DUAL[i]),'remaining',len(remaining))
 assert sums==391;print('PASS: 391/400 excluded')
