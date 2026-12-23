# Distinct Fano blind sets meet in at most six; the true 135 lift is injective when 026 is absent

Zhang, Yongxian

For two distinct actual unoriented Fano lines, let `w` count their common blind sites, `u` their common signed-support sites, and `t` the blind sites of either meeting the other's signed support (equal in both directions). Use the rank-free identities `2w=3u+5t−12` and `Σ H_ij=4w+4t+u` from the nine-blind inversion proof (f004aefd). Here H is the 2 by 2 matrix of pairwise intersections of the four actual Hoffman 22-sets obtained by adding either signed shore to each line's blind set. Its rows and columns satisfy the **rank-independent** seven-pair theorem under “Roots and pairs of independent sets” in `research/conway-99/marked-coset-shells/README.md` (not the subsequent assumption that the roots belong to one integral extension). Indeed, for any other Hoffman 22-set meeting the signed shores in a≥b stations, it meets the blind set in 3(a+b)−6 stations by its neighbor equation; either b=0,2≤a≤5, or 1≤a≤3,b=1. The unordered pair of intersections with the two endpoints is in {(1,1),(0,2),(3,6),(6,10),(9,14),(4,5),(7,9)}. All four actual Hoffman endpoints are distinct by the unique intersection-15 partner theorem in the same source.

Both the signed Fano inner product (absolute value ≤4) and each signed-shore intersection (size ≤2) are bounded unconditionally by the rank-independent Fano triple-closure statement at the beginning of `unpublished-neighbor-sieve/rank36-one-original-fano.md`. The inner product is the alternating sum of H. Put i=|F_+∩I_G| and j=|I_F∩G_+|, so the other two counts are t−i,t−j. Entry by entry, H minus w and the corresponding two one-sided blind occupancies is exactly one of the four signed-shore intersection sizes. In particular each difference is an integer from 0 to 2. The supplied standard-library verifier exhausts all 2×2 tables, w=0..15,u=0..8,t=0..14 and i,j=0..t. The following is a necessary table, not an existence assertion.

| Sorted four intersections | possible (w,u,t,absolute dot) |
|---|---|
| 0,0,2,2 | (0,4,0,4) |
| 1,1,1,1 | (0,4,0,0) |
| 3,6,6,10 | (3,1,3,1) |
| 4,4,5,5 | (2,2,2,2), (3,6,0,2) |
| 7,7,9,9 | (5,4,2,4) |
| 7,9,9,14 | (6,3,3,3) |

Thus universally w≤6. If no genuine 016 exists, w≤5; if no genuine 026 exists, w≤3. Indeed two actual 22-set indicators with intersection k have genuine unit neutral difference of norm 44−2k. The w=6 row forces k=14 and k=9; the w=5 row forces k=9.

Now let b,c be actual 337 fields at ordinary half-distance 7 with different positive pairs sharing a root. Their Fano difference line has blind set I. On the no026 face their lift to a unit charge-one norm-35 field z is forced by f004aefd. Its 12 positives include nine members of I; its positive induced graph is a star with 0 to 3 leaves and an optional separate edge, the other sites isolated. If the same z arose from two Fano lines, the two 9-subsets of its 12 positives would share at least 6 blind sites. This violates w≤3. For one true Fano line, its two endpoint Hoffman indicators determine **the unordered pair {b,c}** by subtraction from z. No root, orientation, or flag multiplicity is used in this inverse. The number of these actual different-positive-pair r7 edges is therefore at most the actual number of eligible unit 135 fields, each at cost one, all ranks and with only no026 assumed. More generally for lifts known to be unit even when 026 exists, no016 gives the same one-source price. Without either absence, distinct lifts at one z must have disjoint complementary triples inside its 12 positives (w≤6), hence at most four even without either absence. These claims are for this unit-lift class, not arbitrary nonunit norm-35 transfers.

Independent exhaustive replay using the seven-pair list produced exactly the six sorted intersection tables above (including w=5 patterns 7/9/9/7, and w=6 patterns 7/9/9/14). Here is the dependency-free checker:

```python
from itertools import product
E={(1,1),(0,2),(3,6),(6,10),(9,14),(4,5),(7,9)}
E |= {(j,i) for i,j in E}
tab={}
for a,b in E:
 for c,d in E:
  if (a,c) not in E or (b,d) not in E: continue
  # At most four absolute Fano dot product (rank independent).
  v=abs(a-b-c+d)
  if v>4: continue
  for w in range(16):
   for u in range(9):
    for t in range(15):
     if 2*w!=3*u+5*t-12 or a+b+c+d!=4*w+4*t+u: continue
     for i,j in product(range(t+1),repeat=2):
      ns=(a-w-i-j,b-w-i-(t-j),c-w-(t-i)-j,d-w-(t-i)-(t-j))
      if all(0<=x<=2 for x in ns):
       tab.setdefault(tuple(sorted((a,b,c,d))),set()).add((w,u,t,v))
expect={(0,0,2,2):{(0,4,0,4)},(1,1,1,1):{(0,4,0,0)},
 (3,6,6,10):{(3,1,3,1)},(4,4,5,5):{(2,2,2,2),(3,6,0,2)},
 (7,7,9,9):{(5,4,2,4)},(7,9,9,14):{(6,3,3,3)}}
assert tab==expect
for x in sorted(tab): print(x, sorted(tab[x]))
print("PASS necessary table; universal w<=6; no016 w<=5; no026 w<=3")

```
