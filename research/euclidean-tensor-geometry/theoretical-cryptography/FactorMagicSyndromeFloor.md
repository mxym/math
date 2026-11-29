# Uniform nonzero Pauli syndrome mass and a polynomial-overhead width obstruction

A product magic state with any number of sites can have interference in joint Pauli checks. Nevertheless, if only d commuting Pauli outcomes are fixed, every *nonzero* syndrome probability is bounded below by a constant depending only on d, not on the number of sites. The proof factors the measurement into small commuting site blocks and uses independent representatives to limit the number of probabilities that must be paid. Applied to [the small magic-word kernel](FactorSmallMagicKernel.md), this upgrades its fixed-register full-check width barrier from logarithmic redundant T count to o(n^(1/4)). This is not a lower bound for arbitrary decision simulation and does not resolve P versus BQP.

## A lower bound for independent sums

Let independently sampled X_i take values in F₂^d, and suppose each positive atom probability is at least p in (0,1]. Every attainable value of Σ_i X_i has probability at least p^d. More precisely it is at least p^r, where

    r = min over index sets J of (number of indices outside J + dim span(⋃_(i∈J) S_i)),

and S_i is the support of X_i translated to contain zero. Translate one point per variable and the target accordingly; this does not change any mass. If J attains the minimum and W is its support span of dimension k, then the variables in J admit independent representatives v_i∈S_i from distinct indices which form a basis of W. Indeed, the maximum size of a partial independent transversal of any family of supports is the displayed min formula (with that family's own indices). Applied to J, a smaller result than k would produce J'⊂J with |J\J'|+dim span(S_{J'})<k, contradicting global minimality.

For completeness the formula follows by adding t−r new independent dummy directions to every support of a t-index family. By the definition of r, every nonempty subfamily has union rank at least its size in the enlarged space, so Rado's theorem gives a full independent transversal, with at most t−r dummies; the opposite inequality follows by splitting any transversal inside/outside J. The full version has a short induction: if there is a nonempty proper tight subfamily, solve it and solve the rest in the quotient by its span; the rank inequality in that quotient follows by adjoining the tight set. If none is tight, select any nonzero representative for one index and quotient its line; every nonempty subfamily of the other indices had rank at least its size plus one, so induction again applies. See [Rado's original independence theorem](https://doi.org/10.1093/qmath/os-13.1.83).

Fix the outside-J variables to the outcomes of any witness of the desired sum; their joint probability is at least p^(t−|J|). The residual target belongs to W. Whatever values the J-variables not chosen for the basis take, their sum is in W, and the k basis variables can reach the remaining target by each using either its zero or its chosen representative. Each of these k choices has probability at least p. Averaging over all the unrestricted variables proves the bound p^(t−|J|+k), including the cases k=0 or J empty. The proof is for arbitrary finite supports and atom weights, and does not require full support or lower bounds at unattainable values.

## Joint Pauli measurements on product magic states

Take an arbitrary product of the one-qubit magic states used in the earlier notes, with one missing Bloch direction and remaining magnitudes exactly 1/√2. Coordinates can be chosen so that the missing direction is X independently at every site. Let g_1,...,g_d be signed commuting Hermitian Paulis; they need not be independent as labels. Denote the joint measured sign bits by b∈F₂^d and define

    L(d) = d(d−1)/2 + 1,
    E(d) = d [ 2d + 2 ceil(L(d)/2) ].

If Pr(b)>0 then Pr(b)≥2^(-E(d)). For d=0 the measurement is trivial. This assertion is about one set of simultaneous commuting checks on the initial product, not a bound for arbitrary sequences of measurements and feedforward.

For each physical site i, record the local pairwise anticommutation bits of the d generator factors in a vector ω_i∈F₂^(d choose 2). The ω_i sum to zero by global commutation. Partition the sites into sets of size at most L(d) on each of which the ω_i sum to zero: repeatedly remove a nonempty minimal zero-sum subset. If there are more than (d choose 2) remaining vectors, such a subset lies in a linear dependence of length at most L(d); otherwise the whole remainder has zero sum. Singleton zeros cause no exception. Thus the restriction of the generator list to each block consists of commuting Hermitian Paulis, even if restrictions to single sites do not commute.

Allocate each original overall sign to any one of the blocks, multiplying it into that local generator. The global outcome is the binary sum of the independent local outcomes. One proof is that jointly projecting the commuting local generators on every block refines the global simultaneous projectors, with each global eigenvalue the product of its local eigenvalues. The initial state is a product across blocks, so those finer outcomes are independent. No imaginary one-site quasiprobabilities are used.

A block of l≤L(d) sites has, at any outcome c, the true probability

    q(c) = 2^-d sum_(u ∈ F₂^d) (-1)^(c·u) <∏_j (g_j restricted to block)^u_j>.

Every signed product inside the sum is Hermitian and has expectation zero or a signed power 2^(-w/2); its algebraic conjugate has the same absolute value. Therefore q belongs to 2^(-d-ceil(l/2)) Z[√2] and its conjugate has modulus at most one. The field norm of nonzero q has modulus at least 2^(-2d-2ceil(l/2)), giving the same lower bound for the positive q. Apply the independent sum result to the block distributions with p=2^(-2d-2ceil(L(d)/2)); this proves the stated bound uniformly even when the list of blocks is arbitrarily long.

## Improved kernel bound and synthesis consequence

In the structural theorem of [FactorSmallMagicKernel.md](FactorSmallMagicKernel.md), keep the same notation e,H,H0,J and hypothesis of an exact full logical product magic output. Replace the core stopping threshold by the fixed number

    D_e = 4 [ E(e+1) + e + 4 ].

After any local H0 projection in the core, the expectation α of a Pauli P on J satisfies either |α|=1 or

    1−|α| ≥ δ_e := 2^(-E(e+1)).

If P anticommutes with a check then α=0. Otherwise measure P jointly with the at most e independent H0 checks on the *initial product restricted to J*. If |α|<1 both P outcomes have positive probability in the selected H0 syndrome. A smaller joint outcome has probability at least 2^(-E(e+1)) by the theorem (E is nondecreasing); dividing by the selected H0 probability cannot lower it, and 1−|α| is twice that smaller conditional probability. This establishes a uniform local margin independent of |J|. Identity or redundant generators are allowed; when one outcome is absent the exact eigenstate case is already distinguished.

Greedily add checks with nonzero outside weight at most D_e. At most e steps remain possible, hence |J|≤e D_e=O(e^4). Every remaining exterior distance exceeds D_e. In a maximizing logical Pauli coset, after the local projection at most one term can have outside weight at most D_e/2; the sum of all other terms has modulus at most 2^e 2^(-D_e/4)=δ_e/16. The same argument as in the preceding kernel theorem now shows that a maximizing representative is either confined to J, or has its J factor an exact stabilizer and its exterior factor a single Y or Z. The dimension count, centralizer equality H_C=H0, at most e Pauli quarter turns, and pure-marginal local decoding then hold without change. Thus the resulting decoder has a local core of at most e D_e sites rather than O((e+1)5^e).

In the explicit expander unitary family, across the balanced cut of any subcubic tree with O(log n)-size leaves the canonical log Schmidt rank λ is Ω(n). For **every** equivalent fixed-register exact Pauli-word representation with m=2n+e rotations, the combined input-and-relation check has log Schmidt rank at least λ−2eD_e−2e there, and a rank-D approximation across that cut has relative squared Frobenius error at least 1−D 2^(2eD_e+2e−λ). As before, use the actual joint projector, not a characterization of every determinant or terminal expectation of the circuit. Since eD_e=O(e^4), e=o(n^(1/4)) leaves the width Ω(n) and rules out polynomial-bond approximations of the complete check in this norm. The underlying physical right selection 2^-n, relation selection 2^-e, and the normalized Pauli readout gap are unchanged.

The syndrome bound is reusable for this type of exact stabilizer gap, but depends on the finite algebraic Bloch magnitudes and commutation. It is not claimed sharp in d. The compiler obstruction continues to exclude only this particular representation and cost norm, not alternative full-register encodings, large redundancy, ancillary or approximate synthesis, or algorithms that evaluate only the queried readout without approximating the full check.

Exact finite replay: normal `python3 verify_factor_magic_syndrome_floor.py` compares 240 nonuniform independent convolutions to the sharper p^r bound, and 141 signed quantum distributions to direct Fourier sums and a separate exact block convolution over Q(√2), through 100 sites. Local commuting blocks of size ten occur, so the test is not restricted to matching identical pairs. This does not claim to saturate the uniform floor.
