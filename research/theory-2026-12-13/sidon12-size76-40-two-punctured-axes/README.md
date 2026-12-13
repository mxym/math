# Two punctured axes and the exclusion of weights 16,24,24

Assume exactly the hypotheses of the [sixteen-cell parity obstruction](https://github.com/mxym/math/blob/37390410a0ff91a0efa582113741e316e566aff4/research/theory-2026-12-13/sidon12-size76-40-zero-affine-sixteen-even/README.md): binary Sidon size 76 in dimension twelve, width at most 45, nonzero total sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side second-moment rank two, λ=1/8, Z empty, L identically zero, and cell sizes (16,8,8,8). All pair counts use unordered pairs of distinct **indices**.

**Result.** The three eight-cells have signed parity weights 16,16,32 in some order, not 16,24,24. In the common six-space K the sixteen-cell is a union of complementary punctured three-spaces plus two copies of one point, up to translation. This is a necessary structure; the remaining weights are not excluded here.

Use the same splitting X=Y⊕W, Y=K⊕B, with cell labels in B and character ξ on W. As in the cited proof put

    v_I^η(t)=∑_{(y,z)∈I} η(z)(−1)^(t·y),      t∈K*,    η=ξ or trivial 0,
    g_I^η=v_I^η/4 mod 2,     b_I=wt(g_I^ξ),      M_I=∑ yyᵗ,     A_I=im M_I.

For each cell the two functions are quadratic with the same polar matrix M_I. Each cell has zero sum; ∑M_I=0 since the 40-list second moment vanishes on projection to Y. The number ρ of identified index pairs in Y is 1 or 3. On K, parity of the entire 40-list pair histogram is identically one and receives only within-cell contributions. At any nonzero t on the trivial sheet, a magnitude eight in one cell forces all other cells zero there.

## 1. Constant parity for the sixteen-cell P

The cited result gives b_P=0, so M_P=0. Each signed v_P^ξ(t) is an average of four full signed values of magnitude at most twelve; each is divisible by eight. Thus v_P^ξ only takes values 0,±8. In particular h=v_P^ξ/8 mod 2 is the indicator of magnitude eight.

As a Boolean polynomial on six bits h has degree at most three. Indeed the integer-valued v_P^ξ/8 has integral multilinear coefficients by finite differences. In the character expansion each coefficient of degree d≥4 is divisible by 2^(d−3), even with repeated entries. Reducing modulo two proves the assertion. Hence for every x the count of t with h(t)=1 and t·x=1 is even, by summing a polynomial of degree at most four on six bits. The unnormalized Walsh transform ĥ is therefore constant modulo four.

Let ℓ_P^ξ(x) count pairs in P of projected K sum x, weighted by the product of their ξ signs. Inversion of (v_P^ξ)²=64h gives

    16δ₀ + 2ℓ_P^ξ = ĥ.

Since signs disappear modulo two, the ordinary pair parity in P is constant throughout K, including at zero.

## 2. Eight-cell footprints

The three eight-cells have b_I≥16 by the [eight-cell bound](https://github.com/mxym/math/blob/d96b812f278f9d9feeac5a1e02f2e348c494460b/research/theory-2026-12-13/sidon12-size76-40-positive-zero-L-no-12-12-8-8/README.md). Their one-sets on the ξ sheet partition K* by L=0 and b_P=0. Hence their weights sum to 64 and are at most 32. The quadratic sign formula on six bits permits only 16,24,28,32 in this interval, so the possible triples are 16,16,32 and 16,24,24. Weight 16 means polar rank two and weight 24 means rank four. In the former triple, the two rank-two supports intersect as in §1 of the sixteen-cell proof: their affine one-sets are disjoint. Their alternating matrices are therefore either equal or have sum of rank two (write them as r∧s, r∧t along a common line). The third matrix is their sum, of rank zero or two.

For an eight-cell I let D be the direction space of its projected list in K, of dimension d, and H=D⊥. As the augmented matrix with columns (1,y) has rank d+1 and its Gram matrix has zero first row and column, rank M_I≥2(d+1)−8. Thus d≤4 at rank at most two, and d≤5 at rank four. Also A_I⊆D since each functional constant on the cell kills M_I.

On the trivial sheet put F=v_I^0, g'=g_I^0. Exactly the frequencies in H give magnitude eight (including zero); the only other values are 0,±4. With ℓ_I denoting ordinary within-cell pair counts in K,

    F² = 16g' + 64·1_H,
    8δ₀ + 2ℓ_I = ĝ'/4 + |H|·1_D.                                 (1)

At rank zero or two the first term on the right of (1) vanishes modulo four, since the sign (−1)^g' has transform divisible by 32 and 2ĝ'=64δ₀−widehat{(−1)^g'}. So does the second, since d≤4. Thus these cells have **all pair counts even**.

At rank four the transform of (−1)^g' has magnitude sixteen on one affine four-flat of direction A_I and is zero elsewhere. This flat lies in D: translation by any frequency in H only changes F by a sign, preserving g'. Thus ĝ'/4 is two modulo four on that flat and zero modulo four elsewhere. If d=4 then |H|=4 and the odd pair footprint is the flat itself. If d=5 then |H|=2 and (1) replaces it by its complement in D, the other parallel four-flat. In either case exactly one affine four-flat of direction A_I is odd.

## 3. Excluding two rank-four cells

Suppose the weights are 16,24,24. The parity from P is constant, and that from the first eight-cell is zero. The other two footprints have size sixteen each, so their symmetric difference cannot be all 64 points. Thus the parity from P is one, and the two affine four-flats coincide. Write A for their common direction.

If zero is absent from this flat, each of the two D spaces must have dimension five since a four-space would give the linear flat D itself. But the linear span of a noncentral affine four-flat has dimension five. Hence these two D spaces coincide. A nonzero frequency in their common annihilator gives magnitude eight simultaneously, impossible.

If zero is present, both cells use at least one projected coincidence, and P uses an odd number. Since ρ≤3, each of these three lists has exactly one doubleton and is otherwise injective in K. In a rank-four cell, the six singletons have zero sum. Their affine dimension is at most four by the all-ones dependency; it is at least four since their second moment has rank four (the doubleton cancels) and its image lies in their direction space. Their direction space is therefore A. At every frequency in A⊥ the six terms have the same sign on the trivial sheet, so the cell magnitude is at least four even after the doubleton. A nonzero element of H for one such cell belongs to A⊥ and forces the other cell to be zero. This is the final contradiction.

## 4. Structure for the other weights

Only 16,16,32 remains. By §2 all three eight-cells have solely even within-cell pair counts. Thus the projected P has odd pair counts at every point of K. Apply §3 of the cited sixteen-cell proof **up to and including the heavy row/column argument**, without its later selection of the rank-two alternative. This argument assumes only size sixteen, zero projected sum, ρ≤3 and all pair counts odd. Its odd-multiplicity set has size fourteen and is either a pair of punctured complementary axes U,V or this set toggled on a rectangle. Since M_P=0 the rectangle (which contributes a nonzero rank-two matrix) is impossible. After one common translation and choice of coordinates,

    P = (U∖{0}) ∪ (V∖{0}) plus two further copies of p,    K=U⊕V,   dim U=dim V=3.

With the low three bits for U and high three for V, the three cases for p are 0,1,9 up to independent invertible maps on the axes and their interchange. Such a map transports **all** cells. For t∈K* the exact trivial-sheet transform is

    v_P^0(t)=8·1_{U⊥}(t)+8·1_{V⊥}(t)−2+2(−1)^(t·p).

In particular every D from §2 projects onto both axes and contains p: its nonzero annihilator frequencies must be mixed and must kill p, since they are zeros of v_P^0.

For clarity, there are also few projected shapes for the weight-32 cell. Let h count its signed magnitude-eight frequencies, m be the signed count of coincidences and ρ_I the ordinary count. By the eight-cell bound, 32=b_I=32+8m−4h. Either h=0, or h=2^(6−d)≥4 by d≤4. Since ρ_I≤2 after the contribution of P, in either case m is even and ρ_I is zero or two. Two coincidences give precisely the B3/B4 description of §2 of the sixteen-cell proof, independent of the ξ weight. In the injective case d is three or four. For d=3 the eight points constitute an affine three-space. For d=4 they have the projected cylinder shape G: the augmented dependency code has dimension three, contains the all-ones word and has all six other nonzero proper words of weight four (no repetition or complementary repetition). Choose two rows modulo the all-ones word. Because the rows and their sum have weight four, their four column patterns occur twice each. The indicator of any two patterns is an affine Boolean function of the pattern and hence a dependency. So the four pairs have a common displacement k, giving exactly the projected cylinder as in that §2. No assertion about lifting these shapes is needed.

## 5. Local checks

Run `python3 -BS controls.py` with assertions. The script checks (1) and the odd direction lists on seven actual projected lists, including six singletons with a doubleton inside or outside their affine span, and checks the axis formula for all three p choices. These are local controls only. The proof does not depend on the checks.
