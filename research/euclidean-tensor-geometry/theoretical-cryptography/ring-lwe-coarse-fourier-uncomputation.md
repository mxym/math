# How much uncomputation is needed for a prescribed Gaussian Fourier readout?

**Scope.** This is an exact and approximate criterion for a given finite Fourier experiment and the stipulated work register preceding its terminal measurement. It is not a method for computing the work register or performing a BDD/GDP query. All amplitudes, groups and output coarsenings are specified. No secrets, targets, deployments or noisy observations are inputs.

## 1. Exact necessary and sufficient condition

Let G be a finite abelian group of order N and H a given subgroup. Write H^perp for the characters of G that are trivial on H. Given a real nonnegative amplitude vector a with sum_x a_x²=1, the ideal state is |a>=sum_x a_x|x>. With work vectors, the actual joint state is

    |Psi> = sum_x a_x |x>|w_x>,                                   (1)

where each work vector on the support of a is a unit vector. It may include a phase. Tracing out this work space gives a state with the same basis probabilities a_x². Conversely every state with those basis probabilities has such a purification, on the positive support; a zero diagonal entry in a positive semidefinite matrix has zero row and column.

Perform the Fourier measurement on the first register and keep the character **restricted to H**, an element of the character group of H. Equivalently, only keep the quotient of the full frequency by H^perp. Let p and p_w denote the ideal and actual laws of that coarse record. For a coset C=x+H put

    A_C = sum_{x in C} a_x,        P_C = sum_{x in C} a_x².

Terms for zero A_C are omitted. Character orthogonality shows that the effect for record chi_H has matrix entries

    1_{x-y in H} chi_H(y-x) / |H|,                                (2)

with the usual choice of Fourier sign. In particular the coarse measurement is unchanged by dephasing **between** distinct input cosets of H. It may be described as choosing C with probability P_C, followed by the Fourier measurement on H of the normalized state within that C. A coset representative contributes only a common phase, so the description is independent of its choice.

For the single output that is the trivial character of H, the deficit is exactly

    J_H := p(0)-p_w(0)
        = (1/|H|) sum_C [ A_C² - ||sum_{x in C} a_x w_x||² ]
        = (1/|H|) sum_C sum_{x,y in C} a_x a_y [1-Re <w_y,w_x>].
                                                                    (3)

Every summand on the last line is nonnegative. Thus:

**Theorem.** The coarse Fourier record has exactly its ideal law if and only if the work vector is identical for all positive-amplitude indices in each individual coset of H. The common work vector can be arbitrary and can differ between cosets. It suffices to verify just equality of the probability of the trivial output. For the **full** Fourier output, take H=G: the condition then forces global uncomputation (up to a single common normalized work vector).

Necessity uses (3) and the equality condition Re <w_y,w_x>=1 for unit vectors, not a claim that individual Fourier probabilities can only decrease. Sufficiency follows from (2) since the surviving inner products then equal 1. This also gives a constructive characterization of the interface: one can retain an exact orthogonal tag specifying the input coset C while preparing the normalized within-coset state, with its own common work vector. Choosing C by P_C, preparing that state on H and measuring its Fourier transform gives the exact coarse result. This description does not assume that such a state can be prepared for free or that the tag is independent of the coarse result.

For an approximate state that is at trace distance delta from (1), all claims about its measured record acquire the additional error delta, by data processing. There is no independence hypothesis on the different work vectors or promise that they are orthogonal. Positivity of a is essential for the necessity in (3).

## 2. Quantitative versions, and the cost of retaining labels

Two lower bounds on TV(p_w,p) are J_H in (3) and

    (1/2) sum_x a_x a_(x+t) [1-Re <w_(x+t),w_x>]    for every t in H.  (4)

For (4), take the Fourier coefficient at t of the two laws on the character group of H. The real part of the difference equals the indicated sum before division by 2, and an expectation of a modulus-one test can change by at most twice TV.

An upper bound valid even if p(0) is very small is

    TV(p_w,p) <= sqrt(E_2),
    E_2 = sum_C P_C [1-|| sum_{x in C} (a_x²/P_C) w_x ||²].        (5)

Indeed dephase between cosets as permitted by (2). The normalized ideal state in a coset is pure; its squared fidelity with the actual reduced state in that coset is exactly the squared norm in (5). The trace distance bound by the square root of one minus squared fidelity, data processing and Cauchy–Schwarz for the coset mixture give (5). For example, if the work vector agrees with some coset-dependent common vector except on a set of total basis probability epsilon, then E_2<=4 epsilon: in each coset two independent draws from its squared-amplitude weights can contribute to the inner-product deficit only if at least one is exceptional, and the deficit never exceeds two.

There is a converse when the squared amplitudes are not too concentrated **within** any retained coset. Put

    B_H = |H| max_C max_{x in C} a_x²/P_C.
    Then E_2 <= B_H J_H.                                        (6)

In the pair expansion of each term of E_2, the weight is a_x² a_y²/P_C. Compared with (3), it is at most (max_C a_x²/P_C) a_x a_y, using the maximum over positions in that same coset. Every pair deficit is nonnegative. This proves (6), including for complex work vectors, and explains why (3) alone does not certify a dimension-independent trace error without a flatness condition. The two weightings in (3) and (5) are not interchangeable.

For the special work vectors that are mutually orthogonal between distinct cosets C, and identical within each, the **full** Fourier law is exactly P*U_K, where P is the ideal full law, K=H^perp and U_K is uniform over K. This follows by expanding the convolution: (1/|K|) sum_{k in K} k(x-y) = 1_{x-y in H}. For M_K=|K| the uniform mixture includes the original P with weight 1/M_K. If there is a set S with P(S)>=1-epsilon and with at most one point in each K coset, then

    1-1/M_K-epsilon <= TV(P*U_K,P) <= 1-1/M_K.                   (7)

In fact (P*U_K)(S)<=1/M_K, since convolution makes each K coset conditionally uniform. In particular retaining even one binary coset tag can cost almost 1/2 TV for the **full** Fourier record, while it costs exactly zero for the coarse one. Merely recording the entire input basis value corresponds to H={0} and gives full Haar in frequency, regardless of the correct input-basis statistics.

## 3. Application to the given Gaussian reduction stage

In [Regev, Lemma 3.14, the preparation immediately preceding Eq. (16)](https://cims.nyu.edu/~regev/papers/qcrypto.pdf), the first work register initially contains the sampled lattice lift x alongside the residue x mod P(L*). The oracle is used reversibly to uncompute that first register on the good support, before the finite Fourier measurement. The truncated good-support map is injective on its residue labels under the stated short-region condition, so retaining that first register is precisely retaining distinct orthogonal work tags for each amplitude on that support. [LPR, Lemma 4.2](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf) uses this part of Regev's argument; [PRSD, Lemma 6.7](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) uses its rescaled GDP variant. The arguments below concern the ideal nonnegative amplitudes, not the feasibility of the original coherent query.

Write the period lattice M=L*, with a supplied basis dual to a given basis of L. The fine grid is G=(M/q)/M in the notation M/q=(1/q)M, so G is identified with (Z/qZ)^n in the basis chart. Its dual frequencies are L/qL. Suppose a divisor q' of q is specified. For H=(q/q') (Z/qZ)^n, character restriction reduces each supplied frequency coordinate modulo q'. Consequently exact uncomputation **only within each H coset** is enough for the Fourier record in L/q'L. The preparation can retain different tags between any of the (q/q')^n cosets, e.g. the original coordinate vector modulo q/q'. This is genuinely weaker than a full coherent readout interface whenever q'<q; the choice does not by itself supply the partial uncomputation algorithm.

Use the specified ideal periodic amplitudes of width sigma=1/r, as in [the finite Fourier readout note, §§1–2](https://github.com/mxym/math/blob/746fe0edbe243959479b61a971af17a34f06009f/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-periodic-gaussian-fourier-readout.md). Set u=r/sqrt(2) and

    b_alias = sum_{z in L without zero} exp[-pi q²||z||²/(2r²)].

That note gives TV at most b_alias from the folded D_(L,u) at the fine grid, uniformly for arbitrary prescribed centers. Reduction modulo q' gives the same bound there by data processing (no separate alias condition at q' is required).

In addition, the coarse record already suffices to generate the **unwrapped specified lattice Gaussian** when wrapping at q' rarely changes its basis coordinates. Write l_1,...,l_n in M for the given linear coordinate functionals of the basis of L and B=max_j ||l_j||. If X~D_(L,u) then

    Pr[ max_j |<l_j,X>| >= q'/2 ]
       <= 2n exp[- pi (q')²/(4u² B²)] = eta_tail.                 (8)

Indeed completion of the square and centered maximality of a translated Gaussian mass give E exp(t<l_j,X>)<=exp(t² u²||l_j||²/(4pi)). Apply Chernoff on both sides and a union bound. Thus a sufficient known arithmetic cutoff for tail epsilon is q'>=2u B sqrt(log(2n/epsilon)/pi). Take the centered representative in each supplied coordinate in [-q'/2,q'/2), and form the corresponding known lattice vector. This is only decoding a **fresh generated coordinate record**, with no unknown noisy input. The exact model of folding and the tail bound couple the unwrapped output to X. If the within-coset work mismatch has budget E_2 and another prep discrepancy has trace-distance budget delta, the total error is at most

    delta + sqrt(E_2) + b_alias + eta_tail.                       (9)

The bounds may be allocated across any number of fresh rows by sequential coupling. No BDD/GDP or Ring-LWE oracle is replaced; in particular it is not shown that the needed within-coset state can be prepared for general supplied ideals by an ordinary classical procedure. The result is only a weaker **sufficient output interface** and an exact necessity statement for the ideal coarse measurement. It does not change the production or use of the earlier Gaussian stock.

For these same Gaussian amplitudes, the gap in (7) is effective. Take S to be the fine frequency image of the centered-coordinate cutoff box used in (8), which contains at most one point per coset of K (the fibers of reduction modulo q'). The ideal fine Fourier law gives S mass at least 1-b_alias-eta_tail. Keeping the exact orthogonal input coset tag then changes the fine law by between 1-(q'/q)^n-b_alias-eta_tail and 1-(q'/q)^n, even though it preserves the entire coarse record. This contrast holds for any prescribed center. It is not a bound on a target system's output.

## 4. Why a classical output sampler is not a state preparation

The two marginals must not be confused. If a single actual state has precisely the stipulated basis marginal and the ideal full Fourier marginal, §1 does certify it. Two stand-alone classical samplers provide no such single state.

* Before the readout, a preparation can have exactly the input-basis probabilities and yet deliver a completely wrong Fourier law. As seen in §2, pair each basis position with a distinct orthogonal tag. In a normalized orthogonal Gaussian example, take L=Z^n, fixed r=1 and a given fine q>=n². The ideal law has nearly all mass in the cube of centered frequency integers with magnitude at most ceil(sqrt(n)) (independent scalar Gaussian tails and the finite-grid alias bound), while a uniform fine frequency lands there with probability at most ((2 ceil(sqrt(n))+1)/q)^n. The TV gap tends to one exponentially. This is a fully specified Gaussian example; no inference is involved.
* After the readout, a classical sampler of P can be encoded in Fourier basis states. Its density matrix is then the dephased version of the desired output vector, and it has **exactly** the right measured law. But its trace distance from the coherent Fourier vector is at least 1-sum_k P(k)², by the two-outcome projection onto that vector. This can approach one already on a given line: L=Z, r tending to infinity, q>=r², then the folded D with width r/sqrt(2) has maximum mass O(1/r) by centered-maximality of the qZ coset weights and Poisson's lower bound on the total mass, and the alias error is exponentially small in r². A classical sampler for the measured marginal, such as the all-width sampler in the preceding note on explicit block lattices, therefore does not certify a coherent interface or a joint channel with external work data.

The elementary coset Fourier decomposition and overlap/visibility mechanism have standard precedents: compare the uniform-coset setting of [Ettinger–Høyer–Knill](https://arxiv.org/abs/quant-ph/9901034) and the path-register overlap in [Englert](https://doi.org/10.1103/PhysRevLett.77.2154). We do not claim a new Fourier transform, general decoherence principle, or a new solution of a subgroup problem. The increment here is the exact coset-by-coset **necessity** at arbitrary nonnegative amplitudes, its two weighted error gauges, and the quantitative sufficient Gaussian readout interface with a separately certified coarse modulus. The companion checker tests the finite arithmetic and quotient identities on generated rational examples.
