# Adjacent double: at most 22 cube-bearing product-six pairs per difference

Inherit all notation, physical assumptions and the ≤36 proof from c02b5740b25de70df418d8ea60ce8183a039d4e1. In particular h=d_t−w and its reflected mate h′=d_s+w have exactly two negative edges each. There are at most two completions per private owner coloring.

(1) No potential freedom cycle. When the far D–R matrix has at most ten edges the already-verified 4×4 enumeration gives ≤11 admissible unordered far colorings. If it has at least eleven edges then Σ_{d∈D}deg_{N(h)}d≥3, since e(D,R)=8+Σdeg_{N(h)}d. Out of two negative edges at least one has both ends in D, and the symmetric assertion gives an edge entirely in R. These same-sign end pairs must each be assigned opposite owners. Up to global swap one has at most two ways to choose a balanced D coloring separating a prescribed D pair, and four oriented R colorings separating a prescribed R pair. In this case ≤8. Hence ≤11 private colorings.

(2) A potential cycle exists. It uses ≥1 near mate in each wing. If there were ≥2 in either wing, the count of Y mate edges plus empty mate pairs in the six t-wing private axes (equal in number to its Z mates) would exceed h's two available negative edges. Thus exactly one Y–Y and one Z–Z mate exist in total. The potential cycle must be the four vertices of these two mates: its cross-wing matching has to join their ends. The Y mate and the t-wing empty mate exhaust the two negative edges of h, the analogous two exhaust those of h′; no other same-sign singleton edges can exist. Indeed every w-positive singleton belongs to N(h), the only h-negative edge between positive singles is the Y mate (the other empty mate has w=0), and symmetrically for the negative side. Every D vertex therefore has two R neighbors and two additional opposing neighbors in Z; every R has two D neighbors and two in Y. The two Z points of the cycle have two far D neighbors each, and those two pairs partition D: an adjacent pair already has its common neighbor t and cannot have any other. Thus every D has exactly one neighbor among the four other Z, called healthy. Each healthy Z has two opposing single neighbors (d=0,η=1), at most one near and therefore at least one far. There are four healthy points and precisely four remaining D incidences; this is a matching D–Z_healthy. Symmetrically obtain a matching Y_healthy–R. Each healthy point has exactly one opposing near neighbor, necessarily from the healthy opposite wing since the cross matching is spent on the cycle vertices. This gives three consecutive perfect matchings D—Z_healthy—Y_healthy—R. On all three, the two singleton owners must agree, since d−η+c=−1+c=0 at a healthy point. The D to R bijection therefore preserves owners. There are at most three unordered far colorings (the three partitions of D into two two-sets; all R colors then prescribed). The one possible free cycle at most doubles this to six private colorings.

Thus across both cases ≤11 private colorings, or **22 incidences per adjacent-double direction w**. The nonadjacent bound is unchanged, so K6≤22E+840F. The fully cube-free demand now costs 540U+512E+19740F−540(G020−11844); price this in the original 144 coordinates separately.

## Whole final-seven-face direct high-angle demand

Using the physical identity for E in [ordinary 123 edge stock](2026-12-22-123-ordinary-edge-stock/README.md), apply the original 144-coordinate exact dual to
[
Z=540U+512E+19740F-540(G020-11844).
]
The signed rational price uses 71 equality rows and 65 nonnegative rows in the same domains as the prior [138/166 matching proof](2026-12-22-last-seven-138-and-166-high-matchings.md). It gives

```
Z <= 203333647716792674581001214518749735283796
     /743566440013265144465478307104801629
  < 273458 .
```

Substituting into the total demand derived in the cost-28 cube bound, and using integrality, gives **H_hi + 9 P1 + 28 P2 >= 134783 + 72 B**. In this definition H_hi counts only physical direct five-site flags of products 7,9,10,12,13; P1/P2 are the physical four-line inventories. There is no remaining cube-incidence term in the inequality, nor any auxiliary low-/high-angle subfamily hypothesis. This necessary positive lower bound concerns the final exact seven-type rank38 palette only, not a complete exclusion of that palette.

### Reproduction

Use the seven SHA-pinned inputs of the [137 verifier](2026-12-22-last-seven-137-disjoint-intermediate-high-pairs.md), exactly as previously used by the 138/166 certificate, and the [new verifier](2026-12-22-cubical-six-22-and-high-demand.py) in this folder:
```sh
python3 2026-12-22-cubical-six-22-and-high-demand.py verify.py atlas.json.gz unres.json.gz convex.json.gz certificate.b64 verify-516.py verify-5922.py
```
Independent replay passed `PASS: high direct/diagonal >=134783+72B` with the same exact rational value above. No numerical optimizer is required.
