# No triangle exterior of a hypothetical Conway 99 graph can be a Cayley graph

Research progress, 2026-12-20. Zhang, Yongxian. Exact computational exclusion.

This concerns the graph F induced on the 60 vertices with no contact to one chosen triangle. We make **no assumption** that an automorphism of F extends to the unknown graph on 99 vertices. It is not the usual exclusion of a Cayley or symmetric entire Conway graph; that is already known. This theorem does not yet exclude all non-Cayley vertex-transitive F, nor does it solve global existence.

## Local and spectral inputs

Write W for the 36-site cubic wing diagram and C for its 36×60 far-contact incidence. F is connected and 8-regular. Its second eigenvalue is 3, with that eigenvalue of multiplicity exactly 18; every eigenvalue is at least −4. In particular rank(F−3I)=42. The triangle counts satisfy t(F)=32−t(W). These unconditioned facts follow from the mixed block and exterior projection in [triangle-complement.md](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/triangle-complement.md). For example N=12I+2J−F−F²=CᵗC is positive semidefinite with entry N_xy=2−F_xy−(F²)_xy≥0 for x≠y. The cubic W has one mate within its wing and one matched neighbor in each other wing, so a triangle of W must use only inter-wing edges, one vertex per wing. These edges form a union of cycles, hence there are at most twelve such triangles.

If F is vertex-transitive then 20 divides t(F), by counting triangles per vertex. Since 20≤t(F)≤32, exactly 20 triangles occur and every far vertex lies in one unique triangle. These triangles partition F into twenty blocks.

## No equitable triangle cover

Suppose all interblock edges are empty or full matchings. There cannot be repeated edges at one endpoint between a pair of distinct triangle blocks, since a point adjacent to two members of another triangle would belong to another triangle. The quotient Q on the twenty blocks is connected and simple 6-regular; acting on block constants F acts as 2I+Q, so λ₂(Q)≤1.

For completeness one does not need the optimal published theorem v(6,1)=15: the following elementary bound v≤19 suffices. Let f(x)=(x−1)(x+7/2)². On the nonprincipal eigenvalues f≤0, on the principal value f(6)=1805/4. Hence tr f(Q)≤1805/4. On the other hand tr Q³≥0, tr Q=0, tr Q²=6v, so tr f(Q)=tr Q³+6·6v−49v/4≥95v/4. Thus v≤19, contrary to v=20. The stronger published bound can be found in Cioabă–Koolen–Nozaki–Vermette (2016), Theorem 3.2, https://arxiv.org/abs/1503.06286.

## The two remaining Cayley groups

Assume F is Cayley on a group G of order 60 with inverse-closed generating set S (right multiplication for edges, left multiplication for automorphisms). The unique triangle H containing 1 is a subgroup: for each h∈H, h⁻¹H is the unique triangle at 1, hence H itself. It is a Sylow 3-subgroup. All other triangle blocks are its left cosets. If H is normal, left multiplication by H fixes every block and acts transitively within it, forcing every nonempty interblock matching to be full, already ruled out.

By Sylow, nonnormal H has either four or ten conjugates.
* If four, let G act on its four Sylow 3-subgroups. The transitive image in S4 has order dividing 12 and divisible by 4. An image of order four would give a normal kernel of order 15, cyclic by Sylow; every Sylow 3-subgroup lies in the kernel and there could not be four. Thus the image has order 12 and equals A4. The normal kernel K=C5 is central: conjugation factors through A4→Aut(C5)=C4 and A4 has no nontrivial abelian quotient of order dividing four. This coprime central extension splits by Schur–Zassenhaus, yielding G=A4×C5.
* If ten, |N_G(H)|=6. A normal Sylow 5-subgroup would be centralized by H since 3 does not divide |Aut(C5)|=4; it would lie in N_G(H), impossible. Thus G has more than one Sylow 5-subgroup; a group of order 60 with this property is A5. One reference for this elementary classification is [A. Gracia-Saz, Classification of groups of order 60](https://www.math.toronto.edu/alfonso/347/Groups60.pdf). Alternatively: if G were solvable, a minimal normal elementary abelian subgroup could only have order 2 or 4 (the Sylow 3 and 5 subgroups are nonnormal). The quotient by such a subgroup has order 30 or 15, each with normal Sylow 5-subgroup. To see the order 30 case, six Sylow 5-subgroups force the Sylow 3-subgroup unique by counting nonidentity elements; that normal C3 is centralized by every C5, which contradicts a Sylow-5 normalizer of order 5. The inverse image of the normal Sylow 5-subgroup in the quotient has order 10 or 20, hence characteristic Sylow 5-subgroup, a contradiction. If nonsolvable, the only nonabelian simple composition factor of order dividing 60 is A5 itself; all proper divisors of 60 involve at most two primes or equal 30, the latter covered above.
In particular the case split does not assume that every transitive group has a normal Sylow 3-subgroup.

## Reproducible finite check on A5 and A4×C5

Use explicit even permutations in S5, or S4 with an added Z/5 coordinate, and lexicographically order them. Sylow conjugacy lets us fix one subgroup H of order three in each group. An inverse-closed valency-eight group subset containing its two nonidentity elements is uniquely given by a collection of further involutions and complete two-element inverse pairs. Enumerate every such subset, even when disconnected; this is a superset of the required generating sets. Exactly one triangle through identity is equivalent to exactly two ordered products xy∈S, x,y∈S. The two-step multiplicity at g is the number of products xy=g. Require 1[g∈S]+(F²)_{1,g}≤2 at every g≠1; translation then covers all pairs.

Compute the rank of F−3I modulo 101, stopping upon reaching 43. A mod-101 rank of 43 implies rational rank at least 43, excluding the required exact rank 42. For any survivor the verifier forms v=p(F)e_1 with p(x)=x(x−8)(x−3)(x−1)(x+1)(x+3), and tests exactly that v≠0 and Fv=−5v. No assumption that these factors cover the spectrum in advance is needed: the displayed witness suffices. A −5 eigenvalue contradicts N≽0 since v is centered and 12−(−5)−25=−8.

| Cayley group | inverse-closed subsets | unique triangle at 1 | pass two-step bound | survive modular rank | rejected by integer −5 witness |
|:--|--:|--:|--:|--:|--:|
| A5 | 57,050 | 12,532 | 1,876 | 3 | 3 |
| A4×C5 | 3,978 | 1,275 | 222 | 0 | 0 |

The standard-library script below (save as `cayley_exterior_audit.py`) performs the full run, asserting counts and witnesses. This exhausts Cayley actions on the exterior alone. No census of general 60-point exteriors is claimed.


## Reproduction source

```python
from itertools import permutations,product,combinations
from collections import Counter
def perms(n):
 return [x for x in permutations(range(n)) if sum(a>b for a,b in combinations(x,2))%2==0]
def run(n,m):
 G=list(product(range(m),perms(n)));ix={g:i for i,g in enumerate(G)}
 M=[[ix[((a+c)%m,tuple(b[y]for y in d))] for c,d in G] for a,b in G]
 inv=[r.index(0)for r in M]; h=next(x for x in range(1,60)if M[M[x][x]][x]==0);H=[h,inv[h]]
 A=[x for x in range(1,60)if x==inv[x]];B=[x for x in range(1,60)if x<inv[x] and x not in H]
 stats=Counter();dist=Counter();examples=[]
 def rank(S):
  p=101;Q=[[0]*60 for _ in G]
  for x in range(60):
   Q[x][x]=-3
   for s in S:Q[x][M[x][s]]=1
  k=0
  for j in range(60):
   i=next((i for i in range(k,60)if Q[i][j]%p),None)
   if i is None:continue
   Q[k],Q[i]=Q[i],Q[k];q=pow(Q[k][j],-1,p)
   v=[a*q%p for a in Q[k]]
   for i in range(k+1,60):
    t=Q[i][j]
    if t:Q[i]=[(x-t*y)%p for x,y in zip(Q[i],v)]
   k+=1
   if k==43:return k
  return k
 for a in range(0,min(len(A),6)+1,2):
  for AA in combinations(A,a):
   for BB in combinations(B,(6-a)//2):
    S=H+list(AA)+list(BB)+[inv[x]for x in BB];stats['tested']+=1
    if sum(M[x][y] in S for x in S for y in S)!=2:continue
    stats['exactly_one_triangle']+=1
    cnt=Counter(M[x][y]for x in S for y in S)
    if any(v+(g in S)>2 for g,v in cnt.items()if g):continue
    stats['local']+=1
    w4=sum(v*v for v in cnt.values())
    dist[w4]+=1
    r=rank(S)
    if r<=42:
     examples.append((r,S))
     nb=[[M[x][s]for s in S]for x in range(60)]
     v=[1]+[0]*59
     for t in [0,8,3,1,-1,-3]:
      v=[sum(v[y]for y in row)-t*v[x]for x,row in enumerate(nb)]
     assert any(v) and all(sum(v[y]for y in row)==-5*v[x]for x,row in enumerate(nb))
     stats['excluded_minus5']+=1
 assert (stats['tested'],stats['exactly_one_triangle'],stats['local'],stats['excluded_minus5'])==({(5,1):(57050,12532,1876,3),(4,5):(3978,1275,222,0)}[(n,m)])
 print(n,m,stats,'rank survivors rejected at eigenvalue -5:',len(examples),flush=True)
run(5,1);run(4,5)
```
