# The seven-adic Jordan layers of the negative Fano field, and a secondary test on actual labelled cores

Research progress, 2026-12-20. Zhang, Yongxian.

Use Π for the projector on the 16-dimensional negative field E supported on Y in the norm-14 Fano split. The projector here is **not** the full rank-44 one. Let χ be the quadratic character of F₇ units; χ(−1)=χ(3)=−1. Write E locally as U_m ⊥ 7V_k ⊥ 49W_5, where m=11−k and all three coefficient lattices are unimodular. Exactly five 49 factors are proved in the [companion note](../2026-12-20-fano-negative-five-49/README.md). The true unscaled metric on E has determinant 3^13·7^(10+k) and Hasse invariant −1 at 7 (rational model I₁₄ ⊥ ⟨3,63⟩). In particular k is odd.

**The actual principal minor.** Physical Y coordinates with signed labels (1,1),(1,2),(1,3),(1,4),(1,5) exist because every label pair occurs. Their five-by-five Gram in the projector metric 147Π, reduced mod 7, is represented by the symmetric integer array

    -12   0  -3   0  -3
      0  -6   0   3   0
     -3   0 -12   0  -3
      0   3   0  -6   0
     -3   0  -3   0 -12

because entry (p,n),(q,t) reduces to 12−9([p=q]+[n=t])−3(B(p,t)+B(q,n)). The integer determinant of this chosen lift is −39366 ≡ 2 mod 7. This is a **principal minor**, not merely a list of pivots. The unknown true integer entries can differ by multiples of 7; no claim is made about their un-reduced determinant. The Gram of the projected coordinate points is the inverse metric E*; indeed projection sends the ambient lattice onto the dual E*. For 49Π its leading nonsingular five-space is therefore the inverse of W_5. The same determinant becomes 2/3^5≡6 mod 7, a nonsquare: χ(det W)=−1. The inverse does not change its square class. Now χ(det U)χ(det V)χ(det W)=χ(3^13)=−1 gives χ(det U)=χ(det V). As a rational quadratic space over Q₇, 49W is just W; call the joint unit block S=U⊥W. For odd k the Hasse invariant of S⊥7V is (−1)^((k−1)/2)χ(det S): cross terms inside the k scaled units have even total exponent on each unit, and the cross terms with S contribute χ(det S). Combining with Hasse = −1 gives

    χ(det U) = χ(det V) = (−1)^((k−1)/2).

In particular k=11 is impossible (m=0 but the formula gives a nonsquare). In the unscaled E the remaining possible positive m are 2,4,6,8,10 and U_m is always of nonsplit type: χ((−1)^(m/2) det U)=−1. ‘Nonsplit’ does not mean anisotropic if m>2. For the integral lattice with Gram 147Π on projected coordinates, the elementary layers are consequently rank 5 with square determinant, then rank k with determinant character −(−1)^((k−1)/2), then rank m with determinant character (−1)^((k−1)/2). This multiplies the Gram form of E* by 147=3·49: all inverse Jordan determinants keep their class, multiplying a rank-d block by 3 contributes (−1)^d.

**How to test a partial configuration.** Construct a physical principal Gram G of 147Π on a given subset of Y. If its first layer mod 7 is the full five-dimensional nondegenerate primary plane, it splits that plane over Z₇. Reduce G by invertible basis changes mod 49: split off unit diagonal pivots by orthogonal Schur complements, using e_i+e_j if only an off-diagonal entry is a unit. Divide the remaining matrix (entries all divisible by 7) by 7, and take its rank q and determinant character d on the regular quotient mod 7. This quotient must be represented by the ambient k-space: q≤k and, if q=k, the discriminant character must be −(−1)^((k−1)/2). These implications do NOT require the projected coordinate vectors to be independent. We do not extend this secondary inference to a missing first layer.

**Example: fixed orbit 74 among one-canonical-shore Baker geometries.** The physical matching on 14 old Y₀ coordinates is, with indices 0–13, [3,2,1,0,7,8,11,4,5,13,12,6,10,9]. Its old triples are the subsets of size 3 of {0,…,6} at the lexicographic bit positions of mask 2908840579. For each of the 17,024 labelled Y₀ cores in the accompanying input file (pre-filtered ternary-primary survivors, not all sign labellings of the graph), take the 14 physical Y₀ coordinates. With P_i,N_i their signed labels, T_i their zero triple and M their matching, the entries used are

    63[i=j]−21[M(i)=j]+12−7|T_i∩T_j|−9([P_i=P_j]+[N_i=N_j])−3(B(P_i,N_j)+B(P_j,N_i)).

All 17,024 matrices had regular first layer rank 5, square character, using 147Π. The second-layer counts (q,χ) were (6,−):49, (6,+):54, (7,−):1,377, (7,+):1,464, (8,−):6,955, (8,+):7,125. Thus all 17,024 fail k=5; precisely 15,457 also fail k=7, so these 15,457 cannot occur in a graph of [global rank 38](../2026-12-20-fano-rank7-linkage.md) **on this norm-14 split**. The remaining 1,567 are not excluded from that rank by this test. None are excluded at k=9 by the test on 14 points alone. These are counts of exclusions by this particular seven-adic test, **not** counts of previously unexcluded cores or a claim of eliminating this entire graph class. The bundled plain-Python reproduction works on the unmodified input row order; it does not need the previous special-purpose search code.


Companion archive SHA-256: `1ad81551b24fdd371d0d784187f4da305b7b3a3eecaad1a20e63ef2a8879d796`. Unpack and run `python fano35-seven-secondary.py fano35-mate-delta-geometry.dat 74 fano_delta_schur13/0074.seeds.gz`.
