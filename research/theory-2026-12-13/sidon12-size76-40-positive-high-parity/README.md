# The odd multiplicity locus of the signed high frequencies

Keep the [positive-chart repeat hypotheses](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md). In particular this concerns size 76 in binary dimension twelve, width at most 45, nonzero total sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8 and **Z empty**. These are necessary conditions only.

Use the [signed-coset notation](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset) for X, W, Y=X/W and the marked character ξ. The negative affine chart has coordinates in Y*. Its sign s=(−1)^(U/4) has two-dimensional polar radical R and is constant on the cosets of R because its mean is nonzero. Let K=R⊥ inside Y. Fix linear splittings X=Y⊕W and Y=K⊕B with B a two-space. Use one choice throughout; write t∈K* and e∈B* for the chart frequencies. Each position t therefore has four extensions (t,e,ξ). Write s(t) for their common sign.

Use U,V for the Walsh transforms of the whole 36- and 40-lists. For a label i∈B denote the transforms on K* of the individual cells by uᵢ and vᵢ, respectively, weighted by the signs of their ξ labels. Thus an entry with coordinates (x,i,w) contributes ξ(w)χ_t(x), χ_t(x)=(−1)^(t·x). Repeated projections are counted by indices. For each t,

    U(t,e,ξ) = ∑ᵢ χ_e(i) uᵢ(t),        V(t,e,ξ) = ∑ᵢ χ_e(i) vᵢ(t).

Let k(t) be the number of e with |V(t,e,ξ)|=12, and let gᵢ=vᵢ/4 modulo two. The latter is defined since each 40-cell has cardinality divisible by four and zero actual X sum, by the cited repeat lemma. It is a quadratic Boolean function: if b is the even count of negatives in the cell evaluation, its parity formula is |cell|/4+binom(b,2) modulo two.

**Claim.** There is one affine Boolean L on K* such that, at every t,

    k(t) mod 2 = 1_{s(t)=+1} L(t)
               = ∑_{i<j} gᵢ(t)gⱼ(t)
               = g₁(t)+(g₁(t)+g₂(t))(g₁(t)+g₃(t)).

The last display uses any numbering of the four labels. The odd locus consequently has size 0,16,20 or 36. The same L is determined by each of the four 36-cells. The individual numbers of frequencies with |uᵢ|=6 obey additional evenness constraints.

## 1. The common affine function from the 36-side

The projected 36-list in Y has zero sum, and its second-moment matrix is the polar form of the exponent of s. Indeed on this affine chart the exponent U/4 modulo two equals 9+binom(b,2) for the even weight b of the 36-list evaluation. The affine offset from ξ changes lower terms but not the polar form. Since R is the radical, the sum of the products of the two label coordinates is zero, and the sum of either label coordinate times any K-coordinate is zero. The first identity forces an even 11-cell; together with zero total label sum and even total size this gives even sizes nᵢ for all four 36-cells. The second identities and zero total K-coordinate sum give the same K-coordinate sum T for each one. Thus

    uᵢ(t)/2 mod 2 = cᵢ + t·T,             cᵢ = uᵢ(0)/2 mod 2.

This follows directly by subtracting the signed sum over entries with t·x=1 from uᵢ(0)/2.

If s(t)=+1 then Z empty and the chart restrictions give exactly 4−k(t) extensions with |U|=8 and the rest zero. Hadamard inversion shows that every uᵢ(t)/2 is a sum of 4−k(t) signs, of parity k(t). If s(t)=−1 then every |U|=4, all |V|=4, and k=0. Each uᵢ(t) is a sum of four signs by inversion; the four sums are equal modulo four, since two label characters differ in exactly two positions. Thus uᵢ(t)/2 have a common parity also when the sign is negative. In particular all cᵢ agree, yielding one L(t)=c+t·T and the first equality in the claim.

## 2. The precise modulus on the 40-side

Every extension has |V|=4 or 12. By the four-character orthogonality relation,

    ∑ᵢ (vᵢ/4)² = (1/4) ∑ₑ (V(t,e,ξ)/4)² = 1+2k(t).

Reducing **modulo four**, an integer square is its parity. The integer count N of ones among the four gᵢ is therefore congruent to 1+2k modulo four. As 0≤N≤4, it is exactly one for even k and three for odd k. Thus ∑gᵢ=1 over the binary field and binom(N,2) modulo two is the parity of k. Substituting g₄=1+g₁+g₂+g₃ gives the last equality of the claim.

On the six-space K* the nondegenerate quadratic sign s has sum 8 and Walsh magnitudes 8. In particular its positive set has 36 points. When L is constant the selected count is 0 or 36. For T≠0 the count is

    (1/4)∑_t (1+s(t))(1−(−1)^c χ_t(T))
       = 18 − (−1)^c ŝ(T)/4 ∈ {16,20},

where ŝ is the unnormalized transform on that six-space.

## 3. A signed pair count in each 36-cell

Write Aᵢ for the number of t with |uᵢ(t)|=6. If s=−1, then |uᵢ|≤4. If s=+1, Hadamard inversion gives uᵢ as twice a sum of 4−k signs. A magnitude six is possible only at k=1, where there is exactly one: a three-entry sign pattern has one character agreeing up to a common sign on those three entries. Indeed any three distinct inputs of B* are affinely independent, so all sign assignments on them are affine characters including an overall sign. Consequently

    ∑ᵢ Aᵢ = #{t : k(t)=1}.

On L=1, all uᵢ have magnitude two or six: for a negative sign this follows from even size, the bound four and uᵢ/2 odd, and for a positive sign from k=1 or 3. Define mᵢ⁻(d) as the signed count of unordered pairs of distinct indices in this cell whose K-coordinate sum is d, each weighted by the product of the two ξ signs. Upon squaring, the nᵢ diagonal terms all have sign +1, while the two orders of any pair of distinct indices have the same sign. Thus

    uᵢ(t)² = nᵢ + 2∑_{d∈K} mᵢ⁻(d) χ_t(d).

In particular the constant term is nᵢ+2mᵢ⁻(0), not necessarily nᵢ. If at some fixed K-coordinate the two sign counts are a,b, its contribution to mᵢ⁻(0) is binom(a,2)+binom(b,2)−ab. Equivalently its contribution to the full constant term is (a−b)². If T≠0, summing the square on the half-space L=1 gives

    4·32 + 32Aᵢ = 32(nᵢ+2mᵢ⁻(0)−2(−1)^c mᵢ⁻(T)).

If L=1 identically the corresponding full-space equality is

    4·64 + 32Aᵢ = 64(nᵢ+2mᵢ⁻(0)).

For L identically zero every Aᵢ vanishes. Thus all Aᵢ are even, and in the constant case they are multiples of four.

## 4. Local checks

Run `python3 -BS controls.py` with assertions and compare the log. It tests all 128 integral inverse patterns on the V side and all relevant U signs, including the 16 possibilities at s=−1. A six-variable quadratic of sign sum eight supplies all 128 affine-function checks. Five separate signed single-cell inputs test the half-space and full-space summation formulas, including a nonzero mᵢ⁻(T). These are local controls, not evidence that a full 76-set exists.
