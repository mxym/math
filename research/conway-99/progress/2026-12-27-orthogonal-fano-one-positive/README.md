# An orthogonal genuine 123 meets each Fano shore positively in at most one site

Zhang, Yongxian

At every rank, without any missing-shell assumption, let Y be an ordinary genuine signed-unit 123 and F any oriented physical Fano with Y·F=0. Then **each of F⁺,F⁻ contains at most one positive site of Y.** Thus the putative same-shore two-positive event is impossible, rather than merely forcing an additional true 123.

Let S be the union of the two Fano shores and W the 15 exterior sites blind to both. Write s=Y(S). The Fano equitable identity is Y(W)=3+3s. Orthogonality implies each shore sums to s/2, so s is even. If s≥2, W would require at least nine positive sites but Y has only six. If s≤−6 then S and W together have negative sum at least 21 in absolute value, exceeding the seventeen negative sites. Hence s∈{−4,−2,0}. For the two Hoffman fields h_η=−1_(W∪F^{-η}), η=±1, we have
```
h_η·Y = −3−7s/2.
```
The equalities follow equally from the physical 22-cocliques and Fano setup in the [inverse-cap ledger](https://github.com/mxym/math/commit/532eda803a5f1e7526edad220af7e6ce32628c77); their local content does not need its no-026 incidence assumptions.

* If s=−4, h_η−Y has charge one and norm 22+23−2×11=23. Its coordinates are at most +1. The [ordinary 123 classification](../2026-12-22-123-ordinary-edge-stock/README.md) therefore makes it genuine: every nonunit has a positive double or triple. In particular Y cannot be positive anywhere in either cap, which would give a negative double. There are no positives on S∪W.
* If s=0, H=Y+h_η has charge three and norm 23+22−6=39, and cannot have two negative doubles. Indeed if H(z)=−2 then the station shift H+d_z has charge four, norm 39+23+2(7(−2)+6)=46, and value +1 at z. This positive site uses the entire excess in Σ(H+d_z)_i((H+d_z)_i+1)=46−44=2, so all other entries are 0 or −1. Another negative double in H could not have been increased by d_z away from z. Thus each cap W∪F^{-η} contains at most one Y-negative site. In particular each Fano shore contains at most one Y-negative site; its signed sum is zero, so it contains at most one Y-positive. More precisely, writing m=|Y⁻∩W|, we have |Y⁺∩W|=3+m and m+|Y⁺∩F^η|≤1 for each sign.
* If s=−2, suppose i,j are two positives on F⁺, reversing F first if needed. The [rank-free same-shore transformation](https://github.com/mxym/math/commit/c308774847e1039fa932f3844de36e67b0cb842c) gives the genuine 123 T=d_i+d_j−Y−F, orthogonal to F and still positive at i,j. A station on F has four neighbors on S, so d_i(S)=d_j(S)=3−4=−1; F(S)=0. Consequently T(S)=−2−s=0, contradicting the preceding case for T.

The earlier conditional transformation and its injection remain correct; the premise of that particular same-shore ticket never occurs in a real graph. In a physical model one should forbid the event, not use it as positive stock. The cross-shore station swaps involving one negative and one positive are a different condition.
