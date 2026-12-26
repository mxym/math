# Every nontriangular 339 has joint mixed-plus-pure price at most forty

Zhang, Yongxian

On the rank-42 no-Fano determinant-49 selected N412, (M,S)=(0,1) face of the [physical 339 co-occupancy theorem](../2026-12-25-rank42-339-joint-triples/README.md), use that theorem's actual m_v (unoriented 022 × 333 mixed parents) and p_v (unordered pure 333 × 333 splittings). For every nontriangular 339 v, including all nonunit ones, **m_v+p_v≤40**, rather than the previous 41. This is a pointwise restriction, not the strongest global sum bound: the [whole-inventory ledger](https://github.com/mxym/math/commit/e51b9954626585b78d4d14c7a21e3ba9293e31fb) is stronger for the scalar sum. No complete face exclusion is asserted.

## Saturation of the fixed-coordinate restriction

Let E be the real −4 eigenspace orthogonal to the centered v, of dimension 43. The three fixed exceptional sites consist of the positives in the unit case, or the negative double and its two positive neighbours in the nonunit case. Project their three coordinate vectors into E, calling them f_i; they are independent by the cited theorem. Write L=span(f_i). In all mixed y=q−v/2, the three inner products with f_i are the same vector h. At a positive the value is 1/3, at a negative double it is −1/6. Pure y give zero there (and do not exist for a nonunit). Thus proj_L y is the same z≠0 on mixed columns and zero on pure columns; all y lie in L^⊥ ⊕ span(z) inside E. This is a 41-dimensional space. In 63 times the fixed projection Gram, before subtracting vvᵀ/28, the base diagonal is 28, mutual entry −8 on graph edges and 1 otherwise. Subtract (3v_i)(3v_j)/4 to obtain the matrix B; it is positive definite in all four physical fixed triples. The common squared norm c=||z||²=63 hᵀB⁻¹h is 7/6 for independent positive sites, 28/15 for the one-edge positive triple, 133/195 for a negative double with its two positives nonadjacent, and 7/6 for a negative double with them adjacent.

Suppose m+p=41. Since p≤13, m≥28. The physical y are independent by the prior theorem: on a single perpendicular pair their Gram is positive definite; if mixed parents occur across perpendicular pairs no pure parents occur and the preceding positive-definiteness theorem applies at m=41>28. (A set of pure only cannot have size 41.) Thus the y span exactly the preceding space and in particular z. Write Y for their columns, G=YᵀY and b for the vector of indicators of mixed columns. Since Yᵀz=cb, we have z=cYG⁻¹b, and
```
 c bᵀG⁻¹b=1.
```

If mixed parents occur across both perpendicular pairs, the cited sector theorem gives G=14I+ZKZᵀ, with unsigned group indicators Z of group sizes (a,b,c₀), where a+b,c₀>0, and K=[[1,0,2],[0,1,2],[2,2,1]]. (Empty peripheral groups may be inserted.) The all-ones vector is the mixed indicator. Applied to group-constant vectors the inverse uses (14I+K diag(n))⁻¹. Every composition a+b+c₀=41 with nonsingular matrix misses the required scalar identity for all three possible c. Singular cases are already impossible for the actual positive-definite G, by the nonzero-eigenvalue determinant lemma.

In the remaining single perpendicular pair case G=14I+ZZᵀ with signed group indicators Z. Write (n₁,n₂)=(t,41−t); (m₁,m₂) for their mixed populations; and A_j for the sum of their mixed orientation signs. The scalar equality reads
```
 c (m₁+m₂−A₁²/(14+n₁)−A₂²/(14+n₂))=14.
```
Enumerate t=0,…,41; 0≤m_i≤n_i, m₁+m₂≥28, A_i=−m_i,−m_i+2,…,m_i. At c=28/15 there are no solutions. At c=133/195 there are 32 and at 7/6 there are 28; **none** has m₁+m₂=41, so no nonunit 339, which has p=0, survives. Only 28 cases with independent positives and c=7/6 need more than this scalar equation.

## A required true negative site

For an independent positive triple P, the three-site B has diagonal 24 and off-diagonal −3, whence z=(7/6)Σ f_i. The centered graph projector is P₋=(3I−A+J/9)/7 and v=g+1/3. Direct substitution gives
```
 6z = 7P₋1_P−v = 3·1_P−A1_P−g.
```
Each positive has ten negative neighbors by Ag=−4g−6·1, so the 36 negative sites receive 30 positive contacts in total. Sites with two or three such contacts contribute at most 2·(2·binom(3,2))=12: each positive pair has two common neighbors and d≤2 binom(d,2) for d≥2. Hence at least 18 actual negatives touch precisely one positive. Fix such an x and name this positive first. There 6z(x)=0, v(x)=−2/3. Set d=(−8,1,1)/63 − v(x)(4/3)·1/28, the three inner products of e_x with the three f_i. Since Y spans L^⊥ ⊕ span(z) inside E, the exact projector diagonal is
```
 4/9 − v(x)²/28 −63 dᵀ B⁻¹d + z(x)²/c.
```
On a negative site all pure columns vanish. A mixed column y is 1_{x∈T}−2/3 there, because q=g+1_T. In each positive/negative orientation subgroup of sector j let h_j⁺, h_j⁻ count the true mixed sets containing x; independently allowing every number between zero and (m_j±A_j)/2 enlarges the domain. Let s_j=h_j⁺−h_j⁻−2A_j/3 and l_j=h_j⁺+h_j⁻−2m_j/3. In these variables the two simultaneous physical requirements are
```
 diagonal = (4m/9−Σ(h_j⁺+h_j⁻)/3−Σ s_j²/(14+n_j))/14,
 0=6z(x) = (Σ l_j−Σ A_j s_j/(14+n_j))/2.
```
Both follow exactly from G⁻¹=(I−Z(14I+ZᵀZ)⁻¹Zᵀ)/14 and 6c/14=1/2. Every one of the 28 populations fails the two simultaneous rational equalities, so the required actual site cannot occur. This closes the equality at 41 for all shapes.

Run `python3 -I -B verify.py` (exact standard-library integers and rationals; exhaustive finite composition and coordinate tests only).
