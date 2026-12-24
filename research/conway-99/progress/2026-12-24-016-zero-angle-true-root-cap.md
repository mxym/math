# Per-016 physical supply of the zero-angle 337 mixed comparisons

Zhang, Yongxian

In the notation and scope of the [complementary-field inverse theorem](https://github.com/mxym/math/commit/e80921f1), let M0(f) count true 337 tickets of angle zero at the chosen genuine **oriented** 016 f. Then
```
M0(f) ≤ 128;     M0(f) ≤ 96 if there is no neutral 018.
M0(f,p) ≤ 22;    M0(f,p) ≤ 16 if there is no neutral 018.
```
In particular on the no-018/no-026 face one may use M0 ≤ min(96 N016, 3 U339[independent positives]). These are two alternative bounds for the same physical tickets; N016 counts oriented fields. This is not a bound on all angles or all short pairs and does not close the rank. The supremum 96 comes from a single labelled necessary height-board among 1,820; its realizability is not asserted.

### Physical board and margins

For given f, use the all-rank [C8 signed support](../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md) and the preceding zero-angle equality theorem. The 8+8 old sites are P,N. Each of the eight H sites sees the endpoints of one deficiency-cycle edge of P and one of N, corresponding edges permuted by a bijection. The sixty-four Y sites each have exactly one parent i in P and one j in N. The eleven Z sites miss both shores. Write X for the 8-by-8 crossing matrix and H_i for the H-neighbours of each signed site i. As an opposite-shore pair has no common old neighbour, its Y multiplicity — not just an LP relaxation — is
```
C_ij = 2 − X_ij − |H_i∩H_j|.
```
Rows and columns sum to 8. A source at p∈P has exactly one b-negative z∈N, missing p and with H_z=H_p. There is at most one such z (two would have two H plus one common positive neighbour). There are two further negatives T⊂P excluding p and all four neighbours of z, hence at most C(3,2)=3 choices. The source is −1 on all H and has just its other positive at x∈Z, zero on the other ten Z. It has 24 negative Y and 40 zero Y. At an old site s, the number of its negative Y-neighbours is
```
4+4b_s+Σ_{old a∼s} b_a,
```
by summing its b-equation and using exactly two negative H neighbours. These are the row/column demands of a capacitated 8-by-8 binary board. Row p is entirely occupied, the two T rows and column z empty. Sources with fixed f,p,z,T may have different x; no second factor 11 is charged.

### Two distance rules, independently of the outside adjacency

Within a fixed (f,p,z,T) family the source difference only uses Y (the five unfixed P rows) and at most two Z of opposite sign. Its half squared norm r is an integer and at least seven for distinct sources. At r=7 it is a true norm-14 Fano difference: each pair of its seven positive sites has both common neighbours on its negative shore. At least six positive sites are on Y but their five P-parent rows each give a zero common neighbour for any two using one parent. This contradiction gives r≥8.

Fix b in the family. Its r=8 neighbours give outward differences g=b'−b of norm sixteen. They all lie in the same closed coordinate orthant since on each varying coordinate all source values belong to the same fixed two consecutive integers. For two such differences r(b',b'')=16−g·h. The [physical norm-16 angle rules](2026-12-24-rank38-016-joint-axis-and-frame.md) ban product seven and bound a genuine direction to at most two signed +8 partners. If h is one +8 partner, the other is g−h, but h and g−h have opposite signs somewhere outside the support of g (the two nonidentical norm-16 fields have the same support size, and identical support would force equality up to sign). Hence both cannot lie in this orthant. Therefore on the d neighbours of b all pairs have distance at least ten, except the edges of a **matching**, each at eight. This does not assert that the global r8 graph is a matching. For unrestricted pairs in the entire family, nonedges of that graph have r≥9, or r≥10 when neutral 018 is absent (a hypothetical distance-nine difference would itself be a true signed unit 018).

### Exact variance and finite replay

For any m distinct sources in this family, let n_y be number selected at each Y site and k_x the number using each secondary root in Z. Let B(m) denote any upper bound on twice the sum of their unordered pairwise radii. Since only these binary coordinates vary it suffices to bound
```
Σ_y n_y(m−n_y)+Σ_x k_x(m−k_x)
   = 25 m² − Σ_y n_y² − Σ_x k_x² .
```
The n row/column marginals are m times their single-source demands; the k's sum to m. The checker propagates full or zero margins, charging m² for each forced occupied Y. In the relaxed board use integer row and column duals (a_i,b_j) in units 1/D, D=32. For occupancy proportion u∈[0,1], u²≥(a_i+b_j)u/D−phi((a_i+b_j)/D), phi(t)=max_{0≤s≤1}(ts−s²). Sum over individual Y seats; the linear term is evaluated exactly from the fixed margins. Combine this lower bound on Σ(n_y/m)² with Σ(k_x/m)²≥1/11. Thus B(m)≤v m² for the computed rational v, **for every m and every subset**, without any dual optimality requirement. For each remaining m, stronger integer prices replace phi by the literal maximum over n=0,…,m and replace m²/11 by the minimum integer sum of squares at total m. All grid selection, evaluators, floor/ceiling and comparisons are integers or Fractions; no optimizer or externally stored prices are needed.

On the d neighbours of any b, 10d(d−1)−4 floor(d/2) ≤ B(d), so d≤12/(10−v). Use the stronger finite integer tests to bound dmax. For the entire family m, at most floor(mdmax/2) pairs are at eight. Thus rho m(m−1)−2(rho−8)floor(mdmax/2) ≤ B(m), rho=9 or 10 as appropriate. Both tests also cover m=1. First the continuous price bounds m, then the checker retains all integers in the finite range that pass the stronger tests; passing candidates are never mistaken for constructions.

### Complete cover

Enumerate all 8! edge bijections. Reject if the two pairs in a height-two station do not induce a partial matching (they lie in a vertex neighbourhood), two H sites already share over two old sites, or a C entry is negative. The result has 1,820 labelled necessary H overlays. At p=0 there are 483 matching opposite z-roots, 1,449 choices including T, and 1,342 not rejected by full/zero margin propagation. The largest relaxed variance upper bound is 46271/5632<8.216. For a fixed (overlay,p) add its T bounds. The positive shore of this explicit signed core has all eight cyclic rotations as true relabellings (check by rotating each of the eight column masks). Charge the eight roots **on the same physical H overlay** by these relabellings before taking the maximum, not by independently multiplying the worst root by eight. This yields 16/22 per positive root, 96/128 per directed field as claimed. No assumption that these relabellings extend to automorphisms of a hypothetical graph is used.

At a previously observed continuous test point N016≈1551, the conditional cap 96N016 is about 149,000, materially tighter than the approximately 526,000 triple-flag cap there but still above the 48,616 demand for E26+M. That comparison is a diagnostic for one point, not an exclusion or a global exact count.

### Independent standard-library checker

```python
from itertools import permutations,combinations
from fractions import Fraction as F
from collections import Counter
M=[53,77,83,106,154,166,169,212];L=range(8)
X=[[v>>i&1 for v in M]for i in L];Xt=list(zip(*X))
de=[[(i,j)for i,j in combinations(L,2)if sum(x*y for x,y in zip(A[i],A[j]))==1]for A in (X,Xt)]
def torbit(perm,k):
 # cyclic action of true signed core automorphisms, rotating P by k
 remap=[M.index(((v<<k)|(v>>(8-k)))%256) for v in M]
 ret=[-1]*8
 for i,j in enumerate(perm):
  a=tuple(sorted((s+k)%8 for s in de[0][i]));b=tuple(sorted(remap[s] for s in de[1][j]))
  ret[de[0].index(a)]=de[1].index(b)
 return tuple(ret)
def occupied(C,r,d):
 C=[list(row)for row in C];r=list(r);d=list(d);fixed=0
 while True:
  if any(x<0 or x>sum(C[i])for i,x in enumerate(r))or any(x<0 or x>sum(C[i][j]for i in L)for j,x in enumerate(d)):return
  change=False
  for i in L:
   if sum(C[i]) and r[i] in (0,sum(C[i])):
    change=True;s=int(r[i]>0)
    for j in L:
     v=s*C[i][j];d[j]-=v;fixed+=v;C[i][j]=0
    r[i]=0
  if change:continue
  for j in L:
   sm=sum(C[i][j]for i in L)
   if sm and d[j]in(0,sm):
    change=True;s=int(d[j]>0)
    for i in L:
     v=s*C[i][j];r[i]-=v;fixed+=v;C[i][j]=0
    d[j]=0
  if not change:break
 return C,r,d,fixed
D=32
# phi(n/D)*4D^2
def phi(z):return 0 if z<=0 else z*z if z<=2*D else 4*D*(z-D)
def price(C,r,d):
 # Symmetric grid coordinate ascent. Every iterate is a valid integer dual.
 a=[0]*8;b=[0]*8
 adj=[[ (j,C[i][j])for j in L if C[i][j]]for i in L]
 rad=[[ (i,C[i][j])for i in L if C[i][j]]for j in L]
 for rep in range(80):
  moved=False
  for u,v,ct,neighbors in ((a,b,r,adj),(b,a,d,rad)):
   for i in L:
    if not neighbors[i]:continue
    def obj(x):return 4*D*x*ct[i]-sum(c*phi(x+v[j])for j,c in neighbors[i])
    o=obj(u[i])
    for direction in (1,-1):
     while True:
      now=obj(u[i]+direction)
      if now<=o:break
      u[i]+=direction;o=now;moved=True
  if not moved:break
 return a,b,F(4*D*(sum(x*n for x,n in zip(a,r))+sum(x*n for x,n in zip(b,d)))-sum(C[i][j]*phi(a[i]+b[j])for i in L for j in L),4*D**2)
def getcaps(vr):
 # m distance avg cap m^2 vr/2; neighborhood has >=10C(d,2)-2d.
 assert vr<9
 k=int(12//(10-vr))
 def flo(n):return n.numerator//n.denominator
 return flo((10+2*k)/(10-vr)),flo((9+k)/(9-vr))
hist=Counter();bykey={};allk=[];vmax=F(0);vexp=F(0)
for perm in permutations(L):
 near=[de[1][j]for j in perm];wf=[set(a)|{8+j for j in b}for a,b in zip(de[0],near)]
 if any(any(sum(X[i][j]for j in n)>1 for i in a)or any(sum(X[i][j]for i in a)>1 for j in n) for a,n in zip(de[0],near)):continue
 if any(len(w&z)>2 for w,z in combinations(wf,2)):continue
 H=[[int(i in way)for way in wf]for i in range(16)]
 C=[[2-X[i][j]-sum(x*y for x,y in zip(H[i],H[8+j])) for j in L]for i in L]
 if min(min(row)for row in C)<0:continue
 hist['overlay']+=1
 cp=[0,0];p=0;allk.append(perm)
 for z in L:
  if X[p][z] or H[p]!=H[8+z]:continue
  hist['zroot']+=1
  for T in combinations([j for j in L if not X[j][z] and j!=p],2):
   hist['old']+=1
   r=[4+4*(int(i==p)-int(i in T))-X[i][z] for i in L]
   d=[4-4*int(j==z)+X[p][j]-sum(X[i][j]for i in T) for j in L]
   outcome=occupied(C,r,d)
   if outcome is None:continue
   hist['local']+=1
   cap,r,d,fix=outcome; aa,bb,pr=price(cap,r,d); v=25-F(1,11)-fix-pr;vmax=max(vmax,v)
   def VB(m):
    def pp(z):
     w=max(0,min(m,(m*z+D)//(2*D)))
     return m*z*w-D*w*w
    dual=m*m*(sum(a*n for a,n in zip(aa,r))+sum(b*n for b,n in zip(bb,d)))-sum(c*pp(aa[i]+bb[j])for i,cr in enumerate(cap)for j,c in enumerate(cr)if c)
    lo=(dual+D-1)//D
    w,hv=divmod(m,11);z=(11-hv)*w*w+hv*(w+1)**2
    return (25-fix)*m*m-lo-z
   dm=max((e for e in range(1,1+int(12//(10-v))) if VB(e)>=10*e*(e-1)-4*(e//2)),default=0)
   lim=getcaps(v)
   a,b=[max(m for m in range(1,nmax+1) if VB(m)>=rr*m*(m-1)-2*(rr-8)*(dm*m//2))for nmax,rr in zip(lim,(10,9))]
   cp[0]+=a;cp[1]+=b
   hist[('perTmax',a)]+=1
 bykey[perm]=cp
maxfl=[0,0]
for perm in allk:
 n=[sum(bykey[torbit(perm,k)][j]for k in L) for j in range(2)]
 maxfl=[max(u,v)for u,v in zip(maxfl,n)]
 hist[('nf',n[0])]+=1
assert (hist['overlay'],hist['zroot'],hist['old'],hist['local'])==(1820,483,1449,1342)
assert vmax==F(46271,5632)
assert [max(x[j]for x in bykey.values())for j in range(2)]==[16,22]
assert maxfl==[96,128]
assert sum(v for (k,v)in hist.items()if isinstance(k,tuple)and k==('nf',96))==1
print('PASS: 1820 H overlays, 483 selected roots, 1449 old triples, 1342 non-rejected tables; max grid variance 46271/5632; root caps 16/22 and actual 016 caps 96/128.')
```
