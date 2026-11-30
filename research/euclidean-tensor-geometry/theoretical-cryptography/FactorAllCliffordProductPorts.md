# Arbitrary product input profiles in the Clifford port receiver

The [balanced product-port Clifford algorithm](FactorBalancedCliffordPorts.md) and [clean-ancilla extension](FactorBalancedCleanAncillas.md) use a sufficient multiplicative condition on the squared Bloch weights. There is a different exact purity identity that eliminates that condition. For any fixed finite algebraic alphabet of **arbitrary pure single-qubit states**, including the usual equatorial \(T\) state and real \(H\)-type states, an arbitrary Clifford word \(U\), and a normalized output MPS in its specified site order of bond dimension at most \(D\), the scalar
\[
                          \langle\phi_{\rm MPS}|U|\psi_{\rm prod}\rangle
\]
is deterministically approximable at additive \(\varepsilon\) in time polynomial in the input description size, \(D\), and \(1/\varepsilon\). Clean stabilizer ancillas are included, and the output can in particular be any product state. As before assume fixed algebraic number-field MPS entries of polynomial bit length, allowing explicit final scalar normalizations like Dicke's. The algorithm either finds a polynomial-width **exact** phase-sensitive Choi contraction or rigorously certifies the scalar can be replaced by zero at the requested unitary scale.

This is a static Clifford receiver, not a sampler, not a receiver for exponentially normalized postselection, and not a BQP source compiler. All non-Clifford resources are in the input product or output bra, not interleaved into \(U\). The last restriction is essential to the proof.

## 1. An exact axis-mixture purity formula

Label one-qubit Paulis modulo sign by \(0,X,Y,Z\in\mathbb F_2^2\) with the symplectic commutation form \(\omega\). For the local pure input on wire \(i\), the three squared Bloch components \(t_i(X),t_i(Y),t_i(Z)\) sum to one. Independently choose an axis \(\ell_i\in\{X,Y,Z\}\) with these probabilities; zero probabilities cause no problem. Let \(L=\bigoplus_i\langle\ell_i\rangle\) be the product Lagrangian in the \(2N\)-dimensional Pauli space. For each Pauli word \(u\), the actual squared product expectation is exactly \(\Pr_L[u\in L]\). This is only an identity for **squared** Pauli coordinates; it does not express the resource density matrix as a mixture of stabilizer states.

For an arbitrary output cut \(S\), pull its two support subspaces back through the Clifford symplectic map \(F\). Denote them \(W_S,W_{\bar S}\), with projection \(P=F^{-1}D_S F\) onto \(W_S\). The actual output purity is
\[
            \pi_S=\mathbb E_L \left[2^{-|S|}|W_S\cap L|\right]
\]
by the local Pauli expansion and the preceding label probability. For each **fixed** \(L\), the expression inside is the purity of a stabilizer state's output \(S\) (start with any product eigenvector of its prescribed axes). Such a pure state's two complementary reduced purities agree. Put \(d_S=\dim(W_S\cap L)\), \(d_{\bar S}=\dim(W_{\bar S}\cap L)\). Then the squared fixed-\(L\) purity is \(2^{-N+d_S+d_{\bar S}}\).

On the other hand let
\[
                       K_L(i,j)=\omega(\ell_i,P\ell_j).
\]
For \(w\in L\), saying \(Pw\in L\) is precisely the kernel condition of this matrix, because \(L=L^\perp\). This subspace equals \((W_S\cap L)\oplus(W_{\bar S}\cap L)\) by splitting \(w=Pw+(I-P)w\). Hence \(N-d_S-d_{\bar S}=\operatorname{rank} K_L\), and the exact screen identity is
\[
                      \boxed{\displaystyle
                 \pi_S=\mathbb E_L\,2^{-\operatorname{rank}(K_L)/2}.}
 \tag{1}
\]
The rank is even, also because \(P\) is self-adjoint and idempotent: \(K_L\) is symmetric and \(\omega(\ell_i,P\ell_i)=\omega(P\ell_i,P\ell_i)=0\). This derivation does not assume any three positive local probabilities or compare ratios of them.

## 2. Exponential screens from keeping independent scalar pivots

Separate pure Pauli eigenstate inputs as clean ancillas by absorbing their known single-qubit Cliffords into \(U\). On all other input qubits there are at least two nonzero axes (if exactly one is nonzero, its squared component equals 1 and the state is a Pauli eigenstate). Fix two allowed axes per such resource wire. Any two distinct nonzero axes are a basis over \(\mathbb F_2\). Their probabilities have a common positive rational lower bound \(\delta\), fixed by the alphabet. The ancillary axis is always \(Z\), whose match probability is 1. Resource column blocks are expressed in the chosen axis basis; resource row blocks in the dual covector frame \(\omega(\ell_{i,0},-),\omega(\ell_{i,1},-)\). For ancilla columns use the sole \(Z\) direction. This choice makes every preset selected entry of the matrix accessible as an entry of \(K_L\) when the involved axis choices match. There is no gate modification on the resource wires, only a change of binary row/column coordinates.

For completeness, if an \(r\)-by-\(r\) binary matrix has full rank and its row and column indices are independently retained with probabilities at least \(\delta\), then
\[
 \mathbb E (3/4)^{\operatorname{rank}(\mathrm{retained\ matrix})}
                              \le (1-\delta^2/4)^r .
\]
Condition on the retained columns first. They are independent as full columns. Choose a row basis of that rectangular matrix. Every matched row of this chosen basis contributes one to rank, independently with probability at least \(\delta\), and averaging their factors \(3/4\) gives at most \((1-\delta/4)^{\#\text{retained columns}}\). Average over the columns to finish. This can use heterogeneous probabilities, including 1. The constant \(3/4\) merely bounds \(2^{-1/2}\) from above for rational comparisons.

Use the [clean-ancilla notation](FactorBalancedCleanAncillas.md): \(\Omega\) consists of all resource Pauli labels and ancillary \(Z\)-labels, \(M\) comprises the resource rows of \(P|_\Omega\), and \(r_0\) is the rank of the ancillary-\(X\) rows of \(P|_\Omega\), which record violations of expectation support. Two consequences of (1) are:
    
* Among \(r_0\) independent scalar columns of the violation matrix, choose one per distinct qubit block. This leaves at least \(\lceil r_0/2\rceil\) columns with independent matches. All violation rows are present in \(K_L\) because their axis is the fixed ancillary \(Z\). Therefore \(\pi_S\le(1-\delta/4)^{\lceil r_0/2\rceil}\).
* In the transformed frame of \(M\), greedily choose an invertible scalar submatrix of size \(r\) with every selected row/column in a fresh qubit block and the row blocks disjoint from the column blocks. Matching its rows and columns to the random \(L\) choices retains an actual submatrix of \(K_L\). Independence across row and column blocks is exactly the premise of the rank-retention bound. Thus \(\pi_S\le(1-\delta^2/4)^r\).

For an output of bond at most \(D\), the square of the desired overlap at any output-prefix cut is at most the sum of the \(D\) largest reduced eigenvalues of the evolved product. Cauchy--Schwarz gives absolute overlap at most \(D^{1/4}\pi_S^{1/4}\). Consequently either upper bound on \(\pi_S\) can screen when it is at most \(\varepsilon^4/D\). If neither screen does, both \(r_0,r=O_\delta(\log(D+1)+\log(1/\varepsilon))\).

## 3. The remaining contraction is the same rank-controlled exact one

The rank arguments in [the clean-ancilla receiver](FactorBalancedCleanAncillas.md) depend on the computed \(r_0,r\), not the old local dominance hypothesis. Briefly, the unused off-block Schur entries of the greedy pivot of \(M\) vanish, so \(M\) differs from some resource-block-diagonal map with zero ancillary columns by rank at most \(9r\). This statement survives the independent local frame changes; return to the original symplectic frame before using adjoints. The full projection's idempotence and self-adjointness, together with the violation rank \(r_0\), round that local map to a projection on **whole resource qubits** by changing rank at most \(O(r_0+r)\). For the rectangular Choi state of the Clifford isometry \(U(I\otimes|0^a\rangle)\), the resulting input qubit region \(I\) at an output prefix \(S\) has log Schmidt rank \(O(r_0+r)\) at \(I\cup S\). See §§2–3 of the cited note for the explicit rectangular dimension formula; in particular the \(a\) clean ancillas are not counted as an exponential number of product-input exceptions.

Precisely as there, minimize the submodular stabilizer log-Schmidt-rank function at each prescribed output prefix, pick inclusion-minimal minimizers, and uncross them to obtain a nested sequence. The imbalance bound uses \(|S|-s_S\) for the clean-output stabilizer rank correction, changing by at most one when a single output is inserted. This gives a full boundary order with logarithmic Choi width preserving the **specified** output MPS order. Use the signed stabilizer reduced-support bases and exact phase-sensitive overlaps for the prefix transitions. When crossing an output carry its target MPS index as well as the Choi index. Contraction and the final Choi normalization are exact on the chosen fixed algebraic input representation. Both screens used only rank tests and rational threshold comparisons; exact contraction is run only in the polynomial-width branch. This proves the stated runtime.

## 4. Scope of the postselection extension

The nonzero-residual-probability algorithm of [the clean-ancilla note](FactorBalancedCleanAncillas.md), §4, also works with the present arbitrary pure profiles if each nonstabilizer input is counted as a resource and all Pauli eigenstate inputs are counted as clean: after stripping ancillary independent flips, the nontrivial resource Pauli rank still forces the residual probability down exponentially, using only a fixed upper bound \(<1\) on all nonidentity Bloch moduli of the resource alphabet. At inverse-polynomial residual probability one can expand the remaining \(O(\log n)\) data conditions, and each Clifford overlap in the expansion is now covered without a balanced-profile assumption. This does not extend the earlier **if and only if** statement about uniformity: when a resource has a zero Bloch component, even a data-only measurement can be exactly uniform.

In particular prepare \((|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2\) on a magic wire, apply a CNOT from a data qubit to it, and select zero on the magic wire. The corresponding Kraus operator on data is \(T/\sqrt2\). This is an exactly uniform-looking one-bit record on all data inputs, but its normalized map is non-Clifford: its randomness is not from a clean ancillary flip. Repeating this with fixed records on many \(T\) pulses gives exponentially small *residual* probabilities in the straightforward general-BQP implementation. The unitary-scale product receiver cannot simply divide its additive error by that factor. This distinction is not a lower bound on other compilers.

The stabilizer and Choi facts used here are standard; see [Fattal et al.](https://arxiv.org/abs/quant-ph/0406168) and [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). The new mechanism compared with the balanced-port drafts is (1) and its independent orientation-pivot screens, permitting every fixed pure product profile. The usual stronger complete-output sampling task for Clifford magic circuits is different; see [Yoganathan, Jozsa and Strelchuk](https://arxiv.org/abs/1806.03200).

Run \(\texttt{python3 verify_factor_all_clifford_product_ports.py}\) in normal mode for dense Clifford purity comparisons with the full exact orientation average, zero-Bloch profiles, frame changes, independent rank-retention checks and both rank screens.
