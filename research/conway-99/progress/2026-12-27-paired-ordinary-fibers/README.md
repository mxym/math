# Paired eigenmode lift for a compressed ordinary footprint space

Author: Zhang, Yongxian

Let A be the adjacency matrix of a putative SRG(99,14,1,2); its restrictions to the zero-sum space have eigenvalues 3 and −4. Write X⊔O for any vertex partition, B=A[O,X], T=A[O,O], L=A[X,X]. Let k₊,k₋ denote the dimensions of the true eigenfunctions at +3 and −4 supported on X. For any m-dimensional space G contained in B(1_X^⊥), the space U=R^X ⊕ G contains **exactly k₊+m and k₋+m true eigenfunctions** at the two eigenvalues. The dimension paid for both is only |X|+m.

For each g in G, take x with Bx=g and sum x=0. The two vectors (A+4I)(x,0)/7 and (3I−A)(x,0)/7 are respectively genuine +3 and −4 eigenfunctions, with ordinary restrictions g/7 and −g/7. Hence restriction from either eigenspace inside U onto G is surjective; its kernel is precisely the old eigenspace supported on X. This proves the exact dimension statement without requiring the compression to preserve U.

Every ordinary footprint difference B(e_x−e_y) satisfies the hypothesis. The following less immediate case covers the physical involution on ordinary stations. Suppose f is an automorphism of the induced ordinary graph of order dividing two; it need not extend to the whole graph. Write F for its permutation matrix. Since A²=12I−A+2J,
     
     BBᵀ=12I−T−T²+2J.

This commutes with F, and im(BBᵀ)=im(B). Thus g=(I−F)Be_p belongs to im(B) and is F-odd. Write g=BBᵀz and replace z by (I−F)z/2; then x=Bᵀz satisfies Bx=g and has zero sum, since B1_X=14·1_O−T1_O is F-even. Any linear combination of such g and ordinary footprint differences also lies in B(1_X^⊥). In particular every g_x=Be_x−FBe_p qualifies, including when some individual ordinary footprints are f-fixed.

For integer independent columns G₀ spanning G put N=diag(I,G₀ᵀG₀) and
     
     M = [ L       BᵀG₀    ]
         [ G₀ᵀB  G₀ᵀT G₀ ].

The integer polynomial det(zN−M) is divisible by (z−3)^(k₊+m)(z+4)^(k₋+m). We claim the exact *true* eigenspace dimensions above; additional non-true Ritz roots at +3 are not ruled out by this statement. In one dimension, writing ℓ=gᵀg, h=gᵀTg, u=Bᵀg gives exactly
     
     (ℓ z−h) det(zI−L) − uᵀ adj(zI−L)u.

Applications to the two single-anchor E=C=212 sectors: |X|=36, k₋≥6 or 7, C=N(p)∩O and F(C) the ordinary negative footprint of the true signed field. If C≠F(C), the one-dimensional model on 37 compressed coordinates retains at least 7 or 8 true −4 modes and at least one true +3 mode, regardless of the size or overlap of the two shores. The same applies with any x whose footprint differs from F(C). In particular the literal site set X ∪ supp(g_x) already supports the extra modes at **both** eigenvalues, even if it does not contain the entire closed star at x. The paper’s lemma does not exclude either remaining rank or solve Conway 99.

The optional deterministic standard-library checker uses the Petersen graph, whose nontrivial eigenvalues are +1 and −2, to test the projection lemma at its two corresponding eigenvalues on arbitrary induced ordinary involutions, without presupposing an extension of these involutions. The 99-vertex statement is proved algebraically above, not inferred from that test.