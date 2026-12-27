# At most one doubled positive pair on the last negative four-shore

Zhang, Yongxian

The only negative-center, four-ordinary-neighbor spectrum still under study in the selected rank-42 E212/r7 branch is m=4, e(X)=120, T(X)=6. This note excludes all three neutral-repeat topologies and the two-positive-repeat topology. It leaves exactly two combinatorial possibilities, no repeated remote station or one positive repeat; neither is asserted realizable. The proof does not exclude the whole signed spectrum or the whole rank.

Use the notation and native charge floors of [the earlier two-228 transfer](https://github.com/mxym/math/commit/5bd96335a5f3d9eea7ddbd19730767d62c62fc48), [the signed overlap](https://github.com/mxym/math/commit/1243d7fd6b8f61475a04785d7d24d8aab013ed87), and the [signed four-shore reduction](https://github.com/mxym/math/commit/68297c5c55de51bd670a80e88e02c41a033cc851). Write S(o)=N(o)∩X and d_x=(3I−A)e_x. Each matched low arm has
```
S(C_i)={p,U_i,R_i},     S(F_i)={z,a_i,b_i}.
```
Here s(p)=−1, s(z)=s(a_i)=1, s(b_i)=0. The p-local U_i are distinct and paired to C_i in N(p); the R_i are remote and nonadjacent to U_i. The unique edge of S(F_i) pairs b_i to z (ν_i=1) or to a_i (ν_i=0). These four exterior F_i are all s-negative, while C_i are s-neutral. All physical sites in the displayed words other than p and z have native cost six, i.e. their integral native columns Δ_x have sum −11, squared norm 29 and all entries in [−2,1]. At z the native norm is 31. Δ is symmetric and (A+4I)Δ=−2J. For all arms, the two exact transfer equations are
```
s+Δ_Ui+Δ_Ri = d_z+d_ai+d_bi,     Δ_z+Δ_ai+Δ_bi = d_p+d_Ui+d_Ri.
```
Physical footprint Gram is preserved by the ordinary involution. Since C_i and C_j already share p, F_i,F_j already share z, a repeated R is equivalent to a further shared physical v in those F triples. At most two arms can share R (p,R have just two common neighbors); repeat groups are disjoint pairs. The ordinary C vertices are independent and so are the F vertices. The affine transfer does not assume that the involution extends to an automorphism of the full graph.

## Native uniqueness and the single-arm entries

If a cost-six column Δ_x has a −2 entry at y, the field Δ_x+d_y has charge 2 and norm 29+23+2(2−14)=28. Every integral charge-two vector of this norm has entries in {−1,0,1}: testing its difference and sum with d_j gives norms 43−14u(j) and 59+14u(j), constrained by the charge-one/charge-three floors 23/33 respectively. Since d_y(j)≤0 off y, Δ_x has *no other* −2. Its eight +1 sites follow from the native mass and norm; exactly six are adjacent to y because AΔ_x(y)=6 and Δ_x≥0 on N(y). The other two, along with y, are the complete positive support of Δ_x+d_y. Thus −2 entries between cost-six sites form a partial matching (possibly a diagonal entry). This statement is independent of the present m4 repeat topology.

For every low arm the reverse transfer at R_i equals 3; each of the three summands is ≤1 by symmetry at R_i. Thus Δ_Ri(z)=Δ_Ri(a_i)=Δ_Ri(b_i)=1. Substitution into the forward equation at z,a_i,b_i gives Δ_Ui(z)=1−ν_i, Δ_Ui(a_i)=ν_i, Δ_Ui(b_i)=1.

## A neutral repeat is impossible

Suppose a repeat v is neutral, so a_1,a_2 are distinct positive private tips. The two common neighbors F_1,F_2 of z,v prohibit z~v, hence v~a_i for both arms. Evaluate the forward equation of arm 2 at a_1. Its left side starts with s(a_1)+Δ_R(a_1)=2, while the right side is at most −1 since v~a_1 and a_1 is not in the second F footprint. This forces Δ_U2(a_1)≤−3, impossible.

## A positive repeat forces an exact sign pattern

Write its common sites as z,v and private tips as b_1,b_2. The b_i are nonadjacent since the U_i are nonadjacent and the physical adjacency sandwich preserves the difference of the paired footprints. Subtracting paired transfer equations gives Δ_U1−d_b1=Δ_U2−d_b2 and Δ_b1−d_U1=Δ_b2−d_U2. The cross native Δ_Ui(b_j), i≠j, are −2: diagonal entries Δ_Ui(b_i)=1 by the preceding single-arm relation, and shifting from d_bi to d_bj changes by three at the private tip. Therefore
```
T=Δ_U1+d_b2=Δ_U2+d_b1,     V=Δ_b1+d_U2=Δ_b2+d_U1
```
are actual charge-two norm-28 fields with three positive and 25 negative sites. V is positive exactly at U_1,U_2,R. The first two follow from the cross −2 entries and the third from Δ_R(b_i)=1 and R not adjacent to U_i. At p, V=−1. Exactly two V-positive points neighbor p, so exactly two V-negative points neighbor p by AV=−4V−4. They are C_1,C_2 by the ordinary formula Δ_x(o)=−[f(o)~x]. **Every other local U_h has V(U_h)=0.**

For the exact s overlap one does not require s(R)=0. If K=Δ²−(3I−A)² then K annihilates e_p+e_Ui+e_R by the paired transfer, since (3I−A) commutes with Δ. K_pp=0 and K_UiUi=K_RR=6, hence K_pUi=K_pR=0 by the three coordinate equations. Thus s·Δ_Ui=2−7, s·d_bj=2, giving s·T=−3. T is positive at both private b and is negative at both F_1,F_2, by the ordinary formula. Direct native evaluation gives T(z)=1−ν_1−ν_2, T(v)=ν_1+ν_2−1. If the two phases agree, the third T-positive would be an s-positive (z or v), so s·T≥1−5+2=−2, impossible. Hence ν_1+ν_2=1 and T(z)=T(v)=0. In s·T the possible third T-positive contributes at least −1, at most four other s-positives can have T=−1, and the two doubly negative F's contribute 2. Equality at −3 forces all four other s-positive sites to have T=−1, the third T-positive to be s-negative, and the only common negative sites to be F_1,F_2.

## No second positive repeat

For a different low arm h use V(U_h)=0. As it is a different physical p-local from U_2 and not adjacent to U_2, the V formula forces Δ_Uh(b_1)=0. At U_h, the reverse transfer of arm 1 therefore gives
```
Δ_Uh(v) = ν_h−2−[U_h~R].
```
Indeed Δ_Uh(z)=1−ν_h, the term at b_1 is zero, and the right-hand side is −1−[U_h~R]. If h belonged to a second positive repeat, apply its T' formula at v. Since v is an s-positive distinct from z and that second shared positive, T'(v)=−1; its private tips are neutral and are not v, so Δ_Uh(v)=−1+[v~b_h']≥−1. The displayed identity now forces ν_h=1. Both members of the hypothetical second pair satisfy this, in contradiction with their opposite phases. The proof covers either ordering of the two matching phases and all possible identifications of physical tips and cross arms.

## Extra 228s if a remaining ordinary arm has ν_h=0

For the one-repeat case the displayed identity, the native lower bound, and uniqueness of a −2 in the cost-six column at v show at most one of the other two arms can have ν_h=0. Such an arm must have U_h not adjacent to R and Δ_v(U_h)=−2. For its partner other arm k the identity forces ν_k=1 and U_k not adjacent to R, since no second −2 can occur in the v column. Normalize the twin so that ν_1=0 and ν_2=1. Then **V'=Δ_v+d_Uh is a third true 228 with complete positive support {U_h,U_2,R}.** It is 1 at U_h by definition, at U_2 since Δ_v(U_2)=1 and U_2,U_h are distinct unmatched local sites, and at R since Δ_v(R)=1 and R misses U_h. Also T'=Δ_Uh+d_v is another true 228, positive at z and v, and at b_h if b_h does not see v. These conditional new fields are not an exclusion of the final one-pair topology.
