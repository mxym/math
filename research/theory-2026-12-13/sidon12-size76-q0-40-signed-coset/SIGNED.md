# A signed-coset obstruction for projected rank two on the 40-side

Assume exactly the hypotheses of [R](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/rank-preliminaries.md) in the 36+40 split: size 76 Sidon in binary twelve-space, affine hyperplane width at most 45, nonzero sum g, polar rank ten for q on g⊥ and q zero on its radical. Let a be its nonzero radical vector. Translate the two sections separately into ker a and retain multiplicities in the projection onto X=ker(a)/⟨g⟩. Use U for the unnormalized Walsh transform of the 36-list and V for that of the 40-list on X. Suppose the 40-list's binary matrix ∑xxᵗ has rank two and write W for its image. Present conclusions are necessary conditions **only**.

By R the original 40-section has sum g, and β=(−1)^(V/4) has mean 1/2. As β(0)=+1, its negative set is **not** a linear subspace. Its quadratic exponent is constant along the radical W⊥ (nonzero bias), so this set is the single coset restricting to one nontrivial character ξ of W. Label W={0,w,u,v} with ξ(w)=+1, ξ(u)=ξ(v)=−1. Write Y=X/W and choose a linear splitting X=Y⊕W. Thus z∈Y* identifies the original frequency (z,ξ). All calculations with z below use this same affine chart, including z=0.

Write α=(−1)^(U/4) and s(z)=α(z,ξ). Since αβ=−σ for the ambient sign σ=(−1)^q on the frequency quotient, s is the restriction of σ to this coset. Put

    J(y) = (1/256) ∑_z s(z)(−1)^(z·y),      λ = J(0).

Write m(x),ℓ(x) for counts of unordered pairs of distinct indices in the 36- and 40-lists, respectively, with X-sum x. Keep repeated projected points, including pairs of sum zero. Put

    B_x = 2m(x)+ℓ(x),
    m⁻(y) = ∑_{t∈W} ξ(t) m(y+t),       ℓ⁻(y) = ∑_{t∈W} ξ(t) ℓ(y+t).

At a point of the negative coset, V has magnitude 4 or 12 and |U|+|V|≤12. Neither transform has a principal exception here. Put Z={z: U(z,ξ)=0 and |V(z,ξ)|=4}. Then

    U²+V²/2 = 48+24s−64·1_Z.

Indeed for |U|=4 both magnitudes are four and s=−1. With s=+1 either |U|=8, |V|=4 or U=0, |V|=12, except on Z. In the signed chart the same left side is 56 plus the unnormalized Fourier transform of 2m⁻+ℓ⁻ by direct expansion of the two squares. Normalized inversion gives

    2m⁻(y)+ℓ⁻(y) = −8δ₀(y)+24J(y)−Ẑ(y)/4,                  (1)

where Ẑ is the **unnormalized** transform of the indicator on the chart. In particular

    D + |Z|/4 = 24λ,
    D = (4−B_u)+(4−B_v)+B_0+B_w.                            (2)

Each direction of X has at most two lifts to actual pair sums in ker a, and at zero only one nonzero lift. Thus m+ℓ≤2 everywhere, m(0)+ℓ(0)≤1, and D is a nonnegative integer. The polar rank r of the restriction s is six or eight, since restriction by codimension two costs at most four ranks. By the quadratic Walsh formula the nonzero J values have magnitude 2^(−r/2). Hence λ belongs to {0,1/16,1/8}.

* If r=8, every J equals ±1/16 and positivity forces λ=1/16. Integrality in (1) forces Ẑ(y)≡2 mod 4 everywhere. Thus |Z|=2 or 6 by (2). Furthermore |Z|−Ẑ(y) is twice the number of z in Z evaluating to one at y. Those counts are even for every y, so ∑Z=0. Two distinct points cannot sum to zero, hence |Z|=6 and D=0.
* If λ=0, equation (2) gives D=|Z|=0.
* If λ=1/8, then r=6. Here 24J is integral, so Ẑ≡0 mod 4, again ∑Z=0. The four possible pairs (|Z|,D) are (0,3), (4,2), (8,1), (12,0).

Whenever D=0, all four terms in D vanish. The bounds on m+ℓ force exactly

    (m(0),m(w),m(u),m(v))=(0,0,2,2),
    (ℓ(0),ℓ(w),ℓ(u),ℓ(v))=(0,0,0,0).

Thus in particular in both λ=0 and λ=1/16 the 40-list projects **injectively** to Y. The 36-list has four pairs collapsing there, all of opposite ξ-sign; no three points project together since among three at least two have the same sign. The signed 36-projection on this chart is therefore supported on 28 distinct points with coefficients ±1. This is not an exclusion of those cases.

For orientation, define K=ℓ(0)+ℓ(w)−ℓ(u)−ℓ(v). The number of z with |V(z,ξ)|=12 is 48+4K, since the negative slice's second moment is both 40+2K and 16+128·#{|V|=12}/256. This is a signed affine slice, not a thirty-point frequency set on the principal slice.
