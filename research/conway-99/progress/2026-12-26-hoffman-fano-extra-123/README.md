# Separate 123 receipts from the two Hoffman sets of a Fano line

Author: Zhang, Yongxian

At rank 38 without a genuine signed-unit 026, let N be the number of native genuine 123 fields, U the total naturally oriented genuine 123 population and L the total unoriented 014 (Fano) population. Assume L≥2 or that no native Hoffman set is present (H=0). For each pair (native Y, Fano line F) with nonzero product, orient F so Y·F=7, and let a=|Y⁺∩supp F|. Write P for the number of these pairs, A₂ for those with a=2, and B for the number of zero-product pairs for which the signed sum of Y on supp F is −4. Then
```
U − N ≥ P + A₂ + 2B.
```
This counts different real fields, not marked multiplicities. It applies to both fourth-entry no125 H0 supports and does not exclude either support alone.

**Sets and signed sums.** For a genuine Fano F, let S=F⁺∪F⁻ and W its 15 blind points. The two actual independent sets of size 22 are C₊=W∪F⁺ and C₋=W∪F⁻. Write h_±=−1_{C_±}, genuine charge-two fields of square 22; h₋−h₊=F, h₊·F=−7, h₋·F=7. For a different real Fano G the light/heavy support table (the real-Gram source in 6b13cb1e) gives W·G=0 in indicator notation: one point of each sign for a light pair, none for a heavy pair. Also |F|·G=0, and all common signs obey the sign of F·G. Hence
```
h₋·G=(F·G)/2,    h₊·G=−(F·G)/2,
```
each ±1 or ±2, never 0 modulo 7. Native fields have product zero modulo 7 with every ordinary charge-zero Fano. It follows that both h's are nonnative if L≥2. The alternative H=0 gives the same conclusion when L=1; L=0 is vacuous.

Let s=Σ_S Y and v=(Y·F)/7. The equitable blind equation gives Σ_W Y=3+3s (sum AY=−4Y−2 over W, using 3 blind neighbors on each wing and none on S or W). Thus for C with h·F=7η, η∈{−1,+1},
```
h·Y=−3−(7/2)(s−ηv).
```
For v=1, the ordinary payment geometry of a013e4b2 gives s=2a−7 with a=2 or 3, and precisely h₋ gives 11 when a=2. For v=0, the support sum is even and lies in {−4,−2,0}: a larger sum makes the blind set require >6 positives, and s≤−6 makes the disjoint S and W require ≥21 negatives. Both h's give 11 exactly when s=−4.

**Each such event gives a new genuine field.** Set Z=h−Y. It has charge one, square 22+23−2·11=23 and is nonnative, since h is nonnative and Y native. It is genuinely unit: no coordinate can exceed +1; a physical nonunit 123 must be a station with positive 3 or have a positive double, as in the ordinary-123 classification (2026-12-22-123-ordinary-edge-stock). This also shows no negative double occurred.

**No collisions among the new receipts.** If h_F−Y=h_G−Y′, take products with F modulo 7. The left side is 0; if F,G are different unoriented lines the right side is ±1 or ±2, impossible. On the same line the same h forces the same Y. The two opposite h's differ by ±F, which is nonnative at rank 38 (the native neutral shell has no Fano), whereas Y−Y′ is native. Thus no cross-side collision is possible.

**No collision with the original ordinary payment Z′=Y′−G** (G oriented so Y′·G=7; the ordinary payment pool is already injective, 3e200604). If Z=Z′, take products with F modulo 7. We get G·F≡0, hence G=±F. If h+G is the other Hoffman field of F, rearranging gives Y′=(h+G)−Y, nonnative, impossible. Otherwise G=ηF, the sign pointing away from the other h, and (h+G)·F=21η. Since |Y·F|≤7 we get |Y′·F|=|(h+G−Y)·F|≥14, impossible for a native 123. This covers both signs of the zero-product source. Adding the disjoint populations gives the result.
Independent mathematical review checked the ordinary norm-23 classification (absence of positive doubles implies unit), the two Hoffman-side pairings, all three payable (v,s,η) cases and the coset/angle separation from the original payment pool. The upper bound on available distinct nonnative 123s must pay all these disjoint actual receipts.
