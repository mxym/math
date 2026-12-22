# A single opposite cross edge is impossible at j=4

All ranks, no marking absences. We retain the two distinct 121 edges pq,pr on the same host triangle, common phase on physical p-wing X and disjoint six-cycles C,D. Write X_i for a vertex with sign i (±1), Y_i, Z_i for its wing-matching neighbors, colored −i. The other cross matching connects a Y_i to a Z_k; its four sign-class cardinalities are 6−j,j,j,6−j. We prove that at j=4 there is no opposite-sign cross edge at all; the signed cross law previously allowed one and at most one. In particular, over all remaining j, the **only** possible opposite-sign dark cross is now j=5,t=1 (the j=6 case is already entirely excluded).

Use the 60×60 far adjacency F, and x,y,r the half-sums at a far vertex of its two parent signs in each wing. Keeping the 99-site station vector equal to +i on X, zero elsewhere, gives Fx=y+r as in the j=6 argument. The two analogues at a far vertex d are
 2(Fy)(d)=2x(d)+Σ_{Z_k parent of d} i  (Y_i matched to that Z_k),
 2(Fr)(d)=2x(d)+Σ_{Y_i parent of d} k  (Z_k matched to that Y_i).
For the first formula apply A²=12I−A+2J to the vector supported on the 12 Y slots with coefficients −i. Its sum is zero. Its A-image is zero on the triangle; at X_i it is −i, at Y_i it is +i by its same-wing sign-reversing mate, and at Z_k it is −i from the matching. On the 60 far sites it is 2y. Restrict the square identity to the far sites: 2Fy−2x−2y−Σ i=−2y. The third formula follows by symmetry. No regularity or quotient uniformity beyond the actual three wing matchings is assumed.

**Finite proof.** The accompanying standard-library verifier conway99-121-commonphase-j4-t1-verify.py has no solver or floating point calls. By the four signed cross budgets s=e_+++e_−−=3, t=1, and each endpoint of the single opposite edge needs a same-sign cross neighbor as well (opposite dark contact cannot occur alone by the outer centered eigenrow). Simultaneous reflection may assume E_++≥E_−−, hence they are 2,1; swapping the marks ensures E_+−=1. The enumeration loops all signed 3×3 bipartite blocks with these counts, all six dark sites of each mark indexed in signed antipodal pairs (0↔3, etc.). It applies only the exact bound of two contacts to the other cycle, their correct signed majority, and the previous sign-budget necessary bounds; quotienting by independent S3 relabelings of C and D gives 15 orbits. Six have core common-neighbor residual c_uv=2−(A0)_uv−(A0²)_uv<0, where A0 is the genuine symmetric 12-dark adjacency. Nine remain.

Every site outside the core is of one of four classes; triangle sites have no dark contacts and no price. On X one dark neighbor in each cycle has the same sign. A particular pair of darks can use at most one X parent (each sign’s three C/dark X-parent pairs are a perfect matching of the six X sites, likewise D, and the two matchings have no common edge because the far physical site for an X-pair is unique and the cycles disjoint). On Y_i, its C neighbor has sign i, and the signed D-neighbor sum is (k−i)/2: a zero sum permits zero contacts or one of each sign, a unit sum permits one or three (two major and one minor). The analogous Z_k has one D contact of sign k and signed C sum (i−k)/2. The old single-121 six-exceptional-witness lemma proves these upper bounds on passive contacts. A remaining far site has x,y,r∈{−1,0,1} and is neutral in both marks: its signed dark neighbor sums are −x−y,−x−r. It may have at most two of each cycle’s darks. At an actual dark in C of sign s its coordinates are (−s,−s,s−signed D contact sum) and those of a D dark are the symmetric triple. Thus all 12 dark triples are known from the literal core.

For each admissible type enumerate the actual dark-neighbor labels Q. Necessarily Q induces a matching (a vertex’s link is a matching). A pre-exhausted dark pair cannot both belong to Q. At a far site seeing two like-signed C darks, every adjacent D dark is C-neutral and cannot have a C-dark neighbor of that sign, by the ordinary-W equality; impose this in both directions. No Y/Z site is incorrectly treated as an ordinary W, and any site with one or no contacts is retained. The resulting overapproximation has 639–724 columns per remaining core.

**Only rows used:** the eight Y/Z sign-cell counts; the true quota of two parents in *each* wing for each individual dark; each core pair’s exact remaining common-neighbor inventory; at most one of those slots within a given individual wing (two physical sites in that wing already share their root); the cap one on each X column above; and all three physical projection identities just proved, at each of the 12 dark sites with contributions of other known darks subtracted. The old placeholder row indices are retained but zero, and the script asserts that none of their multipliers is used. Every count and coefficient is integer. Each nonnegative column combination of a hypothetical realization would have the prescribed totals. The 9 explicit integer row sums are nonnegative termwise on every generated column, use only permitted signs on upper bounds, and have strictly negative available global total. The exact deficits in orbit order are 8,4,2,4,2,4,4,4,4. No LP infeasibility status is used as evidence.

As a separate necessary narrowing at j=5,t=1: let c∈C+, d∈D− be the unique opposite pair, with extra same-sign cross partners u∈D+ at c and b∈C− at d. The entire cross graph is the 3-edge path u–c–d–b. If c~b, the cap of c–d is b; u is therefore not adjacent to d, so it sees both other D-negative darks d1,d2. The two Z parents of c see a D-negative each and none can see d. They already use the only two remaining possible joint witnesses of (c,d1),(c,d2) besides u. Each of the two Y parents of c has i=+; if its partner has k=− it too must see a D-negative. Hence both need i=k=+, which only one Y slot has at j=5. Contradiction. Similarly d cannot see u. The sole residual cross core thus joins two respectively antipodal dark pairs, one on each cycle. This last configuration is not claimed excluded.

Independent standard-library replay: 15 orbits, 6 core codegree violations, 9 exact signed certificates with 639–724 allowed columns and deficits 2,4,8. Each tested column minimum is nonnegative. The supplied code uses no numerical solver.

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

DUAL = "{\"((0, 0), (0, 3), (1, 0), (3, 3))\": [[11, -8], [12, -1], [13, 3], [49, -2], [50, -1], [56, 1], [67, 6], [69, -4], [71, 7], [74, 7], [90, -4], [91, 2], [92, 2], [100, -6], [109, -6], [117, 8], [124, 8], [136, -4], [137, -4], [138, 4], [141, -8], [151, 2], [153, 2], [154, 1], [156, 1], [169, -4], [170, -4], [172, -1], [174, -1], [175, -1], [177, -1], [195, 2]], \"((0, 0), (0, 3), (1, 0), (5, 3))\": [[13, 2], [49, -2], [50, -1], [67, 2], [68, -2], [69, -1], [91, 2], [92, 2], [100, -2], [109, -2], [117, 2], [124, 2], [138, 2], [151, 1], [153, 1], [169, -1], [170, -1], [196, 2]], \"((0, 0), (0, 3), (1, 1), (3, 3))\": [[11, -10], [12, -8], [13, 2], [56, 1], [67, 6], [69, -5], [70, 6], [72, -5], [74, 6], [77, 6], [80, 6], [83, 6], [90, -6], [91, -6], [100, -6], [101, -6], [109, -6], [110, -6], [117, 10], [124, 10], [125, 10], [130, 10], [131, 10], [137, -16], [141, -16], [151, 2], [153, 2], [154, 2], [156, 2], [157, 1], [159, 1], [169, -5], [170, -5], [172, -5], [173, -5], [175, -4], [177, -4]], \"((0, 0), (0, 3), (1, 1), (5, 3))\": [[76, -2], [77, -2], [78, 1], [112, -2], [120, 2], [127, 2], [178, -1], [179, -1], [204, 4]], \"((0, 0), (0, 4), (1, 0), (3, 4))\": [[69, -1], [124, 2], [169, -1], [170, -1]], \"((0, 0), (0, 4), (1, 1), (3, 4))\": [[11, -6], [12, -4], [13, 2], [49, -2], [52, 2], [56, -1], [57, -2], [69, -3], [70, 2], [72, -2], [73, -2], [74, 4], [77, 2], [79, -4], [80, 6], [81, 2], [82, -4], [83, 6], [84, 2], [91, -4], [92, 4], [95, -4], [100, -2], [101, -4], [104, -4], [105, -4], [109, -4], [110, -2], [111, 2], [112, 2], [113, -2], [114, -2], [117, 6], [118, 4], [121, 4], [122, 4], [124, 6], [125, 4], [128, 4], [129, 4], [130, 6], [131, 4], [134, 4], [135, 4], [136, -8], [137, -8], [141, -16], [151, 2], [153, 2], [154, 2], [156, 2], [157, 1], [159, 1], [169, -3], [170, -3], [172, -4], [173, -2], [174, -2], [175, -2], [177, -2], [181, -2], [182, -2], [184, -2], [185, -2], [230, 4], [235, 4]], \"((0, 0), (0, 5), (1, 1), (3, 5))\": [[82, -2], [83, -2], [84, 1], [114, 2], [122, 2], [129, 2], [135, 2], [184, -1], [185, -1]], \"((0, 0), (1, 0), (1, 3), (3, 3))\": [[13, 2], [52, -2], [53, -1], [67, 2], [68, -2], [69, -1], [90, -2], [101, 2], [102, 2], [109, -2], [117, 2], [124, 2], [138, 2], [154, 1], [156, 1], [169, -1], [170, -1], [198, 2]], \"((0, 0), (1, 1), (1, 4), (3, 4))\": [[15, -2], [16, -2], [49, 2], [50, -1], [57, 2], [58, 2], [59, -1], [61, -2], [62, 1], [63, 4], [64, -2], [65, 1], [66, 4], [85, -8], [90, -2], [91, -2], [92, -2], [93, 2], [94, 2], [95, 2], [96, -8], [117, 2], [118, 2], [119, 2], [120, -2], [122, -2], [124, -2], [125, -2], [126, -2], [127, 2], [128, 2], [129, 2], [130, -2], [131, -2], [132, -2], [133, 2], [134, 2], [135, 2], [151, -1], [153, -1], [154, -2], [155, -2], [160, 1], [162, 1], [163, -1], [165, -1], [166, -1], [168, -1]]}"
if __name__=='__main__':
 raw=cores(4,1)
 assert len(raw)==30
 # Swapping C and D preserves same-sign counts and interchanges e_+− and e_−+.
 G=[e for e in raw if any(i<3 and k>=3 for i,k in e)]
 assert len(G)==15
 dual=json.loads(DUAL)
 ans=Counter(exact(e,4,1,dual) for e in G)
 print('j=4,t=1: total',len(G),ans)
 assert ans['core']==6 and sum(q for a,q in ans.items() if a!='core')==len(dual)==9

```
