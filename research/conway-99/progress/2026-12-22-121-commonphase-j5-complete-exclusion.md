# The one-gate argument excludes the last same-phase j=5 pair

In any SRG(99,14,1,2), consider two unit charge-one norm-21 markings on respective primary edges pq,pr of a host triangle. Assume the common p-wing phases agree after orientation and the two signed dark six-cycles C,D are disjoint. All ranks are covered and no shell is assumed absent. The prior opposite-cross theorem and its convention (commit 1c6b785e2adc7705a203a5c1ca6d333b3d45e98a) give t=0 and exactly 6−j like-sign dark cross edges. Thus for j=5 there is only one edge. By simultaneous reflection and independent relabelings of the antipodal pairs on each C6 it can be C0—D0, both positive.

The physical signs on wings X_i,Y_i,Z_k are respectively i,−i,−k. Each Y_i belongs to a unique cross matching edge with Z_k; the four classes ++,+−,−+,−− have cardinalities 6−j,j,j,6−j. At Z_k (the passive wing for C), the signed sum of its C-dark neighbors is (i−k)/2. At Y_i (the passive wing for D), the signed D-dark sum is (k−i)/2. In particular the formulas so far apply even to passive witnesses with three dark contacts.

**Gate lemma for every j.** Let f be an ordinary C witness of sign s, i.e. a far nondark site with two C darks of like sign s. In the orientation where those two darks are positive, f is neutral and every neighbor of f outside the negative shore has zero positive neighbors. This is the rank-free two-walk equality for a true121 (2026-12-20-cost21-six-exceptional-dark-witnesses.md); every passive-wing site is neutral in both orientations. Therefore a Z_k parent of f cannot see any C dark of sign s. If that parent has physical sign s, then k=−s. At a mismatched gate, i=s would make its signed C sum equal s, so the Z_k site would necessarily see a C dark of sign s. This is impossible. Thus each physical-sign-s Z parent must lie on a matched gate i=k=−s, and in fact must see no C dark at all (its signed sum is zero). There are only 6−j such sites. Swapping the marks yields the same statement for ordinary D witnesses and Y parents. No inference is made about an ordinary W adjacent to a general other neutral with zero positive contacts.

In particular at j=5 only **one** such passive site exists even before asking if it has any dark contacts. The two parents of any far site in a particular wing are distinct physical vertices. With r the half-sum of passive Z parent signs, an ordinary C witness of sign s therefore cannot have r=s: it would require two distinct parents through this unique gate. Symmetrically a far ordinary D witness cannot have passive Y half-sum y=s.

Rerun the existing j4/t1 physical column generator (published e567dc2afbc586dec35ae19f14e170cb70bbad85) at j=5,t=0 with this sole new filter. It is applied only to far nondarks with two like dark neighbors of one mark, never to a passive-wing or other ordinary site, including mixed-polarity pairs. The remaining 840 ordinary and wing station columns still cover every potential realization by the gate lemma. The companion conway99-121-j5-one-gate-verify.py, standard-library integers only, recomputes the unique signed cross core and all those columns. A combination of 40 exact row weights is nonnegative on every column and gives −12 on their required total; it uses only the 8 YZ sign inventories, individual wing-parent counts, actual core residual codegrees and the three individual far-coordinate projection identities. No floating-point decision, integer-program solver, global shell counts, full wing flows, or heuristic symmetry of a putative graph is required. This excludes all of j=5. Together with the j=0,6 and no-opposite results, only j=1,2,3,4 remain in the common-phase, disjoint-dark subproblem, with exactly 6−j like-sign cross edges. This is not the exclusion of the second marking, the last seven-type support, or Conway's graph.


Independent standard-library replay: 840 actual necessary columns, fixed 40-weight integer price has negative RHS −12; all column inequalities pass. In combination with the earlier opposite-sign exclusion this closes j=5 completely. Other j values and phases are not excluded by this result.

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
  # An ordinary W of sign s cannot use two passive-wing parents of physical sign s at j=5.
  if typ=='f' and j==5:
   for lbl,ax in ((u,2),(v,1)):
    if len(lbl)==2 and (lbl[0]%6<3)==(lbl[1]%6<3) and F[cell][ax]==(1 if lbl[0]%6<3 else -1):return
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

DUAL="{\"((0, 0),)\":[[10,-1],[11,-8],[13,-1],[15,-4],[60,4],[63,4],[66,4],[68,8],[71,8],[74,8],[85,-4],[86,-4],[96,-4],[115,-4],[116,-4],[123,-4],[136,-8],[137,-8],[141,-8],[148,-8],[149,-8],[150,-8],[151,-1],[153,-1],[154,-1],[156,-1],[157,-1],[159,-1],[160,1],[162,1],[163,1],[165,1],[166,1],[168,1],[171,-1],[174,-1],[177,-1],[180,1],[183,1],[186,1]]}"
if __name__=='__main__':
 cores5=cores(5,0);assert cores5==[((0,0),)]
 result=exact(cores5[0],5,0,json.loads(DUAL));print('j5 single same edge:',result)
 assert result==('dual',840,-12)

```
