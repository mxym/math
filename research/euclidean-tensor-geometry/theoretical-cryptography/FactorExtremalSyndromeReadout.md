# The extremal syndrome-defect boundary is still exactly simulable

On n standard product magic qubits with n−1 independent commuting Pauli checks, exact deterministic polynomial-bit-time readout of an arbitrary specified nonzero-mass syndrome extends from exact uniformity to the closed condition

    χ²(p || uniform) ≤ 1/16.

The strict inequality was already forced to be exact uniformity by [the global stability gap](FactorGlobalSyndromeStability.md). The new case is genuine nonuniform equality. Its bad local-axis choices form an affine subspace of codimension four. The surviving nonconstant Fourier words have a common support; their differences supply enough pure-X checks to cut the active sites down to only 16 coherent possibilities. Each then reduces to an unbiased one-logical-qubit problem on the other sites. This includes nonuniform cases with unbounded numbers of sites, with no tiny-conditioning cost in the exact arithmetic, and does not compile arbitrary BQP.

## 1. Equality in the hereditary cube bound

For a nonempty set B⊂{0,1}^n say its hereditary distance is at most w if in every coordinate subcube meeting B, every point of the subcube outside B is at Hamming distance at most w from B within that subcube. The elementary density estimate in [the earlier theorem](FactorUniformityGapDeficit.md) gives density at least 2^−min(n,w). For 0≤w≤n, if density is exactly 2^−w then B is an affine binary subspace of codimension w. Conversely every such affine subspace has hereditary distance at most w.

To prove the equality statement induct on n. For w=0 it is the entire cube; for w=n it is a singleton. Otherwise split on one free bit. If one half does not meet B, the other has hereditary width at most w−1 by reflection of anchors into the all-good half. Its density is exactly 2^−(w−1), so by induction it is affine in that half, and is affine with the required codimension in the original cube. If both halves meet B, each inherits width at most w and has at least density 2^−w, so both have equality. By induction write the two slices as R_0 y=b_0, R_1 y=b_1 with R_0,R_1 of full row rank w.

Suppose a set T of w coordinate columns is a basis for R_1 but not for R_0. An affine coordinate cube varying precisely T can be chosen to avoid the R_0 slice (the R_0 image of those variations is a proper subspace). The R_1 slice meets that cube in exactly one point, by its invertible restriction to T. In the enlarged cube which also varies the original splitting bit, the point opposite that unique member of B needs w+1 flips to reach B, a contradiction. Reverse the two slices to show their families of column bases agree. Binary row spaces for the two matrices then agree: normalize both to the identity on the same chosen set of basis columns. For a nonbasis column, its entry in a basis position is 1 iff replacing that basis column by the nonbasis column gives another basis, so every entry of the normalized matrices agrees. The two affine slices therefore have a common direction and combine into a single affine system by making their right side affine in the split bit. This proves the induction. For the converse, in any coordinate subcube containing a solution to an affine system of rank w, use a column basis among the free coordinates to express the needed correction to any starting point. At most w flips are required.

## 2. The complete geometry of nonzero moments at equality

Let L be the unsigned isotropic label space of the given checks, rank d=n−1. An axis string τ selects Y or Z independently at each site; D_τ is the span of the selected axes. If χ² is nonzero in the promised range, the collision identity and sharp stability bound give

    1/16 = χ² = E_τ[2^dim(L∩D_τ)−1] ≥ Pr[L∩D_τ ≠ 0] ≥ 1/16.

So every bad axis string has exactly one nonidentity compatible word, and the bad set B has density 1/16. It has hereditary distance at most four by the stability proof. Thus B is affine of codimension four by §1. In particular n≥4 in this case.

Call a coordinate active if its unit vector is not in the direction of B. Denote the active set by A, its size by a, and the complementary set by I. All surviving nonidentity words have support **exactly A**. Indeed, if such a word were identity at an active site in a compatible bad axis string, flipping the corresponding axis would preserve the word and yield an axis outside B, impossible. At an inactive coordinate, flipping the axis always leaves the string in B. If its selected word were nonidentity at that site, the word after the flip would either have identity there (and hence also match the first axis string, contradicting uniqueness) or carry the opposite local type Y/Z. In the latter case the two words anticommute: they conflict at exactly that site, and at every other site the nonidentity labels can only be the same compatible axis. This contradicts isotropy. Therefore every surviving word is identity at inactive sites.

All these words have z-label 1 on A (both Y and Z do) and their x-label on A is their compatible axis pattern there. Their x-labels form the affine codimension-four set B restricted to A; the inactive axes are wholly free. It follows that the pure-X subgroup U supported on A has dimension a−4. The lower bound on its rank follows from differences of these words; for the reverse bound, adding any element of U to some surviving word still yields a word carrying Y or Z exactly on A, and hence must yield an axis pattern in that same affine set. Thus U is precisely the direction of the surviving words. Both A and U can be found without listing the words: find one bad axis string by the polynomial sparse-X search in the stability theorem, test its n adjacent strings by binary rank, and compute U by linear intersection. A **good** pattern τ_A on A itself is obtained by flipping any active coordinate of that bad string. It is then good regardless of every inactive axis.

There is also a short exact description of all normalized probability errors. The surviving words form one coset h_0+U. For u∈U, commutation with h_0 (whose z on A is all ones) forces even u-weight. Multiplying the signed representatives of h_0 and X^u changes their local Y/Z moment sign by a linear sign and (−1)^(|u|/2); the latter comes from the Hermitian Pauli phases i^(number of Ys). A syndrome sign only adds a linear character. Hence 2^d p_b−1 is ±2^−(a/2) times a binary affine quadratic Gauss sum on U, with bilinear form u·v there. If r is the dimension of its radical, the Gauss sum is zero or has magnitude 2^((a−4+r)/2), by squaring and summing the linear characters on U. Here r≤4 since U has codimension four on A. Thus relative errors are zero or one of the magnitudes 2^−(2−r/2) for r=0,...,4. In particular a nonzero syndrome mass satisfies 2^d p_b ≥ 1−1/√2, though we do not require that all syndromes have positive mass. We do not claim every listed magnitude is attained.

## 3. Use the good active axes without exponentially many outcomes

Fix the stipulated actual signed syndrome and let Π denote its check projector. Let P_U be the projector onto the corresponding signs of the pure-X subgroup U, acting only on A. Choose the product eigenbasis |σ⟩ of Y/Z axes given by the good pattern τ_A, with standard known phases, indexed by binary σ∈F₂^a. For u∈U, applying X^u flips that basis's labels by u (up to computable phases), since X anticommutes with either chosen axis. Consequently the following 16 normalized vectors form an orthonormal basis of the image of P_U on A:

    |χ_j⟩ = 2^(dim U / 2) P_U |σ_j⟩,

where σ_j runs through the 16 representatives of the cosets of U in F₂^a. Their supports in that product basis are disjoint, and each norm is one because a nonzero X word has zero expectation in an eigenvector of all those axes.

Write λ(u) for the signed eigenvalue prescribed for X^u, a known binary character on U. For the actual active magic input μ_A, the coefficients needed for the global projection are

    c_j = 2^(dim U / 2) ⟨χ_j|μ_A⟩
        = sum_(u∈U) λ(u) ⟨σ_j|X^u|μ_A⟩.

They are evaluated exactly by scanning the active sites with a four-bit parity accumulator for a check matrix of U. Extend λ to a linear character on F₂^a, and at each site multiply the factor for u_i=0 or 1, updating the accumulator by the corresponding parity-check column. The factors are known single-qubit algebraic amplitudes. There is no enumeration of U. Since ΠP_U=Π, the actual projected state is

    Π|μ_A,μ_I⟩ = sum_(j=1)^16 c_j Π|σ_j,μ_I⟩.

This is a coherent sum, not an average of readout probabilities. It may retain interference between all 16 vectors. Also sum_j |c_j|² =1, since the projection P_U has probability 2^−dim U on the product because the one-site X expectation is zero.

## 4. Each retained vector is a known Clifford image of an unbiased smaller readout

Let F be the rank-a group of one-site axes of the good active pattern τ_A, signed to stabilize the particular basis input |σ_j⟩ when used below. Let L_0=L∩F^⊥ be the zero-commutation kernel and let h be the rank of the commutation pairing between L and F, so its dimension is d−h. Restrict L_0 to the inactive sites. Its active factors lie on the specified axes, so the restriction is isotropic. Its kernel is zero: a nonzero word supported on A and matching τ_A would collide for every extension to I, contrary to the good choice. Hence the restricted group has rank d−h on |I| sites. Because h≤a, this is at least |I|−1. Moreover the restriction is unbiased, since a surviving restricted word compatible with some choice of axes on I would combine with its matching fixed active labels into a bad full axis string. Its rank is therefore |I| or |I|−1, and remains so under all actual signs.

Project L_0 first. On each |σ_j,μ_I⟩, the active factors of its checks have known eigenvalues and the projection is exactly the appropriate signed L_0 projection of μ_I tensored with |σ_j⟩. With rank |I| this is the full pure-X case, or empty if there are no inactive sites. With rank |I|−1 the [unbiased readout algorithm](FactorOneLogicalMagic.md) now gives the two exact inactive amplitudes in a known signed Clifford basis. These are the scalar two-state sums, not just a probability computed from them.

For each of the h remaining independent checks choose a signed Pauli f_i for the requested syndrome and a dual axis word g_i in F with + sign on |σ_j⟩, so f_i anticommutes with g_i and commutes with all other chosen dual words. Such duals are found by binary elimination. Each g_i still has its + eigenvalue after the L_0 projection. On that state, the normalized anticommuting projection identity is

    (I+f_i)/2 · |η⟩ = 2^−1/2 · [(I+f_i g_i)/√2] |η⟩.

The bracket is a known signed Clifford rotation. The orthogonal pairing ensures previous brackets do not change the hypotheses for subsequent duals. This evaluates the remaining projections by known Cliffords with the scalar 2^−h/2 and no sum over h alternatives.

Each of the resulting at most two inactive basis components, tensored with the known active basis state and passed through these Cliffords, is an explicit stabilizer vector in the same final two-dimensional code. Thus the complete projected input is a sum of at most 32 explicitly specified stabilizer vectors with exact coefficients. Its mass and Pauli numerator can be obtained by their pairwise stabilizer inner products; the relative signs and global phases here are fixed by the displayed projectors and Clifford rotations. Standard binary quadratic stabilizer evaluation (e.g. [Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0304125)) computes the required overlaps in polynomial bit time. All residual coefficient operations lie in the same fixed-degree cyclotomic field as the one-logical algorithm and have polynomial bit size. Return the numerator divided by the exact nonzero Born mass. This gives deterministic exact readout at equality, for any supplied Pauli. If the syndrome instead has zero mass it can be reported rather than conditioning on it.

The uniform case of the promise is recognized by the prior fixed-deficit test and handled by the earlier two-state algorithm. No arbitrary-precision probability estimates are needed to distinguish the two cases within the promise. The new boundary method therefore reaches the minimal nonzero deviation, not just the forced-exact case below it. It does not assert tractability of the regime strictly between 1/16 and the χ²<1/2 universal calibrated [AWPP model](FactorCalibratedAWPP.md).

Replay: `python3 verify_factor_extremal_syndrome_readout.py`. The script independently checks the density equality on small cubes, examines all four-site isotropic boundary codes and selected larger cases, and checks the active product-eigenbasis grouping and anticommuting Clifford reduction by exact cyclotomic amplitudes.
