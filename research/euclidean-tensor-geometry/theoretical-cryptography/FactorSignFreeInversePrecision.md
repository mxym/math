# Classical hardness on the sign-free side of a succinct Green function

A known positive row-scaling certificate can justify Monte Carlo estimation of a diagonal inverse without curing the need for randomness. We show that a normalized diagonal inverse is PromiseBPP-complete even for a rational four-sparse symmetric nonnegative walk matrix whose marked component is a very simple lazy tree. On the same tree family, a sufficiently fine but polynomial-bit estimate is #P-hard even at condition number below two. At constant condition number *and inverse-polynomial additive precision*, ordinary deterministic sparse expansion suffices.

The inputs are explicit Boolean circuits for computing the rows and positive certificate, not a hidden oracle or an explicitly materialized exponentially large matrix. The tree claims are about succinct access and are not claims about local Hamiltonians or about resolving P versus BQP.

## 1. The normalized task and randomized upper bound

An input describes a real symmetric nonnegative sparse matrix A by a polynomial-time row generator on binary vertex labels. Nonzero entries are polynomial-bit rationals and each row has at most a fixed number of them. It supplies a polynomial-time generator for strictly positive rational h_i with polynomial bit lengths, with the promise

    sum_j A_ij h_j ≤ h_i.

It also supplies a marked vertex r, a rational γ∈[0,1) with 1/(1−γ) polynomially bounded in description size, and a positive integer scale M with polynomial bound. One can use unary bounds for the latter two conditions. The value to compare is

    G = M(1−γ) [(I−γ A)⁻¹]_(r,r).

Consider the promise that G≤5/8 or G≥3/4. With the same resources any specified inverse-polynomial precision can be obtained by bounded-error classical randomness.

Indeed K=D_h⁻¹ A D_h is substochastic and similar to A; its row sums are at most one. In particular the eigenvalues of A lie in [−1,1], so the inverse exists. Turn K into an ordinary Markov walk by adding an absorbing cemetery state, and draw a length L with Pr[L=t]=(1−γ)γ^t. The probability of being back at r after L steps is precisely G/M: expand the inverse by the Neumann series and use equality of the marked diagonal under the similarity. Thus a Bernoulli estimator with additive accuracy ε/M suffices. For a strict polynomial-time implementation truncate L after O((1−γ)⁻¹ log(M/ε)) steps, and approximate each finite local categorical choice using uniformly random bits so the total coupling error is at most ε/(constant·M). All rational operations have polynomial bit complexity. Hoeffding and polynomially many repetitions give the required precision and success probability. The positive certificate is a promise, not something the algorithm has to verify at every succinct row.

## 2. Four-sparse weighted tree

Let f be the Boolean acceptance predicate for a particular input to a randomized polynomial-time verifier with T random bits. Pad an unused bit if necessary to make T=2L even, and ensure T≥2. Let p=Pr[f=1] over uniform T-bit strings, and set M=3L+1.

Take a full binary tree of depth T (a core vertex is just a binary prefix), with a tail of M new vertices attached to every accepting leaf. A tail is a single path starting from that leaf; other leaves have no tail. Give every core vertex at depth t the positive value h_t=2^(−floor(t/2)); every vertex on a tail has the weight of its own leaf. All vertex tests and h-values are polynomial-time computable from the prefix or the full coin string and tail position, and evaluating f is unnecessary except to test its corresponding leaf or tail. This is ordinary succinct access. If fixed-bit labels include unused encodings, use isolated zero rows for them and set h=1 there.

On each edge from parent i to child j put symmetric weight

    A_ij = A_ji = (1/8) h_j/h_i.

These weights are 1/8 or 1/16, including the tail edges. On a valid vertex let the diagonal be the unique value making (Ah)_i=h_i. In the similar walk K, every nonroot vertex moves up with probability 1/8. A core vertex has total down probability either 1/4 or 1/16 when it has core children, and 0 or 1/8 at the boundary; a tail step down also has probability at most 1/8. Thus every holding probability is at least 5/8, and all matrix entries are nonnegative. The simple marked graph is a tree of ordinary degree at most three, hence A is at most four-sparse including its diagonal. K is lazy, so its spectrum, and that of A on this component, is contained in [0,1]. The padding does not affect the marked component.

The stationary measure is π_i=h_i²/Z by reversibility. The h² mass at core depth t is 2^t h_t², equal to 1 for even t and 2 for odd t. Its core sum is M, while the total mass of the last level is 1. Each accepting leaf contributes M copies of its own mass on its tail. Therefore

    Z = M(1+p),             π_r = 1/[M(1+p)],

where r is the root.

## 3. Polynomial relaxation time and a fixed gap

Here is a direct tree-path bound. The relaxation gap of the component is at least 1/[144(T+1)²]. For every real function v, its variance is at most sum_i π_i (v_i−v_r)². Expand the difference along the unique path from r and use Cauchy–Schwarz; the path length is at most T+M≤3(T+1). The coefficient of a squared edge difference on the resulting upper bound is at most 3(T+1) times the stationary mass of the child's subtree. For a core child c, each deeper core level within that subtree has mass at most 2π_c, by the alternating h_t. All the tails together have mass at most 2Mπ_c. A tail child's subtree also satisfies the resulting upper bound 6(T+1)π_c. The reversible conductance of the edge ending at c is π_c K_(c,parent)=π_c/8. Hence

    Var_π(v) ≤ 144(T+1)² E_K(v,v),

where E_K sums one conductance per unoriented edge times its squared difference. This proves the claim by the variational characterization, with no regularity assumption on the accepting leaves.

Choose δ=1−γ to be the reciprocal of the least power of two at least 32768(T+1)³. On the marked component, the eigenvector h gives a stationary contribution π_r to the normalized inverse diagonal. The remaining eigenvalues satisfy λ≤1−1/[144(T+1)²], and hence contribute between zero and 144(T+1)²δ in total:

    0 ≤ (1−γ)[(I−γ A)⁻¹]_(r,r)−π_r ≤ 144(T+1)² δ.

After multiplication by M≤2(T+1), the upper error is less than 1/64. For p≥2/3 this gives G≤3/5+1/64<5/8; for p≤1/3 it gives G≥3/4. The inverse diagonal thus decides the original promise in the relevant direction. The construction is uniform, has polynomial bit complexity, and has the positive row certificate already supplied. This proves PromiseBPP-completeness even for the specified trees. Equivalently, the unnormalized inverse diagonal of H=(I−γ A)/[M(1−γ)] has these same fixed thresholds and polynomial condition number.

The same trees give a PromiseBPP-complete return-probability problem at a specified deterministic time. Take t at least 144(T+1)² ceil(log₂(64M)); then 0≤(A^t)_(r,r)−π_r≤1/(64M) by the same spectral bound. Consequently M(A^t)_(r,r) has the same separated cases, and a length-t random walk supplies its randomized upper bound. Stationary root mass has the analogous classification within this fast-relaxing tree family.

## 4. Fine precision is #P-hard even when the condition number is below two

Use the same encoding of a Boolean circuit f and its accepting leaves, but now take γ very small. Let A_f be the decorated tree matrix and A_0 the same encoding with all tails absent. The change at a formerly rejecting leaf is a reduction of its diagonal by 1/8, together with the new outgoing tail edge. Every proper ancestor's diagonal and weights are unchanged. Let w_1,…,w_T be the core edge weights down any fixed root-to-leaf path, which depend only on depth, and set

    m = 2T+1,               c = (1/8) prod_(j=1)^T w_j².

A closed root walk of length less than m cannot detect any change: it either cannot visit a leaf or cannot use a modified leaf loop before returning. A walk of length m using a modification must be exactly T downward steps, one loop at a leaf, and T upward steps. Traversing the new edge and returning takes at least 2T+2 steps. Therefore

    (A_0^t)_(r,r)−(A_f^t)_(r,r) = 0                for t<m,
    (A_0^m)_(r,r)−(A_f^m)_(r,r) = c·#accept(f).

Here both matrices remain positive semidefinite contractions. If J(A)=[(I−γ A)⁻¹]_(r,r), choose the scalar γ=c/16. The higher moments contribute at most γ^(m+1)/(1−γ) in absolute value, since each marked moment is in [0,1]. Consequently

    | (J(A_0)−J(A_f))/(c γ^m) − #accept(f) |
       ≤ γ/[c(1−γ)] < 1/8.

Two estimates, each with absolute error at most cγ^m/16, recover the exact count by nearest-integer rounding. These are polynomially many bits of requested precision: c has O(T) bits and log₂(1/[cγ^m]) is O(T²). Padding the number of Boolean inputs to even T only multiplies the count by a known power of two. The matrix being inverted is I−γ A_f (or its zero-acceptance baseline), each SPD and with condition number at most 1/(1−γ)<2. This is #P-hardness under polynomial-time Turing reductions for fine-bit estimation, not hardness of a coarse approximation or a claim that an exact rational inverse itself has short explicit encoding.

For contrast, for any fixed sparsity d and fixed γ≤γ₀<1, truncating the Neumann series after O(log(1/ε)) terms gives absolute error at most ε times a known constant. Enumerate all marked walks of length at most this cutoff; there are at most d^O(log(1/ε)) and their weights have polynomial bit lengths. For general signed sparse SPD matrices with a known fixed condition bound and lower eigenvalue bound at least inverse-polynomial, rescale by the known spectral upper bound first to get the same truncation for I−H/b. Thus the fine-precision hardness here does not contradict deterministic polynomial time for constant-condition coarse estimates.

## Comparison and replay

[Janzing–Wocjan, signed sparse matrix diagonal powers](https://arxiv.org/abs/quant-ph/0606229) and [Cifuentes et al., matrix functions](https://arxiv.org/abs/2410.13937) establish BQP-hardness in broader signed settings. Prior Monte Carlo [stationary probability estimation by Lee, Ozdaglar and Shah](https://arxiv.org/abs/1312.1986) supplies randomized estimators; no such upper bound alone gives a deterministic classical one. The point here is a matching classical hardness example on the positive side of the [row-certificate comparison](./FactorSignedSparsePositiveInverse.md), and the separate coarse/fine precision distinction on the same four-sparse family. A deterministic polynomial-time algorithm for every coarse input in this family would imply P=BPP for total decision languages; it does not by itself address P versus BQP.

Normal replay:

    python3 theoretical-cryptography/verify_factor_signfree_precision.py

The checker builds small explicit trees, checks both exact moment and inverse predictions independently, and checks the numerical certificate inequalities with rational arithmetic. It does not run an exponentially large instance.
