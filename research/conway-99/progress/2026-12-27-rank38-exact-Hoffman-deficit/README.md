# Exact paid-edge and degree-defect ledger for ordinary native/Fano/Hoffman receipts

Zhang, Yongxian

Work on either rank-38 fourth-entry support without true 125, assume L≥2 physical Fano lines, and use the already proved [Hoffman extra receipts](../2026-12-26-hoffman-fano-extra-123/README.md) and [reflected positive edge receipts](../2026-12-26-rank38-reflected-123-receipts/README.md). With U true charge-one 123s let e be the edge count of their ordinary graph under Fano translation, **not** the number E of positive edges inside native 123 fields. Let N be the genuine native population, P its Fano payments, A₂ those payments with positive overlap two, B the zero-product pairs with Y(S_F)=−4. Write C,C_H for the physical reflected translated and reflected Hoffman targets counted in the second reference. Define B₀⊂B to be the pairs whose two primary Hoffman targets share a positive edge, and also write B₀ for their number.

**Exact components.** In addition to the disjoint native stars, the following form whole connected components in the true 123 graph:
- A₂+C+C_H−2B₀ isolated vertices;
- B+B₀ isolated two-vertex edges.

Specifically, primary A₂ caps and every counted reflected translation are isolated; the two caps at each B form one isolated edge; and reflected caps contribute an isolated edge precisely for a shared-positive-edge B pair, being isolated otherwise. Consequently one can delete exactly
```
N+P+A₂+2B+C+C_H  vertices;    P+B+B₀  edges.
```
In particular e≥P+B+B₀, independently of which remaining components survive. These are counts of disjoint genuine objects, not an unwarranted addition of possibly intersecting coupon pools.

**Why no other Fano direction can enter.** For a native Y and any station d_p, their products with all Fanos are zero mod seven. A cap field h_η=−1_(W∪F^{-η}) has h_η·F=7η and h_η·K=η(F·K)/2 for any distinct physical Fano K (η=±1). Translation or reflection receipts have nonzero phase ±F or ±F/2 on the other lines: |F·K| is 2 or 4, nonzero mod seven. Hence the only possible translation edge incident to any of these nonnative receipts is along its own line F. Along F a field with absolute product 7 surely pays, and others do not.

**Individual transfers.** Orient each paid F so Y·F=7. Primary A₂ cap V=h_+−Y has V·F=0, so is isolated. At v=0 in B both V_η=h_η−Y exist, V_η·F=7η and V_+−V_−=F; they form an isolated K₂. Fix a positive edge pq of a genuine receipt and write R(V)=d_p+d_q−V; d_p·F=7F(p).
1. If V=Y−F and the positive edge is counted by C, at least one endpoint is a Y-zero where F=−1. Two F-negative endpoints cannot be adjacent because the F-minus shore is independent. The other endpoint must be an old positive outside the support of F (sign agreement of a genuine paid translation). Thus F(p)+F(q)=−1, V·F=−7 and R(V)·F=0: the reflected translation is isolated.
2. The positives of any primary cap V_η are negative Y sites outside the cap. For a paid A₂ cap, no such negative can lie on the F-positive shore (the original translation has no opposite-sign overlap), hence all positive edge endpoints are outside supp F and R(V)·F=0.
3. For a zero-product B cap V_η the positive edge has k=0 or1 endpoints on supp F, all on F^η since the other shore is inside the cap and each shore is independent. Then R(V_η)·F=7η(k−1). If k=1 the reflected target is isolated. If k=0 both endpoints remain positive in V_{−η}=V_η−ηF, so pq is also its unique positive edge. Conversely if k=1 the positive support endpoint ceases to be positive under this translation, so pq is not shared. In the k=0 case R(V_η)−R(V_{−η})=−ηF and the reflected pair is an isolated K₂. No uncounted phase or reflected edge is presumed genuine; the two cited incidence theorems establish distinctness across source pairs, orientations, and the old/reflected pools.

Write U' and e' for the residual counts above. The [rank-38 no-026 defect bound](https://github.com/mxym/math/commit/fe0b4271210a786b5d21b85a8307193d3735bc0b) then applies unchanged to the residual graph: 2e'≤3U'−ceil(U'/63), or denominators 31/15 for at most seven/five Fanos. This separates *actual* lower spending P+B+B₀ from internal-native-edge or mere label counts. Previously published fourth/no125 221-coordinate prices contain U and E, not e: without an independently derived lower bound on these receipts on a particular face this result alone does not settle that face.
