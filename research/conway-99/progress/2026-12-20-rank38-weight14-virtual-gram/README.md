# Appending known minimum-support fields as actual mod-seven Gram labels

Zhang, Yongxian.

Assume rank 38 and use the conventions and root-component bounds of the [preceding weight-14 study](../2026-12-20-rank38-weight14-root-systems/README.md). Set Q=9H₋ with H₋=7P₋ and H=7P₊. Then Q≡−9H modulo 7 because P₊+P₋=I−J/99. For any integral +3 field u whose reduction belongs to im Q, there is a with u=Ha over Z_(7): first choose a modulo seven, then absorb the 7-divisible difference by adding its quotient (another +3 field) to a. Thus the finite nondegenerate rank-38 Gram space, presented by the physical labels Q, contains a virtual label with pairings exactly u_x to every physical point: its coefficient vector is represented by −a/9. Two such virtual labels for u,v have pairing

    −(u,v)/(9·7) mod 7.

Indeed H²=7H, and (−a/9)ᵀQ(−b/9)≡−aᵀHb/9. A weight-14 field gives norm −2/9=6 in F7, in contrast with a physical point’s Q_xx=28≡0. One may therefore append these extra rows and columns to any partial graph chart with known signed fields. The conclusion uses a Gram-space pairing, *not* the ambient coordinate pairing, which is zero on im Q mod 7.

## A singular Cartan block costs two more positions

Virtual simple roots in the normalization (real root length squared 2) have the Cartan form scaled by −1/9. The only singular permitted component types mod 7 are A6,A13,A20. With m=n+1 divisible by 7, the coefficient vector on the simple roots (1,2,…,m−1) represents the vector (1,…,1,1−m) in the usual coordinates. It is in the mod-seven radical of this Cartan block. At a physical point of block type ±(1_B−|B|1/m), its pairing with this combination is ±(|B|−m·1_{m∈B}), i.e. ±|B| mod 7.

The radical vector is genuinely nonzero in the global Gram space. For A6 and A20 the small-side block size satisfies |B|<7 by the diagonal bound 42/11 (and ≤3 for A6); if all sizes are zero it would contradict the frame trace. For A13, all multiples of 7 would give only sizes 0 and 7, the latter of norm squared 7/2. The frame trace 7·13=91 forces only 26 active physical sites. Those sites would carry 13 independent +3 fields. In a 26-vertex induced graph with such an eigenspace the remaining 13 eigenvalues sum to −39, so 2e≥13·9+39²/13=234. But the mixing upper bound is 3·26+26²/9<154. Thus some site has |B| nonzero modulo 7.

The span of all virtual roots consequently has a nonzero radical whenever at least one singular component occurs. A subspace with nondegenerate rank c and radical dimension at least one consumes at least c+2 dimensions in a nondegenerate ambient space (separate the nondegenerate part and pair the radical with an independent witness). Hence c≤36 in that case, without assuming the radical directions of distinct components independent. If c=38 with no singular block, the determinant product must be square (the established rank-38 Gram discriminant is square, and (−1/9)^38 is square).

## The full-rank diagonal test and count

If the roots span the mod-seven Gram space nondegenerately, every physical label is determined by its pairings with the roots. Inverting the virtual simple-root Gram matrix gives its intrinsic norm −9 Σ_R ||λ_(x,R)||² mod 7; the denominators of these squared norms are units because the component determinants are. Thus a physical site must satisfy all three conditions:

- not all component weights zero (the physical column has nonzero off-diagonal values),
- Σ ||λ_(x,R)||² ≤42/11 over the reals,
- Σ ||λ_(x,R)||²≡0 mod 7 because Q_xx≡0.

The frame trace of each component of rank r is 7r over the 99 physical sites. In A_n the squared weights are k(n+1−k)/(n+1); in D_n they are 0,1,n/4.

The attached standard-library integer and fraction replay enumerates all multisets of permitted components with more than 750 oriented roots, respecting the real dimension 54, finite ranks, singular surcharge, and full-rank determinant. The density pruning merely fills the rest with the current most favorable roots-per-cost quotient. Exactly four survive these initial gates: A21+A17, A22+D11+D5, 2A19, A22+D11+D4+A1. The two candidates involving D11 force zero projection on that component at every site under the diagonal test. In 2A19 every surviving site has total squared projection 7/2, inconsistent with 99 sites and trace 7·38. In A17+A21 the only possible block sizes are (0,1),(1,3),(4,0); no nonnegative integer multiplicities summing to 99 also give both frame traces. Run `python3 replay.py` for the full check.

Accordingly the rank-38 weight-14 image layer contains at most **750 signed integral roots, 375 projective lines, or 2,250 nonzero mod-seven words**. These are three counts of the same restricted layer, not graphs and not exclusions of the weight-14 layer or of rank 38.

**Stronger follow-up:** The [complete exclusion of A3](../2026-12-20-rank38-weight14-no-A3/README.md) leaves only A1 and A2 components, lowering the upper bound to 112 signed roots or 56 projective directions.
