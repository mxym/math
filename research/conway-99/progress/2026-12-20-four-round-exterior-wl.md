# Four rounds of ordinary 2-WL separate vertices of every Conway triangle exterior

Research progress, 2026-12-20. Zhang, Yongxian.

This is a corollary of the [five-step prism-detection theorem](2026-12-20-five-step-prism-detection.md). Let F denote the simple 60-point graph obtained by keeping the far vertices of any triangle in any putative SRG(99,14,1,2). F alone is the input: no wing labels, contacts, root vertex, marked pair or individualized exterior point is supplied.

**Convention.** Standard ordered-pair, 2-dimensional Weisfeiler–Leman refinement is initialized at round 0 with the three colors equal, adjacent and distinct nonadjacent. Round r+1 keeps the previous color of (x,y) and the multiset over all z of the ordered two-color tuples (col_r(x,z), col_r(z,y)). The claim is that by the end of round 4 at least two diagonal colors col_4(x,x) occur. Algorithms with a differently numbered initialization should shift the reported iteration number accordingly.

At round r, knowing a pair color determines every entry (F^j)_xy for 0≤j≤2^r. This holds at round 0 because I,F are known. For 2^r<j≤2^(r+1), factor F^j=F^u F^v with both exponents within the prior bound; by induction both factors' entries are constant on the old color classes, so the multiset of tuples gives the sum over z. Earlier powers are preserved by refinement.

If any of the diagonal sequences of F³,F⁴,F⁵ is nonconstant, round 3 already separates two vertices. If none varies, the five-step theorem forces six prism components. The six sign columns S of that shell satisfy SᵗS=60I and span the whole −2 eigenspace of F. The distinct eigenvalues of this F are 8,3,1,−1,−2,−4. Therefore

E_{−2}=(F−8I)(F−3I)(F−I)(F+I)(F+4I)/300 = SSᵗ/60.

Since this projector is a polynomial of degree five, every round-3 pair color determines its value. The corresponding Hamming distance is (6−60(E_{−2})_xy)/2. This requires no assumption that graph automorphisms permute the particular sign coordinates.

If all round-4 diagonal colors agreed, their multisets of prior ordered-pair color tuples would agree. Reading the first coordinate alone gives the same multiset of pairwise sign distances around every far point. In particular each row has the same number m of zero distances, namely the multiplicity of its own six-bit word; hence all distinct words occur with equal multiplicity. Divide the counts in every distance class by m: the distinct-word set is distance-invariant. It has d=60/m elements and strength two (the six sign columns and constant are orthogonal). Thus d divides 60, is divisible by 4 and at least 7. Every such d (12,20 or 60) is 4 mod 8, contradicting the six-bit Walsh lemma proved in the five-step theorem. Thus round 4 always splits some diagonal pair of vertices. This excludes far graphs with homogeneous 2-WL closure, whether or not that closure comes from an actual transitive group. It does not assert a singleton diagonal cell or an isomorphism test for the entire graph.

A practical equivalent necessary filter is to compute, for every x, the three short closed-walk counts and, when they are uniform, the histogram over y of the degree-five integral polynomial in the displayed projector. At least two resulting vertex signatures must differ. The filter predicts necessary heterogeneity; passing it does not establish a completion.
