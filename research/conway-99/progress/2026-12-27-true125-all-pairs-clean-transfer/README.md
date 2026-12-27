# A joint integral transfer for two genuine 125s at a common clean square endpoint

Zhang, Yongxian

Let two distinct genuine charge-one, norm-25 fields be y,y' in an SRG(99,14,1,2). A *common clean endpoint* is a vertex on which both fields are negative, have the very same two positive neighbors, and are zero at every other neighbor. It includes, but is not limited to, an endpoint reported as clean by both fields at the same signed square. A clean vertex with one field only is not being counted. Each such endpoint determines at most one common signed square as its two positive neighbors fix the diagonal. The result is rank free.

Set Δ=y−y', w=|Δ| pointwise, S=supp Δ, j=Σw/2, t=7−|P(y)∩P(y')|, and r=#{v: |Δ(v)|=2}. Here j is a half **one**-norm, not a half quadratic norm in the crossed case. On the positive and negative shores of Δ form e+ and e− by summing w_i w_j over the unordered internal graph edges of the respective shore. Put e=(e++e−)/2. This is an integer. For i in S let d_i be the sum of w on its same-sign neighbors and b_i=max(y_i,y'_i)∈{0,1}. Define C=Σ_{i∈S} binom(d_i+b_i,2), and B0=Σ_{i∈S}(d_i+b_i−1).

If both fields share m clean endpoints, then for **every** k=0,...,m,
```
(k−j+5)^2 ≥ 7(t+e+1) − 4j + 2r + C.                         (1)
```
For k=1 there is a further test retaining the entire 14-neighbor row. Define φ_n(s)=min Σ a_i(a_i+1)/2 over n integers of sum s, with φ_0(0)=0: by convexity they split between floor(s/n) and ceil(s/n). Then
```
(6−j)^2 +4j−7−7(t+e)−2r
  ≥ C + φ_14(2j−26) + φ_(84−2j+r)(9j−96−B0).               (2)
```
These tests apply to **every field pair**, also when one or both types of ±2 crosses occur. They do not upper-bound all 125s using a square by seven.

## Exact transforms and where the squared price comes from

Write K=3I−A and d_v=K e_v. Then K²=21I−7A+2J and Kx=7x+2c·1 for a charge c field x of sum −11c. A row of K has sum −11. Define
```
q=(y+y'+Kw)/2+1,              z=(y+y'−Kw)/2−1.
```
These are integer fields: Kw≡KΔ≡7Δ≡y+y' mod 2, and K kills the 3-eigenspace. Their charges are j−8 and 10−j. They are independent of exchanging y and y'. Their exact square norms are
```
q²=102−29j+2j²+14t−14e−4r,     z²=146−23j+2j²−14t−14e−4r. (3)
```
Here ||Δ||²=||w||²=2j+2r and w·(y+y')=4t−2j: the crossed sites contribute zero to the latter and delete the same number of exclusive positive and negative single incidences. The total weighted edge sum across the two shores is 4(j+r)+2e by AΔ=−4Δ. Computing it by one shore at a time gives 2e+ +4Σ_{Δ_i>0} w_i²=2e− +4Σ_{Δ_i<0} w_i². The two sums of w_i are equal; the square-sum difference is twice the difference of the numbers of double sites. Hence e−−e+ is a multiple of four, proving the asserted integrality. In particular wᵀAw=8e+8(j+r). Substitution using K² gives (3).

On the support, (Kw)_i=−w_i−2d_i from the neutral row; thus z_i=d_i+b_i−1. At any clean endpoint v the full closed star agrees, so w vanishes there and z_v=−2. All common clean endpoints are independent because each is isolated in the negative shore of y. For k of them put D=Σd_v and L=z+D. Their entire stars miss S at the centers' neighbor sets, so L|S=z|S, while L_v=1 at all k centers. Use D²=23k+2k(k−1), z·D=k[−14+2(10−j)], and the exact charge of L, namely 10−j+k. It follows that the total integer defect off the k centers is
```
Σ_(v not a center) L_v(L_v+1)/2 = (k−j+5)^2+4j−7−7(t+e)−2r.
```
The summands on S supply C, all others are nonnegative, proving (1). At k=1, L at the chosen root equals one; its 14 neighbors sum to −4−2(11−j)=2j−26. The leftover 84−|S| coordinates sum to 9j−96−B0, proving (2).

## Small physical differences

For a unit 016 difference (j=8,e=r=0), let U,V be the two eight-shores, H its eight exterior height-two sites and Z its eleven blind sites. The physical 016 deck and its [two 127 shifts](../2026-12-27-true-016-edge-transfer/) are used only in this subsection. On U as on V, q is +1 on the t selected sites, zero elsewhere; z is zero on the selected sites, negative on the others. Outside S the two 125s agree, and q=y+1−h, z=y−1+h, where h is the common number of neighbors on each shore. From q²=14t−2, z²=90−14t and charge floors we get t=2,3,4.

* At t=4, **at most one common negative blind vertex in the entire graph**, regardless of cleanliness. At two such m,n the charge-four z+d_m+d_n has norm 44 if they are nonadjacent, but has a positive entry at m; if adjacent its norm is only 30. Both are impossible. A single blind negative m gives the genuine 337 z+d_m with m positive: it has charge three and norm 37, no positive double by its defect, no negative double because adding its station would give charge four of norm 44 with a positive entry. Thus at most one same-clean-end signed-square incidence is supplied by this pair.
* At t=3, each of the number d0 of common positives on Z and c2 of common negatives on H is at most two. They are the positive and negative double sites of neutral q of norm 40. Two doubles of one sign cannot be adjacent (the two-station shift costs only 20 at absolute charge two if adjacent); three pairwise independent same-sign doubles would shift to absolute charge three, norm 37, with three entries opposite its total sum, which needs ≥39. Writing c0 for common negatives on Z and d2 for common positives on H gives c0+d2=1+d0+c2 from (3) or the dot of the 127 shift with y. Thus the number of simultaneous clean endpoints is at most 5−d2.
* At t=2 with **no genuine 026**, at least one of d0,c2 is nonzero, each is at most one, and if both occur their sites are adjacent. Indeed neutral q has norm 26. Shifting any one double gives an actual signed-unit 121 of one or the other sign since the new norm is 21. A second double of the same sign cannot be corrected by that shift and a double of opposite sign must be adjacent. If d0>0, its pivot v is blind, hence R=d_v−q is a genuine charge-one 121 with both selected pairs on its negative shore. That shore is independent, so the 2×2 selection in U×V has **zero internal cross edges**, just 20 of the 784 labeled 2×2 choices on the physical 016. In this layer c0+d2=7+d0+c2. The conversion produces an actual 121, not a blanket bound on how many inverse pairs it pays.

For j=10 (020 signed-unit difference), t+e=5 or 6 gives at most 3 or 2 common clean endpoints respectively by (1). For j=11 (022 signed-unit), t+e=6 or 7 gives at most 3 or 2 respectively. These are per field pair. Other layers need not satisfy those same numerical caps. No entire support, rank, or eight-field square pencil has been excluded.

The verification program checks the independent coefficient calculation including crossed sites, the exact integer local-star convex price, the low-shell consequences and the 2×2 census. The graph assumptions in the proof are not inferred from sampling.