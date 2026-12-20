# Arbitrary marked triangle: a universal exterior-triangle projection test

Research progress, 2026-12-20. Zhang, Yongxian.

Let A be a hypothetical SRG(99,14,1,2), fix a triangle L, and put W for the adjacency of its 36 wing sites (three wings of 12, internal mate and two cross matchings; W is symmetric 3-regular). The exterior comprises 60 vertices with adjacency H, which is 8-regular. B is the 60×36 zero-one matrix of their wing contacts; rows sum to six, two per wing, columns sum to ten. Writing Z for the 36×36 indicator that the wing colors coincide, A²=12I−A+2J implies
BᵗB=12I+2J−Z−W−W², HB=2J−B(I+W), H²+H−12I=2J−BBᵗ.

**Input for the necessary condition.** Give W and a candidate 18-element subset C of its 36 sites, intended as the full shell contact union of a triangle T in H. Write c=1_C, q=c−½·1 and L_W=3I−W. There must be six selected sites in each wing: each of the three points of T has two contacts per wing and no two share any contact since their edge already has its unique common neighbor inside T. Each connected W-component must be hit in exactly half its sites. To see the latter, every cubically connected component meets the three physical wings equally (the cross matchings are bijections). Any component-constant vector orthogonal to the global 1 therefore has zero sum in every wing and is killed by BᵗB=(3I−W)(4I+W) on that space. Thus q is orthogonal to ker L_W. Solve L_W d=q with d of mean zero on every component; this rational d equals L_W^+q and has zero sum in every wing. Indeed W preserves the space of vectors constant on each wing (acting there as J3), and so its eigenspectral pseudoinverse preserves that space and its orthogonal complement.

**Projection identity.** Put v=1_T (in 60-space). Then Bᵗv=c, ||v||²=3, vᵗHv=6, and the squared norm of the constant projection P8v is 9/60. On the nonconstant part of col(B) arising from a zero-wing-sum W-eigenvector of eigenvalue λ≠3, H acts with eigenvalue μ=−1−λ. The word-space norm scale is k_λ=(3−λ)(4+λ)>0. All directions in the wing-constant 3-space map to constants or zero. The μ-projection of v therefore has squared norm ||q_λ||²/k_λ and vector B q_λ/k_λ. The orthogonal complement of col(B) has only H-eigenvalues 3 and −4 by the last block identity. The −4 eigenvalue cannot occur inside col(B), since λ=3 outside the global constant is killed. Subtracting known eigenspaces from 3||v||²−vᵗHv gives
7||P₋₄ v||²=15/4−qᵗd.
In vector form,
7P₋₄ v=(3I−H)v+¼·1−Bd,
since the coefficient (3−μ)/k_λ=1/(3−λ) on the nonconstant contact subspace, and 5P8v=¼·1. In particular
qᵗd≤15/4,  Σ_y dist(¼−b_y·d,ℤ)² ≤ 7(15/4−qᵗd),
where b_y is the 0/1 contact word at y. The exact (3I−H)v has value +1 on the three points of T, −1 on their 18 distinct exterior neighbors (adjacency to two members is forbidden), and 0 at the other 39 points. This allows stronger type-conditioned residue estimates. The simple distance bound already requires neither a guess for the physical triple (only its union C) nor any root symmetry. In particular these formulas apply to non-saturated roots and triangles T that intersect other exterior triangles.

**Exact integer residue screening for any W.** Use rational linear equations with one zero-mean constraint per component. Let N be a common positive denominator for d and ¼, D=N d, L=N/4. Enumerate physical words b (216,000 unrestricted: choose two rungs and one endpoint on each in each of three wings), optionally rejecting only by already-proved conditions. For each word compute R_b=min(r,N−r)^2, r=(L−b·D) mod N. Observed 36×36 pair moments fix μ_ij=(BᵗB)_ij from W. To prove impossibility without knowing all sixty words, supply integer or rational weights a_ij on physical site pairs with Σ_{i<j∈b}a_ij≤R_b for every allowed word b. Then Σ a_ij μ_ij is a lower bound for Σ R_{b_y} and genuinely excludes C if strictly greater than N²·7(15/4−qᵗd). Vertex and constant quotas may also be added (ten of each site, sixty words). No floating-point LP status is a certificate. The simpler six-prism m=4 branch is a positive example collapsed to two-coordinate counts (≥540 against 140 after scaling20); no claim of a new arbitrary shell exclusion purely from this statement.

## Arbitrary shell having at least two complete prism components (two grids on the marked line)

A 3×3 rook grid containing the marked triangle L as a line gives six additional vertices in the wings. Their two opposite triangular faces and three mate edges form a triangular prism. Those three edges at every vertex exhaust W's cubic degree, so this is an entire W-component; different such grids give disjoint components. In a single six-site component, no two physical sites share any far vertex: a mate edge has its common root, a face edge its third corner, and two nonadjacent sites have their two required common neighbors already in the prism. Since each site sees 10 far vertices, each far vertex touches exactly one site in this component. Giving its two faces signs ± defines the ternary-color/signed face letter at every far vertex; the sign column is an H-eigenvector of eigenvalue −2. This follows because the ±1 face vector, zero on other W-components, is a W-eigenvector of eigenvalue 1, has zero total and maps under B to the sign column; now use HB=2J−B(I+W). For two such components, the number of occurrences of any pair of specific letters is one if their wing colors coincide and two if not, directly from BᵗB since W and W² never join different components. Consequently each of the four joint sign fibers has size 3·1+6·2=15.

Take any fixed fiber A. An H-triangle wholly in A has at least twelve distinct neighbors in the opposite joint-sign fiber exactly as in the [two-prism proof](2026-12-20-two-prism-sign-cells.md). At a fixed y, t_y (its H-neighbors in its own fiber) is at most 3, since Hs=−2s implies just three same-sign H-neighbors at each of the two coordinates separately. Thus any two whole H-triangles in A are automatically disjoint: sharing y would give it four different neighbors in A (λ=1 means different triangles share no edge). For any such T,T′ the count from two prisms plus opposite-class overlap gives o+5e≤3 exactly as in the six-prism proof. Here o counts the intersection of their two sets of twelve contact sites among **all the other 24 sites of W**, irrespective of that part's layout, and e counts cross edges T–T′. For three whole triangles the sum of their pair intersections on those 24 sites is ≥12 (36 distinct-per-set marks in 24 slots, minimizing Σ C(m,2)); the upper bound from three pairs is 9. Contradiction. Thus **each of the four 15-point sign fibers contains at most two complete exterior triangles, at most eight over all four fibers.** No saturation or global symmetry assumption is needed.


## Exact rational reproduction source

```python
from fractions import Fraction as Q
from itertools import combinations,product
from math import lcm
def W_from_transfers(p,q,r):
 n=len(p);W=[set() for _ in range(3*n)]
 for w,p0 in enumerate((p,q,r)):
  assert sorted(p0)==list(range(n))
  for i,j in enumerate(p0):
   u=w*n+i;v=((w+1)%3)*n+j;W[u].add(w*n+(i^1));W[u].add(v);W[v].add(u)
 return W
def comps(W):
 unseen=set(range(len(W)));out=[]
 while unseen:
  block={next(iter(unseen))};front=set(block)
  while front:
   nex={j for i in front for j in W[i]}-block;block|=nex;front=nex
  out.append(sorted(block));unseen-=block
 return out
def solve(M,b):
 n=len(b);a=[[Q(x) for x in row]+[Q(t)] for row,t in zip(M,b)]
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i]);a[i],a[j]=a[j],a[i];p=a[i][i];a[i]=[t/p for t in a[i]]
  for j in range(n):
   if j!=i and a[j][i]:
    p=a[j][i];a[j]=[u-p*v for u,v in zip(a[j],a[i])]
 return [v[-1] for v in a]
def projection(W,C,root=3,far=60):
 # For SRG(99,14,1,2) root=3,far=60. For the known positive control (243,22,1,2) root=4,far=180.
 n=len(W); assert len(set(C))==18 and all(len(N)==3 for N in W) and all(i in W[j] for i in range(n) for j in W[i])
 fdeg=8 if far==60 else 16; assert (root,far) in ((3,60),(4,180));q=[Q(int(i in C))-Q(18,n) for i in range(n)]
 d=[None]*n
 for block in comps(W):
  X=[[root*(i==j)-int(j in W[i]) for j in block] for i in block];b=[q[i] for i in block]
  if root==3:
   if sum(b):raise ValueError('imbalanced exterior-triangle footprint on a component')
   X[0]=[1]*len(block);b[0]=0
  sol=solve(X,b)
  for i,t in zip(block,sol):d[i]=t
 assert all(root*d[i]-sum(d[j] for j in W[i])==q[i] for i in range(n))
 en=sum(t*u for t,u in zip(d,q));center=Q(3*(fdeg-root),far);bound=(2*root+1)*(3*root-6+3*center-en);return d,center,bound
def scaled(d,center):
 den=lcm(center.denominator,*[x.denominator for x in d]);return den,int(den*center),[int(x*den) for x in d]
def check_cert(W,C,u):
 d,mu,b=projection(W,C);n,k,D=scaled(d,mu);ii=range(36)
 lists=[[(12*w+2*a+p,12*w+2*b+q) for a,b in combinations(range(6),2) for p,q in product(range(2),repeat=2)] for w in range(3)]
 for c in product(*lists):
  t=sum(c,());r=(k-sum(D[i] for i in t))%n; assert sum(u.get(tuple(sorted(ij)),0) for ij in combinations(t,2))<=min(r,n-r)**2
 def gram(i,j):return 2-int(i//12==j//12)-int(j in W[i])-len(W[i]&W[j])
 lb=sum(v*gram(i,j) for (i,j),v in u.items());return lb,n*n*b

for h in (0,1):
 W=W_from_transfers(*[list(range(12))]*3);C={12*c+2*i+int(i>=4 and c==(0 if i==4 else h)) for c in range(3) for i in range(6)};d,alpha,b=projection(W,C);den,k,D=scaled(d,alpha);assert den==20 and b*den**2==140
 # The residue mod10 of the two selected letters suffices for a dual certificate. Coefficient weights on pairs of sites from prisms 4 and 5 only; unused pairs zero.
 u={}
 for a,b0 in product(range(6),repeat=2):
  i=12*(a//2)+8+a%2;j=12*(b0//2)+10+b0%2
  z=(5+(3-4*(a//2==0))*(1-2*(a%2))+(3-4*(b0//2==h))*(1-2*(b0%2)))%10;u[tuple(sorted((i,j)))]=min(z,10-z)**2
 # The proof relies on each actual exterior word picking one site in each isolated prism: use that rigorously established extra gate in this demonstration rather than generic word universe.
 lists=[(i,j) for i in range(12) for j in range(i+1,12) if i//2!=j//2];low=0;seen=0
 for c in product(lists,repeat=3):
  t=tuple(i+12*w for w,sub in enumerate(c) for i in sub)
  if len({(i%12)//2 for i in t})!=6:continue
  r=(k-sum(D[i] for i in t))%den;assert sum(u.get(tuple(sorted(p)),0) for p in combinations(t,2))<=min(r,den-r)**2;seen+=1
 lb=sum(z*(2-int(i//12==j//12)-int(j in W[i])-len(W[i]&W[j])) for (i,j),z in u.items())
 assert seen==5760 and lb==(540,620)[h]
 print('99 six prisms',h,'words',seen,'integer lower bound',lb,'necessary limit',b*den**2)

```
