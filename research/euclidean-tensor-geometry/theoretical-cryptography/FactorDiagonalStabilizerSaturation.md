# Near-unit stabilizer transitions under bounded-arity algebraic diagonal gates

**Theorem.** Fix a finite alphabet of algebraic complex numbers of modulus one and a constant gate arity b. Given two qubit stabilizer states by signed tableaux or Clifford circuits, and a diagonal circuit D of m gates of arity at most b whose diagonal-entry tables take values in that alphabet, there is a deterministic polynomial-time test whether
```
F = |⟨S₂|D|S₁⟩|²
```
is one. If it is not one, then F ≤ 1−c(2+m)^(−C) for positive effective constants c,C depending only on the alphabet and b. Thus the circuit cannot produce a nonidentical stabilizer transition superpolynomially close to unit fidelity in this model. The gates can overlap arbitrarily and their total number is unrestricted. This also gives the same exact test and gap for comparing two diagonal-phase preparations from stabilizer states up to their global phases, using the product of one inverse diagonal circuit with the other.

The conclusion concerns the neighborhood of **unit** transition probability, not a polynomial-time additive estimator at every probability for these circuits. In particular it is not a claim about general Clifford-plus-phase circuits with alternating nondiagonal layers or about P versus BQP itself.

## 1. Reduce to a phase on a single affine support

Use the binary affine/quadratic normal form of [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125) to find the computational affine supports A₁,A₂ and phases of the two normalized stabilizer states, with unsigned magnitudes 2^(−dim A_j/2). D does not change support. If the supports are disjoint, F=0. If they intersect but differ, their intersection has dimension d with 2d−dim A₁−dim A₂≤−1, so even without phase cancellation F≤1/2. These cases need no arithmetic estimate.

Otherwise put A₁=A₂=A and select affine coordinates y∈F₂^k on A. Up to an irrelevant global phase the amplitude is E_y f(y), where f(y) is a unit complex number: the product of the local diagonal entries indexed by affine binary coordinates, times the relative stabilizer phase. The latter is a fourth-root-of-unity function with exponent a polynomial of degree at most two over Z/4Z in the binary y's. In particular the integer lift of an affine binary parity has degree at most two modulo four; the twice-a-binary-quadratic part is quadratic modulo four as well. The same formulas handle a change between two stabilizer normal-form bases on A. Unit fidelity is precisely constancy of f.

Adjoin i to the fixed phase alphabet, and let Γ be the subgroup of the unit circle it generates. Its torsion subgroup is cyclic of a fixed order q divisible by four, and its torsion-free quotient is free abelian of fixed rank. Fix multiplicative coordinates
```
Γ ≅ (Z/qZ) × Z^r.
```
These are constants of the fixed alphabet, not instance advice. They can be found effectively: in a fixed number field containing the alphabet, first remove relations detected by prime-ideal valuations of the principal fractional ideals, then use the roots of unity and unit group on the valuation-zero combinations (integer normal forms give generators and the relation basis). Alternatively the algorithm can be stated with this one finite exact presentation as part of its fixed alphabet. Each local gate entry and i then contributes a fixed torsion exponent and fixed integral exponents in the free coordinates. The relative stabilizer phase contributes only to torsion.

## 2. Polynomial constancy tests and anti-concentration

For a free coordinate, the corresponding exponent f_j(y) is a sum of m terms, each a table on at most b affine parities. Expand each table as its exact Walsh expansion on those b local bits, then substitute the affine parities. Every resulting Walsh character of y is recorded by its binary index and rational coefficient. There are at most 2^b m entries before coalescing, and uniqueness of the Walsh expansion tests constancy by checking every nonzero character. Coefficients have fixed denominators dividing a power of two and numerators of polynomial bit length.

For torsion write q=2^s r₀ with r₀ odd and s≥2. Over Z/r₀Z use the same sparse Walsh representation, since powers of two are invertible. The full Walsh character matrix on F₂^k is invertible over this ring by its orthogonality identity. The relative stabilizer phase vanishes in this odd component because the exponent of i has order four. This tests constancy modulo r₀ (if r₀=1 there is no check here).

Modulo 2^s, use the unique multilinear **Boolean monomial** representation instead. The integer lift of a parity has coefficients (−2)^(d−1) for its monomials of degree d≥1. An affine complement just changes its sign and constant. A local table can be expanded in its at most b original binary bits by Möbius inversion. After substitution, a product involving t≤b nonconstant parity monomials of total raw degree d is divisible by 2^(d−t). Terms of raw degree above b+s−1 can therefore be skipped. Reducing repeated y variables by y_i²=y_i only lowers degrees. The phase polynomial has degree at most B=b+s−1, also including the relative fourth-root stabilizer phase. Its nonconstant coefficients vanish exactly when the function is constant: Boolean Möbius inversion is valid over Z/2^sZ. The expansion takes polynomial time for fixed b,s, including the lists of all necessary parity subsets. The three tests together decide F=1.

**Mass bound.** If f is not constant, for any value g in its range one has
```
Pr[f(y) ≠ g] ≥ 1/K,       K=max(2^b m+1, 2^B).
```
Choose any nonconstant multiplicative component; disagreement in that component suffices. For a free exponent minus the proposed constant, its Walsh expansion has at most 2^b m+1 supported indices. Its support as a function of y has fraction at least the inverse of this number. Indeed, the translation matrix with entries h(x+y) has rank at most the number of characters in the expansion over the coefficient field. Take a basis among its rows: their supports cover the whole group, since every column has some nonzero entry from a translate of a nonzero h. Each row has the same support size. This proves the bound without a numerical Fourier uncertainty approximation.

For an odd component, some prime-power divisor ℓ^a of r₀ has a nonconstant exponent. After subtracting the proposed torsion value, choose the minimum ℓ-adic valuation of its nonzero Walsh coefficients modulo ℓ^a, divide all by that power, and reduce to F_ℓ. The reduced Walsh polynomial is nonzero by character independence for odd characteristic, with at most as many supported coefficients. Its function support is contained in the original disagreement set. Apply the same translation rank argument over F_ℓ.

For a nonconstant 2^s component, subtract the proposed exponent value, divide by the minimum 2-adic valuation of its nonzero multilinear coefficients, and reduce to F₂. The resulting nonzero Boolean polynomial has degree at most B and support fraction at least 2^(−B): induct on degree, splitting along a variable with nonzero derivative; on each derivative-one input exactly one of the two values on that fiber is nonzero. Again its support is contained in the original disagreement event.

## 3. Separation of distinct phase values

For complex numbers from a fixed algebraic phase alphabet, all the distinct values of f are separated on the circle by at least c₀(2+m)^(−C₀). A quotient of two values is a product of the fixed generators and i with integer exponents bounded by O(m+1); the stabilizer phases can be chosen as representatives in {0,1,2,3}. Choose fixed imaginary logarithms of all generators. Add an integer multiple of (2πi), equivalently an even multiple of the fixed logarithm of −1, to make the sum's imaginary part lie in [−π,π]. This added integer is also O(m+1). If the quotient is not 1, the resulting linear form is nonzero. [Baker–Wüstholz's bound for a nonzero linear form in fixed algebraic logarithms](https://geodesic.mathdoc.fr/item/JRAM_1993__442_153550/) lower bounds its modulus by a fixed inverse power of 2+m. Use (|exp(it)−1|≥2|t|/π) on [−π,π] to obtain the stated chordal separation. Since a global phase has already been factored out, possible global conventions in the Clifford circuits do not enter this bound.

For independent phases Z,Z′ drawn by evaluating f on uniform y, the mass bound gives Pr[Z≠Z′]≥1/K (sum of squared atom masses is at most the largest atom). The identity
```
1−|E Z|² = (1/2) E |Z−Z′|²
```
then gives at least (c₀²/2)(2+m)^(−2C₀)/K, a fixed inverse polynomial. Unequal supports already give a constant gap. The stated robust discrimination follows from the exact classifier; no enumeration of all y or approximate evaluation of the transition probability is used.

## 4. Two limits of the argument

*Even for a fixed odd root, the mass bound can be sharp in order.* Prepare the stabilizer code state (2^{−k/2}sum_y |ell(y):ell≠0angle) listing the values of all nonzero binary linear forms. It is a linear reversible encoding of k free bits with computational-basis ancillas. Apply a one-site phase with a primitive third root on each of the m=2^k−1 output sites. For y≠0 exactly 2^(k−1) forms have value one; for y=0 none do. Comparing to the original state gives exactly two distinct phases, with one occurring at just 1/(m+1). Thus no constant mass gap can hold even with arity one and a fixed algebraic alphabet.

*Polynomial-time computability of an angle alone does not give an inverse-polynomial fidelity gap.* Let a fixed irrational Liouville angle θ have ||m_j θ||_(mod 1)<m_j^(−j) along infinitely many increasing positive integers (e.g. from its factorial decimal construction after relabeling the exponent index). Choose the fixed one-qubit diagonal phase (exp(2πiθ)); applying its gate m_j times between |+⟩ and itself gives (F=cos²(πm_j θ)<1) with 1−F≤π²m_j^(−2j). These are circuits of increasing length over one fixed phase. The arithmetic assumption is a source of the robustness and is not merely a bit-encoding convention. This example does not make any claim about decidability for an individual transcendental alphabet supplied with exact phase relations.

The use of phase polynomials and stabilizer normal forms is classical in diagonal circuit descriptions. The present conclusion combines the exact constant test for mixed torsion and free phase alphabets with a robust unit-fidelity gap, and is separate from deterministic additive estimates for specified product events in the [Clifford input-block theorem](./FactorPauliHellingerScreen.md).

Normal finite replay:
```
python3 theoretical-cryptography/verify_factor_diagonal_stabilizer_saturation.py
```
The checker compares the exact Walsh and dyadic-monomial tests with full small-table enumeration, tests the support bounds, and replays the sharp odd-root family. The uniform angular spacing is the analytic theorem in Section 3; the verifier does not attempt to numerically establish it.
