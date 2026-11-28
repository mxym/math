# Deterministic additive product marginals of biased controlled-Z networks

Consider an explicitly given diagonal quadratic-sign circuit
```
D_q |x⟩ = (−1)^{q(x)} |x⟩,     q a degree-at-most-two polynomial over F₂.
```
The input is a product of blocks of at most b qubits each. An individual block can be mixed or internally entangled. Every nonzero diagonal probability in each block is at least δ>0. The block supports are supplied; they need not be affine or full. The output event is a tensor product, over the same blocks, of rank-one projections and identities. For fixed b and δ, there is a **deterministic** algorithm estimating the probability of any one such event to additive ε in time polynomial in the explicit description and 1/ε. In particular the result allows a dense graph of CZ gates, arbitrary output product directions, and any tested subset of blocks; no width or decomposition is promised. It does not give a sampler, a relative estimate for exponentially small events, or an algorithm for general Clifford circuits.

The proof uses a dichotomy. A high necessary cut rank certifies that the requested event already has small probability. If all tested ranks are low, a deterministic contraction with short binary signatures evaluates it. The method does not optimize a width or use it as a hypothesis.

## 1. A rank-to-purity bound with support gaps and arbitrary phases

Within block i choose an anchor a_i of maximum diagonal probability (or use any support anchor in the implementation; the cut rank is basis independent, and the proof can choose its own maximizer). Choose a basis of its support's affine span consisting of differences d_(i,j)=x_(i,j)−a_i to support points. The support can be expressed in these binary coordinates u_i of dimension at most b, even if it does not fill the resulting cube. The anchors have probability at least 2^(−b). Substitute x_i=a_i+Σ_j u_(i,j)d_(i,j) in q; it remains quadratic over F₂. We work in these reduced block coordinates. If a tested vector has some amplitude outside the affine support, restrict it to the support's affine span, giving a vector of norm at most one. This blockwise compression preserves the exact event probability.

Take any cut of whole blocks into L and R, and let A be the cross matrix over F₂, so
```
q(u,v)=q_L(u)+q_R(v)+uᵀ A v.
```
For any such input, let P_L,P_R be its two computational-basis distributions, and R_L its input density on the left. The output marginal ρ_L has matrix entries
```
ρ_L(x,x′)=(−1)^{q_L(x)+q_L(x′)} R_L(x,x′)
           E_{y~P_R} (−1)^{(x⊕x′)ᵀ A y}.
```
Since |R_L(x,x′)|²≤P_L(x)P_L(x′) by positivity, summing squared entries proves
```
Tr(ρ_L²) ≤ E (−1)^{ ξᵀ A η },
ξ = U⊕U′,  η = V⊕V′,
```
where U,U′ and V,V′ are independent draws from the input diagonal distributions on the respective sides. The expectation is nonnegative because averaging a difference against a character gives a Fourier coefficient squared; the inequality is equality on pure input. The difference variables are independent **between** blocks; no within-block independence is assumed. This is also why no decomposition of a higher-dimensional mixed block into pure states with the same diagonal is needed.

Let r=rank A. In an ordinary rank-r pivot system choose one independent column from each of its occupied blocks, leaving at least r/b independent columns. Choose independent rows for the restricted matrix; keep one per occupied row block, leaving rank at least r/b². Select independent columns again. The resulting square minor of dimension s≥r/b² is invertible, and uses at most one coordinate per block on each side.

Fix η. For a selected coordinate j in a left block i, the corresponding coordinate of Aη is the value of that linear form on the actual support difference d_(i,j). If this value is 1, the form takes both signs on the support, each with probability at least δ, so the conditional expectation over that left difference block is at most R₀=(1−2δ)². Indeed this expectation is the squared real Fourier coefficient of the original block distribution, and is nonnegative. Dropping other factors at most one, the expectation over ξ is bounded by R₀ to the power of the Hamming weight of the selected row vector of Aη.

In each selected right block independently, the difference law puts mass at least 2δ·2^(−b) on the chosen direction (the difference between the anchor and a support point with probability at least δ), and at least that much on 0 (use the squares of these two probabilities). We may therefore express this difference law as a mixture of the uniform law on {0,d_(i,j)} of weight τ=4δ·2^(−b) and an arbitrary residual law. When a pivot exists we have δ≤1/2, and τ≤1. Condition on the resulting active subset S of pivot blocks and on all other right differences. The selected rows of Aη then form a uniform affine distribution whose direction matrix has rank |S|, because the square pivot minor was invertible. Projecting onto an independent set of |S| rows produces independent uniform bits. Since every omitted factor is at most one, the conditional expected bound is at most ((1+R₀)/2)^|S|. Averaging independent activations proves
```
Tr(ρ_L²) ≤ (1−τ(1−R₀)/2)^s
          ≤ exp(− (4δ²/(2^b b²)) r ).
```
Here 1−δ≥1/2. This includes r=0 with bound 1; if every block is a computational basis state the circuit is trivial. An output test imposing a rank-one projection on the entire left side and any effect 0≤E_R≤I on the right has probability at most the largest eigenvalue of ρ_L, hence at most sqrt(Tr(ρ_L²)). If the input is mixed, this last conclusion is unchanged.

**Sharp purity version for single qubits.** If b=1, the mass of a nonzero pivot difference is exactly 2p(1−p)≥2δ(1−δ), while the mass of zero is at least 1/2. Use τ=4δ(1−δ) and s=r in the preceding proof:
```
Tr(ρ_L²) ≤ (1−8δ²(1−δ)²)^r.
```
Equality is possible for r disjoint CZ pairs across the cut, with all 2r input bit probabilities equal to δ. Thus the quadratic small-δ rate in a rank-only purity test cannot be replaced by a linear small-δ rate. The estimate is not the claim that its subsequent largest-Schmidt bound is always tight.

## 2. Applying the screen to a partial product event

Write M for the tested blocks and U for the untested ones. There are two ways the probability is already small:

1. If the cut matrix A_(M,U) has high rank, use the preceding purity bound on the full output. The probability of the one product test on M (with identity on U) is at most the largest eigenvalue of that reduced density, bounded by the square root of its purity.
2. In any chosen order of the tested blocks, if a prefix cut in the **induced tested system** has high rank, use the bound on the state of M conditional on the ignored computational coordinates of U. After fixing those coordinates, the state on M is the same block product input evolved by the same internal quadratic signs, modified only by unary signs on its binary coordinates. The probability bound is uniform in the fixed coordinates, so averaging gives the same bound for the original event.

For ε=2^(−k) and fixed b,δ≤1/2 it suffices to test ranks against
```
R_* = ceil( (2^b b²/(2δ²)) (k+1) ).
```
If any of these ranks is at least R_*, return zero. Either argument gives error at most ε. One does not query exponentially many bipartitions: the first cut and a single predetermined tested-block ordering suffice. This is not postselection on a rare event; the conditioning is just an analysis of the ignored computational coordinates and averages back to the unconditional probability.

## 3. Exact low-rank pass

If all examined ranks are below R_*, compute the induced unary phase pattern u=A_(M,U) y from the untested coordinates y. Its support lies in an explicitly known binary span of dimension less than R_*. Convolve its distribution by processing one untested block at a time: on local label y_i, XOR the contribution A_(M,i)y_i with its computational probability. Each block has at most 2^b labels and the table has at most 2^R_* entries.

For each resulting u run a tested-block contraction. After processing a prefix P in the ket and bra with assignments x_P and z_P, store both signatures
```
s = A_(M∖P,P) x_P,     s′ = A_(M∖P,P) z_P.
```
There are at most 2^(2R_*) signature pairs by the rank bound on the corresponding prefix. For each pair of possible next local labels x,z, the local weight is the input density entry R_i(x,z) times the conjugate tested amplitude at x and the tested amplitude at z. Multiply by its specified unary and internal phases on x,z, and by the sign from pairing each of these labels with its current signature on this block. Remove the consumed coordinates of both signatures and XOR each next label's contribution to the suffix. Summing these transfers gives the exact probability conditional on u. If the input is pure, one can instead contract just the ket signature, square its amplitude, and obtain the same result. Average over the phase-pattern law. This tests arbitrary axes on the chosen blocks, not just computational marginals or those with fixed phases.

The number of operations is polynomial in the explicit input size times (2^{O(R_*)}). Rational complex local coefficients and rational block descriptions give literal bit bounds: a common denominator can be chosen as the product of the bounded-size local denominators, and numerators require only polynomially many bits even after summing exponentially many implicit assignments. To handle polynomial-time computable local density entries, approximate on the declared support, enforce Hermitian symmetry, add a sufficiently small positive rational multiple of the identity on that support to dominate numerical negative eigenvalues (by the matrix norm error), and renormalize its trace. This yields exactly physical, rational local inputs within the requested trace norm. Approximate tested vectors by exactly unit rational vectors on a bounded stereographic chart, or approximate their already restricted subnormalized vectors by computing the full vector before restriction. Reserve a fixed part of the error budget for the total trace-norm error of the input and the operator-norm change of the product test; telescope these changes with local precision O(ε/N) for N blocks. Run the algorithm at smaller accuracy and with support bound δ/2 to allow for rounding. No question of deciding whether an unspecified real entry vanishes is needed; the support or an equivalent exact encoding is part of the input.

## 4. Fixed-prime extension

The same conclusion holds over any fixed prime field F_p, with a p-dimensional carrier at each wire, diagonal phase ω^(q(x)) for ω=exp(2πi/p), and each supplied block of at most b carriers. Rank computations and signature sums use F_p. The maximum anchor mass is now p^(−b). For a nonzero value on a selected support difference, the squared modulus of the Fourier coefficient of a block is at most
```
R_p = 1−2δ(1−δ)(1−cos(2π/p)).
```
In fact the linear form has two distinct phase classes, with one class of mass in [δ,1−δ]. The cross terms between that class and all others give the stated definite drop by the minimum nonzero angle. The difference law has mass at least δ p^(−b) at the chosen direction and at zero. Use mixture weight τ_p=2δ p^(−b) on a uniform pair {0,d} (not on a full line).

For an active set of size h, a rank-h minor maps its independent uniform binary choices to h selected row values over F_p. Those row values need not be uniform. Any ℓ of these h rows are independent over the field; imposing zero on those rows can constrain ℓ independent pivot bits, so has probability at most 2^(−ℓ) (each prescribed field solution might not even be binary). Expanding the product of R_p+(1−R_p)·1_(row=0) over the h rows therefore bounds its conditional expectation by ((1+R_p)/2)^h just as before. The resulting purity bound is ((1−τ_p(1−R_p)/2)^s) with s≥r/b², so the threshold is O_(p,b)(δ^(−2)log(1/ε)). The finite field arithmetic and fixed cyclotomic phase factor do not change polynomial bit time. For example use the rational lower bound 1−cos(2π/p)≥8/p² (sin(π/p)≥2/p), avoiding any exact comparison with a transcendental threshold. This extension only uses the prime field; it does not assume that any nonzero linear form over a nonprime extension is detected by a chosen additive character.

## 5. Related methods and limits

[Van den Nest–Dür–Vidal–Briegel](https://arxiv.org/abs/quant-ph/0608060) connect small graph-state rank width to exact tree-network simulation. In the usual flat-input case the Schmidt probabilities across a cut are already uniform on the cut-rank support. The argument here treats arbitrary phases and biased block distributions, even on non-affine supports, and pairs a quantitative **large** rank screen with an exact low-rank pass on a fixed order, without a rank-width promise. The prior [Choi-axis screening theorem](./FactorSymplecticAxisExposureChoi.md) covers arbitrary Clifford gates on sufficiently separated one-site inputs and arbitrary fixed finite one-site alphabets in qubit/qutrit dimension. The present result restricts the gate algebra but permits arbitrary bounded-size mixed blocks and variable input states arbitrarily close to a Weyl eigenstate, as long as the announced computational support probabilities maintain their fixed gap. It does not require any particular Choi tree. It gives deterministic additive specified-event estimation, not the same task as efficient adaptive sampling from a genuinely narrow tensor network. [Ni–Van den Nest](https://arxiv.org/abs/1204.4570) give randomized classical simulation results and hardness boundaries for commuting circuits. [Pashayan–Bartlett–Gross](https://arxiv.org/abs/1712.02806) distinguish additive simulation of requested marginals from sampling; the two should likewise be kept separate here.

No conclusion is asserted for arbitrary Clifford circuits, arbitrary diagonal nonquadratic cross phases, or arbitrarily imbalanced inputs at polynomial cost. For example the theorem's explicit exponent grows with δ^(−2). Indeed for r disjoint CZ pairs, take all 2r inputs with probability δ_r=1/r on |1⟩ and test against the same input product. The probability is (1−2δ_r²)^(2r)→1 although the cut rank is r. This rules out simply dropping the support-gap dependence from a rank-only screen; it is not a hardness result for arbitrarily biased inputs. The quantities estimated here also do not give any unconditional equality or separation of P and BQP.

Normal exact replay from the enclosing research directory:
```
python3 theoretical-cryptography/verify_factor_biased_cz_cut_screen.py
```
The finite checks cover non-affine support, rank computation, exact purity and exact pure and mixed marginal contractions, and independent three-valued checks of the finite-field bound; the proof of the purity inequality does not depend on finite checks.
