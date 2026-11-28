# Exact integer proximity for strongly connected observation languages

## 1. Model and cycle test

Fix a rational vector space V of finite dimension d≥1, an invertible rational operator U on V, and a finite strongly connected directed multigraph G. Each edge e has a fixed ordered finite packet (v_{e,j}) of rational vectors in V; an empty packet is allowed. An input is a finite path e_0,…,e_{n−1}, with arbitrary initial and terminal vertices. Its explicit coefficient coordinates are pairs (i,j), one for each packet slot of e_i. Its observation map has columns

    (i,j) ↦ U^i v_{e_i,j}.

Thus the observation is a single sum in V, not the list of separately sampled observations. Let K be its real kernel and Λ=K∩Z^{coordinates}, with covering radius in the sup norm. The radius of the zero space is zero.

Choose q divisible by the orders of all root-of-unity eigenvalues of U and the orders of all root-of-unity ratios of its distinct geometric eigenvalues. For variable rational data a terminating choice is lcm(1,…,2d^4): the relevant ratios have degree at most d² and φ(m)²≥m/2. The latter inequality follows termwise from the prime-power formula for φ²/m. Set T=U^q. The spectrum of T has no root of unity other than possibly 1, and no distinct eigenvalues have a root-of-unity ratio.

Lift G to time phase Z/qZ, with edge (e,r) from (tail e,r) to (head e,r+1). Every lifted edge stays within a strongly connected component: its underlying edge belongs to a closed walk, and repeating that walk a suitable number of times makes its length a multiple of q. Consider any such component H. A type θ=(e,j,r) is active in H if (e,r) is an edge in H and the packet has slot j. Put

    w_θ=U^r v_{e,j}    (using 0≤r<q),
    E_θ=span_Q{T^k w_θ:k≥0},
    E_S=Σ_{θ∈S} E_θ.

Let R_H denote all active types in H and M_H=(T−I)E_{R_H}. For a directed cycle γ in H, let S_γ be the set of its actual types, taking all slots of each traversed edge. A simple directed cycle suffices, including a self-loop: any directed closed walk contains such a cycle. Define the cycle condition by

    M_H ⊆ E_{S_γ}     for every H and every directed cycle γ in H.       (C)

**Theorem.** The sup-norm covering radii of the integer kernels are bounded uniformly over all finite G paths if and only if (C) holds. In the positive case, one can construct integer real-spanning relation matrices of uniformly bounded maximum row ℓ₁ norm in polynomial bit time on explicit paths, for fixed G,U,packets. A rational point of any affine fibre can then be rounded within the corresponding uniform radius bound, given an integer anchor in that fibre. This is a proximity theorem, not a decision for every exact boxed fibre without inward margin.

The phase condition is a terminating finite test as all the model parameters vary: to detect a bad cycle, enumerate subsets S of the active types of H for which M_H⊄E_S, and test for a directed cycle after retaining exactly the edges whose whole packets have types in S. All spaces are rational and each E_θ uses at most d columns by Cayley–Hamilton. We make no polynomial-time bound for this preprocessing with variable model.

## 2. Two facts about the powered observation operator

For every m≥1,

    Q[T^m]=Q[T],         ker(T^m−I)=ker(T−I).             (1)

The first equality follows by complex Jordan form: distinct eigenvalues of T remain distinct on taking m-th powers, and the largest Jordan block at β keeps its size because the derivative mβ^{m−1} is nonzero. Explicitly (β+Z)^m−β^m=Z times an invertible element of any truncated algebra in the nilpotent Z, so the nilpotency index is unchanged. The degree of the minimal polynomial is therefore unchanged. The inclusion of rational operator algebras and their equal dimensions give equality. The second equality follows because the polynomial (X^m−1)/(X−1) has no zero in the spectrum of T (at 1 its value is m). Both conclusions apply to T-invariant restrictions and quotients: their geometric spectra have the same two properties. Also, every T-invariant span used here is preserved by T^{-1}, since T is invertible and the spaces are finite-dimensional.

Use Schmidt's zero-multiplicity theorem, Acta Math. 182 (1999), Section 1, pp. 243–244: for any nonzero bi-infinite complex recurrence of order at most d with no distinct characteristic roots in root-of-unity ratio, the number of zero terms is at most a computable Z_d depending only on d, including repeated roots. One may use the crude integer tower 2^{2^{2^{100(d+1)^2}}}. In particular, for any rational functional ℓ on E_{R_H}, the sequence k↦ℓ(T^k w_θ) is identically zero, or has at most Z_d zeros, because its minimal recurrence divides that of T. It is identically zero exactly when ℓ annihilates E_θ.

## 3. Why the cycle test gives a local span

Write a path in a lifted component H with initial phase a, using integer representatives 0≤a<q. At time i use absolute exponent a+i instead of i, multiplying the original map by the invertible U^a. An observed column of type θ and absolute exponent b≡r (mod q) is T^{(b-r)/q}w_θ. All its columns are therefore in E_{R_H}. Write E=E_{R_H} and M=M_H.

Assume (C). Let L be a multiple of q larger than or equal to |H|(|R_H|Z_d+1), where |H| counts vertices. The columns in every contiguous length-L subpath of H span a space containing M. Otherwise choose a rational functional ℓ on E vanishing on their span but not on M. Let S be the types whose E_θ it kills. The graph restricted to edges with all types in S has no directed cycle: otherwise its cycle space E_{S_γ} would be contained in ker ℓ, contrary to (C). Thus each contiguous subpath of length |H| contains an edge with at least one type outside S. For each such edge all its observed columns are zeros for ℓ, in particular an outside-S one. The first |R_H|Z_d+1 disjoint subpaths of that length yield that many distinct (θ,k) outside-S zero pairs, a contradiction. The case M=0 is immediate. One can find a usable L by finite search on successive multiples of q rather than evaluating the displayed tower.

This part is a relative rank condition for the moving subspace M. It is not a requirement that every long block span E. The distinction matters when some directions remain fixed under T. The analogue using full rank, together with the use of periodic masks and the Skolem–Mahler–Lech theorem, is standard in linear systems with automaton-constrained observations; see UPSTREAM.md.

## 4. From local relative rank to uniformly bounded integer lifting

Choose one L working for all lifted components. For a path shorter than L, only finitely many coordinate patterns can arise, so fix rational kernel bases and clear denominators. Otherwise split the path's absolute time interval into blocks starting at a+jL, merging a terminal remainder shorter than L into the previous block. Each block has length between L and 2L−1. Its columns, after factoring T^{jL/q}, come from finitely many fixed templates with exponents a,…,a+2L−2. These normalized blocks still span M, since T^{jL/q} preserves M. Fix a rational section over M of each normalized block observation, and a rational kernel basis. Denote the corresponding section for the actual block by s_j:M→Q^{block coordinates}; its value on c is given by the normalized lookup on T^{-jL/q}c. All template sets are finite.

We describe the integer matrix via rational columns, then clear a fixed common denominator. Write W_j for the subspace of coefficient arrays in block j whose observation lies in M, and W for their direct sum over the blocks.

**Local and inter-block relations.** Include the local kernel bases. For each neighboring pair of blocks and each vector c of a fixed rational basis of M, include the transfer

    s_j(T^{jL/q}c) − s_{j+1}(T^{jL/q}c).

The normalized inputs are c and T^{-L/q}c. These columns span W∩K: after quotienting by the local kernels the block values form a tuple of vectors of M summing to zero, and nearest-neighbor opposite transfers of arbitrary M-vectors span all such tuples. Each coordinate sees only a fixed amount of this row mass.

**Same-type relations.** For each consecutive occurrence of a type θ at absolute times b<c, subtract the earlier coordinate from the later one. Its observation is the sum, over u=b,b+q,…,c−q, of the increment

    (T−I)T^{(u-r)/q}w_θ   ∈ M.

Subtract the section of each increment in the block containing its starting time u, whether or not the edge or slot occurs there. This yields an exact relation. Within one type, the sets of starting times across all consecutive pairs are disjoint. Thus a block receives at most (2L−1)|R_H| increments in total. The normalized input for each is from a fixed finite list: its exponent after removing jL remains between a and a+2L−2. Raw endpoints occur at most twice per coordinate. There is no common bound on how far consecutive occurrences of one type may be separated.

**Type-total relations.** In E/M the classes of all occurrences of a type are equal. For each possible subset of types actually present in the path fix a rational basis of the kernel of the map from type totals to E/M, using w_θ as the representative classes. For each basis vector (b_θ), place b_θ at the first present coordinate of type θ, giving a raw vector. Set a virtual occurrence of every present type at the unique time u_θ∈[a,a+q−1] of its phase. This time is at or before its first actual occurrence, and within the block horizon. The virtual sum

    Σ_θ b_θ T^{(u_θ-r)/q} w_θ

lies in M because T acts as the identity on E/M. Lift it in the first block, lift every weighted telescope from its virtual time to the corresponding first actual time as above, and subtract the lifts from the raw vector. There are only finitely many coefficients and basis vectors for fixed model. Each row therefore sees only bounded mass, even if a particular type first occurs very late.

Every resulting vector is a relation. The uncorrected same-type differences and type-total vectors span the preimage of zero observation in E/M: take the totals by type and then decompose the difference within each type as zero-sum coordinates. All corrections are in W. Consequently, on an input relation the corresponding combination of corrected vectors leaves an element of W∩K, covered by the local and inter-block relations. This proves real span of K.

All entries are sums of values from fixed finite normalized tables, with fixed rational denominators. Clearing one common denominator over the tables gives an integer matrix. Its maximum row ℓ₁ norm is bounded by a constant D of the model alone: every coordinate is in one block; the table entries are fixed; the number of local, inter-block and type-total contributions per coordinate is bounded; and the starts of same-type increments are disjoint within each type. We claim real span, not integral generation by these chosen columns.

For a vector in K solve in the real span and round the multipliers coordinatewise to nearest integers, changing the output by at most D/2 in sup norm. For an affine fibre first subtract the integer anchor. On an explicit path the number of columns and the total count of telescope increments are O(n) for fixed model. Exact rational powers of U have bit length O(n) (use a common fixed denominator and powers of a fixed integer matrix); normalized table operations and rational elimination have polynomial bit complexity. A rational observation target can optionally be tested for existence of an integer anchor by Smith/Hermite form after clearing denominators. A supplied rational box may be inset by D/2 and solved for a real feasible point by exact rational LP. These claims are about explicit words, not words compressed into exponentially long runs.

## 5. The excursion-packet converse

We use one elementary lattice fact. If a full lattice in a real normed space has covering radius at most D, it is generated, and hence real-spanned, by its vectors of norm at most 2D+1. Subdivide the line segment from zero to any lattice point into steps of length at most one and approximate each subdivision point by a lattice point within D, using the exact endpoints. Successive lattice differences prove the claim. Kernel lattices here are full in their real kernels by rationality.

Suppose a directed cycle γ violates (C) in H. Use a vertex z of γ as start and fixed lift phase a. Write c=|γ|, a multiple of q, and let E_S be its phase span for S=S_γ. In the quotient Z=E/E_S choose an active type whose image is not fixed by T. Such a type exists: otherwise T−I kills the images of all w_θ and therefore all their T-cyclic spans, contrary to M⊄E_S.

There exists a finite closed excursion η at z traversing an edge of the chosen type, by strong connectivity of H. Write l=|η|, also a multiple of q. Let (p_1,…,p_b) be the projected observation columns of the excursion beginning at absolute time a, including all its slots (some may vanish in Z). At least one p_i is not T-fixed: the chosen slot is a power of T times its phase representative. For every integer t≥0 use the admissible path

    γ^d η^d γ^t η.                                            (2)

Every slot outside the d+1 copies of η is an observation of a type in S and therefore vanishes in Z. The set of all such cycle observations in the initial γ^d already spans E_S: for each cycle slot the d copies span its T^{c/q}-cyclic space, which by (1) is the same as its T-cyclic space. The fixed d initial excursions span in Z the whole T-cyclic space of the packet, using powers T^{l/q} and again (1), with a common invertible initial time shift. The final excursion is a shifted copy of the packet and all its images lie in this span. Thus every choice of real coefficient vector on the final packet extends to a full real relation for the path: first cancel the quotient using the initial excursions, then cancel the remaining E_S value on the initial cycle copies. This includes a vector whose last packet value, before its common time shift, is a chosen nonfixed p_i.

Assume for contradiction a uniform radius bound D. The lattice fact implies that every full real kernel in (2) is spanned by integer relations whose coordinates have absolute value at most 2D+1. The restriction of any such short relation to the d+1 excursion packets is drawn from a single finite set of integer arrays, independent of t. For one fixed array, its projected relation equation in Z has the form

    v + T^{dc/q+dl/q+tc/q} p = 0,

where v depends only on its first d packets and p is its last packet's unshifted value. If the equation holds for two distinct t then T^{(c/q)|t−t'|}p=p, hence p is fixed by T by (1). Thus each of the finitely many arrays with nonfixed p can occur at most once. For all sufficiently large t every bounded integer relation has its last packet value in ker(T−I). Their real span does too, contradicting that a final slot with nonfixed value extends to a full real relation. This proves unbounded radius whenever (C) fails. It works for expanding, contracting, nonintegral and purely unipotent motion and does not break up the excursion into separately insertable slots.

## 6. A specialization, separation examples, and scope

**Binary masks.** Take U to be multiplication by x on a finite rational Laurent quotient, with packet (1) on observed edges and empty packet on others. A type span depends only on its phase, so (C) reduces to the moving-subspace condition on cycle observation phases. For the graph of binary words with no g consecutive zeros, use states tracking the number of consecutive zeros, a 1-reset and a 0-increment until g−1. It is strongly connected and the 1-loop at state zero makes its phase lift strongly connected. The phase subsets of its closed walks are exactly the cyclic g-dense subsets: every allowed periodic mask has that property, and a g-dense repeated residue mask follows a closed walk over a complete period. Removing leading and trailing absent sites gives exactly the windows of maximum adjacent gap g (any nonempty such window can be represented by its word starting and ending in 1). This recovers the bounded-gap classification, though its earlier special proof gives more explicit one-dimensional rare coefficients.

**A graph can permit larger gaps without sacrificing lifting.** For x²=4, use a graph with two closed walks '11' and '1100' sharing only their base vertex, with separate interiors. Any cycle in its phase lift contains both observed parity phases, so the criterion passes. There are masks with gap 3, while the class of all masks already fails at gap 2 for this quotient: an even-phase backbone alone spans a proper line. Thus applying a maximum-gap bound alone cannot prove this result for the language.

**Motion can contract or be unipotent.** Use the same two-loop graph with words '10' and '111100'. The first is a bad background for x²=4 and for the quotient (x−1)²(x+1)²=0. The second yields an excursion in which two rare odd positions must occur together; the proof uses the actual packets, not arbitrary single rare insertions. For the unipotent example the only eigenvalue of T is 1, but T−I has a nonzero quotient image.

**A full-rank test would reject some positive cases.** At every step of a one-vertex graph with two self-loops, emit either (e_1,e_2) or (e_1,e_3) in Q³ and let U=diag(2,1,1). Every phase cycle spans M=Q e_1, but a periodic word using only one of the two labels misses one ambient direction. The theorem still gives uniform proximity. This is an observation model with genuine packets, not just a scalar binary mask.

Strong connectivity and unrestricted end states are part of the theorem. For example take an acyclic start edge labelled 1 entering an intermediate zero-loop state, and an exit edge labelled 1 to a sink. With scalar U=2, schedules have two observed time points whose gap can tend to infinity. Their kernels have primitive generators (−2^h,1). Testing cycles only inside individual SCCs of such a reducible graph would miss this transient packet obstruction. The theorem does not provide a classification of that more general case.
