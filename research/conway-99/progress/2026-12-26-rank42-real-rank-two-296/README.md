# A real rank-two physical frame defect forces E≥296

Zhang, Yongxian

On the selected rank-42, determinant-49, no-Fano N333=412, (M,S)=(0,1) station face we prove **rank_R K=2 ⇒ E≥296**. This is not a radial price bound, a rank bound on the original graph, or exclusion of physical E=240 at larger real defect ranks. The [primitive plane theorem](https://github.com/mxym/math/commit/587a3c7630e0891268ab0cbca1b90d3e18138ab1) already leaves only E=240 and two saturated-plane Grams below 296. Write H=(h₁,h₂); in both cases B=13I and K=HLHᵀ with L=120G⁻¹. We exclude **both** remaining Grams by actual graph incidence.

Each hᵢ is a neutral integer −4 field. For a norm-60 field |h(x)|≤4, since a signed station translate has charge one and squared norm 60+23−14|h(x)|≥23. The norm-30 field has unit coefficients by the preceding proof. Primitivity of H means H mod p has two independent columns for every p. In particular mod 7 its span equals the actual station plane im Φ and every nonzero scalar projection is subject to the existing weight and histogram theorems, independently of the basis of H. A row is zero mod 7 exactly when it is integrally zero, because |hᵢ(x)|≤4. At any other site the frame diagonal e_x=h(x)ᵀLh(x) costs at least six. There are at least twenty nonzero rows by the [twenty-site theorem](https://github.com/mxym/math/commit/9ac2d6efee74205e1aabaacff5589528c512ca69).

Any nonzero binary residue field g of this plane satisfies Ag=0 mod 2 and has weight ≥8: take a nonzero site p. Each of the fourteen neighbors of p must see a second occupied site, and a second site accounts for at most two of those neighbors. For an integer field its parity weight is congruent to its square mod four.

## Gram diag(30,60)

Now e_x=4h₁(x)²+2h₂(x)². On the 30-point unit support of h₁, h₂ cannot vanish (e=4), while outside it h₂ cannot be ±1 (e=2). The binary difference of h₁ and h₂ has nonzero parity, weight 2 mod 4 by square 90, hence weight ≥10. At a differing site inside the 30, h₂ adds at least three squared units above its baseline of one; at a differing site outside it adds at least nine. The total surplus is just 60−30=30. Thus all differing sites are inside and exactly ten, with |h₂|=2; at the twenty others |h₂|=1; nowhere else is h₂ nonzero. The remaining signed histogram is fully covered by choosing the population of each of (1,1),(1,−1),(1,2),(1,−2) and of its opposite, with fixed absolute totals 20 and 10, dot(h₁,h₂)=0 and both means zero. Independent sign flips identify duplicate charts. This gives 24 charts, all strictly separated below.

## Gram diag(60,60)

Here e_x=2(x²+y²) on a station row (x,y), so a nonzero row has x²+y²≥4 (three is not a sum of two squares). Its contribution to the diagonal of the orthoprojector onto the plane is (x²+y²)/60≤4/9, by compression of the full −4 orthoprojector. Thus x²+y²≤26. In particular 20≤u≤30, since the total squared radius is 120.

Choose one sign per antipodal pair with |x|,|y|≤4 and 4≤x²+y²≤26. The bounded recursion exhausts all populations n with total u, both second moments 60, and cross moment zero. The remaining-resources test for the cross moment is Cauchy's necessary inequality. For u=20,…,30 the mother counts are respectively 19518,10384,5158,2170,947,338,117,38,12,2,1. Each of h₁,h₂,h₁+h₂ mod two has weight ≥8 and divisible by four. Every projective direction mod seven has weight ≥16; at weights 16,17 it must have one of the signed histograms proved in the [small-support paper](https://github.com/mxym/math/commit/9ac2d6efee74205e1aabaacff5589528c512ca69), up to nonzero scalar. First apply the absolute histograms, then assign orientations exhaustively. There are 57 remaining unsigned charts under coordinate sign changes and swap, and 8,023 neutral signings. The full signed scalar lists at 16/17 and the rigorously forbidden signed scalar profiles at 18–22 (rechecked by the [price-156 verifier](../2026-12-26-rank42-price156-excluded/)) leave 2,641 assignments and 852 signed charts under those same eight integral changes of basis. No graph automorphism is assumed.

## Actual neighbor rows

For each surviving signed chart let vⱼ be its distinct nonzero **integer** pairs, Nⱼ their populations, and set v₀=0,N₀=99−u. At a center of type i, each nonzero neighbor count 0≤qⱼ≤Nⱼ−[i=j], ∑qⱼ≤14 must satisfy ∑qⱼvⱼ=−4vᵢ over the integers (not just residues). Enumerate this entire finite set. If a center class is empty, its positive population is already a contradiction. Otherwise each counted center contributes one such column with nonnegative multiplicity; require every center population, the 14Nⱼ incidence sums, and balance of each distinct pair of nonzero neighbor colors. Finally A²=12I−A+2J supplies for every i,j>0
```
 Σ_centers [qᵢ(qⱼ−[i=j])+1_{center=i}qⱼ] = 2Nᵢ(Nⱼ−[i=j]).
```
This is a necessary simultaneous collection of **physical** equations. For diag(30,60), all 24 charts have strict integer prices. For diag(60,60), 22/852 have a locally empty center and the other 830 have individual strict integer prices. Each price y is checked against every regenerated column (y·column≤0) and the complete required right-hand side (y·rhs>0). The checker guards 64-bit arithmetic bounds and uses no numerical optimizer.

Run `python -I -B verify.py` with NumPy, in the repository layout alongside the cited price-156 proof. The included prices.json is the complete set of new integer separators.