# Exact Schur-character sampling for near-flat Pauli readout

The [support-orbit algorithm](FactorSupportOrbitReadout.md) reduces a one-logical standard-magic readout to exact unbiased readout on a smaller register whenever a supplied collection of support classes accounts for enough of the syndrome chi-squared defect. Its search on the active union A was bounded by 2^O(ρ²), where ρ is the codimension of the active pure-X space. We replace that search by **2^O(ρ) deterministic bit time**, preserving the same promise without an inverse-polynomial slack assumption. In particular with the support collection explicitly given, ρ=O(log n) now gives a polynomial-time exact algorithm, even if the physical active set has linear size.

The method constructs a small linear sample space of axes that preserves the matching probability of **each** Pauli support class, separately for any fixed choice of all outside axes. It does not approximate individual coherent amplitudes by sampling. Coherent evaluation is carried out exactly only after a passing pattern is found.

## 1. Which characters does a support class actually use?

Let L be the unsigned isotropic check space on n sites. For an active set A, let U_A be the pure-X words of L supported entirely in A, identified with masks on A. Write V=U_A^⊥ and ρ=dim V. Encode each axis by a bit, with a Y site giving x=z and a Z site giving x=0. For a nonempty global z-support B, let f_B(τ_A,τ_I) be the indicator that the axes are compatible with a check word whose z-label is 1_B, where I is the complement of A. At fixed axes there is at most one matching word of this support, because z and the selected axes determine x.

Fix τ_I and put S=A∩B. If no word with z=1_B matches the axes on I and has x supported in B, then f_B is identically zero as a function of τ_A. Otherwise the matching patterns restricted to S form one affine coset of U_S, the pure-X words supported on S. Outside S within A the axes are unrestricted. Indeed the difference of two compatible lifts that have the same z and match τ_I is a pure-X word supported only on S; conversely all such pure-X additions preserve the outside match and provide every pattern in that affine coset.

The Fourier characters of this affine cylinder on A are the members of U_S^⊥ on S extended by zero outside S (or only the zero character if the event is constant). Orthogonality gives

    U_S^⊥ on S = proj_S(V).

To see this, a mask on S annihilates proj_S(V) precisely when its zero extension belongs to V^⊥=U_A, so it belongs to U_S; take orthogonal complements. Thus each required character on A has the form 1_S ⊙ v, for v∈V and with ⊙ the coordinatewise binary product. Moreover 1_S∈V whenever the global support is viable: it is the projection of the z-label of a check, orthogonal to U_A by isotropy.

The entire set of possibly nonzero characters required for **single** support-class events is consequently contained in

    P = {v⊙w ≠ 0 : v,w ∈ V}.

Its cardinality is less than 2^(2ρ), even though its linear span can have dimension ρ(ρ+1)/2. This is stronger than only controlling the rank of an individual affine condition: the needed characters are products, not arbitrary linear combinations in the quadratic-sized span.

## 2. From a sparse character list to an exact deterministic sampler

Enumerate V using its basis and list the distinct members of P. Construct vectors a_1,a_2,... on A as follows. At each step take the products still orthogonal to all previously chosen vectors. A uniform new binary vector has dot product one with exactly half probability for each such nonzero product. Deterministically obtain a vector eliminating at least half of them by fixing its coordinates using conditional expectation. For each product there is either a remaining free bit in its support, giving conditional hit probability 1/2, or its dot product is known. Compute the sum of these probabilities for each of the next two bit choices and retain a maximizing one. The count can be computed with integer scores after multiplying by two.

After at most 2ρ steps no product remains orthogonal to all chosen vectors. Let K be their binary linear span, and enumerate all its elements. If P is empty take K={0}. For every p∈P the character (−1)^(p·s) averages to zero when s is uniform on K, because it is nontrivial on K. Therefore every f_B has exactly the same mean when the active axes are uniform on K as when they are uniform on the entire A cube, for **each** τ_I. This follows either by Fourier inversion or by the induced surjectivity on the equations of each affine cylinder. The construction is uniform, deterministic 2^O(ρ)·poly(n) bit time; the list has at most 2^(2ρ) axes. No numerical accuracy or probability oracle is needed. For comparison, [Naor and Naor](https://epubs.siam.org/doi/abs/10.1137/0222053) give small bias simultaneously for all parity tests. Here exact zero bias is needed only on an explicitly enumerable product list, not on every nonzero parity in its span.

More generally for any fixed positive integer j one can preserve the joint indicators of up to j specified support classes simultaneously, for all outside axes. Enumerate the nonzero sums of at most j products, in number below 2^(2jρ) for ρ>0 by including zero as a product and using j slots. A product of j indicators has Fourier support only on those sums and zero, so the same greedy construction with at most 2jρ rows works. Consequently it also reproduces the first j moments of any weighted sum of support indicators exactly. The single-support sampler is all that the readout algorithm needs.

The distinction from enumerating the axis-swap quotient is real. For example let V be the code of evaluating linear forms on the columns e_i and e_i+e_j of F₂^ρ for i<j. The coordinatewise products of its basis span a space of dimension ρ(ρ+1)/2: cross products give the coordinates indexed by e_i+e_j, and the squares independently project onto the coordinates indexed by e_i. Enumerating all quotient representatives in that case has the quadratic exponent, while the product sampler still has a list of dimension at most 2ρ. This demonstrates the parameter difference, not a lower bound on every possible selector.

## 3. Preserve the support-mass promise and the true selected gap

For independent standard odd-π/8 inputs, let ν be the joint chi-squared defect and take a specified, distinct collection of viable supports of total mass m<1. Let A be their union. Each mass is computable from its rank as in [the support-orbit theorem](FactorSupportOrbitReadout.md); actual viability and signed tableaux are verifiable by linear algebra. Let K be the sampler above for this A.

Since each constituent of the defect is the mean of a support indicator, over K and uniformly random outside axes the mean selected-class count is exactly m and the mean unlisted count is exactly ν−m. Whether any selected class matches depends on the active axes alone; this event has probability at most m over K by the union bound. At every candidate where none matches, the conditional expected total count is only the unlisted contribution. If

    ν − m < (1−m)/16,

the average conditional count over those remaining candidates is less than 1/16. Some candidate attains less than the threshold. No nonzero word can then remain in the puncturing kernel, since it would match for every outside choice. For n−1 original checks the punctured deficit is at most one, so [the exact defect gap](FactorUniformityGapDeficit.md) forces the residual to be exactly unbiased. This is the same argument as before, now applied to an exactly calibrated list rather than the full axis cube or its large quotient.

Test every candidate by Gaussian restriction and the exact residual uniformity test. A passing candidate supplies exactly the all-good restriction needed by the [coherent support readout](FactorSupportOrbitReadout.md): assemble at most 2^ρ active terms, reducing each to one or two exact unbiased logical amplitudes on the complement, and contract the signed stabilizer overlaps. Thus the actual selected Born denominator and arbitrary Pauli readout are obtained exactly in 2^O(ρ)·poly(n) bit time on the promise. Neither the numerical value of ν nor a lower bound on the strict inequality's slack is needed for the algorithm; the passing condition is tested directly. The algorithm can also succeed beyond the sufficient promise.

For a fixed cutoff r the support list can still be found by the earlier small-X search. For growing r the present proof does not make that search polynomial, and the O(log n)-rank conclusion is for a supplied support collection. Furthermore a general ordinary BQP circuit is not shown to compile into this support promise. This is a stronger exact readout algorithm in a specified model, not a proof of P=BQP.

Exact replay: `python3 verify_factor_schur_axis_sampler.py` verifies individual and paired support probabilities for fixed outside choices, constructs the sampler by the integer conditional-expectation algorithm, and checks the full quadratic-span example and the reproduced passing-restriction criterion.
