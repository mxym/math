# Exact independent coefficient rounding on divisible cyclotomic grids

**Scope.** This is a forward sampling theorem for a completely prescribed *uniform public coefficient* on a finite lattice grid. It improves the fair-bit cost of the rounding step for large odd-prime blocks and its averaged variance proxy. Nothing is inferred from a response. No target, implementation or parameter set is studied.

The coset requirement is the one in [Lyubashevsky–Peikert–Regev, Toolkit, §8.3.1 and Lemma 8.9](https://sites.cc.gatech.edu/fac/cpeikert/pubs/toolkit.pdf). Their formal procedure bounds a rounding error for **every** supplied input, not just a fresh uniform one, and also rounds a generally correlated response slot. We treat only the arithmetic coefficient slot under the exact uniform input assumption, in the divisible-grid case. The sharp averaged proxy proved here does **not** replace their pointwise bound.

## 1. Statement and exact finite coupling

Let L be a full lattice in a real Euclidean space V. Supply a block presentation B with columns b_{jt}: for each j, the block has p_j≥2 columns summing to zero, and dropping its last column in each block yields a Z-basis of L. The blocks need not be orthogonal or have equal size. Let R be the number of blocks. Set q=d q' for integers d≥2 and q'≥2. Let h≥1 be a given integer coprime to q. Choose an integer v satisfying d v=1 mod h, and put l=(d v-1)/h, so gcd(l,d)=1. For h=1 one may use v=0.

For X uniformly drawn from L/qL, consider the following conditions on a randomized rounding of a representative x:

    Y = x/d + F in L,        F in (v-1/d)x + hL,
    E[F | x] = 0.                                                    (1)

The output class is Y mod q'L. The auxiliary residue assertion is about compatible representatives: Y=vx mod hL, or equivalently qF in hL. It is not a residue map from L/qL to L/hL.

**Theorem.** There is a rounding rule obeying (1) on every supplied x, well-defined in law under changing x by qL. For the given uniform X, the pair (Y mod q'L,F) has exactly the following product law:

    Unif(L/q'L)  independent of  h B Z,

where the coordinates of Z are independent and uniform on
{(a-(d-1)/2)/d : a=0,...,d-1}. Consequently

    Cov(F) = h² (1-d^{-2}) B B*/12,                                  (2)
    E exp(<u,F>) <= exp(<u,Cov(F)u>/2)   for all u in V.

The covariance in (2) is the least possible matrix variance proxy for the law of this F. The rule uses one independent d-point threshold draw per block and O(sum_j p_j) integer arithmetic steps in the supplied deleted-column basis chart; it does not query a Gaussian sampler. No smoothing or factorization of q is required. An exact alternative uses O(log(p_j+1)) expected fair bits per block instead of an expected O(log d), at the cost of sorting that block.

**Proof.** For u=l x/d, choose any t with entries in (1/d)Z and Bt=u. In each block independently take U_j uniform on {0,1/d,...,(d−1)/d} and define

    W(u)=sum_{j,t0} b_{j,t0} floor(t_{j,t0}+U_j),    F=h(u-W(u)).

The kernel of B consists exactly of blockwise constant vectors: those block relations are independent and span the kernel by the deleted-column basis assumption. Thus changes of t by another compatible lift translate each block by an integer multiple of 1/d. These translations are absorbed in U_j modulo one, and the remaining integer shift is killed by the block column sum. If u is shifted by any element of L, an integral shift of t realizes it and shifts W by the same lattice element. The law of W-u therefore depends only on u mod L. At fixed t, each fractional part of t_{j,t0}+U_j is uniform on the d-point grid, and

    W-u = -sum_{j,t0} b_{j,t0} {t_{j,t0}+U_j},

because the constant U_j contributions vanish. The same cancellation shows E[W|u]=u. Now F in h u+hL=(v-1/d)x+hL and Y=vx-hW in L, as required. Shifting x by d z, z in L, shifts u by l z, preserves F in law, and shifts Y by z. This includes the claimed compatibility under qL shifts.

For uniform X, identify L/qL as a set with pairs x0+d z, where x0 selects representatives in L/dL and z is uniform independently in L/q'L. The error law depends only on x0, whereas for fixed x0 and F the class of Y is a translate of z. This proves exact independence from the *entire* F, not just a zero correlation. Because gcd(l,d)=1, u mod L is uniform on (1/d)L/L. We can generate a lift by taking all entries t uniform independently on the d-point grid: the surjective group map induced by B pushes its uniform measure to the required uniform coset. The lift invariance already proved lets us use this convenient proof-only coupling. Conditional on the thresholds U_j, all fractional parts are again independent uniform d-point variables. Subtract their common mean, which B kills, to obtain hBZ exactly.

The centered scalar d-point uniform law has variance a_d=(1-d^{-2})/12 and MGF sinh(t/2)/(d sinh(t/(2d))). By the Euler product for sinh and log(1+x)-log(1+d^{-2}x)≤(1-d^{-2})x for x≥0, its log MGF is at most (1-d^{-2})t²/24. At t=0 use continuity. Independence now gives (2); expansion at zero of each directional MGF shows why no smaller matrix proxy works. This scalar strict sub-Gaussian fact also appears in [Atouani–Marchal–Arbel, Theorem 4.1](https://arxiv.org/abs/2510.06132); the finite coupling, not that scalar fact, is the application here.

All operations on the grid chart are exact integer floors, additions and reductions with bit lengths polynomial in those of the given inputs. One option uses a uniform d-point draw by fair-bit rejection; cap at T proposals and use threshold zero on failure, at TV cost at most 2^{-T} per block. A second option sorts the block's threshold cutpoints, which are rational multiples of 1/d. Its outcome is constant in the interiors of at most p_j+1 intervals. A uniform binary expansion on [0,1) gives exactly the same category probabilities as the discrete d-point threshold, since the cutpoints are on that grid. Reveal bits until the dyadic interval lies wholly within one category, testing its endpoints by rational comparison. After T bits the undecided probability is at most p_j 2^{-T}, because at most p_j dyadic intervals meet a cut in their interior. Therefore the expected fair-bit count is at most ceil(log2(p_j+1))+2, with O(p_j log(p_j+1)) preliminary comparisons in that block. It is harmless to treat category intervals as half-open. On M fresh rows either capped version has joint TV error at most M(sum_j p_j)2^{-T}. A failure can always use threshold zero: it still obeys support and congruence, but the capped kernel need not be exactly unbiased. In particular no numerical factor d is required even for negligible error.

## 2. The powerful basis gives inexpensive blocks

Let L be the canonically embedded ring of integers of a cyclotomic field of conductor m, and mhat=m if m is odd and m/2 if m is even. Suppose m has an odd prime factor p and supply its standard powerful chart, the product of the prime-power charts. We can use just this one odd prime factor to form the blocks above, with every p_j=p and R=n/(p−1), n the field degree. No other factor has to be made redundant. The canonical operator norms obey

    ||B B*|| = ||B_pow B_pow*|| = mhat,                               (3)

where B_pow is the ordinary powerful basis before adding one column per block. In particular the maximum directional variance proxy in (2) is h² a_d mhat.

Here is the construction and calculation. For p^a the selected odd prime power, write r=0,...,p^{a-1}−1. Keep the p columns indexed by zeta_{p^a}^{r+j p^{a-1}}, j=0,...,p−1, in the r-th block. These columns sum to zero. Deleting j=p−1 in each block gives the ordinary power basis. By the trace formula for p-power roots the blocks are orthogonal in this factor and their full Grams are p^{a-1}(p I_p-J_p), with J_p the all-ones matrix. The full block frame operator is scalar p^a on its image. The deleted block operator has maximum p^a as well (p≥3). Tensor this frame with the ordinary powerful charts of all remaining prime powers. The canonical Gram is a tensor product since the coprime cyclotomic embeddings are independently indexed. The remaining odd prime-power norms are the same p_i^{a_i} calculation (deleted blocks), and the dyadic chart contributes its orthogonal squared width 2^{b−1} for a factor 2^b, b≥1. This proves (3). These are familiar powerful-basis norm facts, see LPR Lemma 4.3; their use here does not assume the other factors are orthogonal. The redundancy overhead satisfies sum_j p_j≤(3/2)n.

For comparison, the independent coordinate-wise unbiased rule in a supplied deleted-column basis chooses adjacent integers with the required mean in each scalar coordinate. At a uniform fine-grid coordinate, this scalar error has weight (d−|k|)/d² at k/d for |k|<d, computed by averaging its two adjacent outcomes. Equivalently it is the difference of two independent centered d-point uniforms. All scalar errors are independent in this comparison because the fine coordinate phases and rounding bits are independent. Its exact proxy is therefore 2 h² a_d B_pow B_pow*. So the **maximum** proxy from (3) is precisely halved, while only R threshold draws are used rather than n independent scalar thresholds. With cutpoint decoding the new expected fair-bit cost is O(n log(p+1)/(p−1)) for the rounding conditional on a supplied fine input, independent of d. In contrast, for independent scalar rounding the average conditional entropy of its n Bernoulli choices is Omega(n): for a uniform fine input at least one third of each coordinate's possible phases lie in [1/4,3/4], where the binary entropy is bounded below. A binary random-bit sampler cannot have expected length below its conditional output entropy. The comparison is about fresh bits for the rounding kernel, not the bits needed to draw the fine input or a claim of less integer arithmetic after sorting. This is not Loewner dominance of the two covariance matrices: in the selected odd factor the deleted operator has a small eigenvalue p^{a-1}, while the full frame has eigenvalue p^a in that direction. Do not read the maximum comparison as an improvement in every direction.

If m has just one odd prime factor (with any dyadic factor), the new maximum h² a_d mhat is optimal among all unbiased kernels respecting the cosets in (1), with arbitrary dependence and no computational restriction. In fact the full blocks are then mutually orthogonal. On one block take the primitive integer-valued character given by the difference of two lift coordinates, and zero on the other blocks. Its Euclidean squared dual length is 2/mhat, because the block is a scaled isometry on the all-ones complement. For every unbiased admissible F, this character of F/h is supported on a fixed translate of Z with mean zero, of fractional part {character(u)}. The least possible variance on such a coset is z(1−z) at fractional part z, by averaging the adjacent-integer quadratic inequality. This fractional part is uniform on the d-point grid since the character is primitive and gcd(l,d)=1. The resulting directional variance is at least

    h² [(1-d^{-2})/6] / (2/mhat) = h² a_d mhat.

This uses only the supplied auxiliary cosets and unbiasedness. No optimality for all multiple-odd-prime fields is claimed.

## 3. Scope of the source interface

This applies directly to the *given public coefficient coset* (v-q'/q)x+hL in LPR §8.3.1 when the fine modulus is divisible by the target modulus and the coefficient is freshly generated and uniform. The conditional rounding convention still holds per input (1); the promised small variance proxy and independent coarse output concern the uniform experiment only. Both ordinary equivariant rounding and the present coefficient rule require no smoothing; exact uniformity on the full coarse coefficient space is the familiar translation argument, not a new smoothing removal. In a forward experiment with an independently supplied error and known linear multipliers, those may be carried along; the coarse coefficient is still independent of this rounding residual and the independently supplied error. This statement neither turns the residual into a Gaussian nor asserts that other rounded coordinates in the original procedure have that independence.

The difference from a pointwise guarantee is real. In one regular block and even d choose a fine input with lift coordinates 1/2 on a subset of a block of size r and zero elsewhere (including one possible omitted coordinate), with all other phases zero. The block error is then equally likely to be the two signs of h B 1_subset/2. Its variance in that direction is h² mhat r(p−r)/(4p) in the single-odd-factor case, a factor of order p larger than the averaged maximum at r near p/2. Hence this does not replace the original guarantee for arbitrary inputs, nor the corresponding response-side noise treatment, a fixed-law decision oracle or a quantum step.

The earlier [unbiased lattice rounding note](https://github.com/mxym/math/blob/f442657183d090303aa12e9c61a49f8e778f89e5/research/euclidean-tensor-geometry/theoretical-cryptography/unbiased-lattice-rounding-covariance.md) already contains the common-threshold rule for one superbase and its continuous Haar residual. The additions here are the exact finite-grid/auxiliary-residue coupling and full coarse independence, matrix proxy with sharp finite-grid constant, and one-factor blocked calculation for the general powerful basis. This is not a claim of inventing common thresholds, Gaussian concentration, or standard translation-equivariant uniformity. The companion script checks finite rational examples of the joint law, representatives, conditional mean, and scalar moments; it uses no cryptographic data.
