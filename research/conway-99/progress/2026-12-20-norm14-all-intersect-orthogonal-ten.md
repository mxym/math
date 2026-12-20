# All norm-14 supports intersect; an orthogonal family has at most ten lines

Zhang, Yongxian · 2026-12-20

Let f,g be norm-14 Fano vectors in the integral −4 eigenspace of a hypothetical SRG(99,14,1,2). Write s_i, y_i, z_i for the indicator vectors of its supported, singly adjacent and invisible layers (sizes 14,70,15). Define t=s_f·s_g, u=z_f·s_g=s_f·z_g, v=z_f·z_g. The symmetry in u follows either from the old projection identity or the fact that z_i is a common symmetric polynomial in A applied to s_i plus a fixed multiple of the all-one vector (since A s_i=4s_i+2y_i). Distinct norm-14 lines have absolute pairing k in {0,1,2,4}.

The three-layer equations A z_i=3 y_i and A y_i=10s_i+9y_i+14z_i yield
    9(y_f·y_g) = z_f·A²z_g.
Now y_f·y_g=41+t+2u+v; the right side is 30u+27(15−u−v)+42v. Therefore exactly
    2v = 3t + 5u − 12.
No modular or rank assumption is needed.

From the [previous invisible-set independence lemma](./2026-12-20-norm14-support-and-zero-set.md), for even k the equal signed counts in Z_f∩S_g are at most one each, so u=0 or 2. Thus t=0 is impossible, because it would give 2v≤−2. The prior Fano-intersection analysis now determines t entirely:
- k=0 has t=4, one point of each of the four sign-cell types. Either (u,v)=(0,0) or (2,5).
- k=1 has (t,u,v)=(1,3,3).
- k=2 has t=2, and necessarily (u,v)=(2,2).
- k=4 has t=4, namely the shared square, and either (u,v)=(0,0) or (2,5).

In particular every pair of norm-14 supports intersects. The projected support pairing for k=2 is always −2/63; for k=1 it is 1/9. The unsigned support Gram on ANY family of lines has diagonal 14 and its distinct-line entries are precisely 4 for k=0,4, 1 for k=1, and 2 for k=2.

For completeness, in an orthogonal family let d_x be the number of supports containing x. Then d_x≤4. Indeed with H=27I−9A+J and f_i mutually orthogonal, Q=2H−9Σ f_i f_iᵀ is 126 times an orthogonal projector, since it is 126 times the difference between the negative-eigenspace projector and the orthogonal projection on their span. Q has zero row sums and integral entries equal to 2 modulo 9, so the sum of squares in every row is at least 1386: sum (q−2)(q+7)≥0 over its 99 entries. This sum is 126Q_xx=126(56−9d_x); it forces d_x≤5. Equality d_x=5 would force every entry in this row to be 2 or −7, contradicting the diagonal 11, so d_x≤4.

If there are m mutually orthogonal lines, each of the other m−1 supports meets a fixed seven-point shore of any root in exactly two sites (one from each signed cell of the other root). Hence 2(m−1)≤7·3 and m≤11. If m=11, each of the 22 shores has total remaining capacity Σ_{x in shore}(4−d_x)=21−20=1. Every occupied vertex therefore has multiplicity 3 or 4. Summing the unused capacity over the 22 shores gives
    22=Σ_x d_x(4−d_x)=3·#{x:d_x=3},
a contradiction. Thus any orthogonal norm-14 family has at most ten lines.

At global rank 42 all distinct norm-14 lines are orthogonal by the earlier 7-local anisotropic-plane lemma, so the whole rank-42 shell has ≤10 lines, or ≤20 signed vectors. At rank 40, all roots in any fixed projected color or single isotropic projective point, together with all radical roots, are mutually orthogonal, so their total multiplicity is at most 10. Neither restriction is a proof of nonexistence.
