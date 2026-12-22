# The same-phase j=0 branch is impossible

Assume an actual same-phase disjoint-dark 121 pair on two primary edges of a triangle. Use the signed-wing, far half-sums x,y,r and far adjacency F as in the j=4 projection note. Suppose j=0 and the six cross edges match every C dark to one D dark of the same sign. We prove the following physical six-station and integer-field constraints, without rank or absence hypotheses. We first exclude the matching stratum by hand and then close all nonmatching j=0 cores by exact integer certificates.

The sitewise signs on C,D, extended by zero on the other far sites, are c,d. The six ordinary same-sign pair witnesses for each cycle are W_C,W_D, with signed indicators w_C,w_D using the sign of the dark pair. Indeed at j=0 every passive station has mixed active parents; exactly six passive stations see two opposite darks, and none are exceptional. Among the 54 far sites outside one cycle, exactly twelve see two of its darks: the six dark vertices already use six of the 24 available pair-codegrees and the six passive vertices another six. The 36 far nondark incidences with this cycle then leave exactly twelve single-contact stations. Six of the latter are the other dark cycle. Since here t=j=0, the two opposite-sign budgets U_+−,U_−+ vanish. A far ordinary W for either cycle cannot touch the other cycle: the only permitted sign is its own, and every such other dark already touches a positive dark of the corresponding orientation, forbidden by the ordinary-W equality. It follows that all residual joint contacts are single–single and of the same sign. U_++=U_−−=3. Thus there are precisely six such sites S (three per sign), using *all* remaining single-contact seats of each cycle. Write s for their signed indicator on far sites.

The three coordinates at each C dark are (−c,−c,0), at D dark (−d,0,−d), at C ordinary W (−w_C,−w_C,w_C), at D ordinary W (−w_D,w_D,−w_D). A joint single of sign s has x+y=x+r=−s, so either x=−s,y=r=0, or x=0,y=r=−s. Each of the 30 other far sites has y=r=−x by its signed eigenrows. Each physical wing has exactly 30 nonzero pair half-sums (15 + and 15 −): if h joints have nonzero x and n of the other 30 sites have nonzero x, the totals for X,Y are 24+n+h=30 and 18+n+6−h=30. Hence h=0 and n=6. Every joint has coordinates (0,−s,−s).

On a C dark, Fx=y+r and Fy=x−r (j=0). Five of its eight far neighbors are already identified: two opposite C darks, the unique same-sign D dark, and exactly two ordinary W_C of its sign through the two other same-sign partners. The remaining three neighbors after the five identified ones have x sum zero: Fx gives the complete target −c and the five already contribute −c. A joint neighbor there has y=−s while every nonjoint neighbor in those three has y=−x (there are no W_D touching C); their y sum from Fy is −c. Thus each C dark is adjacent to **exactly one** same-sign joint, and analogously for D. The six joint sites realize a sign-preserving perfect matching of C with D, not necessarily the literal dark-edge matching.

Two full integer eigenfields follow. Write u=c−d, W=w_C−w_D, h=c+d, k=w_C+w_D+s on the far sites, and B for the wing×far incidence matrix. Direct dark-neighbor sums give Fu=−3u+2W and Fh=−h+2k. (For example Fc=−2c+d+2w_C+s.) Using F²=12I−F+2J−BᵀB, Bu on X,Y_i,Z_k equals respectively 0,i,−k; Bh equals −2i,i,k respectively. Thus BᵀBu=−2y+2r=2u+4W, BᵀBh=−4x−2y−2r=6h+4k, by the coordinate list above. Consequently FW=2u and Fk=3h−2k, and the following two vectors, supported only on the far sites, are true −4 eigenfields of the full graph:
  2u−W (norm²60),       h−k (signed-unit norm²30).
Indeed the displayed F identities give eigenvalue −4 in the far block; A+4I is positive semidefinite for an SRG(99,14,1,2), so extending each by zero on triangle and wings also gives a full −4 eigenvector (the Rayleigh quadratic is zero). Equivalently B(2u−W)=B(h−k)=0.

At X the two sign-equal C,D contacts give Bu=0 and Bh=±2. Thus the signed counts of w_C and w_D around X agree, and the signed S-neighbor count is even. Every S has one + and one − X parent since x=0. The six S sites give six distinct nonmate X-parent pairs in a bipartite simple graph, all of even degree. With only six edges its only possible nonempty cycle decomposition is a single 6-cycle. This C6 is on the X parents with S as its edges; it is **not** an assertion that the S sites induce a six-cycle in the host. At every Y and Z, Bu and Bh are odd, so eliminating either w count from the two wing equalities shows the S-neighbor count is odd. There are just twelve S incidences in each wing, so every Y,Z site sees exactly one S. 
Now let Y_i be any Y site (its physical parent sign is −i). The unique S adjacent to it has sign i, since the S coordinate y is −s and both Y parents there carry sign −s. Therefore (Bs)(Y_i)=i. The two full wing equations yield
  (Bw_C−Bw_D)(Y_i)=2i,   (Bw_C+Bw_D)(Y_i)=Bh(Y_i)−Bs(Y_i)=i−i=0,
so (Bw_D)(Y_i)=−i. In particular EVERY Y site touches an ordinary witness of D. But Y is the passive wing for D, and exactly six of its sites touch an opposite-sign D pair (twelve incidences, with 0 or 2 per site at j=0). Pick any of those six Y sites. It is neutral in both the second 121 field and its reflection. Its two D contacts include a positive isolate in either orientation. For an adjacent ordinary W_D, choose its orientation so the two like darks at W_D are positive. The codegree equality for a neutral point with two positive neighbors forbids any neighbor outside its negative shore from seeing a positive. The chosen Y is neutral and sees a positive. Contradiction. This uses the rank-free public “Six neutral witnesses for the dark cycle of a cost-21 marking” (2026-12-20-cost21-six-exceptional-dark-witnesses.md), not any missing mark. All three signed-isomorphism matching types are excluded together.

For the nonmatching cases, conway99-121-commonphase-j0-verify.py is pure standard-library integer arithmetic on the same physical rows as the published j4/t1 projection theorem. With (j,t)=(0,0) the four sign blocks reduce to two 3×3 like-sign blocks with six edges in total and zero opposite ones. By simultaneous reflection the larger block comes first, each has at most four edges by U≥0, and each dark sees at most two opposite-cycle darks. The independent permutations of the three antipodal dark pairs on each side preserve the original two signed C6s. Exhausting all combinations gives 279 representatives, not counting reflection twice when the block sizes differ. Of these 226 immediately exceed a host codegree, 50 yield strictly negative integral available totals on nonnegative column prices, and the other 3 are the perfect matchings above. The 50 sparse certificates use no shell totals or numerical LP decision, only the same physical eight wing sign inventories, parent quotas, codegrees and per-dark three projection identities as the existing j4/t1 proof. Thus j=0 is fully impossible for a same-phase disjoint-dark pair on two edges of the same host triangle. Together with the preceding opposite-sign theorem this leaves j=1..5 with exactly 6−j cross edges, all same-sign; no assertion about the other phases or the entire graph.

Independent standard-library replay reproduced all 279 signed core representatives: 226 violate codegree, 50 satisfy the provided exact negative-price certificates on 366–480 columns, and the three perfect matchings fall under the stated hand proof. The two full eigenfields and final passive-wing contradiction were independently checked. No other j-value is excluded by this note.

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
  if arg[0]=='x':
   a=[0]*n;a[i]=1;H.append(a);w.append(1)
 rows=M+H;rhs=b+w
 co=dual[str(E)]
 assert all(10<=i<18 or 49<=i<len(M) or i>=len(M)+2 for i,q in co)
 assert all(q>=0 for i,q in co if i>=len(M))
 assert all(sum(q*rows[i][k] for i,q in co)>=0 for k in range(n))
 out=sum(q*rhs[i] for i,q in co);assert out<0
 return ('dual',n,out)
pairs=tuple(I.product(range(3),repeat=2));P=list(I.permutations(range(3)));group=[tuple(6*(p[i%3]+3*(i>=3))+q[k%3]+3*(k>=3) for i,k in I.product(range(6),repeat=2)) for p,q in I.product(P,repeat=2)]
def cores(j,t):
 tot=6-j+t
 out=set();seen=set();ss=lambda a,b,rs: [(x+3*a,y+3*b) for x,y in rs]
 for aa in range(tot+1):
  bb=tot-aa
  if not(aa>=bb and max(aa,bb)<=(12-t)//3):continue
  for pm in range(t+1):
   mp=t-pm
   if max(pm,mp)>(j-t)//3:continue
   if aa==bb and pm<mp:continue
   for a in I.combinations(pairs,aa):
    for b in I.combinations(pairs,bb):
     for c in I.combinations(pairs,pm):
      for d in I.combinations(pairs,mp):
       E=ss(0,0,a)+ss(1,1,b)+ss(0,1,c)+ss(1,0,d)
       A=set(6*i+k for i,k in E)
       key=tuple(sorted(A))
       if key in seen:continue
       for g in group:seen.add(tuple(sorted(g[a] for a in A)))
       good=True
       for orient in [E,[(k,i)for i,k in E]]:
        for i in range(6):
         D=[k for h,k in orient if h==i]
         if len(D)>2 or 2*sum((i<3)==(k<3) for k in D)<len(D):good=False
       if good:out.add(key)
 return sorted(tuple(divmod(a,6) for a in key)for key in out)

DUAL = "{\"((0, 0), (0, 1), (1, 0), (1, 2), (3, 3), (3, 5))\":[[12,4],[50,-2],[60,-4],[79,-2],[80,-2],[81,1],[93,4],[94,2],[113,2],[121,2],[128,2],[134,2],[151,-2],[153,-2],[181,-1],[182,-1]],\"((0, 0), (0, 1), (1, 0), (1, 2), (3, 3), (4, 3))\":[[64,-2],[65,1],[66,-2],[69,-2],[77,-4],[117,4],[124,4],[131,2],[132,2],[133,2],[134,2],[135,2],[166,-1],[168,-1],[169,-2],[170,-2]],\"((0, 0), (0, 1), (1, 0), (1, 2), (3, 3), (4, 4))\":[[13,-1],[17,-1],[51,-2],[54,-2],[56,4],[68,-2],[71,-2],[74,-2],[93,2],[105,2],[117,2],[118,2],[125,2],[126,2],[131,2],[132,2],[151,-1],[153,-1],[154,-1],[156,-1],[157,1],[159,1],[169,-1],[170,-1],[172,-1],[173,-1],[175,-1],[176,-1]],\"((0, 0), (0, 1), (1, 0), (1, 2), (3, 5), (4, 4))\":[[13,-1],[17,-1],[51,-2],[54,-2],[56,4],[68,-1],[71,-1],[74,-1],[77,-1],[80,-1],[83,-1],[93,2],[103,2],[118,2],[119,2],[125,2],[126,2],[131,2],[132,2],[151,-1],[153,-1],[154,-1],[156,-1],[157,1],[159,1],[169,-1],[170,-1],[172,-1],[173,-1],[175,-1],[176,-1]],\"((0, 0), (0, 1), (1, 0), (1, 2), (3, 5), (5, 3))\":[[64,-2],[65,1],[66,-2],[133,2],[134,2],[135,2],[166,-1],[168,-1]],\"((0, 0), (0, 1), (1, 0), (2, 1), (3, 3), (3, 4))\":[[50,-2],[60,-4],[82,-2],[83,-2],[84,1],[93,4],[94,4],[105,2],[114,2],[122,2],[129,2],[135,2],[151,-2],[153,-2],[184,-1],[185,-1]],\"((0, 0), (0, 1), (1, 0), (2, 1), (3, 3), (4, 4))\":[[13,-1],[51,-2],[54,-2],[57,-2],[68,-2],[69,-1],[71,-2],[72,-1],[75,3],[93,2],[103,2],[104,2],[105,2],[113,2],[114,2],[117,2],[131,2],[151,-1],[153,-1],[154,-1],[156,-1],[157,-1],[159,-1],[169,-1],[170,-1],[172,-1],[173,-1],[175,1],[176,1]],\"((0, 0), (0, 1), (1, 0), (2, 1), (3, 3), (5, 3))\":[[15,4],[61,-2],[62,1],[63,-2],[69,-2],[77,-4],[117,4],[124,2],[126,2],[127,2],[128,2],[129,2],[163,-1],[165,-1],[169,-2],[170,-2]],\"((0, 0), (0, 1), (1, 0), (2, 1), (3, 5), (4, 4))\":[[82,-2],[83,-2],[84,1],[122,2],[129,2],[135,2],[184,-1],[185,-1]],\"((0, 0), (0, 1), (1, 0), (2, 1), (4, 4), (5, 3))\":[[13,-1],[51,-2],[54,-2],[57,-2],[68,-2],[69,-1],[71,-2],[72,-1],[75,3],[103,2],[104,2],[105,2],[112,2],[113,2],[114,2],[117,2],[118,2],[151,-1],[153,-1],[154,-1],[156,-1],[157,-1],[159,-1],[169,-1],[170,-1],[172,-1],[173,-1],[175,1],[176,1]],\"((0, 0), (0, 1), (1, 0), (2, 2), (3, 3), (3, 5))\":[[12,4],[50,-2],[60,-4],[79,-2],[80,-2],[81,1],[93,4],[94,2],[104,2],[113,2],[121,2],[128,2],[134,2],[151,-2],[153,-2],[181,-1],[182,-1]],\"((0, 0), (0, 1), (1, 0), (2, 2), (3, 3), (4, 4))\":[[50,-1],[51,-2],[54,-2],[57,-2],[68,-2],[69,-1],[71,-2],[74,-2],[93,2],[103,2],[104,2],[105,2],[114,2],[117,2],[118,2],[125,2],[131,2],[132,2],[151,-1],[153,-1],[169,-1],[170,-1]],\"((0, 0), (0, 1), (1, 0), (2, 2), (3, 3), (5, 3))\":[[15,4],[61,-2],[62,1],[63,-2],[69,-2],[77,-4],[117,4],[124,2],[125,2],[126,2],[127,2],[128,2],[129,2],[163,-1],[165,-1],[169,-2],[170,-2]],\"((0, 0), (0, 1), (1, 0), (2, 2), (3, 4), (4, 3))\":[[15,4],[61,-2],[62,1],[63,-2],[69,-2],[124,2],[127,2],[128,2],[129,2],[163,-1],[165,-1],[169,-2],[170,-2]],\"((0, 0), (0, 1), (1, 0), (2, 2), (3, 4), (5, 3))\":[[12,4],[50,-2],[79,-2],[80,-2],[81,1],[94,2],[121,2],[128,2],[134,2],[151,-2],[153,-2],[181,-1],[182,-1]],\"((0, 0), (0, 1), (1, 0), (2, 2), (3, 5), (4, 3))\":[[15,4],[61,-2],[62,1],[63,-2],[69,-2],[124,2],[127,2],[128,2],[129,2],[163,-1],[165,-1],[169,-2],[170,-2]],\"((0, 0), (0, 1), (1, 0), (2, 2), (3, 5), (4, 4))\":[[12,4],[17,-4],[50,-6],[51,-12],[54,-8],[55,-2],[56,5],[57,-10],[61,-2],[62,1],[63,-2],[64,-2],[65,1],[66,-2],[68,-12],[71,-8],[72,4],[74,-8],[76,-2],[77,-2],[78,1],[93,10],[103,6],[104,8],[109,2],[110,2],[111,2],[112,8],[114,10],[118,8],[119,8],[120,2],[125,6],[127,4],[128,2],[129,2],[131,6],[132,6],[133,4],[134,2],[135,2],[151,-6],[153,-6],[157,5],[159,5],[163,-1],[165,-1],[166,-1],[168,-1],[169,-4],[170,-4],[172,-4],[173,-4],[175,-4],[176,-4],[178,-1],[179,-1],[191,4],[197,4],[212,4],[219,4]],\"((0, 0), (0, 1), (1, 0), (2, 2), (3, 5), (5, 3))\":[[50,-1],[51,-2],[54,-2],[57,-2],[68,-2],[69,-1],[71,-2],[74,-2],[94,2],[103,2],[104,2],[112,2],[113,2],[114,2],[118,2],[119,2],[124,2],[125,2],[126,2],[132,2],[151,-1],[153,-1],[169,-1],[170,-1]],\"((0, 0), (0, 1), (1, 0), (2, 2), (4, 4), (5, 3))\":[[13,-4],[15,4],[51,-12],[53,4],[54,-8],[57,-8],[58,-2],[59,1],[60,-2],[68,-12],[69,-6],[71,-8],[73,-2],[74,-10],[75,5],[79,-2],[80,-2],[81,1],[82,-2],[83,-2],[84,1],[92,2],[102,2],[103,8],[104,6],[105,6],[111,2],[112,8],[114,6],[117,10],[118,6],[119,8],[120,2],[121,4],[122,4],[125,8],[128,2],[129,2],[132,10],[134,2],[135,2],[151,-4],[153,-4],[154,-4],[156,-4],[157,-4],[159,-4],[160,-1],[162,-1],[169,-6],[170,-6],[175,5],[176,5],[181,-1],[182,-1],[184,-1],[185,-1],[189,4],[197,4],[201,4],[204,4]],\"((0, 0), (0, 1), (1, 0), (3, 3), (3, 4), (4, 3))\":[[12,2],[15,2],[50,-1],[59,-1],[60,-2],[63,-2],[66,-2],[69,-1],[77,-2],[78,-1],[80,-2],[83,-2],[94,2],[103,2],[105,2],[113,2],[114,2],[118,2],[124,2],[126,2],[131,2],[132,2],[151,-1],[153,-1],[160,1],[162,1],[169,-1],[170,-1],[178,1],[179,1]],\"((0, 0), (0, 1), (1, 0), (3, 3), (3, 4), (4, 4))\":[[50,-1],[59,-1],[60,-2],[93,2],[118,2],[151,-1],[153,-1],[160,1],[162,1],[206,2]],\"((0, 0), (0, 1), (1, 0), (3, 3), (3, 4), (5, 3))\":[[77,-2],[78,-1],[112,2],[178,1],[179,1],[210,2]],\"((0, 0), (0, 1), (1, 0), (3, 3), (3, 5), (4, 3))\":[[59,-1],[60,-2],[119,2],[160,1],[162,1],[207,2]],\"((0, 0), (0, 1), (1, 0), (3, 3), (3, 5), (4, 4))\":[[50,-1],[51,-2],[93,2],[151,-1],[153,-1],[191,2]],\"((0, 0), (0, 1), (1, 0), (3, 3), (3, 5), (5, 3))\":[[68,-2],[69,-1],[124,2],[169,-1],[170,-1],[198,2]],\"((0, 0), (0, 1), (1, 0), (3, 3), (4, 3), (4, 4))\":[[69,-1],[77,-2],[78,-1],[103,2],[117,2],[169,-1],[170,-1],[178,1],[179,1],[212,2]],\"((0, 0), (0, 1), (1, 0), (3, 3), (4, 4), (5, 3))\":[[68,-2],[69,-1],[117,2],[169,-1],[170,-1],[197,2]],\"((0, 0), (0, 1), (1, 0), (3, 4), (4, 3), (4, 4))\":[[10,-1],[11,1],[12,1],[13,-1],[51,-2],[56,1],[63,-2],[65,1],[68,-2],[75,1],[80,-2],[84,1],[103,2],[111,2],[118,2],[135,2],[151,-1],[153,-1],[154,-1],[156,-1],[160,1],[162,1],[163,1],[165,1],[175,1],[176,1],[184,-1],[185,-1],[190,2],[199,2],[212,2],[217,2]],\"((0, 0), (0, 1), (1, 0), (3, 4), (4, 4), (5, 3))\":[[64,-2],[65,1],[66,-2],[80,-2],[81,-1],[132,2],[133,2],[135,2],[166,-1],[168,-1],[181,1],[182,1],[220,2],[238,2]],\"((0, 0), (0, 1), (1, 0), (3, 5), (4, 3), (4, 4))\":[[62,-1],[63,-2],[82,-2],[83,-2],[84,1],[114,2],[122,2],[135,2],[163,1],[165,1],[184,-1],[185,-1],[191,2],[236,2]],\"((0, 0), (0, 1), (1, 0), (3, 5), (4, 4), (5, 3))\":[[51,-12],[52,-2],[53,1],[54,-6],[55,-2],[56,1],[57,-6],[58,2],[59,-1],[60,-2],[61,-2],[62,1],[63,-6],[65,2],[66,-6],[68,-12],[70,-2],[71,-6],[72,1],[73,-2],[74,-6],[75,1],[76,2],[77,-2],[78,-1],[79,-2],[80,-6],[81,1],[83,-6],[84,2],[91,2],[92,2],[100,2],[101,4],[102,4],[103,12],[104,8],[109,2],[110,4],[111,4],[112,4],[113,8],[114,10],[116,-8],[118,12],[119,4],[120,-4],[122,-2],[123,-8],[125,8],[126,8],[128,4],[129,2],[132,10],[133,-2],[134,2],[149,-8],[150,-8],[154,1],[156,1],[157,1],[159,1],[160,1],[162,1],[163,-1],[165,-1],[167,2],[168,-2],[172,1],[173,1],[175,1],[176,1],[178,1],[179,1],[181,-1],[182,-1],[185,-2],[186,2],[190,8],[197,8],[203,8],[204,8]],\"((0, 0), (0, 1), (1, 2), (2, 2), (3, 5), (4, 3))\":[[50,-1],[51,-2],[74,-2],[75,-1],[94,2],[132,2],[151,-1],[153,-1],[175,-1],[176,-1],[189,2],[218,2]],\"((0, 0), (0, 1), (1, 2), (2, 2), (4, 3), (5, 4))\":[[74,-1],[224,1]],\"((0, 0), (0, 1), (1, 2), (3, 3), (3, 5), (4, 3))\":[[59,-1],[60,-2],[117,2],[160,1],[162,1],[207,2]],\"((0, 0), (0, 1), (1, 2), (3, 3), (3, 5), (4, 4))\":[[50,-1],[51,-2],[59,-1],[93,2],[117,2],[151,-1],[153,-1],[160,1],[162,1],[191,2]],\"((0, 0), (0, 1), (1, 2), (3, 3), (3, 5), (5, 4))\":[[11,4],[50,-2],[51,-4],[52,-2],[53,1],[54,-2],[56,4],[59,-2],[62,4],[64,-2],[65,1],[66,-2],[68,-4],[71,-4],[74,-4],[93,4],[100,2],[101,2],[102,2],[105,2],[117,4],[131,2],[133,2],[134,2],[135,2],[151,-2],[153,-2],[154,1],[156,1],[160,2],[162,2],[166,-1],[168,-1],[191,4]],\"((0, 0), (0, 1), (1, 2), (3, 3), (4, 3), (4, 4))\":[[50,-1],[51,-2],[73,-2],[74,-2],[75,1],[102,2],[111,2],[132,2],[151,-1],[153,-1],[175,1],[176,1],[189,2],[224,2]],\"((0, 0), (0, 1), (1, 2), (3, 3), (4, 3), (5, 4))\":[[50,-1],[51,-2],[73,-2],[74,-2],[75,1],[102,2],[111,2],[126,2],[151,-1],[153,-1],[175,1],[176,1],[189,2],[227,2]],\"((0, 0), (0, 1), (1, 2), (3, 5), (4, 3), (4, 4))\":[[15,8],[16,8],[55,-2],[56,3],[64,-2],[65,3],[86,-12],[89,4],[96,-12],[99,4],[106,4],[107,4],[109,2],[110,2],[111,2],[112,-2],[113,-2],[114,-2],[116,-12],[123,-12],[130,-2],[131,-2],[132,-2],[133,2],[134,2],[135,2],[157,-1],[158,-2],[159,3],[166,1],[167,2],[168,-3]],\"((0, 0), (0, 1), (1, 2), (3, 5), (4, 3), (5, 4))\":[[10,-1],[14,1],[16,1],[51,-2],[54,-2],[55,-2],[56,1],[65,2],[66,-2],[68,-1],[71,-1],[74,-1],[77,-1],[80,-1],[83,-1],[99,2],[103,2],[105,2],[109,2],[110,2],[111,2],[116,-8],[117,2],[118,2],[119,2],[123,-8],[124,2],[126,2],[131,4],[157,1],[159,1],[160,1],[162,1],[163,1],[165,1],[166,1],[167,2],[168,-1],[178,-1],[179,-1],[181,-1],[182,-1],[184,-1],[185,-1]],\"((0, 0), (1, 0), (2, 1), (3, 3), (3, 4), (4, 4))\":[[55,-2],[56,1],[57,-2],[68,-2],[69,-1],[110,2],[111,2],[114,2],[157,1],[159,1],[169,-1],[170,-1],[219,2],[228,2]],\"((0, 0), (1, 0), (2, 1), (3, 3), (3, 4), (4, 5))\":[[59,-1],[60,-2],[82,-2],[83,-2],[84,1],[105,2],[129,2],[135,2],[160,1],[162,1],[184,-1],[185,-1],[189,2],[236,2]],\"((0, 0), (1, 0), (2, 1), (3, 3), (3, 4), (5, 3))\":[[77,-2],[78,-1],[93,2],[178,1],[179,1],[207,2]],\"((0, 0), (1, 0), (2, 1), (3, 3), (4, 4), (5, 3))\":[[68,-2],[69,-1],[78,-1],[93,2],[117,2],[169,-1],[170,-1],[178,1],[179,1],[200,2]],\"((0, 0), (1, 0), (2, 1), (3, 3), (4, 5), (5, 3))\":[[16,4],[51,-4],[54,-4],[57,-4],[68,-4],[69,-2],[70,-2],[71,-2],[72,1],[75,4],[78,-2],[81,4],[82,-2],[83,-2],[84,1],[91,2],[93,4],[101,2],[105,2],[110,2],[117,4],[122,2],[129,2],[131,2],[135,2],[139,4],[169,-2],[170,-2],[172,1],[173,1],[178,2],[179,2],[184,-1],[185,-1]],\"((0, 0), (1, 0), (2, 1), (3, 4), (4, 4), (5, 3))\":[[11,8],[12,8],[73,-2],[75,3],[82,-2],[84,3],[92,2],[95,-2],[102,2],[105,-2],[111,2],[114,-2],[119,-2],[122,2],[126,-2],[129,2],[132,-2],[135,2],[137,-12],[140,4],[141,-12],[144,4],[145,4],[146,4],[149,-12],[150,-12],[175,-1],[176,3],[177,-2],[184,1],[185,-3],[186,2]],\"((0, 0), (1, 0), (2, 1), (3, 4), (4, 5), (5, 3))\":[[10,1],[11,1],[14,-1],[60,-2],[63,-2],[66,-2],[68,-2],[71,-2],[73,-2],[75,1],[83,-2],[84,2],[92,2],[93,2],[94,2],[102,2],[103,2],[105,4],[111,2],[112,2],[113,2],[118,2],[131,2],[144,2],[149,-8],[150,-8],[160,-1],[162,-1],[163,-1],[165,-1],[166,-1],[168,-1],[175,1],[176,1],[178,1],[179,1],[181,1],[182,1],[184,1],[185,-1],[186,2]],\"((0, 0), (1, 1), (2, 2), (3, 4), (3, 5), (4, 3))\":[[13,-1],[16,1],[17,1],[56,2],[57,-2],[60,-2],[63,-2],[64,-2],[65,1],[68,-2],[71,-2],[74,-2],[86,-8],[93,2],[94,2],[95,2],[96,-8],[103,2],[104,2],[107,3],[114,3],[124,2],[125,2],[133,2],[134,2],[135,2],[151,-1],[153,-1],[154,-1],[156,-1],[157,-1],[158,-2],[159,1],[166,-1],[168,-1],[169,1],[170,1],[172,1],[173,1],[175,1],[176,1]],\"((0, 0), (1, 1), (2, 2), (3, 4), (3, 5), (4, 5))\":[[49,2],[50,-1],[51,-2],[52,-2],[53,1],[54,-6],[56,2],[57,-6],[60,-12],[61,-2],[62,1],[63,-6],[64,-2],[65,1],[66,-6],[68,-6],[69,2],[70,-2],[71,-6],[72,1],[73,2],[74,-2],[75,-1],[76,-2],[77,-6],[78,1],[79,-2],[80,-6],[81,1],[83,-12],[86,-8],[90,-2],[92,-4],[93,4],[94,12],[96,-8],[100,2],[101,4],[103,8],[104,8],[110,2],[111,-2],[112,10],[120,2],[121,2],[125,8],[126,12],[127,4],[128,4],[129,2],[130,10],[131,8],[132,4],[133,4],[134,4],[135,2],[136,-8],[137,-8],[151,-1],[153,-1],[154,1],[156,1],[158,-2],[159,2],[163,-1],[165,-1],[166,-1],[168,-1],[170,2],[171,-2],[172,1],[173,1],[175,-1],[176,-1],[178,-1],[179,-1],[181,-1],[182,-1],[194,8],[206,8],[212,8],[217,8]],\"((0, 0), (1, 1), (2, 2), (3, 4), (4, 3), (5, 3))\":[[11,1],[13,1],[51,-2],[54,-2],[57,-2],[69,-1],[72,-1],[74,-2],[75,1],[77,-2],[80,-2],[82,-2],[84,1],[94,2],[104,2],[117,2],[118,2],[122,2],[124,2],[125,2],[129,2],[130,2],[132,3],[135,2],[137,-8],[141,-8],[146,3],[151,1],[153,1],[154,1],[156,1],[157,1],[159,1],[169,-1],[170,-1],[172,-1],[173,-1],[175,-1],[176,1],[177,-2],[184,-1],[185,-1]]}"
if __name__=='__main__':
 raw=cores(0,0);dual=json.loads(DUAL);hist=Counter()
 for E in raw:
  if len(set(i for i,k in E))==len(set(k for i,k in E))==6:
   hist['perfect matching (hand proof)']+=1;continue
  hist[exact(E,0,0,dual)]+=1
 print('j0 count',len(raw),hist)
 assert len(raw)==279 and hist['core']==226 and hist['perfect matching (hand proof)']==3 and len(dual)==50

```
