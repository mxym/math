# Affine-kernel readout corrections beyond an explicit Pauli list

A backward observable in the preceding [physical residual stream](FactorObservableResidualStream.md) need not be encoded as a Pauli sum. The same signed contraction can accept an affine kernel, and even certain cubic affine kernels, with an explicit test and without changing the certified physical error. This is a verifiable sufficient class, not a general BQP simulator. An exact family below is exponential for **coefficient-preserving Pauli truncation**, not for general classical or observable methods.

Quadratic stabilizer and Clifford kernels are established [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). Pauli conjugation by diagonal cubic gates lies in the familiar [Clifford hierarchy](https://arxiv.org/abs/quant-ph/9908010), and exact Pauli support of Cliffords is treated by [Pllaha–Rengaswamy–Tirkkonen–Calderbank](https://arxiv.org/abs/2006.14040). Here these known forms are used to certify a particular backwards readout and its physical residual correction. We do not claim the standard Clifford support facts as new.

## 1. Affine support can safely carry cubic phase

Write the real backward operator O as

    O(y,x) = λ 1_((x,y) in A) (-1)^q(x,y)

where A is an affine binary subspace on 2n coordinates and q has Boolean degree at most three, represented in free coordinates on A. Start with Z_t: use y=x, q=x_t and λ=1. Store λ as an exact dyadic across complete real-gate conjugations. For any real diagonal phase D_f, conjugation preserves A and replaces q by q+f(x)+f(y), restricted to A. For a real Clifford O this gives an exact criterion that the conjugate is still Clifford: precisely when the restricted additional phase has degree at most two. In one direction its unitary Choi vector is a stabilizer packet. Conversely, a real stabilizer Choi vector has quadratic phase on its affine support, by uniqueness of the Boolean algebraic normal form. The fact that a unitary stabilizer Choi vector represents a Clifford follows also by projecting its stabilizer to input Paulis. The projection has trivial label kernel because output is maximally mixed, hence each input Pauli pairs with exactly one output Pauli; conjugation maps Paulis to Paulis. This argument is for the real unitary setting, not a phase-normal-form statement for arbitrary complex kernels.

For a single partial Hadamard on an input or output axis i, the following is an exact test in **this representation**. Temporarily use the unnormalized Hadamard factor and attach physical normalization after both axis transforms of one conjugation.

* If an affine equation contains x_i, solve it as x_i=L(other) on the support. Then the sum has a unique old x_i, so the new coordinate u_i is free and the sign is q with L substituted plus u_i L. The remaining support is affine and the degree stays at most three.
* Otherwise x_i is an independent coordinate with no support equation. Write q=q_0+x_i d(other). Sum over x_i to get the factor 2 times the constraint u_i=d(other), with phase q_0. In canonical coordinates d has degree at most two. Its graph on the remaining free coordinates is affine exactly when d is affine. A genuine quadratic d makes the support of the partially transformed kernel nonaffine; there is then no single kernel of this form for this partial transform.

The checker tries both commuting orders for the two axes of one H conjugation. On refusal we do not infer that the whole paired H, or a different representation, has no short description. Storing a cubic kernel even if it is not Clifford can allow a later diagonal gate to cancel the cubic terms. A five-wire test shows such an intermediate state, and a restricted contraction that would be rejected by stopping at its first non-Clifford.

The data size is polynomial in n (a binary affine system and O(n³) coefficients) while the gate-wise representation remains valid. Substitutions and the single-axis test run deterministically over these finite polynomials. No residual correction is attempted when the detector refuses.

## 2. Restricted action and pair contraction

If the accepted kernel is quadratic at the desired cut, multiply it by an input packet, sum over the input bits, and obtain a single output packet times a scalar (or zero). Each summation is the zero output row of the corresponding unnormalized Hadamard, followed by pinning that output bit to zero. All support substitutions and any factors of 2 are exact. This costs polynomial binary algebra per packet, independent of the size of the Pauli expansion.

Even if cubic terms remain, a needed pair moment adds the right and left packet's affine constraints and phases. A cubic term can disappear after their joint pinning. If it does not, but there are r surviving cubic monomials **in the canonical kernel before joint pinning**, the identity

    prod_j (-1)^{m_j} = prod_j (1−2 1_(m_j=1))

reduces a pair moment to at most 2^r signed quadratic Gaussian moments by pinning all participating literal bits to 1 for each factor selected. Intersections may be empty. This small-kernel option is used only up to a fixed explicit cap in the experiments. It is not an attempt to exactly partition arbitrary original circuit path sums into quadratic leaves. For r=O(log input size) it has polynomial bit cost per packet pair and can directly compute either cross or full residual correction. Along with the previous hybrid identity, polynomially many retained packets, polynomially many cuts, and the physical squared-residual budget suffice *when these tests pass*. None is guaranteed for unrestricted circuits.

At the physical 9-wire D=4 and 12-wire D=3 sample cuts used in the streaming study, both backwards kernels complete the traversal with two cubic terms. Some pair moments still contain a cubic after pinning, so the purely quadratic option is insufficient. Sparse pin expansion reproduces the same exact corrections and the same certified bounds without a Pauli list:

| n/D | State source/retained | Joint moments retained/cross | Physical certificate | Observed difference | Kernel contraction s |
|--:|--:|--:|--:|--:|--:|
| 9/4 | 29/23 | 529 / 667 | .03597543 | .00163175 | .055 |
| 12/3 | 26/18 | 324 / 468 | .03663636 | .00379181 | .048 |

These times exclude selecting the prefix projection and an independent state-vector reference, and are not claimed as an end-to-end crossover. On corresponding 9-wire D=5/6/7 and 12-wire D=5 stress cases the single kernel detector refuses; this is a substantive structural limitation even though the full Pauli route can still run on some of them.

## 3. Exact revival barrier for coefficient-preserving Pauli truncation

For m disjoint pairs use n=2m+1 wires, shared target t and pairs a_j,b_j. Let D be the product of CCZ(t,a_j,b_j). Use initial plus states, a prefix D, then suffix D and H on t, measuring Z_t. Thus the true bias is one. The effect at the cut is

    D X_t D = X_t prod_j CZ_(a_j,b_j).

In each pair a CZ has exactly four Pauli coefficients (1,1,1,−1)/2, so this tensor product has 4^m nonzero Pauli terms of absolute coefficient 2^(-m). In the cut state ψ=D|+...+>, each corresponding X_t-times-Z-string moment equals the *signed* coefficient. Indeed it is the same two-bit quadratic Fourier transform in that pair; the products of independent sums multiply. Every term of the full readout therefore contributes +4^(-m). Retaining any k exact coefficients and setting the others to zero gives exactly k/4^m, including adaptive choice of which k. Error at most .05 for this state requires k≥.95×4^m. Orthogonality additionally makes the best k-term Pauli approximation in normalized Hilbert-Schmidt norm incur error at least sqrt(1−k/4^m); that is a uniform norm remark, not a lower bound on other fixed-input methods.

The compact operator is just an affine permutation y=x+(1 at t) and the quadratic sign XOR_j a_j b_j. The actual cut state is two real quadratic packets (fix t=0 or 1, with sign on the latter) times physical scale 2^(-n/2); the operator interchanges them. The verifier computes the exact bias using the generic kernel action through m=100, n=201, with 301 stored constraint/phase entries and two output packets. Compare 4^100 Pauli terms; no full Pauli table or statevector is used for that compute. Small cases verify explicit Pauli coefficients and individual moments; separate bigger exact-table attempts stop at their declared 50,000-entry cap. Conceptually this simple family has an obvious gate-pair cancellation; its role is to falsify small generic coefficient-preserving truncation as a guarantee, and to exercise the alternate representation, not to assert hard quantum behavior.

## Replay and next test

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_affine_readout_kernel.py

Normal Python only. The checker compares 62,144 independently computed small matrix entries and 406 explicit packet actions, plus the revival and joint-boundary examples. In the main line, the next falsifiable step is to obtain a state-specific action-error certificate on the failed deeper cuts, rather than assuming that a single compact kernel persists or expanding all its Pauli coefficients. The current results do not prove general P=BQP.
