# Corrected intrinsic low-rank moment argument at a nonzero XOR

For an actual Sidon B⊂F₂¹¹ of size32 with g=XOR(B)≠0 and nonprincipal |W_B|≤12, let h(u)=u·g and let q₀ be the binomial phase `q_B=binomial((32−W_B(u))/2,2) mod2` on h=0. Set ε=η(g)∈{0,1}, the flag of the unique possible unordered B-pair with XOR g. This note proves:
1. If ε=0, the polar rank of q₀ is not 0 or2, with no assumption on the ambient set.
2. If ε=1, polar rank zero and rank two with hyperbolic nondegenerate quotient and trivial radical restriction are also impossible, still intrinsically.
3. The ε=1 elliptic and nontrivial-radical rank-two branches are not claimed here. They are handled by separate actual A45/B32 mixed certificates in the stated maximum45 ambient-elliptic theorem. In particular there is no unconditional intrinsic rank≥4 claim for ε=1.

Write η, τ, T for the true unordered distinct-pair, distinct-triple, and distinct-quadruple sum counts. Let bar denote summing over each physical coset of ⟨g⟩. If K is the normalized inverse transform of (−1)^q₀ on the physical quotient, then
  bar T = 40 −24 δ₀ −16K −6 bar η −4K*bar η.
Indeed, on h=0 check the ordinary four Walsh magnitudes 0,4,8,12 in
  W_B^4=(112−48σ)W_B²−1152+1152σ+983040 δ_{u=0},  σ=(−1)^q_B.
Insert the genuine second and fourth moments W_B²=32+2 hatη and W_B⁴=3008+368 hatη+24 hatT. The principal term contributes 983040/(24·1024)=40. Since T(0)=0 by Sidon, bar T(0)=T(g).

On h=1 check the signed palette σW_B∈{−10,−2,6}, giving W_B³=−6σW_B²+52W_B+120σ. The genuine third moment W_B³=94W_B+6 hatτ therefore gives
  τ(x)−τ(x+g) = −12 K_o(x)−2(K_o*η)(x)−7(1_B(x)−1_B(x+g)),
where K_o(x)=1024⁻¹ Σ_{h(u)=1}σ(u)(−1)^(u·x) and K_o(x+g)=−K_o(x). Since the two affine restrictions of q_B differ by an affine linear form, K_o is supported on exactly 2^r physical quotient cosets at magnitude 2^(−r/2), where r is the polar rank on h=0.

For b∈B outside the K_o support with b+g∉B, there is no triple summing to b, and pairing each quotient pair d,d+g in the convolution bounds the signed contribution by 2^(r/2): each η(d)−η(d+g) is 0 or ±1. Thus τ(b+g)≥7−2·2^(r/2) for these points. At least 32−2ε−2^r points qualify, because the only possible doubled quotient fiber is the actual g-pair. Therefore for r=0,2,
  Σ_{b∈B}τ(b+g) ≥ (32−2ε−2^r)(7−2·2^(r/2)).

**The exact counting identity has a repeated-point term:**
  Σ_{b∈B}τ(b+g) = 4 T(g) + 30 ε.
When the triple does not contain b, the resulting quadruple has four distinct points and contributes once per choice of b. When the triple contains b, its other two points are the unique g-pair, so if that pair exists each of the other 30 choices of b contributes this genuine triple. This term is needed even though τ counts only distinct triples.

At rank zero K is a positive delta, so T(g)≤16−6ε. The upper bound for the sum is 64+6ε, whereas the lower bound is 5(31−2ε), a strict contradiction for ε=0 or1. At hyperbolic rank two with zero radical restriction, K(0)=+1/2 and K has three positive signs and one negative sign, all absolute 1/2. Since barη≤2, the convolution at0 is at least −1; the upper bound is T(g)≤12−6ε, hence 4T(g)+30ε≤48+6ε. The lower bound is 3(28−2ε), again strictly larger for ε=0 or1.

At rank two with nonzero radical restriction K is supported away from zero, still with one negative entry of magnitude1/2 and three positives. Consequently T(g)≤20−6ε. For ε=0 the lower bound84 beats80. No contradiction is inferred from this inequality at ε=1.

For elliptic rank two with zero radical restriction and ε=0, let U be the inverse-transform support, a linear two-space in the quotient, with K(0)=−1/2 and all other values +1/2. Put k=Σ_{U\{0}}barη. The even formula gives T(g)=24−2k; 4T(g)≥84 gives k≤1. Let W be the actual inverse image of U in the eleven-dimensional physical space. The support coset of K_o is a real coset of W. The total number of genuine B-pairs with difference in W is k, so this support coset can contain at most two points of B. Thus at least30 points contribute at least3 to the sum, forcing T(g)≥23 and hence k=0, T(g)=24 exactly. B projects injectively modulo W.

Translate B so the support coset is W, taking its sole B point as the new origin if it contains one; B even retains its XOR and true pair/quadruple counts. In the odd phase this translation moves K_o by the same t because the sign of W_B and its binomial phase are changed together. The even kernel is unchanged. If the B projection avoids zero, the odd formula at each b gives τ(b+g)=7+2(K_o*η)(b). In the sum over b, any nonzero convolution contribution is from a true triple of distinct B points with three different nonzero quotient points summing to zero. The triples are counted exactly three times with the same K_o value. Twice that value is an integer, so the total is 32·7≡2 (mod3), whereas its exact value is 4T(g)=96≡0. If the projection contains zero, B∩W={0}. No B pair difference lies in W, so (K_o*η)(0)=0 and τ(g)=7+12K_o(0), either1 or13. The other31 contributions are at least 31·3, forcing τ(g)=1 and K_o(0)=−1/2. For each b≠0 the unique pair {0,b} contributes 2K_o(0)=−1. All other nonzero contributions again run over genuine triples of distinct nonzero quotient points and count three times. Thus the sum over b≠0 is congruent to 31(7−1)≡0 (mod3), whereas it equals 96−1=95, impossible.

This closes precisely the intrinsic cases stated at the beginning. The ε=1 elliptic and radical branches are sent to the separate mixed child, not inferred by dropping 30 from the exact count.
