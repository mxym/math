# True and nonunit direction prices for the 337 slot forest

Zhang, Yongxian

Assume only SRG(99,14,1,2). As in 5e484c0, at an eligible slot (p,Q) consider two 337s b,c of half-distance r, δ=b−c, H=b+c−D_Q−2d_p. They have neutral costs 2r,76−2r. After the r≤14 edges have been contracted, a forest of the remaining components never pays the same (p,signed H) or the same (slot,unoriented δ) twice. We bound the number of physical receipts of each direction, not the number of actual source pairs.

## Signed complement H, r≥21

Write H²=2u, 10≤u≤17. Both ±3 are impossible: subtracting the signed site translate would produce charge ±1 of norm ≤34+23−42<21. Let k count its absolute doubles, d_± their sign counts, m=u−k the equal integer mass on each sign and n=2u−3k its support size. At each signed site x let s_x=|H_x| and let a_x be the total absolute weight among neighbors of x of its own sign. The opposite weight is 4s_x+a_x from AH=−4H. Outside the support, let j_x be the equal positive and negative neighbor masses. E denotes the sum of weights s_xs_y of all same-sign edges (both shores); L=Σ_signed binom(a_x,2). Set T=Σoutside binom(max(j_x−1,0),2) and n₀=#{outside j=0}. Then
 n₀+T+(5/2)E+L+Σ_signed(s_x−1)a_x=m²−19m+99−k.

Indeed writing v=|H|, the opposite-edge weight is 4u+E by HᵀAH=−8u. The SRG relation A²=12I−A+2J gives ||Av||²=16u+8m²−4E. Its signed-site entries are 4s_x+2a_x and its zero-site entries 2j_x. Subtract the signed squares, using Σs_x²=2u and Σs_xa_x=2E, to get Σoutside j²=2m²−4u−9E−Σa_x². The first moment is Σoutside j=10m−Σa_x. The identity follows from n₀+T=(99−n)−Σj+Σbinom(j,2). Also E is even: if E_± denote the individual same-sign weighted edge totals, use the opposite weight on both shores to get E_+−E_−=−4(d_+−d_−), so E≥4|d_+−d_−| and is even.

Each usable root has four +1 near and four −1 near, in mate pairs, hence j=4 and it consumes three units of T. The root sum inequality of 5e484c0 reads 2(H²−20)=Σfar(2H_y²+s′_yH_y), where s′_y is its two near parents' sign sum. All terms are nonnegative; each double contributes at least 4. Thus k≤u−10, m≥10. Moreover each candidate root consumes four different edges between +1 and −1 sites, disjoint across roots because each edge has one triangle. Of the total opposite-edge weight 4u+E, at least 16k−4d_+d_− lies on edges incident with a double: each double has incident opposite edge weight 2(8+a)≥16, and each oppositely signed double-double edge was counted twice by weight 4. Consequently the number N of possible roots obeys both
  3N≤m²−19m+99−k−(5/2)E,     4N≤4u+E−16k+4d_+d_−.
Maximizing these two necessary bounds over d_++d_−=k and even E≥4|d_+−d_−| gives the following integer upper bounds, by increasing k from 0 to u−10:
  H² 20: 3
  22: 3,0
  24: 5,0,2
  26: 7,1,3,0
  28: 9,3,4,0,1
  30: 13,6,6,0,2,0
  32: 16,9,9,2,3,0,1
  34: 18,13,10,5,5,0,1,0.
Entries with k>0 for H²≤24 are actually 0 by the general charge-one floor, as already noted in 5e484c0. An upper entry is not an assertion of realizability. In particular a direction of norm 26 with only a single double pays at most one root. A fixed H,p reconstructs the sole candidate Q. Each signed H has at most the indicated number of forest payments, including genuine and nonunit cases separately. Actual physical counts of the roots are stronger than these universal ceilings.

## Unoriented direct δ, r=15..20

Write k for the number of doubles of δ (at most two, the two secondary roots). Put v=|δ|, m=r−k and w=(2A+I)v. Integral w≥0 has ∑w=58m and ∑w²=98r+32m² from (2A+I)²=49I+8J. Exactly 2r−4k entries are odd. Every root with δ|N[p]=0 has w_p=0. For any putative number of blind roots n, form 2r−4k positive odd and 99−n−(2r−4k) positive even entries. Start with 1 and 2 respectively, and greedily add 2 to a smallest entry until sum 58m: the increasing incremental squared costs make this the exact integer minimum. A minimum above 98r+32m² rejects n. The resulting blind-root upper counts, for k=0,1,2, are
  r=15: (11,13,15); 16: (10,12,14); 17: (9,11,13);
  r=18: (9,10,12); 19: (8,9,11); 20: (7,8,10).
Only a first/second-moment test was used; they need not be achievable in a graph.

Fix one blind p. On the fourteen real near rows let S₁ and S₂ be the nonmate edges corresponding to the absolute singles and doubles on the far pair model. At a candidate Q the graph K of common far negatives is disjoint from their union S. If ε records the one/two secondary roots as in 5e484c0, then d_K(Q)=24−ℓ(Q)+ε(Q)≤|K|+6−e_S(Q): only the six Q–Q possibilities can contribute twice. Also 2ℓ(Q)=2e_S(Q)+|∂_S Q|+Σ_Q d_{S₂}. For distinct secondary roots, |K|=26−r+k and all doubles are forced secondaries. Thus
 |∂_{S₁} Q|−2e_{S₂}(Q) ≥ 2(r−8−k)+2ε_single(Q),
where ε_single counts incidences at Q of the remaining secondary root(s) on signed unit sites. When the secondary roots agree, k=0, |K|=25−r and the RHS improves to 2(r−7)+2ε(Q). These are physical-direction filters using a specific far labeled support graph; they cost at most 560 mask tests per blind p. In addition the exact 14 degrees from 5e484c0 must be simultaneously realizable by a simple K avoiding S.

A crude independent numerical check: any nonmate edge crosses exactly 240 of the 560 possible Q (choose which endpoint lies in Q, or use probability 2·4/14−2·(4·3/(7·6))/4=3/7). Summing the nonnegative necessary cut |∂_{S₁}Q|≥2(r−8−k) yields, for each blind p, at most min(560, floor(240(r−2k)/(r−8−k))) slots; multiply by the preceding blind cap for a universal price per direction. For k=0,1,2 the local slot bounds are (514,520,528), (480,480,480), (453,450,445), (432,426,420), (414,408,400), (400,392,384) for r=15..20 respectively. Actual support-specific cut and degree tests will usually be stronger. These are directional upper bounds, not a global contradiction.

The accompanying standard-library JS program computes all printed tables by exact integers. Run node conway99-2026-12-24-unrestricted-slot-directional-forest-prices.js.
