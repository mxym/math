# Raw 135 isolated positive edges and the full 337 far-edge moment

Zhang, Yongxian.

**Scope.** Work in the graph-wide ledger, or in a fixed maximal extension in which both true 026 and 121 are absent. All counts below are literal, unordered on pairs and reversal-identified on paths. No rank or negative-triangle assumption. Use the [all-raw135 positive P4–337 cross-private edge bijection](2026-12-22-337-crossed-edge-raw135-bijection/README.md). No population cutoff follows without a further independent inventory.

A raw 135 has values in {−2,−1,0,+1}, with m=0,1,2 negative doubles. If m=2 the two double sites are nonadjacent old positive roots P={p,q} of a uniquely determined true 337 b and f=b−D_P. This is the published raw 135 double profile ([proof](2026-12-20-conway-135-double-profile/README.md)). For each b the two common neighbors H of p,q are negative, the private zero neighbors Zp,Zq number 4 per root, and K=H∪Zp∪Zq is the positive shore of f. Define a(b) to be the number of the four H–root link mates which are old private negatives; the other 4−a are edges of K between H and a private zero. Define γ(b)=e(Zp,Zq) and let F_b denote the 17 far negatives of b. The physical edge identity γ(b)=e(F_b)+a(b)−5 is established in [the grouped positive-edge budget](2026-12-21-135-grouped-337-positive-edge-budget.md).

Let E be the number of all positive edges of raw 135 fields, W the number of all positive induced 3-site paths, E0 the number of positive edges from the m=0 fields alone, and Tcap the number of positive edges marked with a physical −2 cap (one per ++,−2 triangle). Write B=#true 337, k2 for the number of positive components with exactly two sites in all raw 135, and Γ=Σ_b γ(b). Then
```
k2 = E0 + Tcap − 4B + Σ_b a(b).
Γ = 2W − E + E0 + Tcap − 4B + Σ_b a(b).
Σ_b e(F_b) = 2W − E + E0 + Tcap + B.
```

**Proof.** On all actual marked edges xy of raw 135 define the involution (f,xy) ↔ (D_xy−f,xy). The image is again raw 135: charge 2−1=1; squared norm 36+35−2·18=35. Its two entries at x,y are 2−1=+1. At an exterior neighbor adjacent to exactly one end the value is −1−f(v), and at the cap −2−f(v). Thus the marked edge is a two-site component in the **image** precisely when there is no negative double in f touching exactly one of x,y. It suffices to count input marked edges with this property.

* m=0: all E0 marked edges qualify.
* m=1: let p be the unique double. The field h=f+d_p has charge 2 and norm 34. Its positive singles are independent: if xy is positive in any raw 234, D_xy−h is neutral of norm 36+34−2(14+8)=26. Every raw 026 is either unit or comes from a 121 (both excluded). If p missed both x,y, the original positive entries at x,y would survive in h, impossible. The criterion therefore counts exactly the markers whose cap is p.
* m=2: by the partition of K the only positive edge patterns are H–private and cross-private, since each private near-zero deck is independent and H is independent. In the first case one old root sees just the H endpoint, and the other is cap; in the second both roots see just one endpoint. None qualifies. Exactly 4−a(b) of the edges of f have a double cap. Subtracting this from Tcap yields the first identity.

The full raw 135 positive components are paths of order ≤4; W=k3+2k4 and E=k2+2k3+3k4, whence k4=2W−E+k2. The preceding bijection assigns each positive P4 component to a unique cross-private edge of a real 337, so k4=Γ. Substitution and the physical γ formula give the next two identities.

**Normalization and caveat.** In the terminal rank38 stable W atlas, E=693·344·a782, W=8316·344·a2656, Tcap=693·344·a3656. E0 is not the raw adjacency count; it singles out the globally unit subpopulation and cannot be silently replaced by E. Counting E1+2E2 by raw 234 positive-root lifts gives another three-station equality but cancels Γ after one substitutes E2=Σ(e(F_b)−1). Thus the displayed identity is useful with an *independent* unit135 edge bound or independent far-edge stock; no tightening of B or elimination is asserted by itself.