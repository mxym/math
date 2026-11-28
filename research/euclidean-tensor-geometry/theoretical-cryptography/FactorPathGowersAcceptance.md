# Exact Clifford+T acceptance from high Gowers norm on the paired path phase

This extends the [deterministic cubic null-slice search](./FactorCubicNullSliceSearch.md) from two diagonally phased layers to an exact acceptance criterion for an arbitrary-depth binary Clifford+T circuit. It uses the **nonclassical** cubic of the complete two-path phase after identifying outputs. The resulting parameter is about a stated path representation of the circuit, not an invariant of its implemented unitary.

## 1. Statement

Let a finite binary Clifford+T circuit start from a computational-basis word, and let the accepted outputs satisfy a supplied system of binary affine equations (one bit equal to 1 is the usual BQP final measurement). Use the path convention of Section 2. For a nonempty affine space of eligible equal-output path pairs, let Φ be the difference of the two phases expressed in affine coordinates on that space, valued in Z/8. Write
```
g(x) = exp(2πi Φ(x)/8),  γ = ||g||_(U³).
```

There is a uniform deterministic algorithm which returns the **exact** acceptance probability in time γ^(−40) poly(L), where L is the size of the supplied circuit, input word, and affine predicate. It does not have to be given γ, an approximator for γ, or a slice certificate. Equivalently a promised common null direction space of codimension at most k for the third derivative tensor gives time 2^O(k) poly(L). If the affine pair space is empty, the algorithm returns zero directly.

In particular arbitrary-depth uniform families over this universal gate set are in deterministic polynomial time for this measurement task whenever γ is inverse polynomial for their specified accepting event. This statement is not a proof that all such circuits have large γ, nor an equality or separation of P and BQP. A small γ does not constitute a computational hardness result.

## 2. The exact paired path phase

Use the gates H, S, T, X, CNOT (inverses may also be included), and optionally diagonal Z, CZ, CCZ. At each H introduce a fresh path bit for its outgoing wire. All other computational wire values are affine functions of the path bits; starting bits are fixed constants. Write the final output as an affine map L_out(x) on x∈F₂^h, where h is the total number of H gates. For an H on old bit a with new bit b, the phase exponent in Z/8 is 4ab and the common scalar is 2^(−1/2). For S and T on a bit a, the exponents are 2a and a respectively. The optional diagonal gates contribute 4 times their usual Boolean monomials. Summing these phases gives F(x), with normalized amplitude at output z exactly
```
2^(−h/2) Σ_[x:L_out(x)=z] ζ^F(x),   ζ=exp(2πi/8).
```
This is the ordinary sum-over-paths construction. Taking the exact square and summing over admitted z gives
```
Pr[accept] = 2^(−h) Σ_[(x,y)∈A] ζ^(F(x)−F(y)),
A = { (x,y) : L_out(x)=L_out(y),  L_out(x) satisfies the predicate }.
```
Distinct output labels are orthogonal: no pairs of paths with unequal labels are included. A is found by binary elimination, without enumerating outcomes or making its path pairs into a positive distribution. Write A=a+E F₂^d with E injective. The coordinate phase Φ on F₂^d is obtained by composing F(x)−F(y) with that affine parametrization. We can compute it directly: the integer lift of a parity on s bits has degree-r coefficients (−2)^(r−1) for r≥1, and a translated parity is either that lift or one minus it.

The resulting Φ lies in the weighted degree-three class
```
Φ(x)= c + Σ_i a_i x_i + 2 Σ_(i<j) b_ij x_i x_j
                  + 4 Σ_(i<j<l) d_ijl x_i x_j x_l   (mod 8).
```
Indeed lifting and substituting into the gate-phase formula gives exactly this class. An H or CZ term is multiplied by 4, so its Boolean quadratic can be evaluated before lifting; a CCZ term multiplied by 4 similarly stays cubic. X and CNOT contribute no phases, and the expansion of each S/T exponent has the displayed divisibility. The same reasoning applies after affine parametrization of A. The polynomial-size coefficient representation can alternatively be recovered from evaluations at coordinate subsets of size at most three by finite differences.

## 3. The derivative tensor, including repeated directions

For an additive increment a put Δ_a Φ(x)=Φ(x+a)−Φ(x) in Z/8. To see that the fourth difference vanishes, note that for a monomial of positive degree r with coefficient divisible by 2^v, a translation difference either lowers its ordinary degree or keeps degree r with coefficient divisible by 2^(v+1). Thus the degree measure r+2−v drops by at least one; constants are killed by the next difference, and coefficients divisible by 8 vanish. The displayed class has this measure at most three. Consequently the third difference is independent of the basepoint. The identity
```
Δ_(a+b)=Δ_a+Δ_b+Δ_aΔ_b
```
and vanishing of fourth differences show that the third difference is additive in each argument. In each argument the domain has exponent two, so its range is {0,4}. Dividing by 4 in this subgroup gives the explicit symmetric trilinear form
```
T(a,b,c) = (Δ_a Δ_b Δ_c Φ(0))/4  in F₂.
```
This is not in general an alternating tensor. In particular an odd T-phase coefficient in a single coordinate is detected by a repeated direction. Arbitrary affine substitutions preserve the stated weighted class: fourth differences still vanish, so distinct support of size ≥4 has zero coefficient, repeated directions Δ_i³Δ_j=4Δ_iΔ_j force even quadratic coefficients, and Δ_i²Δ_jΔ_l=−2Δ_iΔ_jΔ_l force cubic coefficients divisible by 4.

On any affine translate of a subspace U the cubic tensor is the restriction of T to U³. If that restriction vanishes, then the phase is Clifford on every such coset, up to a constant exponent. In coordinates within a coset, use Δ_i²=−2Δ_i and Δ_i³=4Δ_i. Distinct triples detect the coefficients 4d_ijl, a repeated pair and another index detect the coefficients 2b_ij modulo 4 (their negative double), and a triply repeated direction detects the parity of a_i (its quadruple). Thus zero tensor is exactly the phase form c+2q, where
```
q(z)=Σ_i u_i z_i + 2 Σ_(i<j) v_ij z_i z_j (mod 4).
```
The converse follows by the same coefficient test and trilinearity.

The eighth power of the U³ norm is the cube average of the phase and its alternating conjugates. The third difference here has phase (−1)^T, is independent of the basepoint, and is unchanged by negating the difference. Averaging over the last direction gives
```
γ^8 = E_(a,b,c) (−1)^T(a,b,c)
    = Pr_(a,b) [ T(a,b,·)=0 ]
    = μ.
```
In particular μ>0 (a=0 always contributes). This is exactly the density parameter of the null-slice search, not the magnitude of the desired acceptance probability.

## 4. Uniform algorithm, exact arithmetic and running time

If T is zero, one Clifford-phase sum suffices. Otherwise try the deterministic slice search for k=1,2,…, until an explicit null U is returned. At the latest this is guaranteed for
```
k = ceil((log₂ μ^(−1))/3).
```
Use the known basis of U to enumerate all cosets, substitute their affine parametrizations into Φ, and sum their Clifford phases. The number of cosets is at most 2^(15k+5). The cost of the search is 2^(6k) poly(L), and the subsequent sum costs 2^(15k+5) poly(L); these costs add rather than multiply. The resulting bound is μ^(−5) poly(L)=γ^(−40) poly(L). If a codimension-k null space is promised, Section 3 of the search theorem gives μ≥2^(−3k), yielding the alternate parameter bound.

For exact evaluation of a Clifford-phase coset, factor out its constant root and write the remaining exponent as i^q. To eliminate a variable z_i, separate out its contribution u_i z_i+2 z_i ℓ(z'), with binary linear ℓ. If u_i is odd,
```
Σ_(z_i=0,1) i^(u_i z_i+2 z_i ℓ)
   = (1+i^u_i) i^(−u_i ℓ),
```
which leaves a mod-four Clifford polynomial after substituting the lifted parity. If u_i is even, the same sum is 2 on ℓ=u_i/2 mod 2 and zero elsewhere; impose that affine equation, or evaluate it if constant, and eliminate a pivot when needed. Repeating eliminates the dimensions one at a time, using exact Gaussian arithmetic. All coset answers lie in Z[ζ], with basis 1,ζ,ζ²,ζ³ and ζ⁴=−1. Coefficient lengths are linear in the number of path variables: the full sum is a sum of at most 2^(2h) unit roots, and the elimination uses at most d Gaussian factors, each of bounded integer size. Normalize by the known 2^h. Thus exact comparison with rational decision thresholds has polynomial overhead (for the real part one may use signed integer comparisons of a+b√2).

If the criterion is instead imposed before restricting the common output by any event, the same null-space certificate works for every affine output predicate: intersect its direction space with the selected U. This does not increase codimension within the smaller space, and restriction of T is still zero. These exact probabilities can also be used for ordinary randomized sampling. For each output prefix, compute the probabilities of its two children and use their ratio; compare that exact algebraic conditional probability with successive fair binary digits of a uniform number. After j digits ambiguity has probability at most 2^(−j), including at endpoints with the natural half-open interval rule. This gives expected polynomial overhead and no estimate of small conditional probabilities is needed. The deterministic claim here is for exact probabilities and threshold comparisons, not for generation of nontrivial random outcomes.

## 5. Positive regime and representation boundary

The parameter need not track T-count. For m≥1 and n=2m+1 let the wires be a control c and z∈F₂^(2m), with
```
q(z)=Σ_(j=1)^m z_(2j−1) z_(2j),   D|c,z⟩=(−1)^(c q(z))|c,z⟩.
```
Prepare C=H^(⊗n) D H^(⊗n) on the all-zero input. In the paired paths, fix the two copies of c just before D. The remaining phase is Clifford on every such pair slice, regardless of the affine output predicate. This gives common codimension at most two, even before any predicate. It also holds after compiling each CCZ into its seven parity phases via CNOT and T, since the inclusion-exclusion identity
```
4abc = a+b+c−(a⊕b)−(a⊕c)−(b⊕c)+(a⊕b⊕c)
```
introduces no additional H path bits.

Nevertheless the prepared state has no nonidentity projective Pauli stabilizer. Before the last H layer it is an equal-support phase state for f(c,z)=c q(z). A computational translation can be part of a Pauli stabilizer only if its derivative of f is affine. A translation with nonzero c-component gives the non-affine q on c=0 up to an affine correction. A nonzero z-translation with zero c-component gives a nonzero bilinear term with c, by nondegeneracy of the polarization of q. A Pauli with zero translation is scalar on its full support only if its Z-label is zero. Conjugation by the final Clifford preserves the dimension of this stabilizer group. Starting from a pure stabilizer state on n wires, each T retains at least the codimension-one subgroup of current projective stabilizers that commutes with its Z, and Clifford gates preserve the stabilizer dimension. Hence any unitary Clifford+T preparation of this state needs at least n T gates. The same proof allows clean stabilizer ancillas returned in a stabilizer state (subtract their dimensions at both endpoints). This is a separation from T-count, not a gate-count lower bound for this probability algorithm.

Conversely the raw representation can be bad even for an identity. Let D have phase (−1)^f with f the sum of m disjoint CCZ monomials on 3m wires. The displayed circuit H D H H D H, with each H now the full layer, is identity. For input zero and the output-zero event, in its raw paired path space set every intermediate variable to zero except the first H's outgoing bits in one of the paths. The phase restricts to 4f there. On each three-variable block the tensor of f has contraction rank 0 at the zero vector, and 2 at each nonzero vector. Its density is (1/8)+(7/8)(1/4)=11/32; disjoint blocks multiply their densities. Section 3 of the search theorem then implies null codimension at least m log₂(32/11)/3 on that affine subspace and thus on the whole raw pair space (intersect a putative null direction space with the subspace). Cancelling the adjacent H layers and D layers instead makes the circuit trivially simulable. No invariant under arbitrary rewrites, or tractability regardless of the chosen representation, follows from the parameter.

## Prior work and replay

[Amy, arXiv:1805.06908](https://arxiv.org/abs/1805.06908) develops the sum-over-paths representation for universal circuits. The coefficient rules and additive degree are instances of [Tao and Ziegler, Lemma 1.7](https://arxiv.org/abs/1101.1469); weighted signature tensors also appear in the [Heyfron–Campbell T-count compiler](https://arxiv.org/abs/1712.01557). [Quadratic Sums-of-Powers, arXiv:2605.29944, §6](https://arxiv.org/html/2605.29944v1#S6) gives an exact amplitude algorithm using graph rank-width of another path representation, and [arXiv:2610.00547](https://arxiv.org/abs/2610.00547) treats closure of affine-quadratic factors for exact simulation. These representation and quadratic-elimination facts are not claimed as new. The bound here couples a deterministic common-slice search with the U³ norm of the **matched-output probability phase**, with no graph-width or supplied certificate assumption. The theorem does not compare its worst-case costs to other simulators.

Run `python3 verify_factor_path_gowers_acceptance.py` in normal mode for exact finite checks of the two-path formula, repeated-index cubic coefficient test, shifted Clifford-phase elimination, and the two parameter examples. The uniform bit-time result follows from the proof rather than finite enumeration.
