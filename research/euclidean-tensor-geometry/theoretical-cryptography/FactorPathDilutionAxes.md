# Three-axis path dilution has exact collision floors

Long Pauli paths can dilute a standard two-axis magic-state site into a site whose **mean squared Pauli moments** are isotropic. This sounds like a way of moving sparse support mass into long supports while retaining a small global defect. There is a sharp obstruction. If one diluted site is required to intercept every viable undiluted support, any positive limiting defect for n−1 checks is at least 1/12. If two or more sites are diluted independently, the limiting defect is always at least 1/9, even without that support assumption, and the bound approaches 1/2 as the number of diluted sites grows. These are statements about a specific branch-averaging scheme, not about arbitrary resource substitutions or BQP.

The proof includes a hereditary distance bound for a nonisotropic Pauli space whose radical is entirely nonmatching. This is what establishes the sharp one-site floor, where a local dimension argument by itself does not suffice.

## 1. Exact path attachment amounts to independent isotropic axes in the limit

Write the unsigned base check space as L={(Mz,z):z∈D}, for a symmetric binary M. We will use D of codimension one, but the following local identity is independent of its dimension. Pick sites A and attach a new path of ℓ≥1 sites to each selected base site, with an edge from that site to the first tail site. Extend M by this symmetric adjacency and extend D by all the new independent tail z bits. The enlarged graph has the same logical deficit. All its physical sites use ordinary odd-π/8 magic with squared Y/Z moments 1/2 and X moment zero.

At a base site with a tail, let (x,z) be its Pauli label before the attachment. The new X bit at the root is x plus the first tail z bit. Away from the root, a tail vertex with z=0 must have even neighbor z count. By the path support calculation in [the path floor](FactorPathSupportFloor.md), an active tail contains its last site and all its zeros are isolated. More explicitly an initial zero when the root is zero forces all tail bits to be zero, until the end, since the first zero just before an active site would otherwise have one active neighbor. If the root is one, any initial zero must be followed by a one. The same boundary constraint forces the last site of any active tail to be one.

Sum the squared-moment contributions of the compatible lifts over the tail. With J_j the independent-set sum at activity two on j path sites, J_j=[2^(j+2)−(−1)^j]/3, the factors for the four base labels are

    I:       1,
    X:       2^(-ℓ) J_(ℓ−2)   = [1−(−1/2)^ℓ]/3,
    Y or Z:  2^(-ℓ−1) J_(ℓ−1) = [1+(−1/2)^ℓ/2]/3.

Here J_(−1)=1 for the single-site X-tail case. For I the tail is inactive. For X the first and last tail sites must be active and the inner zeros are an independent set. For Y or Z the root itself contributes 1/2 and tail zeros may occupy the first ℓ−1 positions subject only to independence. Different tails sum independently given the base label. For possibly unequal tail lengths, each resulting nonidentity factor is at least (1−δ)/3 with δ=2^(-shortest length); hence the finite nonidentity total is at least (1−δ)^|A| times the uniform three-axis limit. The all-zero base word has only the all-zero compatible lift, so subtracting the identity yields precisely the sum over nonzero base words with the displayed factors on A and the original factors elsewhere.

Each triple of nonidentity factors sums to one. Thus this identity can also be read as choosing one of X,Y,Z axes on each root with the stipulated probabilities, independently; at unmodified sites the choice is still fair Y/Z. For every fixed base code the factors converge to 1/3 as the tail lengths grow. If no nonzero compatible base word is identity on all roots, every compatible word in an enlarged code has some active tail. Its support is then at least half the shortest tail length. Since the tail graph is z-injective, there is no pure-X subgroup and these support ranks grow with length. The assertion about factors is an unsigned second-moment identity only; no individual output magic state is claimed to be unchanged by a tail.

## 2. A hereditary lemma for a Pauli space with a nonmatching radical

Let W be a binary Pauli label space of dimension m on m sites, not necessarily isotropic. Suppose its restricted symplectic form has rank 2s, and no nonzero word in its radical fits any product Y/Z axis choice. If a product axis choice contains a nonzero word of W, the density of such choices is at least 2^(-2s). In fact the hereditary distance from a good choice to the bad set in any coordinate subcube that contains a bad choice is at most 2s.

To prove the hereditary statement, fix a good choice in such a subcube and take an inclusion-minimal set of positions to flip to a bad choice. Hold the other sites fixed. Let d be the number of free positions. Restrict W to the prescribed axes on the fixed sites and puncture them. The restriction has dimension at least d (one linear condition per fixed site), has zero puncturing kernel by the initial good choice, and preserves the symplectic form of its remaining words: any two deleted factors lie on the same local axis and contribute zero to the pairing.

Swap local Y/Z axes on the free sites as needed so the bad choice is all Z, the only bad choice in this minimal subcube. The nonzero pure Z word h on this restricted space has all d positions occupied; otherwise flipping one unused axis would still be bad. It is unique for the same reason, so h=(0,1^d) spans the kernel of the X-image map. This X-image has dimension at least d−1 and contains no coordinate unit vector: lift one and add h if necessary to make its single X-bit site have a Y, yielding another bad choice. Therefore the X image is exactly the even-parity subspace. In particular every retained word commutes with h.

The original lift of h is not in the original radical, because it yields a bad product Y/Z choice. In the nondegenerate symplectic quotient of W by its radical, the retained subspace maps into the hyperplane orthogonal to the nonzero image of h. That hyperplane has symplectic rank 2s−2, so the punctured subspace has restricted rank at most 2s−2 as well.

Choose any linear lift x ↦ (x,Bx) on the even-parity X subspace, modulo the additional option of adding h. For every weight-two x the two corresponding z entries must differ; if they agree, adding h when necessary makes both ones and gives a second bad choice. Thus q(x)=x·Bx is one on all weight-two x. In the basis e_1+e_j, j=2,...,d, its polar form has zero diagonal and all off-diagonal entries one, since each basis vector and each sum of two distinct ones has q=1. This is exactly the symplectic pairing on lifts, and it has rank at least d−2. Hence d≤2s, including d=1 where the rank comparison is vacuous. The ordinary [hereditary density lemma](FactorUniformityGapDeficit.md) now gives the claimed density. If s=0 the radical hypothesis already makes the bad set empty.

## 3. The sharp one-root floor

Let L be any rank-(n−1) isotropic Pauli space, and imagine choosing a uniformly random X/Y/Z axis at a single root, with independent fair Y/Z at the other n−1 sites. Assume no nonzero word that is identity at the root fits the exterior axes for any exterior choice. This is exactly the no-undiluted-support premise of §1 for one tail.

If L contains a nonzero word supported only at the root, that word alone contributes 1/3. Otherwise puncturing the root gives an injective label space W of dimension m=n−1 on the exterior. Let λ:W→F₂² recover the root label. By total isotropy the symplectic form of W equals the pullback by λ of the root form.

If λ has rank at most one, W is isotropic of full exterior rank. If some collision occurs, [the full-rank gap](FactorUniformityGapDeficit.md) gives a lower bound of 1/4 on its expected nonidentity matching count over fair exterior axes. If λ has rank two, W has symplectic rank two and radical ker λ, which by hypothesis never matches nontrivially. The hereditary lemma in §2 gives the same lower bound 1/4 on the probability of a nonempty exterior match, hence on its expected count. In both cases every nonzero exterior match has a nonzero root label, which matches the independent root choice with probability 1/3. Therefore any positive limiting defect is at least 1/12.

The bound is attained. On four base sites take M with rows [8,4,2,1] as binary masks and D={z:z·3=0}; choose base site 3 in one-based indexing as the root. There are two exterior-compatible possibilities: the full support z=15 has a Y at the root, and z=11 has an X at the root. Each has three nonidentity exterior sites, and there are no root-identity exterior matches. The limiting defect is (1/3)(1/8+1/8)=1/12. Long attachments here give growing support ranks, as in the path examples. This sharp floor is for one fully isotropically diluted root and the stated no-undiluted-support premise.

## 4. Two or more independent uniformly diluted roots

For t root sites, condition on an arbitrary outside axis choice. After imposing the corresponding single linear condition on each outside site, the allowed subspace of L has dimension at least t−1. Its image on roots is an isotropic Pauli space: exterior factors on the same product axes commute. If the projection kernel is nonzero, it alone contributes at least one to the conditional defect. Otherwise the root space has rank at least t−1.

For any such isotropic space S on t roots, take its signed-code normalised projector ρ, of rank at most two. Under uniform independent X/Y/Z axes the nonidentity expected count is

    ν_t = sum_(g∈S, g≠0) 3^(-weight(g)),
    1+ν_t = (2/3)^t sum_(B⊂[t]) Tr(ρ_B²).

For context see [Rains' quantum weight enumerators](https://arxiv.org/abs/quant-ph/9612015) and [Scott on reduced purities](https://arxiv.org/abs/quant-ph/0310137). The identity here follows directly by Pauli orthogonality in each reduced density matrix: a support of size w is counted with weight 2^(-w)(3/2)^(t−w) before the front factor. A reduction to B has rank at most min(2^|B|,2^(t−|B|+1)), because each pure summand of ρ has at most the complementary Schmidt dimension and there are at most two summands. Its purity is at least the reciprocal of that bound. Consequently

    1+ν_t ≥ b_t := E[max(1, 2^(S_t−1))],
    S_t = sum_(i=1)^t Z_i,   Pr[Z_i=+1]=1/3, Pr[Z_i=−1]=2/3.

This is just the binomial sum over the subset sizes. The quantity 2^S_t is a martingale, and the maximum of one and half that quantity is convex, so b_t is nondecreasing. Direct evaluation gives b_2=10/9. Also b_t≤3/2 and b_t→3/2: tilting each step by its factor 2^Z_i exchanges the probabilities 1/3 and 2/3, so the positive tail 2^S_t>2 has ordinary probability tending to zero and tilted probability tending to one. These claims follow also from the corresponding two binomial sums.

The same lower bound b_t−1 applies in the nonzero-kernel case since it is at most 1/2. Taking the outside expectation proves the result for arbitrary L on n−1 checks with t≥2 uniformly diluted roots; no support-coverage premise is used in this case. The two-root value is sharp, for example a rank-one two-site check of full support. In particular adding independently isotropic tails to many sites cannot reach either the 1/16 extremal regime or the neighbourhood of 1/12. More generally, at rank n−k one uses root rank at least t−k, projector rank at most 2^k, and obtains E[max(1,2^(S_t−k))]−1, approaching 2^(-k) for fixed k as t grows. The arguments do not exclude a correlated or adaptive construction nor provide a general compiler preserving an arbitrary BQP decision gap.

Exact replay: `python3 verify_factor_path_dilution_axes.py` checks finite path factors by direct Pauli enumeration, the sharp one-root case, the nonisotropic hereditary lemma on small spaces and coordinate subcubes, and the exact binomial lower bounds.
