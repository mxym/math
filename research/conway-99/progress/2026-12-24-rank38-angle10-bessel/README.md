# A rank-38 bound for the actual 018 angle ten without any missing shell

Zhang, Yongxian

Let E10 count unordered distinct true 018 lines at ordinary absolute product ten, and let c10 be those pairs having the same projective residue. Let L016=G016/2 be the actual number of unoriented 016 lines. At rank 38, without assumptions about 026, 337 or any other type,
```
E10 + 49 c10 ≤ 1000 L016.
```
This is a bound, not an exclusion of angle ten.

For each fixed orientation q of an actual 016 line, an unordered split into two actual 018 fields x+y=q is counted once (the input signs are fixed by q). Conversely every angle-ten line pair has exactly one such sum after orienting them oppositely, up to simultaneous negation. Put w=(x−y)/2; w²=14 and w⊥q. In the six-dimensional nondegenerate square-determinant residue space over F7, q²=16≡2 is nonzero and square. Its orthogonal complement is a five-dimensional nondegenerate square-determinant space, represented by five squares. Every nonzero residue w lies on a singular projective point. Its residue is zero exactly when the two 018 residues agree after orienting x·y=−10: dependent residues have normalized norms 18≡4, and −10≡4 forces the same, not opposite, sign. Write n(q) and n0(q) for all splits and zero-residue splits.

The singular points in this five-space lie in 400 maximal totally isotropic two-dimensional vector planes; each singular point belongs to eight. This is the order-(7,7) parabolic quadric; the script checks the incidence directly as well. Every zero-residue split is visible in all 400 planes. Fix one plane and take every visible half-split w. For two distinct splits, each pair of fields picked from the two is nonparallel: equality would recover the other field from q, and opposite equality would force a field to have two distinct products ±8 with q. The real products between their halves are integers since x·x′=4+w·w′; the four true 018 cross-products are 4±w·w′. The [unconditional absolute-ten bound](https://github.com/mxym/math/commit/9f9132db5b9b66960ab7e454562da1a9de362627) gives |w·w′|≤6. Total isotropy makes the integer a multiple of seven, hence zero. The m visible vectors w/√14 are thus a real orthonormal family in the −4 eigenspace perpendicular to q.

For the adjacency matrix A of the SRG, the orthogonal projector on that eigenspace is P=(3I−A+J/9)/7. Subtract qqᵀ/16 to remove q, and then subtract the m orthogonal projectors wwᵀ/14. The residual is PSD. At any vertex u in the support of q, q_u=±1, and the two unit fields x,y sum to q; thus w_u=±1/2. Multiply the residual by 56 and conjugate the support by the signs q_u. The diagonal is 56(4/9−1/16)−m so m≤21. If m=21 it is exactly 7/18. Choose one positive support vertex u and one negative support vertex v. Their off-diagonal *before* removing the visible projectors equals 8A_uv−79/18. The removed contribution is the sum of 21 signs (2q_u w_u)(2q_v w_v), hence an odd integer. For either A_uv=0 or 1 the distance to any odd integer is at least 11/18. A PSD two-by-two principal minor with equal diagonal 7/18 cannot have this off-diagonal magnitude. Therefore every plane sees at most 20 true splits.

Incidence counting at fixed q gives 8(n(q)−n0(q))+400n0(q)≤400·20. Summing over the physical unoriented q (choosing one representative per line) proves the result. Run `python -I verify.py` for the finite and rational checks; the proof needs no numerical optimizer.

An independent finite-incidence implementation reproduced 400 singular points, 400 maximal planes, exactly eight incidences per point, and the two residual distances 11/18 against the 7/18 diagonal.
