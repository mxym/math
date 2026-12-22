"""
# At j=4 both dark edge signs must occur

In a hypothetical SRG(99,14,1,2), retain two true 121 markings on two different primary edges of a host triangle, equal phases at the physical common wing X, and disjoint signed dark hexagons C,D. The general signed cross balance and preceding all-opposite exclusion (commit 1c6b785e) give exactly two like-sign edges between C,D at j=4. There are no rank or shell-absence hypotheses. The claim here is only that these edges cannot both carry the same sign.

**Two-gate price.** The ordinary-W gate lemma (715b7921) says that if a far ordinary witness W_C^s of sign s has a Z-wing parent of the same physical sign s, that parent must belong to a gate Y_i–Z_k with i=k=−s and has no C-dark neighbor. At j=4 exactly two such Z sites exist for a given s (possibly fewer than two have no C contacts). A W_C^s with passive half-sum r=s must use *both* sites, since it has two distinct Z parents. Those two Z sites already have their wing root r0 (host triangle vertex) in common, so there is at most one further common neighbor in the host. There is therefore at most ONE such W_C^s. Switching the signs, and exchanging C and D / Y and Z, gives the same cap for all four mark/sign choices. This is not applied to any passive-wing witness with three contacts.

If the two cross edges have one sign, simultaneous reflection makes both positive. A simultaneous permutation of each mark's three antipodal pairs preserves its signed dark C6. Between the two positive triples two distinct edges either meet in C, meet in D, or share neither endpoint. These are the three literal cores C0D0+C0D1, C0D0+C1D0, and C0D0+C1D1; there are no additional relative isomorphism types. Generate the standard physical projection cone at j=4,t=0 (published in e567dc2a); its individual columns have been independently described in the j5 one-gate proof. Add only the four at-most-one prices just proved. The companion conway99-121-j4-two-gate-unipolar.py enumerates all three cores and verifies exact integer prices over all their 836, 836, and 877 slots, respectively, with strictly negative totals −2,−2,−16. Numeric optimization does not occur in the replay. Thus every actual j=4 pair must have one positive and one negative cross edge. Up to independent permutations the remaining four labelled-representative cores are C0D0+C3D3, C0D0+C3D4, C0D0+C4D3 and C0D0+C4D4; here index 3 is the antipode of 0, and index 4 is adjacent to 0. The middle two interchange the two markings. Their further numerical screening is not part of the theorem or evidence of full nonexistence.
Independent verification: executed the complete script and obtained the stated strictly negative integer RHS values; no optimizer was used.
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
 # At j=4 two homogeneous ordinary witnesses of one polarity cannot both have two like-signed passive parents.
 for ty in (0,1):
  for s in (-1,1):
   H.append([int(g=='f' and sum((1 if hh%6<3 else -1)==s for hh in (u,v)[ty])==2 and F[ce][(2,1)[ty]]==s) for g,ce,u,v in args]);w.append(1)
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

DUAL="{\"((0, 0), (0, 1))\":[[50,-1],[85,-2],[86,-2],[93,2],[94,2],[151,-1],[153,-1],[250,2]],\"((0, 0), (1, 0))\":[[69,-1],[117,2],[124,2],[136,-2],[137,-2],[169,-1],[170,-1],[252,2]],\"((0, 0), (1, 1))\":[[10,2],[11,-2],[12,-4],[14,1],[15,-2],[16,-1],[49,2],[50,-1],[52,2],[53,-1],[60,6],[63,6],[66,6],[67,4],[69,-2],[70,4],[72,-2],[74,2],[76,-6],[77,6],[79,-6],[80,6],[82,-6],[83,6],[85,-4],[86,-12],[90,-6],[91,-6],[92,-2],[96,-12],[100,-6],[101,-6],[102,-2],[109,-4],[110,-4],[112,-2],[113,-2],[114,-2],[119,-4],[120,6],[121,6],[122,6],[126,-4],[127,6],[128,6],[129,6],[132,-4],[133,6],[134,6],[135,6],[136,-4],[137,-12],[141,-12],[151,-1],[153,-1],[154,-1],[156,-1],[157,-2],[158,-2],[160,-2],[162,-2],[163,-2],[165,-2],[166,-2],[168,-2],[169,-2],[170,-2],[172,-2],[173,-2],[175,-2],[177,-2],[178,-1],[179,-1],[181,-1],[182,-1],[184,-1],[185,-1],[248,4],[250,4]]}"
if __name__=='__main__':
 G=[E for E in cores(4,0)if all(i<3 and k<3 for i,k in E)]
 assert len(G)==3
 sol=[exact(E,4,0,json.loads(DUAL))for E in G];print(sol)
 assert all(v[0]=='dual' and v[2]<0 for v in sol)
