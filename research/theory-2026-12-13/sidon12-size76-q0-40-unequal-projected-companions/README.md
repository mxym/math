# The two projected companion tensors are unequal

We prove inequality of **two alternating tensors**, not necessarily of their support subspaces. Use the [physical companion setting](https://github.com/mxym/math/tree/5ac28b07ebac63fdd231ca894d4d89dc2c977dd3/research/theory-2026-12-13/sidon12-size76-q0-40-physical-companions). In binary dimension twelve, assume a size-76 Sidon set with affine hyperplane width at most 45, total sum g nonzero, polar rank ten and q(a)=0 for the nonzero radical vector. Keep the split 36+40, rank two on the projected 40-side with image W, signed mean λ=0 and cell sizes (12,12,12,4). All claims below are conditional on these hypotheses.

Use E, the eight-space in X containing W, and the cell labels P=L, A, B, C at 00,01,10,11 respectively. Thus L is a two-space and L∩W=0. For any cell i write v_i for its Walsh sum using E coordinates, g_i=v_i/4 modulo two, and M_i=∑xxᵗ for its binary second moment on E. These are alternating matrices since the cell sums vanish, and g_i has polar matrix M_i. In fact an evaluation of weight b has b even, and g_i is the constant |i|/4 plus binom(b,2) modulo two. An overline means projecting the tensor to K=E/W, equivalently restricting the form to W^⊥ in E*. Put

    A₀ = overline(M_P+M_A),      B₀ = overline(M_P+M_B).

**Claim: A₀ ≠ B₀.** In particular this is independent of the numerical lower obstructions for the opposite plane counts.

## 1. High positions and a fourth moment

Assume equality. The sum of all four projected matrices vanishes since the full 40-side moment has image W; the separate cell sums and even sizes make the cell label coordinates irrelevant to this identity. Thus

    overline(M_C)=overline(M_P),       rank(M_C+M_P) ≤ 4.         (1)

The rank bound follows since the form vanishes on a codimension-two space.

A high position of C is a nonzero t in E* where |v_C(t)|=8. We need two properties: |v_C|≤8 away from zero, by the anti-radical cut containing C; and at every high C position

    t kills L    if and only if    t restricts to ξ on W.          (2)

Here ξ is the negative-sheet character from [the signed-coset and cell results](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset). Indeed the four extensions of t to X give the Hadamard transform of the four cell values. Off that sheet the four magnitudes are 0 or 8, so a high C position leaves all other cell values zero by Parseval. On that sheet the magnitudes are 4 or 12; only a diagonal pair can reach 12 because either of the two anti-radical label frequencies reverses the sign s, and s negative forces magnitude four. With h occurrences of magnitude 12, the sum of the four squared cell values divided by 16 is 1+2h. High C requires h=2, with just one more nonzero cell value of magnitude four. The other cell label must differ by 11 from C, since the difference 11 of the two slots where both contributions add in absolute value annihilates the nonzero label difference. Hence the other cell is P. Now |v_P|=4 exactly on L^⊥, proving (2).

Write k for the common number of high C positions on the ξ-sheet and on L^⊥. The sheet in E* is an affine six-space. The polar rank of the restriction of g_C there is two by (1): M_P is the simple bivector of L and L∩W=0. Thus the weight of g_C on this sheet is 16,32 or 48 by the quadratic Walsh formula. The mean square of v_C there is 12 because C is injective modulo W, as averaging the cross terms requires a difference in W. There is no principal frequency on the sheet. Thus

    16 wt(g_C on ξ) + 64 k = 64·12,

giving k=8,4 or 0. On L^⊥ the mean square is likewise 12: L's three nonzero directions are already saturated by P, so C is injective modulo L. This time the principal value 12 counts as odd and contributes an extra 128 beyond 16. Therefore

    wt(g_C on L^⊥)=40−4k.

Weight eight on a six-space is impossible for a quadratic (it would give bias 3/4). This leaves k=0 or 4.

Use the 16-point union P∪C in its nine-space, with spectrum F and γ=(−1)^(F/4). It need not be an anti-radical cut. Its nonprincipal magnitudes are 0,4,8,12; exactly k have magnitude twelve, since each of the k high C positions killing L gives one such extension. At t=0 the nonprincipal extension has magnitude eight. Relative to the identity F⁴=64F²−384(1−γ), each magnitude twelve adds 12,288 and the principal value adds 49,152. Hence the average fourth moment is

    64·16−384(1−mean γ)+24k+96
      = 3·16²−32 + 24(1+p_C),

where p_C is the number of planes in C. The only other plane is P because C has no pair direction in L. The exponent of γ is independent of the last bit and has polar rank at most four by (1). Consequently

    1+p_C−k = 16 mean γ     is a multiple of four.

The cell C affinely spans E since |v_C|<12 at nonzero positions. The kernel of its augmented columns has dimension three and contains the all-ones word. Weight-four words correspond to planes, and each uses one of the three nontrivial complementary word pairs. Thus p_C≤3, forcing p_C=3.

## 2. The physical symplectic space

These three planes are disjoint. Two cannot intersect in two points since a shared pair would give three representations of its direction, whereas only two lifts along g are available. An intersection in one point would give a six-word in the augmented kernel, impossible since all three nontrivial pairs have weights 4 and 8. Write U_i for the three physical plane directions, i=1,2,3. The affine span of C is generated by these directions and the two relative plane offsets. Its dimension eight forces the U_i to be in direct sum, of dimension six together, and the offsets independent modulo that sum. Write U=U₁⊕U₂⊕U₃.

Each of the three nonzero directions in each U_i occurs twice from its plane. In particular W contains none, by injectivity modulo W, and L contains none, because each nonzero L direction already occurs twice in P. In other words **neither W nor L may contain a nonzero vector supported in a single U_i**.

The moment of a plane with direction basis a,b is abᵗ+baᵗ, independent of offset. Thus M_C is nondegenerate on its six-dimensional support U, with inverse symplectic form ω the orthogonal sum of the three plane forms. We record the linear algebra giving

    L⊂U nondegenerate,       W⊂L^⊥ω in U totally isotropic.       (3)

Indeed M_C+M_P has rank **exactly** four by (1) and rank subadditivity. Its four-dimensional support H together with L spans U: their sum contains the image of M_C and has dimension at most six. Hence U=H⊕L. In a basis respecting this decomposition the tensor M_C is the block sum of the nondegenerate restrictions of M_C+M_P to H and of M_P to L. Inverting gives L nondegenerate and H=L^⊥ω. By (1) the rank-four tensor on H projects to zero modulo W. Equivalently the annihilator of W∩H in H* is totally isotropic for this nondegenerate four-dimensional tensor. Indeed these are precisely the restrictions to H of the functionals on E killing W, by extension of linear forms. Its dimension is at most two, so W⊂H. The annihilator is now a maximal isotropic plane; under the tensor isomorphism H*→H it maps to W, proving (3).

## 3. The three individual plane directions

Let L_i,W_i be the projections of L,W onto U_i along the other two blocks. For every nonzero linear functional t_i on U_i there is a high C position whose restriction to U is t_i on this block and zero on both others. In fact the plane in this block contributes zero, and the two others contribute signed fours. Choose the values on the relative offsets to make the latter two signs agree, possible by independence modulo U. Hence (2) gives, for all three nonzero t_i,

    t_i kills L_i    ⇔    t_i composed with W→W_i equals ξ.        (4)

We read ξ additively here, with 1 denoting the negative sign. The number of left-hand solutions is 3,1,0 in projection ranks 0,1,2 for L_i. The right-hand number is 0 if ξ does not factor through W_i, and otherwise 2^(2−dim W_i), since ξ is nonzero. Thus each L_i has dimension one or two, with dimension one exactly when W_i has dimension two. If L_i has dimension two, W_i has rank at most one, and a nonzero rank-one projection of W has kernel different from ker ξ.

The pullback of a symplectic plane form to a binary two-space is nonzero precisely for a full-rank projection; in that case it is the unique nonzero alternating form on that space. By (3) the number of full-rank projections of L is odd. There are two cases.

* All three have rank two. Every nonzero projection of W has rank one, with kernel among just two possible lines of W, those different from ker ξ. Both types must occur for W to embed into U. With only three blocks, one type occurs just once. A nonzero vector on the kernel line of the other type therefore has a single nonzero component, which is forbidden.

* Ranks 1,1,2 in that order. In the first two blocks write the L projection as a_i λ_i, with a_i nonzero and λ_i a nonzero linear form on L. The unique nonzero functional killing a_i is ω_i(a_i,·), where ω_i is the plane form. By (4) the contributions from these blocks to ω on L×W add to (λ₁+λ₂)⊗ξ. The third W projection is zero or rank one. If it has rank one its contribution is μ⊗η for a nonzero μ on L (the third L projection is onto) and a nonzero η distinct from ξ. This cannot cancel the first two contributions, contrary to orthogonality in (3). Thus the third W projection is zero and λ₁=λ₂. A nonzero vector in their common kernel in L has only its third component nonzero, again forbidden.

This contradiction proves A₀≠B₀. It makes no assertion that the two support subspaces are distinct.
