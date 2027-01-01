# The two-dimensional residual excludes 42 ordinary axes at rank 42

Zhang, Yongxian

A hypothetical SRG(99,14,1,2) of Seidel rank 42 over F₇ has **at most 41** ordinary 016 axes. This sharpens the [codimension-one argument](../2027-01-02-rank42-ordinary-codimension-one/). It does not exclude station rank 42 itself. No marking restrictions are used.

## The integer residual

Select 42 ordinary axes and adopt exactly the four-bucket orientations of the [Gram reduction](../2027-01-02-rank42-ordinary-forty-three/). Let V be their 99 by 42 matrix. The four populations nᵢ are at most 31, by the [coherent +2 bound](../2026-12-26-rank42-joint-016-schur-frames/). Reversing the signs of entire buckets as necessary permits decreasing order within each orthogonal pair and decreasing lexicographic order on the pairs. With N=diag(n), U the 42 by 4 bucket incidence matrix, use

    C = [1  0  2  2]       G=VᵀV=14I+2UCUᵀ
        [0  1  2 −2]       B=7I+CN
        [2  2  1  0]       D=det B
        [2 −2  0  1]       R=adj(B) C.

Every principal minor of B must be nonnegative: it agrees with the corresponding minor of 7I+√N C√N, which is the scaled compression of G with dummy positive entries on empty buckets. The checker keeps 34 populations, all with D>0. Here too R is symmetric,

    det G=16·14³⁸ D,       G⁻¹=(I−URUᵀ/D)/14.

Let Q=27I−9A+J where A is adjacency. The [primitive integer lattice L of the −4 eigenspace](../2026-12-22-point-gram-square-minors/) has dimension 44 and determinant 9·7⁴². The projector onto that eigenspace is Q/63. Thus

    T=126D (Q/63−V G⁻¹Vᵀ)

is 126D times an orthogonal projector of rank two. Let vₓᵀ be row x of V and set sₓ=Uᵀvₓ, mₓ=vₓᵀvₓ, zₓ=Tₓₓ. Then

    zₓ = D(56−9mₓ) + 9 sₓᵀR sₓ ≥ 0,           Σ zₓ=252D.
    Tₓᵧ = 2D + 9 sₓᵀR sᵧ − 9D k,     k=vₓᵀvᵧ + 2Aₓᵧ   (x≠y).

In particular T is integral. Given s, m ranges in steps of two from Σ|sᵢ| to the sum of the largest counts ≤nᵢ of the prescribed parity. For **distinct** vertices the displayed k lies between −min(mₓ,mᵧ) and min(mₓ,mᵧ)+2. We never impose that formula on a diagonal entry.

For x≠y set Δ=zₓzᵧ−Tₓᵧ². Adjoin Qeₓ and Qeᵧ to V. Their Gram in the remaining plane is 63²/(126D) times the two-by-two submatrix of T. The determinant of all 44 columns is thus

    16·14³⁸ D (63/(2D))² Δ = 9·7⁴² ℓ²,

where ℓ is their index in L or zero if dependent. Equivalently 9·2⁴⁰ Δ=49D ℓ². Consequently Δ≥0, DΔ is an integer square (its square root is rational), and 3·2²⁰√(DΔ) is divisible by 7D. No assertion about the index of the 42 columns alone is used.

## A single anchor, with zero diagonals allowed

Choose x with the least **positive** diagonal z=zₓ. Both the zero case and the average matter. The checker finds zero diagonal candidates only for n=(29,13,0,0); all have |s₁|≥8 (first bucket). The sum of squares in that bucket over 99 vertices is 14·29+2·29²=2,088, so at most 32 sites can have zero diagonal. In that case z≤252D/67; otherwise z≤252D/99. Reverse all selected axes simultaneously to put sₓ lexicographically at least −sₓ. This leaves 796 candidate anchors. Every **other** vertex y has zᵧ=0 or zᵧ≥z; it is not required to have positive diagonal, and its sᵧ has no sign normalization.

Write aᵧ=Tₓᵧ. Enumerate every allowed y type (sᵧ,mᵧ) and aᵧ in the displayed arithmetic progression within ±√(z zᵧ), retaining all that pass the k and index tests. Exactly one site, the chosen anchor, is reserved separately. For a stronger test also take both signs of

    fᵧ = ±√(D(z zᵧ−aᵧ²)).

These signs can be chosen consistently. Realize T as the Gram of planar vectors with x along the positive first coordinate. The first coordinate of y is aᵧ/√z and its second is fᵧ/√(Dz). Hence any two distinct other vertices y,t must have

    Tᵧₜ = (D aᵧ aₜ + fᵧ fₜ)/(Dz).

For the signed test require this to be integral and to pass the k, nonnegativity and index tests for that pair. Joining distinct signed types that pass gives a graph whose cliques contain the type support of any actual population. Repetitions are permitted; no test on two copies of the same type is needed.

## Moment prices

With S=VU, the column sums of S,a,f are zero. Also

    SᵀS=14N+2NCN,    Sᵀa=Sᵀf=0,    aᵀf=0,
    aᵀa=126Dz,       fᵀf=126D²z,    Σ mᵧ=16·42.

Indeed the two planar coordinate columns are orthogonal, have squared norm 126D each and lie in the remaining plane. These identities include the anchor row, for which aₓ=z and fₓ=0. For each site take its column of 1, m, the signed sums of the nonempty buckets in order, a, optionally f, and the upper-triangular quadratic products of all entries **after m** in row order. Subtract the anchor column from the target totals before testing the other 98 sites.

For 791 anchors a single integer combination is nonnegative on every candidate column but strictly negative on the remaining target. For the other five use the signed graph and a bank of 17 prices in total. A price need only cover one allowed set of types at a time. The verifier checks the entire clique cover recursively: if no price covers the current set, split on a vertex, either omitting it or intersecting with its closed neighborhood. Both subsets must be smaller. An uncovered clique would be an error. Every site combination of nonnegative integer multiplicities is thereby excluded, proving the claim.

## Verification

Run `python3 -IB verify.py` with Python 3.10+ and its standard library. The price entries are sparse pairs (column coordinate starting from zero, signed multiplier); they are read in generated anchor order within each population. Numerical LPs were used only to find prices. All checks use unbounded integers and the verifier generates every required population, anchor, pair test, moment column and signed compatibility graph from the formulas above.

