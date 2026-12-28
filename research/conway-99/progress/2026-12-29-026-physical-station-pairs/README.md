# Physical station tensors force 026 pairs at half-distance sixteen

Zhang, Yongxian

In a putative SRG(99,14,1,2) at rank 38 take **any** subset of M different genuine neutral norm-26 lines, identifying the two signs of a vector. No palette assumption is needed. For the projective half-distance r=26−|x·y| let E count unordered distinct pairs with r≤16. The standard-library certificate proves
```
2E ≥ s M(M−1) − d M,
s = 1459178814254216572835980785512889836936269077843771701/7052225197097364280308153070306896353579882500000000000000,
d = 743057715252457/50000000000000.
```
In particular a set with no such pair has at most 71,825 lines. Apply the [proved clean-subset count](https://github.com/mxym/math/commit/68ad2ab2fdbce3918e92b4db62d50534132aef26): in the second entrance (no true 018, some genuine 026) with B=G337≤5000, its ≥74,912 clean matching axes have at least **23,924** such close pairs; they furnish ≥11,962 distinct long sum vectors up to sign. On the entire 026 population in this region there are at least **114,964** close pairs. Indeed the cited N5000 certificate actually prices T−2B−W+(354889/39640)B≥2371974971/19820, not just the clean count; W≥0 yields T≥84,912. The two pair counts overlap. These are new necessary physical incidences, not exclusions. The [earlier centered five-dimensional wedge price](../2026-12-24-026337-joint-five-dimensional-wedges/) counts r≤17 and also handles centered 337s; our shorter radius here is for genuine **026 only**.

## The individually projected physical station kernels

All lines have representatives x with thirteen +1 and thirteen −1 coordinates. The projector onto the 44-dimensional real −4 eigenspace is P=(3I−A+J/9)/7. Normalize each projected station P e_i to unit length p_i; its unsquared length before normalization is 2/3. Distinct normalized stations have product −2/7 on adjacent sites and 1/28 otherwise. For a unit line representative u=x/√26 we thus know each u·p_i = t x_i, t=3/(2√26), not just the angular average. This uses the same physical frame as the [earlier aggregate 016/018 anchors](../2026-12-24-real-harmonic-frame/); the deletion below acts on **each field's whole 99-component evaluation vector**, and retains the actual support overlap.

Let H_l denote the standard unit-diagonal Gegenbauer kernel in dimension 44, given by the recurrence in verify.py. This is the Gram kernel of spherical harmonic feature vectors. Put e_l=H_l(−2/7), n_l=H_l(1/28). The station-feature Gram has eigenvalues
```
λ0 = 1+14e_l+84n_l,   λ+ = 1+3e_l−4n_l,    λ− = 1−4e_l+3n_l
```
on the constant, +3 and −4 spaces. They are strictly positive in the used degrees. If V_x is its 99-vector of evaluations H_l(t x_i), orthogonally deleting this station span subtracts V_x^T Gram^(-1) V_y from H_l(x·y/26); the residual matrix on any list of fields is PSD. For odd l we have V_x=H_l(t)x, so the subtracted kernel is exactly H_l(t)^2(x·y)/λ−. For even l put g=H_l(t)−H_l(0), μ=H_l(0)+26g/99. Then V_x has constant part μ and centered part g(|x|−26·1/99). We may subtract the slightly smaller PSD kernel
```
99μ²/λ0 + g² (|supp x ∩ supp y|−26²/99)/max(λ+,λ−),
```
since the difference from exact projection is PSD on the perpendicular complement of the constants. Normalize each residue kernel by its positive diagonal. All evaluations used are rational: H_l(t) if l even and H_l(t)/t if l odd are rational.

## Signed support kernels, finite residues and physical cells

Write a=x·y, h=|supp x ∩ supp y|, and align the representatives to a≥0 for each evaluated pair. For p pairs of signed coordinates and a Johnson degree j use
```
J(n,k,j,h)=Σ_i (−1)^i C(j,i) C(h,j−i) C(k−h,i) / [C(k,j−i) C(n−k,i)],
S(p,j)=[z^p](1+z)^((h+a)/2)(1−z)^((h−a)/2) J(99−p,26−p,j,h−p)/C(26,p).
```
For h<p set S=0. The Johnson kernel is PSD: use the product of j differences (1_U(i)−1_U(k)) over uniformly chosen pairwise-disjoint ordered coordinate pairs, and average the product of these features for the two k-sets, dividing by their common positive diagonal. Conditional on a nonzero evaluation at the first set, direct expansion gives the displayed J. For S, take a direct sum indexed by chosen p-subsets of coordinates. A field is zero in a component unless its support contains that subset; otherwise multiply the Johnson feature for the remaining support by the product of those p actual signs. This gives the displayed normalized S. Multiplication of PSD kernels is allowed by tensor product.

The rank-38 [corrected quadratic space](../2026-12-24-rank38-projective26-pool.md) gives a residue of norm 5 in a six-square F7 space, with inner product a mod 7. The 9 ordered relations are same, opposite, or noncollinear at each dot 0…6. These are isometry orbits: on a 2-dimensional span the two independent marked vectors and their Gram specify an isometry, which extends by Witt extension, including degenerate spans. verify.py enumerates the 16,856 finite vectors, computes the nine product tables by one orbit representative each, and proves each used real symmetric kernel K satisfies K²=cK with c>0. For the conjugate pair it checks in Q(√2), then replaces √2 by the **smaller** rational 1414213562373095/10^15, a convex combination of the two PSD kernels. Sign symmetries of the finite, real and support factors cancel for every chosen product; the result is an honest kernel on the projective lines, independent of the representative signs.

Distinct lines have a≤19 by the nonzero neutral minimum 14. Same residue at a=19 would give a nonzero native 014 difference, which is excluded in the cited corrected quadratic space. Set r=26−a. If a neutral difference of squared norm 2r has k positive double entries, choose any t of them, S. Subtracting D_S=(3I−A)1_S gives charge −t, coordinate sum 11t and squared norm 2r−7t+2t²−14e(S). Integral coordinates force the latter ≥11t. Apply to each sign separately, for every t≤k. On x−y this bounds the opposite-sign overlaps; on x+y at r'=52−r it bounds the same-sign overlaps too. Together with h=a+2·#opposite≤26 these necessary constraints leave 176 triples (a,finite relation,h). They are **not** declared realizable. No further angular exclusions, matched-shore conditions, or optimizer output are assumed.

The checker multiplies eleven listed PSD products by positive rational coefficients. The sum has constant diagonal d; on every allowed off-diagonal it is at most 1_(r≤16)−s by direct exact comparison. Summing over ordered pairs proves the inequality. Monotonicity above the threshold and exact ceilings give the stated applications.

## The different long sums

The at-most-two splitting threshold for this range also follows from the earlier [short parity theorem](../2026-12-24-all-short-parity-three/) and [two-pool distinct long stock](../2026-12-25-rank38-two-pool-distinct-long-stock/). The following is a separate short proof; the new quantitative result is the physical-station projection and radius-16 pair lower bound.

Choose sign so x·y>0 for each counted pair. For a fixed long sum up to sign, orient it as 2c and write a splitting as the unordered pair c±v_i. Here ||2c||²=104−2r, ||v_i||²=r/2. For different splittings the four endpoint differences are up to sign v_i±v_j, nonzero neutral vectors with squared lengths between 14 and 2r−14, adding to 2r. If r<14 even two splittings are impossible. When r≤16 the **shorter** difference for each pair of splittings has squared norm 14 or 16 (neutral norms are even); it is a genuine Fano or ordinary 016, respectively, since a double entry would shift to charge one at norm at most 11. Suppose there are three splittings. Color each edge of their K3 by this shorter type. Some vertex has two incident edges of the same color. Orient the other two v's independently so that the two shorter differences are f=v_i−v_j and g=v_i−v_k. Their difference has squared norm at most 2r−14≤18. The lines f,g are distinct: f=g would identify the two splittings, and f=−g would require v_i=(v_j+v_k)/2, impossible for distinct equal-length vectors. Thus f·g≥(14+14−18)/2=5. This contradicts the [Fano/Fano angle bound](../2026-12-24-026337-joint-five-dimensional-wedges/) or the [all-rank ordinary 016 bound](https://github.com/mxym/math/commit/a71ca16304148ea382621e65b70d710c59a7c05d). Each long sum (up to sign but not arbitrary scaling) supports at most two of the counted pairs. This multiplicity argument itself needs no rank restriction.

Run `python3 -IBu verify.py` (Python standard library). No optimizer, native extension, remote fetch, or prepared graph is used.
