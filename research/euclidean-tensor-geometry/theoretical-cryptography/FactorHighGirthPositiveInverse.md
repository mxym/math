# Inverse-diagonal PromiseBQP completeness on logarithmic-girth cubic support

For a real symmetric matrix, its support graph here has the matrix indices as vertices and the nonzero **off-diagonal** positions as undirected edges. The following is a statement about rational weighted positive definite matrices, not the inverse of an unweighted adjacency.

**Theorem.** There is a uniform reduction from bounded-gap circuit acceptance to estimating one marked inverse diagonal of an explicitly row-succinct rational positive definite matrix. The support is simple, connected, bipartite, exactly 3-regular, and has girth at least (log₂ D)/7, where D is its order. The norm, inverse norm, rational bit lengths, and inverse decision gap have polynomial bounds in the source length. All nonzero off-diagonal magnitudes on the hard family are bounded below by an absolute positive constant; no almost-disconnected support padding via exponentially weak links is used. For a fixed circuit shape the support and **all absolute entries** are the same, with only signs carrying the program. In particular the first g−1 marked power moments coincide for that shape, with g the full graph's girth.

This is PromiseBQP-completeness for the indicated positive-definite promise problem with polynomial spectral bounds, with no external oracle. A deterministic polynomial algorithm for the promise problem would imply P=BQP for total languages. The reduction does not show a class separation, does not assert that equality of total classes would give a solver on promises, and does not require an unconditional hardness statement about every individual input.

## 1. The source family and its label structure

Use the [open-clock signed inverse construction](./FactorSignedSparsePositiveInverse.md), already from ordinary circuit acceptance. Write N for its order and T for its padded length. Its rational SPD matrix A has diagonal 1, spectrum in [λ,2] with λ=(T+2)^(−2), at most five off-diagonal entries per row, and rational threshold h with separation δ=24/[25(T+2)] for the marked inverse entry. It has fixed absolute entries for a given shape. The quoted spectrum bound follows from the stated sine spectrum and sin(x)≥2x/π on [0,π/2]. Its nonzero off-diagonal magnitudes can uniformly be taken ≥1/16: the clock weights are half of a diagonal entry of magnitude one or a rotation entry c,s≥1/4; endpoint mixing multiplies the affected entries by 3/5 or 4/5 without cancellation of any pair. One can always use the rational approximants to c,s specified there with this inequality.

Some details of the explicit indexing are useful. Before mixing the two marked endpoint indices, every consecutive clock block is a single or double neighbor matching between work labels; the latter connects each work word to itself and its bit flip at the rotated wire. The sign-program schedule rotates every work wire even when the logical slot is disabled. Thus one can traverse a path holding the work word fixed and flip any individual wire by one such block. The support is connected. Endpoint mixing preserves every existing edge and adds a constant number of edges between their disjoint previous neighborhoods. Consequently the degrees per clock are constant on its work words except for a fixed finite number of explicitly known exceptional vertices, and the original edges admit a compact index by clock, work word and transition kind, followed by the known exceptional edges. No counting of an implicitly defined complicated component is needed.

## 2. Degree-at-most-three core by splitting vertices

Use k=5 ports per original vertex, connected as a path. Assign each original off-diagonal incidence to a distinct port, for example by sorting neighbor labels locally. Let D₀ be the rational symmetric matrix with diagonal A_ii on each port copy and one edge of weight k A_ij between the assigned ports for each original edge; it has norm at most C=1+2k since it is diagonal plus a matching. Add J times the path Laplacian separately within each port cluster, to form B. The physical support has degree at most three, is connected, and has no loops or multiple edges when the diagonal is omitted.

Let Q embed an original coordinate as the normalized constant vector on its cluster. Then QᵀB Q=A, since the matching edge weight was multiplied by k. In the orthogonal complement, the lower block F of B is at least b I provided J≥k²(b+C). Indeed for a mean-zero vector on k path sites, its squared norm is ≤k² times the sum of its adjacent squared differences, by pairwise telescoping and Cauchy–Schwarz. The cross block E from this orthogonal decomposition has norm at most C, since the added Laplacian term vanishes on Q. In particular for b≥2C²/λ,
```
S = A−E F^(−1) Eᵀ ≥ (λ/2) I.
```
Thus B is SPD and its inverse norm is at most 8/λ when b≥C, by block triangular factorization, since the factor norms are at most 1+C/b. Fix one port q on the marked cluster i. In the Q and complementary coordinates q has components a=e_i/√k and u with ||u||≤1. Block inversion gives
```
(B^(−1))_qq =
 (a−E F^(−1)u)ᵀ S^(−1) (a−E F^(−1)u) + uᵀ F^(−1)u.
```
The difference from (A^(−1))_ii/k is at most 10 C²/(b λ²) for b≥C and λ≤1: use ||S^(−1)−A^(−1)||≤2 C²/(b λ²), ||S^(−1)||≤2/λ, and expand the two cross terms and square. Choose integer b≥40 k C²/(δ λ²) as well as the previous bounds. The marked error is now ≤δ/(4k). The new diagonal values, magnitudes and path couplings do not depend on the sign choices of a program of fixed shape. The port sorting uses only fixed support.

## 3. Long subdivisions retaining the inverse exactly

Choose an even integer ℓ, eventually equal to a logarithmic-girth target K. Replace each B-support edge e=(u,v) by a path of ℓ edges. For its old coefficient b_e put w_e=|b_e| and σ=−sgn(b_e). Impose the quadratic energy
```
ℓ w_e Σ_(j=1)^ℓ (y_j−σ_j y_(j−1))²,
y_0=x_u, y_ℓ=x_v,   ∏ σ_j=σ,
```
with only the first σ_j possibly negative, in a predetermined orientation. Include at each old vertex i the additional diagonal coefficient B_ii−Σ_(e containing i) w_e. The off-diagonal signs are the only program-dependent part. Minimizing along the path gives w_e(x_v−σ x_u)² by linear interpolation after a sign gauge. This shows that the Schur complement over all path interiors is **exactly B**, including its diagonal; hence the new matrix M is SPD and its inverse on the old-coordinate principal block is B^(−1).

The interior block on this edge is a sign conjugate of the scaled Dirichlet path Laplacian. Its inverse norm is at most ℓ/w_e: on zero-boundary paths the squared norm is at most ℓ² times energy before multiplication by ℓ w_e. The harmonic extension operator from all old vertices to the interiors has norm squared ≤3ℓ, by convexity of squared magnitude applied at each interpolation point and degree at most three. The same block factorization therefore gives the inverse norm bound
```
K₀(ℓ) = 8ℓ max(8/λ, 16ℓ)
```
for M: w_e≥1/16 and (1+√(3ℓ))²≤8ℓ. Its direct norm is polynomial by the absolute row sums. The support is bipartite, since ℓ is even, and every cycle uses whole subdivision paths, so the girth is at least ℓ. Every edge coefficient has magnitude at least 1/16.

## 4. Explicit large-girth caps and bounded-weight regular completion

We first construct a cubic graph with exactly one degree-two vertex, using only arithmetic on O(K)-bit labels. Put m=3^K and use the Cayley graph of SL₂(Z/mZ) with the four generators
```
U, U^(−1), V, V^(−1),   U=[[1,2],[0,1]],   V=[[1,0],[2,1]].
```
This is a simple 4-regular graph for K≥2. It is connected: powers of U and V give every elementary upper/lower unipotent since 2 is a unit modulo m. Gaussian reduction over the local ring uses these matrices to clear any determinant-one matrix, using a row swap when necessary to place a unit entry first. Specifically a row swap with one sign is a product of three such elementary matrices, and a diagonal matrix diag(a,a^(−1)) with unit a is a product of two signed swaps with reciprocal elementary factors. The usual identity is
```
[[0,a],[−a^(−1),0]] = E₁₂(a) E₂₁(−a^(−1)) E₁₂(a),
```
and multiplying the versions with a and −1 yields the required diagonal.

Over the integers U and V freely generate by the Sanov ping-pong argument: any nonzero power of U sends |x|<|y| into |x|>|y|, and any nonzero power of V sends the latter into the former. This proves nontriviality of all reduced words (an alternating syllable word with opposite end types may be conjugated to one with matching end types without losing reducedness). Each product of j generators or inverses has maximum absolute row sum at most 3^j. For 1≤j<K an entry of a nonidentity integer product differs from its identity counterpart by a nonzero integer of magnitude at most 3^j+1<3^K. Thus modulo m no nonempty reduced word of length below K is trivial. The Cayley girth is at least K.

Split each Cayley vertex into two joined sites, routing the U-pair to the first and the V-pair to the second. Each site has degree three. A simple cycle projects to a closed trail of distinct Cayley edges, since a simple cycle cannot reuse an external edge and the internal split edge alone creates no cycle. It contains a Cayley cycle no longer than itself. Finally subdivide just the internal edge of the identity to create one degree-two root r; the other sites stay cubic. Call the resulting cap graph F_cap. It is connected and nonbipartite: the U orbit in the first sites is an odd cycle of length 3^K untouched by subdividing the internal identity edge. The girth has not decreased.

At every missing degree at a core vertex attach an independent cap by the single edge from that vertex to the cap root. Each attached edge has coefficient 1. Give the cap internal edges coefficient 1 and its diagonal the constant 5. Before taking the double cover this is a connected simple cubic support, with girth at least min(ℓ,K), since the attachment edges are bridges. It is nonbipartite because there is a cap (indeed subdivision interiors have a missing neighbor). Its bipartite double cover is connected, simple and cubic. It cannot create a shorter cycle, because a simple cycle in the cover projects to a cyclically nonbacktracking closed walk in the original graph; immediate backtracking would retrace the same cover edge.

Keep the original diagonal entries on each sheet and lift every off-diagonal weight to cross the sheets. The resulting real symmetric matrix has even and odd sectors, corresponding to the before-cover matrix and to its off-diagonal sign reversal. We now fix the diagonal compensation on core vertices so both sectors are strictly positive and preserve the marked inverse. Let A_cap be the cap's unweighted adjacency, and in the sectors use
```
F_+ = 5 I + A_cap,       F_− = 5 I − A_cap.
```
Both have eigenvalues at least 2. In either sector, Schur elimination of each cap subtracts just g_±=(F_±^(−1))_rr from its core anchor's diagonal; the bridge sign squares to one. The old core block in the odd sector is sign-conjugate to M by its bipartition.

For r₀<K, compute the rational compensation
```
c = (1/5) Σ_(j=0)^r₀ (−1/5)^j (A_cap^j)_rr .
```
The same partial sum is obtained with the other sign: all odd closed-walk counts of length <K are zero. Add c to a core diagonal once for each cap joined there. In each sector the final core Schur complement is M plus a diagonal perturbation (in the indicated sign gauge) of norm at most
```
ε₀ = (3/2)(3/5)^(r₀+1),
```
because the Neumann-series remainder for one cap is at most (3/5)^(r₀+1)/2 and there are at most three at a site. Choose r₀ so ε₀≤min(1/[2K₀(ℓ)], δ/[8k K₀(ℓ)²]). Then both core complements are positive with inverse norm at most 2K₀(ℓ), and their marked inverse entries are within δ/(4k) of M's by the resolvent identity. The norm of the entire bridge block is at most √3, since its distinct columns touch precisely one anchor, and the aggregate cap inverse norm is at most 1/2. Thus by block factorization the full inverse norm in both sectors is at most 8K₀(ℓ). The direct norm remains polynomial by row sums. The diagonal inverse of one marked vertex on one sheet is the average of the two sector diagonal inverses, so the same error applies. This argument uses genuine unit-strength attachment edges, not deleting a tiny perturbative component. The small perturbation is what remains after explicit scalar compensation.

## 5. Uniformity, dimension and complexity

Take ℓ=K even, beginning at K=16+2 ceil(log₂ N). Compute the least r₀(K) satisfying the preceding rational inequalities. If r₀(K)≥K, double K until r₀(K)<K. This is a polynomially bounded deterministic procedure: r₀(K)=O(log K + log λ^(−1)+log δ^(−1)+1), while K grows geometrically, and all source quantities have polynomial bounds and bit lengths. In fact r₀(K)=O(log L) for source length L. Determine c by enumerating the cap walks of length ≤r₀ from r, using 3^r₀ poly(K) bit operations, polynomial in L. It depends only on the shape. This is the only summation over cap walks in the reduction; it never enumerates the cap vertices.

Here are contiguous labels if desired. Use the fixed k-port blocks at N vertices. Index the core subdivision vertices by the original physical edge list and their distance along it; cluster edges have their own uniform block. One missing degree belongs to each subdivision interior. For the port clusters, take two fixed boundary deficit slots and one additional deficit for each unused external port. The number of used ports per cluster is the original degree. As described in Section 1, count and unrank these exactly on uniform clock blocks with the finitely many exceptional locations computed separately. For a cap group label, enumerate a primitive first column (a,c₁) modulo m (unit a first, otherwise c₁ a unit). If a is a unit, set b=t and d=a^(−1)(1+bc₁); otherwise set d=t and b=c₁^(−1)(ad−1), for t from 0 to m−1. This enumerates every group matrix once and gives a contiguous rank/unrank by division and modular arithmetic; each unit modulo 3^K is of the form 3j+1 or 3j+2. Add the two split types, the subdividing vertex, the cap-copy index from the deficit enumeration, and finally the sheet bit. This produces a finite matrix on D explicitly counted vertices, and row indices and rational four-entry lists are uniformly computable in polynomial bit time. Binary quantum registers may pad the simulation by a separate trivial diagonal block without counting that block as an input matrix vertex.

The subdivided core has at most 12 ℓ N vertices. The number of caps is at most three per core vertex, and each cap has 2 |SL₂(Z/3^K Z)|+1<3·3^(3K) vertices. Including the two sheets gives D≤240 K N·3^(3K). For K≥16, log₂(240)<8≤K/2, log₂ K≤K/2 and log₂ N≤K/2, so log₂ D<7K. The full support girth is at least K. Condition and file/circuit description size are polynomial in source length, not polynomial in D.

The total marked error relative to the original inverse divided by k is at most δ/(2k), after port splitting and cap compensation; subdivision gives an exact equality. Compare with h/k and use gap δ/(2k). This yields hardness. Membership on inputs with polynomial norm and inverse-norm promises is the usual sparse-matrix spectral estimation on the marked basis vector: estimate a drawn eigenvalue, clip to the known positive interval, invert there, and average to inverse-polynomial error. The reciprocal is Lipschitz with a polynomial constant there; the row circuit and a polynomial spectral normalization supply the required sparse Hamiltonian simulation. No algorithm has to verify the promise of the input graph.

Every diagonal and off-diagonal absolute value is shape-fixed. For a degree j<g, any closed j-step matrix walk underlying a diagonal moment has a forest as its set of off-diagonal edges: it cannot include a cycle of length g or more. Each of those edges is crossed an even number of times, since deletion of that edge separates the forest components and the walk returns. Diagonal steps have sign-independent value. Thus every term of each such moment is sign-independent, at every marked index. This is an information restriction on low-degree moments, not a lower bound for all classical access to the row circuit.

## Prior work and reproducibility

[Cifuentes, Wang, Silva, Berta and Aolita, Theorem 36/Proposition 63](https://arxiv.org/html/2410.13937v2) prove inverse-entry hardness in substantially more general sparse and Pauli access settings. The positive sign-only open clock is in the earlier repository note linked above. Signed spring subdivision is a Schur-complement computation and logarithmic-girth Cayley constructions from integral free generators are classical (see [Arzhantseva and Biswas](https://arxiv.org/abs/1803.09229)). The additional result here is the simultaneous positive rational, **logarithmic girth**, cubic bipartite connected support and sign-only restriction with well-conditioned polynomial bounds and inverse-polynomial signal. The construction does not require expansion, unit diagonal in the completed matrix, an unchanged spectrum, or unweighted adjacency dynamics.

Run `python3 verify_factor_high_girth_positive_inverse.py` in normal mode. The finite replay checks exact marked inverse and signed subdivision calculations, positive/negative cap compensation, the explicit prime-power indexing and graph transformations, and sign independence of local moments. The asymptotic proof and bounds are the derivation above.
