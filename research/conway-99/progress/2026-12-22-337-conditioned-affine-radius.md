# Conditioning the second positive in a same-star 337 fiber costs at least 14/5 in squared radius

Zhang, Yongxian

Use actual Euclidean coordinates of genuine 337s on the no026 root profile and radius r=37−b·b′. Let p be their common positive, O its four zero seats, A their mates in the link, B0 the other six. The prior one-flip result (e24b6bc59208262b3c953dff64761136a2d201df) gives the exterior 84-label center t_ij=−c_i−c_j, costs c=3/8,1/8,0 on O,A,B0. The exterior residual s has zero seat-row sums and squared norm 31/2. Physically it is not just an arbitrary array with zero row sums: extended by zero on the closed star, it belongs to the genuine −4 eigenspace. One direct proof uses the stationary affine field μ with the original fixed values on the closed star and t on the exterior. Indeed, μ=d_p+(3/8)D_O+(1/8)D_A (its charge 1+12/8+4/8=3; at p it is 3−2=1, at O it is −1+9/8−1/8=0, at A it is −1+3/8−3/8=−1, at B0 −1). Thus s=b−μ is neutral and vanishes on the entire closed star.

The Euclidean orthogonal projector onto the −4 eigenspace E is P_-=(3I−A)/7+J/63. This matrix acts as identity on E and as zero on the +3 eigenspace and constants. It has rank 44. For L={p}∪N(p), let R be the orthogonal projector onto E∩{v|_L=0}. Its matrix is
```
 R=P_-−P_-[:,L](P_-[L,L])⁺P_-[L,:],
```
with + the Moore–Penrose inverse. The 15×15 restricted Gram has rank 14. For instance 63P_-[L,L] has diagonal 28, off-diagonal −8 on the fourteen radial edges and seven mate edges, and +1 otherwise; it has one linear dependency, the root eigenrow. For an explicit eigenvalue check the 7 mate-pair antisymmetric directions have eigenvalue 36; the 6 pair-constant, pair-sum-zero directions have eigenvalue 18; on p and the constant vector of the 14 seats its matrix is [[28,−112], [−8,32]] of rank 1. Thus R has trace 30 and is zero on the star. Its diagonal is equal at all 84 other positions, since each P_-[L,q] consists of the same constants with two exceptional −8 seats taken from different mate pairs, and the abstract automorphisms of the star Gram are transitive on such seat pairs. This does NOT assume the whole graph has any nontrivial automorphism. Consequently
```
 R_qq=30/84=5/14,
 ||s||² ≥ (14/5) s(q)²
```
for any actual exterior neutral residual. The second inequality is Cauchy with R e_q.

If the complete positive pair {p,q} is prescribed, all the residuals in the seed have s(q)=1−t(q)≥1. This fixes their orthogonal projection along R e_q, removing precisely (14/5)(1−t(q))² from the available squared radius. Hence the remaining radius² is 31/2−(14/5)(1−t(q))²≤127/10. In every four-field same-P same-deck fiber, the average r is at most (4/3)(127/10)=254/15<17, so at least one actual exchange has r≤16. Sharper numbers hold if q has one or two parents in A: t(q)=−1/8 or −1/4; q cannot touch O. No rank or scalar stock assumption is used.

For five common-P fields in the union of a one-flip pair of orientations, set S=Σ_i (b_i−μ_i) over the appropriate μ_i. Again S(q)≥5, so ||S||²≥70. If x,y are its orientation counts, the previous affine-center identity gives Σr ≤(25·31/2−70)/2+(7/4)xy ≤169.25. Among ten r the minimum is therefore ≤16. For five in a pure seed that bound is ≤158.75 for the sum and ≤15 for at least one radius. These provide genuinely shorter equal-secondary prices; a total global count of fields at fixed (p,O,q) is not inferred from them.
For four fields in a pooled one-flip box with the same complete pair, the analogous bound is (16·31/2−16·14/5)/2 + 4·7/4 =108.6. Their actual sum of radii is integral, hence ≤108 and some r≤18. The same-secondary hypothesis also forces the common q to miss both flipped seats whenever both orientations occur (each flipped seat is a zero neighbor of p in one field and both shared p,q neighbors are negative). Its two incident seat parents are fixed among retained A and B0. Thus t(q) is identical in all populated orientations, and the bound with any retained A parent is sharper using (1−t(q))²=(1+k/8)², k=0,1 or2. Independently, the proof with the sum S of the unconditioned residuals already handles different t_i(q) without any adjustment to the distance identity.
