# A deterministic additive scheme for finding a closest product effect after a Clifford isometry

Fix a prime-site dimension p and the input-state separation of the [symplectic exposure theorem](./FactorSymplecticAxisExposureChoi.md). In particular p=2,3 and an arbitrary fixed finite alphabet of allowed product inputs are included, with known one-site stabilizers absorbed into the stabilizer ancilla. Fix a supplied Clifford isometry V and a subset S of its outputs. Let σ be the output state for the supplied product input and stabilizer ancillas. This time **the queried product directions are not supplied**. Define
```
F_S = max_(||φ_i||=1) Tr[σ ((⊗_(i∈S) |φ_i⟩⟨φ_i|) ⊗ I_(S^c))].
```
For any fixed additive accuracy ε>0, there is a deterministic polynomial-time algorithm returning product directions whose value is at least F_S−ε, and an estimate of F_S within ε. For pure full outputs this is an additive approximation to their maximal squared product overlap. It is not an additive approximation to the negative logarithm of that overlap when the overlap is tiny, and not claimed polynomial jointly in n and 1/ε. The algorithm also allows product choices drawn from explicitly supplied finite sets instead of all pure directions.

Earlier nearest-product methods for MPS, such as [Shi–Orús–Fjærestad–Zhou](https://arxiv.org/abs/0901.2863), operate with particular tensor-network inputs. [The nearest stabilizer product results, arXiv:2610.02037](https://arxiv.org/abs/2610.02037), instead concern exact optimum thresholds over restricted local alphabets, and their reductions use exponentially small overlap scales. Our input is a Clifford circuit with possibly extensive actual entanglement and magic, not a supplied bounded-width tensor network. The positive result comes by first screening every product direction with the same Choi cuts, then optimizing rounded **feasible** messages on the resulting tree, not by enumerating all combinations of local vectors. There is no conclusion about general BQP.

## 1. A common tree for all competing product directions

If S is empty the answer is one. Otherwise let n bound the number of sites. Use a balanced binary tree of disjoint subsets A of S, with depth H≤ceil(log₂ n) (singletons are leaves). For each A choose the inclusion-minimal set T(A) of reference inputs minimizing the integer Choi cut entropy e_A in base p, using the rank-oracle submodular minimization of the [Choi method](./FactorBalancedMagicChoi.md). The symplectic exposure inequality bounds **every** candidate product probability by q^(e_A/8), with q<1 depending only on p and the fixed separation. Choose L=O_(p,β)(log(1/ε)) with q^(L/8)≤ε/16. If any e_A>L, the optimum itself is at most ε/16; output any product direction and estimate zero. This screening does not require solving a local product optimization.

Otherwise all code support dimensions D_A=p^e_A are at most D=p^L. These cuts give nested, disjoint Choi subsystems Y_A=A∪T(A); the extra bag B_A at an internal node consists only of reference sites and has size ≤3L. Their exact stabilizer bases and map from a parent code into its two child codes tensored with the bag are computable as in the [mixed-effect Choi theorem](./FactorPrimeBalancedMagicChoi.md). Denote the isometric parent embedding by U_A, and its subsystem code isometry (into all of Y_A) by W_A.

For any product choice E of rank-one effects on A, define the true normalized message
```
M_A(E) = p^|T(A)| W_A† [(⊗_(i∈A) E_i) ⊗ bar ρ_{T(A)}] W_A.
```
It is positive and has trace at most D_A. Indeed its defining projection is at most identity on the measured factors, and the support projection W_A W_A† has reference marginal D_A I/p^|T(A)|. Consequently every competing message has operator norm at most D, *uniformly over the chosen product directions*. In particular the rounding grid below need not track exponentially large scaled amplitudes.

At an internal node the exact combination is
```
M_A = U_A† [ M_{A1} ⊗ M_{A2} ⊗ p^|B_A| bar ρ_{B_A} ] U_A .
```
For two pairs (X_1,X_2) and (Y_1,Y_2) of true feasible child messages, the operator norm difference at the parent before any table reduction is at most
```
C ( ||X_1−Y_1|| + ||X_2−Y_2|| ),              C=D^4 .
```
To see this, expand the difference of the two tensor products into two terms, use child norm≤D and bag factor norm≤p^(3L)=D³, and compress through an isometry. This statement only compares feasible messages, not approximate ones that accidentally violate positivity or scale bounds.

At the root the complementary message B, from unmeasured outputs and unused references, is independent of all choices and has trace≤D_root and is positive. The probability is Tr(M_root Bᵀ)/D_root, with an entrywise transpose in the fixed Schmidt basis. In particular it is 1-Lipschitz in the root message's operator norm:
```
|Tr((M−M')Bᵀ)|/D_root ≤ ||M−M'|| .
```
The transpose preserves positivity. The original Weyl tomography argument estimates this linear functional deterministically; it is not assumed available as an oracle.

## 2. Finite representatives and their error

For all pure directions, make a deterministic δ-net in Euclidean vector norm on the unit sphere in C^p with δ=ε/(32n), using a rational grid in 2p real coordinates and normalizing its nonzero vectors. Rounding and normalization give such a net of size (O_p(n/ε))^(2p); using an even finer raw mesh changes only a fixed multiplicative constant. Coordinates can be described as a rational vector plus a square-root normalization. A pure projector changes in operator norm by at most twice the distance of its unit vectors. Telescoping the tensor product of norm-one effects then shows that the optimum over these finite nets is within ε/16 of the continuous optimum. If finite allowed sets are supplied directly this step is unnecessary.

Choose a rational message mesh τ and store **one feasible choice per occupied grid cell** for each node. A cell is obtained by computing the real and imaginary entries of its true message to absolute error at most τ/4, then flooring the resulting coordinates to multiples of τ. Two choices placed in the same cell have true entrywise difference at most 3τ in complex modulus, and hence operator norm difference at most 4Dτ. Cell labels need not depend on exact floor comparisons for algebraic inputs; only the approximate entries are floored. Every stored representative comes with actual net directions (or pointers to child representatives), not a fictitious rounded operator to be reused without feasibility.

At a leaf try the finite net (or finite local menu). At a parent try every pair of retained child choices, compute its true candidate message to the stated bit precision using the existing tree or recomputing from its stored directions, and keep one choice per cell. By induction, for any finite-net choice at height h there is a retained representative with message error at most
```
4D τ (2C+1)^(h+1)
```
in operator norm. The base case is the same-cell bound. In the inductive step first substitute the children's representatives, costing at most C times the sum of their errors, then replace the feasible combined choice by its cell representative, costing at most 4Dτ. Choose
```
τ ≤ ε / [100 D (2C+1)^(H+1)]
```
to make the root error <ε/16. Its impact on the objective is at most that much by the root norm bound.

Evaluate the true objective of each root candidate to ε/16 using the deterministic specified-event estimator and choose the largest reported value. With the same candidate representing the finite-net optimum's root message up to ε/16, plus the net and final comparison errors, the chosen legitimate product directions are within ε of optimum. The largest estimated probability is also within ε of F_S in both directions.

## 3. Size and precision

For a message of size D_A≤D all true coordinates are in [−D,D]; the number of cells is at most (O(D/τ))^(2D²). There are O(n) nodes and at most the square of that table size combinations per node. The use of a balanced tree gives log(1/τ)=O(log(1/ε)+(1+log n)log(D+1)). Message computations can use the prior doubled-tree contraction with the indicated reference normalization, with only a polynomial number of bits (recomputation avoids any accumulated cell-error inside a true message). The pure-effect net and root evaluator also have deterministic polynomial bit cost per candidate for fixed p and separation. For example the runtime is polynomial in the encoded input times
```
(n/ε)^[O(D² log(D+1))],      D=p^L=(1/ε)^O_(p,β)(1).
```
For fixed ε the exponent is independent of n. This is a deterministic additive approximation scheme, not a fully polynomial one. It is not a relative approximation scheme for the small values used by exact nearest-product hardness.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_product_message_net.py
```
The companion checks exact small message tables against full product enumeration, including nontrivial isometric tensor compressions, norm stability and the final objective. The global width screening is supplied by the preceding symplectic proof.
