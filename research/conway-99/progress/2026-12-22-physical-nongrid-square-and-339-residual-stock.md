# Physical non-grid square and residual 339 inventory bridges

Research progress, 2026-12-22. Zhang, Yongxian.

The following rank-independent first mapping bounds non-grid doubly completed squares by the number of true marked123 fields; on the final rank-38 seven-family palette this is at most 516 by the earlier exact stock certificate. It is not an upper bound of 516 for grid squares or every high-capacity square. The distinct rank-42 M51/Y24 inventory gives new necessary counts of hook, missing-pair square and missing-star flags. The six clean and 192 arbitrary single-field cores were fully independently enumerated as stated; no entire rank42 branch or high-W endpoint is excluded by them. These two uses of the 123 geometry are separate parameter domains.

# Non-grid doubly completed squares inject into edge-positive true 123 fields

Let Q be an induced square in a graph with parameters (99,14,1,2). For each edge take its unique triangle cap (third vertex). These four sites are distinct. No cap sees a third square corner (the opposite square corners have already used their two common neighbors) and caps on incident square edges cannot be adjacent (the link at their shared corner is a matching). A completed direction means the two caps on opposite square edges are adjacent. This argument is rank-independent, except when invoking the published population bound at the end.

**Prism trichotomy.** Given two disjoint triangles T,U with three matching edges between them, let C be the three distinct caps of the matching edges. A point outside the two rows can see at most one of each row; a point meeting both must see matched endpoints, because each mismatched cross pair already has its two common neighbors inside the rows. Thus C supplies all three such sites. Each cap sees exactly its matched endpoints in the two rows. Put S=T∪U∪C, k=e(C), and g=(3I−A)1_S+1. Then ∑g=0 and Ag=−4g. The six row sites have g=0 and g(c)=2−d_C(c). Since K=3I−A+J/9 has K²=7K and |S|=9,
||g||²=7(27−2e(S)+9)=42−14k,
using e(S)=6+3+6+k. If k=3 the nine sites form a complete 3×3 rook grid. If k=2 then g is neutral of norm14, necessarily a signed unit Fano field: a double would translate by its station field to absolute charge one of norm at most 9, below even the charge-one mass bound 11. Its positive and negative shores have seven apiece. Every negative has at least four positive neighbors, so their two-point incidence is ≥7·binom(4,2)=42 and the 21 positive pairs have exactly two negative common neighbors each. But the two endpoint caps of the induced path on C have g=+1 and their common middle cap has g=0. Contradiction. Hence **k is 0,1, or 3**.

**Direct inverse on the eight known sites.** For any square Q with both caps on opposite edges adjacent in both directions, write K₀ for its four corners and four caps. The latter induce a matching. All forty private neighbors of a corner, ten per corner, see none of the four caps: the two incident caps are excluded by the matching in the corner link, and the two remote caps already have both their common neighbors with that corner (the other corner and opposite cap). In the remaining 51 far sites, each of the six cap pairs has exactly one common witness: for an adjacent pair the unique triangle cap, for a nonadjacent pair the one beyond their common square corner. A far site seeing four caps completes the nine-site grid. A site seeing precisely three caps necessarily sees a matched pair y,z. Its prism adds this site as the cap of yz, while the two remaining caps are adjacent; of those two it sees exactly one. Its three cap sites then induce k=2, impossible. Therefore outside the complete-grid case the six witnesses are all different, see two caps each, and every other far site sees at most one.

Take h=−(3I−A)1_{K₀}−1. It has sum−11 and Ah=−4h−2·1. Its value at the four square corners is 0, at each cap −1, at private corner neighbors 0, and at far sites the number of their cap neighbors minus one. The four caps have 44 far neighbor incidences (11 each). With six double hits this is 38 far sites hit and 13 unhit. Hence h has six positive sites and seventeen negative sites: a true 123 field. If e_+ and e_- are the induced positive and negative edge counts, the displayed eigenrelation gives e_−=1+e_+. There are at most one positive edge in a true 123 field (direct elementary proof given below); thus the two edges among the four negative caps are **all** its negative edges, and e_+=1. Conversely recover the four caps as the endpoints of these negative edges. For each of the four cross pairs (one endpoint per negative edge) exactly two physical common neighbors exist: one of the six positive far witnesses and the corresponding zero square corner. The latter is read from h, so Q is uniquely recovered.

It follows that the number of non-grid, doubly completed squares is at most the number of true 123 fields whose positive shore contains an edge. On the last rank38 seven face this is ≤516: the existing exact certificate G123−99+7G014/2<517 and the 99 nonunit station fields give it directly. A grid through Q is unique whenever it exists, since its eight initial sites and ninth common cap are forced. Thus all doubly completed squares number at most 9 times the count of complete nine-site grids, plus 516; the rank-free prism bound gives a separate ceiling of 1726. No bound on complete grids stronger than these has yet been used here.

**Why a true 123 has at most one positive edge.** For two incident positive edges choose their three sites S; let e≥2 be the number of induced edges. With d_x=(3I−A)e_x summing to −11, set D_S=Σd_x. D_S−h has charge two, norm 50−14e≤22, and sum −22. If e=3 the norm lies below this mass; if e=2 the norm equals the absolute sum, so all coordinates must be 0 or −1, but both positive endpoints of the path have value 3−1−1=1. If there are two disjoint edges and no two meet, their four endpoints induce 2K2. D_S−h has sum −33, norm39 (the station Gram is diag23, off −5 on edges or 2 off, d_x·h=7h(x)+2), and equals +1 at the four endpoints. Its defect Σv(v+1)=39−33=6 would have to be at least eight. This finishes the bound.

# Rank42, no-Fano M51/Y24: true independent-positive 339 supply for hooks, squares, and stars

Notation: F=W−99 genuine 123s, E with a positive edge, t the ordinary 444 count per signed phase, R=2(F−261−3t)−E remaining native 339s after the +2, triangle D_T, and negative-edge f+D_y+D_z baseline families. A 339 with at least two distinct positives all independent cannot belong to any baseline: the +2 family spends the full excess, D_T has the three positives forming a triangle, the last family carries its positive edge yz. A 339 with two positive units has either a third positive unit or a single negative double, by its excess 6 and the station equation. Every independent-positive 339 below is an actual member of this R. Different rules may charge the same w; their capacities must not be summed as though disjoint.

**Hook.** In a genuine f, let T=(p,z,z') be a PZZ triangle and q a different positive point adjacent to z. No outside vertex meets a triangle twice, so q misses p,z'. Write b=f−D_q (native neutral norm28). We have Σ_T b=2 since Σ_T f=1 and D_q sums to −1 on T. Thus w=D_T−b has charge three and norm 39+28−2·14=39 (D_T·b=7Σ_T b). It is zero on p and z, one on q and z', which are not adjacent, and every other positive would have to be an original f-negative avoiding q and the entire T (there is room for at most one). Its positive shore is therefore independent. For fixed w, each T has at most one possible q: b=D_T−w has a negative double at q; a native 028 has at most one negative double since adding D_q gives a norm23 field and a second negative double could not survive in a genuine field or station D_x. Equivalently w has at most three positive sites, so two possible exterior q touching T would force two negative doubles in the same b. For unit w each of its three independent positives has ten negative neighbors, hence only four zero neighbors. Its neighborhood is a matching, so at most two PZZ triangles pass through that positive. Thus at most 6 inverse hooks per such w. For w with its two positives and unique negative double x, x is a common neighbor of both. Once the ordered pair (q,z') is fixed, its required common zero z must be their other common neighbor; T is the line through z,z', and f=D_T+D_q−w. At most two inverse hooks for double w. Consequently
    Σ_f Σ_{T=PZZ} Σ_{z∈T∩Z}(d_P(z)−1) ≤ 6R.
This counts the ordered hook (including which zero and which extra positive) exactly once.

**Missing-pair square.** Suppose a pair of nonadjacent P points has both common neighbors in Z. Their four-point set S induces a square (the two zero common points cannot be adjacent, since an adjacent pair has only one common neighbor). Then D_S has norm 60, charge four and D_S·f=7·2+8=22. Hence w=D_S−f has charge three, norm39. It is zero at the two old positives and one at the two zero vertices; any further positive is an f-negative avoiding S, and there can be at most one more. It again has independent positive shore. Given w and the unordered pair of its formerly zero positives, their two common neighbors determine the entire square and then f. Thus such square flags across all genuine 123s number at most 3R (at most one per double w).

**Missing triple star.** A zero z with ≥3 positive neighbors cannot see the endpoints of a positive edge, since its cap in a genuine marked 123 is negative. Choose any three of those positive neighbors and let S be their induced 3-star with z. D_S has norm74, D_S·f=7·3+8=29, so w=D_S−f is charge3 norm39, with all three leaves positive: every leaf has value 2−1=1. Hence those leaves are the full positive set, independent. A fourth positive neighbor of z would give w=−2 there (it sees no leaf, since the original positive edge is unique/had negative cap); in fact seeing any leaf only makes w even smaller. This cannot coexist with three positive units by the excess budget. Thus d_P(z)≤3. Given w's three leaves, at most one z sees all of them since any two zeros share at most two neighbors. This gives at most R zero triple-neighbor flags over all genuine 123s.

**Clean marked fields have only six 23-site active cores.** Let A={0,1} be the primary edge and X the four other positives {2,3,4,5}. Four negative points have d_P=3, the remaining 13 have d_P=2. The former pair into the two negative edges, and if f is clean (PNN=0), each such edge cuts P into complementary triples of its positive neighborhoods. The two resulting unordered partitions are different, since three common neighbors are impossible. The positive-pair second moment consumes 25 of the total 29 on N, leaving four units of pair count in Z. For a primary endpoint x there are 9 positive-pair common-neighbor incidences through x; its seven negative neighbors contribute 7+2=9, the +2 from meeting one triple site in each complementary pair. An isolated positive likewise has a residual 10−(6+2)=2. Therefore the zero shared incidence has degree two on each of the four isolated positives and zero on the two primary endpoints, counting a neighbor of degree k with weight k−1. A degree-three zero would fill degree two on three of the isolated positives, leaving a single remaining overlap pair which cannot give degree two solely to the fourth. Thus the four shared zero stations all see exactly two positives, and as pairs on X they form either a simple four-cycle or two doubled edges. In the latter case each f consumes two distinct missing-pair-square flags above, so at most floor(3R/2) such fields. In the former case there is no automatic square flag. Once the two partitions and the four residual pairs are chosen, the 13 remaining negative pairs have multiplicities forced by the pair codegree table (2 except 1 on A). Test degree, all codegrees inside the 23 sites and quotient by the 48 permutations preserving A. Six survivors:

```
   Complement-pair representatives    Residual positive pairs (as six-bit masks)
   ( 7,13)                            (20,24,36,40)     cycle
   (13,14)                            (20,20,40,40)     doubled
   (13,14)                            (20,24,36,40)     cycle
   (13,21)                            (12,20,40,48)     cycle
   (13,21)                            (12,24,36,48)     cycle
   (13,21)                            (24,24,36,36)     doubled
```
A mask v in the first column represents its pair with 63−v. These are necessary 23-site cores, not complete graphs. The enumeration can be replayed by the code below (NumPy can be omitted from the import). Its slightly larger preliminary iteration explicitly checks and discards the three-plus-two formal possibility as well. Single-sided integer exterior-column conditions have zero-hook feasible control cases, not full completions; no blanket clean-field hook lower bound follows yet.

```python
from itertools import combinations,combinations_with_replacement,permutations,product
from collections import Counter,defaultdict

def msk(inds):return sum(1<<v for v in inds)
def bits(w):return [i for i in range(w.bit_length())if w>>i&1]
P2=sorted(msk(c)for c in combinations(range(6),2));P3=sorted(msk(c)for c in combinations(range(6),3))
L=[m for m in P3 if m<63-m]
PER=[]
for a,b in product(permutations(range(2)),permutations(range(2,6))):
 p=a+b;PER.append([msk(p[i]for i in bits(m))for m in range(64)])
def canon(A,Z):
 return min((tuple(sorted(min(p[s],63-p[s])for s in A)),tuple(sorted(p[s]for s in Z)))for p in PER)
def inventory():
 seen=set()
 Z4=tuple(combinations_with_replacement(P2,4));Z3=tuple((u,v)for u in P3 for v in P2)
 for A in combinations(L,2):
  if A!=canon(A,())[0]:continue
  trip=[v for a in A for v in (a,63-a)]
  for Zc in (Z4,Z3):
   for Z in Zc:
    if any(z==3 or z&3==3 for z in Z):continue # root positive pair's cap must be negative
    if any(z.bit_count()==3 and z in trip for z in Z):continue
    if len(set(Z))!=len(Z) and any((z.bit_count()>2 and Z.count(z)>1)for z in Z):continue
    pair=[2-int(b==3)-sum(b&h==b for h in (*trip,*Z))for b in P2]
    if min(pair)<0:continue
    N=tuple([*trip,*[b for b,k in zip(P2,pair)for j in range(k)]])
    if any(sum((m>>i)&1 for m in N)!=6+int(i<2)for i in range(6)):continue
    K=canon(A,Z)
    if K in seen:continue
    seen.add(K)
    B=[0]*23;B[0]=2;B[1]=1
    for i,s in enumerate(N,6):
     B[i]=s
     for j in bits(s):B[j]|=1<<i
    for i in [6,8]:B[i]|=1<<(i+1);B[i+1]|=1<<i
    if any((B[i]&B[j]).bit_count()>2-((B[i]>>j)&1) for i,j in combinations(range(23),2)):continue
    yield K,tuple(B),N,tuple(Z)

ls=list(inventory())
assert len(ls)==6
print([k for k,b,n,z in ls])
```
## Optional extension to every marked field, without PNN=0
The method above also enumerates the two endpoints of each of the two matched negative edges as *arbitrary* three-subsets of positive points meeting in zero or one, with four different triples. The overlap of an adjacent negative pair cannot exceed one by λ; a positive in their overlap is precisely their common-neighbor cap. The remaining positive-pair codegrees determine 13 ordinary pairs in N from the two triple pairs and the degree-two/three zero patterns. At positive point i in the primary edge or its four-point complement the residual weighted degree after those 13 two-blocks is 4−2[i primary]−(# of negative triples containing i), by the same double incidence calculation. Enumerate all 4-pair or triangle-plus-pair zero patterns meeting this degree and the individual pair caps; then quotient exactly under the permutations of P preserving its edge. Only 192 necessary full 23-site cores remain: 6 with no PNN, 38 with one, 148 with two. The counts are for a relative one-field active core, *not* graph existence. Below, append to the preceding code and run.

```python
def general():
 def maskp(t):return tuple(sorted(tuple(sorted(b))for b in t))
 QQ=[];seen=set();out=Counter()
 def zposs(deg):
  @cache
  def lists(i,r,pairs):
   if i==len(P2):return ((),) if not any(r) else ()
   b=P2[i];i0,i1=bits(b);n=min(r[i0],r[i1],pairs,2-int(b==3));s=[]
   for l in range(n+1):
    v=list(r);v[i0]-=l;v[i1]-=l
    if any(v[k] and not any(c>>k&1 for c in P2[i+1:])for k in range(6)):continue
    s.extend([(b,)*l+x for x in lists(i+1,tuple(v),pairs-l)])
   return tuple(s)
  z=list(lists(0,deg,4));z +=[(h,k)for h in P3 for k in P2 if all(2*(h>>i&1)+(k>>i&1)==deg[i]for i in range(6))];return z
 from functools import cache
 zposs=cache(zposs)
 allpair=tuple((x,y)for x,y in combinations(P3,2)if (x&y).bit_count()<=1)
 for a,b in combinations(allpair,2):
  if len(set(a+b))!=4:continue
  ag=tuple(sorted((a,b)));tr=a+b
  ac=min(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in ag))for p in PER)
  if ac!=ag:continue
  deg=tuple(4-2*(i<2)-sum(v>>i&1 for v in tr)for i in range(6))
  if min(deg)<0 or sum(deg)!=8:continue
  for Z in zposs(deg):
   if any(z&3==3 for z in Z):continue
   pair=[2-int(b==3)-sum((b&h)==b for h in (*tr,*Z))for b in P2]
   if min(pair)<0:continue
   N=tuple([*tr,*[b for b,k in zip(P2,pair)for j in range(k)]])
   key=min((tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in ag)),tuple(sorted(p[m]for m in Z)))for p in PER)
   if key in seen:continue
   seen.add(key)
   B=[0]*23;B[0]=2;B[1]=1
   for i,s in enumerate(N,6):
    B[i]=s
    for j in bits(s):B[j]|=1<<i
   for i in [6,8]:B[i]|=1<<(i+1);B[i+1]|=1<<i
   if any((B[i]&B[j]).bit_count()>2-(B[i]>>j&1) for i,j in combinations(range(23),2)):continue
   assert len(N)==17 and all(sum((m>>i)&1 for m in N)==6+(i<2)for i in range(6))
   yield key,B,N,Z

raw=list(general());assert len(raw)==192
print(Counter(sum(bool(x&y) for x,y in K[0]) for K,B,N,Z in raw))
```

Independent standard-library enumeration reproduced the six clean representatives and generalized 192 marked-core distribution (0 PNN:6, 1:38, 2:148). The arithmetic maps are hand proofs. No claim is made that the three residual flag rules have disjoint ranges, or that any of the abstract cores extend to the hypothetical host graph.
