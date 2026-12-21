# Independent neutral shores meeting a 22-coclique: exact charge-two transfers

Zhang, Yongxian

Consider a hypothetical SRG(99,14,1,2). Let f be an oriented signed-unit neutral field with **independent** positive and negative shores of common size r. We treat r=8,9,10. [This independence is automatic at norms 16 and 18](../short-support-packing/README.md); at norm 20 it is an explicit hypothesis. Let I be a 22-coclique containing t positive sites of f and no negatives, and g=f−1_I. Then g is a signed-unit charge-two field with m=r−t positive sites and m+22 negative sites. Conversely, for a unit g of this type, each I for which f=g+1_I is such a field is exactly one corresponding flag. The overlap is g·1_I=−(22−t). This is a statement about actual graph-coordinate fields; it assumes no common eligible extension. In formulas D is not needed.

**The main unconditional numerical instance.** Fix a unit 230 (m=4). Write A for its number of 016 flags (t=4, overlap −18), B for its 018 flags (t=5, overlap −17). Then
```
                          A≤1,     A+B≤2 .
```
Two distinct 018 flags on this g force a true 228 or a true 226, and a mixed 016/018 pair forces 226. In particular where both 226 and 228 are absent, at most one flag of either kind combined is possible on each 230. Globally, the number of (oriented unit 016, I) pairs with four positives and no negatives in I is at most the actual 230 count. The combined 016 and 018 flag census is at most twice the 230 count. No rank, triangle count or absence hypothesis enters the basic bounds.

## Geometry of two flags

Write P,N for the m positives and m+22 negatives of g. For a flag i set Y_i=N∩I_i, E_i=I_i∖Y_i, and T_i=N∖Y_i. Then P∪E_i and T_i are the independent positive and negative shores of f_i; |E_i|=t_i, |T_i|=r_i=m+t_i. In particular P is independent and anticomplete to E_i. The neutral equation gives every support site of f_i four neighbors on its opposite shore. Inside N we have degree η(x)=|N(x)∩P| at every x∈N, by the charge-two row. Each positive has eight negative neighbors, by independence of P. Hence N has 4m internal edges. Its bipartition is Y_i,T_i, since both are independent. In particular the η-total on each T_i equals 4m.

For distinct flags the cocliques I₁,I₂ are distinct, since f_i=g+1_{I_i}. Put h=|I₁∖I₂|, J=I₁∩I₂. By the [coclique gap](2026-12-21-337-fano-switch-fibres.md#global-coclique-consequences), h=7 or h≥11. If h=7, the difference shores X_i=I_i∖J form the Fano-complement graph. All 15 J sites miss both shores. Every outside site has one neighbor on each difference shore and **three** in J: it lies outside I_i and sees exactly four of I_i. Put S_i=N∩X_i, T₀=T₁∩T₂, J₀=J∩N, J_E=J∖J₀, and j=|J_E|. The sets S₁,S₂ make a switched union of components in N, with all remaining negative edges between J₀ and T₀, by the two bipartitions. Every root in P lies outside both cocliques and sees one S_i in each X_i because P misses E_i. Thus each S_i has η-total m and e(S₁,S₂)=m. The remaining 3m negative edges join J₀ and T₀. Each site of T₀ has three neighbors in J. Conversely every site of J_E is a positive of f_i and has its four opposite neighbors in T₀: it misses both difference shores and T_i∖T₀ lies in the opposite one. Therefore
```
                        3|T₀|−3m=4j.
```
Now |S_i|=7−(t_i−j) and |T₀|=r₁−|S₂|=m+t₁+t₂−7−j. Substitution yields
```
                    7j=3(t₁+t₂−7).
```
In particular h=7 is impossible if t₁+t₂ is not divisible by seven. For equal t, 1≤t≤6, this always rules it out.

For h≥11 use the integral fold w=−g−1_{I₁}−1_{I₂}, of charge two and norm
```
                 ||w||²=22+2(m+t₁+t₂−h).
```
This follows from g²=22+2m, g·1_{I_i}=−(22−t_i) and I₁·I₂=22−h. Norm below 22 violates the mass floor; cost 24 is universally impossible. Cost 22 would make w=−1_K for a 22-coclique K, so f₁=g+1_{I₁}=1_K−1_{I₂} would exhibit two cocliques at distance r₁∈{8,9,10}, forbidden by the same gap. Thus the norm must be at least 26. At costs 26, 28, and 30, w is signed-unit: subtracting a site mark at a positive double would give charge one and cost at most 17; adding one at a negative double would give charge three and cost at most 33, with equality impossible because the pivot becomes positive and the norm-33 shell is all nonpositive. Larger entries only decrease the cost further. At higher costs no general unitarity is claimed here. Whenever w is unit, E₁,E₂ are disjoint: their intersection would give a −2. Its positive shore is T₀, of size (||w||²−22)/2=m+t₁+t₂−h, and w+1_{I_i}=−f_{3−i}.

## The unit230 specialization

At m=4 and (t₁,t₂)=(4,4),(4,5),(5,5), the distance-seven condition fails in all three cases. At h≥11:
* For (4,4) the cost is at most 24, impossible. Thus A≤1.
* For (4,5) only h=11 survives, yielding unit 226 and |T₀|=2.
* For (5,5) only h=11 or 12 survives. They give unit 228 or 226 and |T₀|=3 or 2, respectively.

The vector η on the 26 negatives has squared norm at most 56: its total is 32 and each of the six positive pairs has at most two common neighbors, so Σ_N binom(η,2)≤12. Take the sum x of the indicators of any four T-sets of 018 flags. By the preceding three-site overlap bound, x²≤4·9+2·6·3=72, whereas Cauchy gives x²≥(64)²/56>72. This excludes four 018 flags. For one 016 and two 018 flags the overlaps are at most 2,2,3, yielding x²≤8+9+9+2(2+2+3)=40. But η·x=48 implies x²≥48²/56>40. This proves 2A+B≤3.

**No three 018 flags.** Suppose T₁,T₂,T₃ come from three 018 flags and set U=T₁∩T₂∩T₃, t=|U|, α=Σ_Uη. At each negative edge in g the endpoints have complementary memberships in the three bipartition sides. Exactly one endpoint is in the majority set M of sites in at least two T_i, whence Σ_Mη=16 and
```
   Σ_{i<j} Σ_{T_i∩T_j}η=16+2α,
   |M|=Σ_{i<j}|T_i∩T_j|−2t .
```
Moreover |M|≥7. On six sites with total η=16 the minimum of the sum of binomial pair counts is 4·binom(3,2)+2·binom(2,2)=14, more than the twelve available positive-pair slots; smaller sets can be padded by zeros.

For three such 9-sets, the same Cauchy estimate gives x²≥48²/56>41, so their pairwise overlaps total at least eight. Thus at least two of their three pairs are at h=11, with overlaps three. For a pair put H(z)=|N(z)∩(I_i∖I_j)| on the common exterior. Each P-site sees only negative points of this difference shore, since it misses E_i. Its summed height over P is the edge count in the switched union S_i∪S_j (notation as for the Fano case; the two bipartitions give the same identity at any h). All other negative edges go between T_i∩T_j and Y_i∩Y_j. Hence
```
             Σ_{T_i∩T_j}η=16−Σ_PH.
```
At h=11, by the coclique-contact identity Σ(H−1)(H−2)/2=(h−7)(h−11), all exterior heights are 1 or 2. The right side is therefore at least eight. At h=12 the same right side is positive: a zero value would require all four roots to have height four and use twelve anomaly units, above the total five. Thus the three pair weights total strictly more than sixteen, and α>0 implies t≥1. If any pair has overlap two, |M|≤8−2=6, impossible. If all pairs overlap in three, |M|≥7 forces t=1; their weights total at least 24, so α≥4. But the lone vertex in U is exterior to each h=11 coclique pair, and within N its neighbors all lie in Y_i∩Y_j, the full common J (E_i and E_j disjoint). It sees exactly 4−H≤3 of J, so η≤3, a contradiction. Together with the mixed exclusion above this yields **A+B≤2**, and the indicated graph-wide combined flag bound.

The flags counted here are genuinely cross-extension: literal input f and coclique I with f·1_I=4 or 5 cannot both be eligible in one terminal extension with anisotropic residue over F7, since the centered class of a 22-coclique would be zero there. No within-one-extension lower count is used.