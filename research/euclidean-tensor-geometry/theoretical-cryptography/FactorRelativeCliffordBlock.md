# Local relative Clifford recovery and signed operator-norm certificates for a quantum readout

**Scope.** This note follows the *actual* Heisenberg Pauli in a stabilizer-input Clifford/CCZ circuit. It gives a uniform exact or certified approximate algorithm when successive small-rank blocks can compress the current observable to a scalar times one Clifford. It also gives an explicit obstruction to this target on the existing genuinely interleaved regular echo. It does **not** prove that an arbitrary bounded-error quantum decision can be simulated deterministically.

## 1. A small Pauli algebra for a relative block

Absorb ordinary Cliffords into later conjugations, as in [FactorCentralPauliReadout.md](FactorCentralPauliReadout.md). The remaining gates are \(I-2\Pi\) for products \(\Pi\) of at most three commuting signed Pauli eigenprojectors. The terminal observable is a known signed Pauli, so it starts as a Clifford with known scalar \(1\). For a consecutive block with chronological product \(W\), suppose its incoming backward estimate is \(aC\), where \(C\) is a known Clifford unitary and \(|a|\le1\). In the following local derivation \(C\) itself is exact.

Let \(V\subseteq\mathbb F_2^{2n}\) be the span of all generator labels of the block and let \(\sigma_C\) denote the label action of \(C\). Define
\[
R=V+\sigma_C^{-1}V,\qquad r=\dim R,\qquad T=C^\dagger W^\dagger C W.
\]
In particular \(W^\dagger C W=CT\). The Pauli expansion of \(W\) is supported on \(V\): multiply the at-most-eight-term expansions of its gates, merging terms with the same signed label as they arise. Conjugating its adjoint by \(C^\dagger\) takes those labels to \(\sigma_C^{-1}V\), with exact Pauli signs. Therefore \(T\) lies in the span \(\mathcal A(R)\) of Pauli words with labels in \(R\). All these expansions can be computed in \(2^{O(r)}\operatorname{poly}(B)\) bit time for written circuit length \(B\), regardless of how many gates use this same small space. A block of \(h\) CCZ gates always has \(r\le6h\). The bound uses the generator span, not an assumption that a small final support can be located for free.

With the ambient binary commutator form \(\omega\), every Pauli on \(R^\perp\) commutes with \(T\). Conversely an operator commuting with every Pauli on \(R^\perp\) lies in \(\mathcal A(R)\): conjugation by a Pauli multiplies any Pauli basis term by its commutator character, and \((R^\perp)^\perp=R\).

## 2. Exact detection, and construction of an approximate candidate

Choose a full independent binary basis of Pauli labels starting with a basis of \(R^\perp\). Lift it to Hermitian Pauli words \(P_j\). For each of its \(r\) remaining elements compute \(TP_jT^\dagger\) by the small Pauli expansion of \(T\). The others are exactly \(P_j\). The operator \(T\) is projectively Clifford **if and only if** each of these images is a single signed Pauli. This suffices because all Pauli words are products of these generators, up to scalar phases. One can then synthesize a Clifford \(L\) with precisely those signed images; \(L^\dagger T\) is a scalar since it commutes with the entire Pauli group. The phase is retained, not discarded.

One deterministic approximate candidate is obtained by choosing the largest absolute coefficient in the Hermitian Pauli basis of each expanded image, keeping its sign, and keeping the exact signed images on \(R^\perp\). Choose a fixed ordering for ties. Test whether the signed images extend to a Clifford by checking the full binary symplectic pairing matrix of the basis. Preservation makes the images linearly independent, and the signed matching can be synthesized by ordinary symplectic Clifford elimination: express the standard \(X,Z\) generators in the basis, use the signs of the ordered products, and correct the desired generator signs with a Pauli. If the test fails, no guarantee is made for this candidate. The identity is always an allowed alternative. These choices are not assumed to find the nearest Clifford.

More generally, let \(L\) be **any** synthesized Clifford that commutes exactly (including the signs of the images) with \(R^\perp\). Then \(L\), \(L^\dagger T\), and \(L^\dagger T\) minus a scalar all lie in \(\mathcal A(R)\). Compute the coefficients of \(J=L^\dagger T\) on this space: for the canonical Hermitian Pauli \(P_v\) of each \(v\in R\), its coefficient is the normalized trace
\[
 2^{-n}\operatorname{Tr}(P_v^\dagger L^\dagger T).
\]
Use the known expansion of \(T\); every term is a signed sum of normalized traces of Clifford circuits. The normalized trace of a Clifford \(K\) is the exact stabilizer matrix element \(\langle\Omega|(I\otimes K)|\Omega\rangle\), where \(\Omega=2^{-n/2}\sum_x|x,x\rangle\). Stabilizer circuit arithmetic can retain complex phases, for example by summing the Clifford paths after imposing their affine input/output constraints: H gates give binary quadratic phases and S gates add mod-four linear terms. In a \(\mathbb Z_4\) quadratic with even mixed coefficients, split the binary symmetric polar into one-dimensional nonalternating pieces, alternating pairs and a radical, and take the product of the resulting small Gauss sums. This gives exact entries in \(\mathbb Q(\sqrt2,i)\) with polynomial bit length. This phase bookkeeping also gives the final stabilizer-input expectation of a synthesized Clifford. A normalized trace here does not require enumerating \(2^n\) states.

## 3. A local spectral moment in physical operator norm

Put \(t=2^{-n}\operatorname{Tr}(J)\), so \(|t|\le1\), and \(H=(J-tI)^\dagger(J-tI)\). Within \(R\), let \(2k\) be the rank of the restricted commutator form and \(c=r-2k\) its radical dimension. In a symplectic Pauli normal form, this algebra is a direct sum of \(2^c\) active \(2^k\)-dimensional matrix sectors, with all sectors repeated with the same multiplicity on the physical Hilbert space. Explicitly, the \(k\) pairs are ordinary \(X,Z\) operators on \(k\) qubits, the \(c\) center generators are \(Z\)'s on the next \(c\) qubits, and all other sites are identities. Thus, for the normalized full trace \(\tau\), the largest eigenvalue of any positive element of this algebra is counted with normalized multiplicity at least \(2^{-(k+c)}\). For every positive integer \(p\),
\[
\bigl(\tau(H^p)\bigr)^{1/(2p)}
\ \le\ \|J-tI\|_{\rm op}\
\le\ \bigl(2^{k+c}\tau(H^p)\bigr)^{1/(2p)}.
\]
The moment can be computed by exact Pauli multiplications inside \(\mathcal A(R)\). In particular the dimension loss is \(2^{k+c}\), not \(2^n\); its \(2p\)-th root can be made smaller than any fixed factor greater than one by taking \(p=O(k+c+1)\). Dyadic upper rounding of the final root can be certified by powering and comparing exact algebraic numbers. Alternatively, the absolute sum of the nonzero-label Pauli coefficients of \(J\) is an elementary, sometimes much looser, bound on the same quantity.

With a certified upper bound \(\Delta\) from this test, replace \(W^\dagger(aC)W\) by \((at)\,(CL)\). Its error is at most \(|a|\Delta\), because \(C,L\) are unitary. For a sequence of blocks, propagate the previous error unchanged under unitary conjugation and add each new certified term. The scalar never exceeds one in magnitude. The resulting estimate for the actual stabilizer-input Pauli expectation is within
\[
 \sum_{\text{blocks }j}|a_{j-1}|\Delta_j .
\]
Take a real part at the end if needed. For \(\epsilon\) on the bias, the corresponding error in the single-bit acceptance probability is \(\epsilon/2\), with no Hadamard-dependent amplification or postselection.

An exact block structure with \(r=O(\log B)\) can be found by dynamic reachability if promised to exist: at each reached time cut, know its exact Clifford observable with phase; try the allowed blocks to every later cut, filter their generator ranks and test the exact Clifford condition. There are at most quadratically many pairs of cuts, and every exact arrival at the same cut represents the same unitary. For approximate blocks the estimate depends on prior candidates, so no such global search guarantee is claimed. Any specified partition plus passing local bounds can still be evaluated deterministically in polynomial time when the block ranks are logarithmic and the required certificate precision is inverse-polynomial. This gives a direct target that permits rank-three gates, not only rank-one or rank-two sectors.

## 4. Finite positive and negative stress

On three qubits let \(Z_c\) denote the all-\(Z\) CCZ reflection and \(X_c\) its all-\(X\) Clifford conjugate. Starting with \(X_0\), the backward four-gate test \(Z_c,X_c,X_c,Z_c\) has exact Clifford status true, false, true, true; an exact block can pass over a non-Clifford intermediate observable. More significantly take \(W=(X_cZ_c)^{39}\) and \(C=Z_0\). This is a long nontrivial word inside a block of binary rank six. The exact observable \(W^\dagger C W\) is not itself Clifford. Choose \(L=I\). The standard-library checker proves with rational comparisons
\[
 8\,\tau(H^6)<(1/4)^{12},\qquad
 \sum_{v\ne0}|[P_v]J|>1/4.
\]
Thus the moment certifies a safe quarter-unit error in physical bias for the scalar Clifford even where the direct coefficient bound fails. Dense Gaussian-integer propagation separately checks all eight computational inputs, with nonzero worst error about \(0.006574\). This is a controlled test of the certificate, not an inherent hardness example.

There is a sharp limitation of the *single scalar Clifford* state space on the genuine nine-qubit full-H regular echo from [FactorRegularEchoStress.md](FactorRegularEchoStress.md). Let \(K\) be the actual unitary Heisenberg observable at a cut. For every unitary Clifford \(L\), its vector \((I\otimes L)\Omega\) is stabilizer and hence has equal absolute amplitudes on a power-of-two support after the Clifford change to the raw Pauli Bell basis `(I⊗X^x Z^z)Ω`; changing Pauli phase conventions does not alter magnitudes. In that same basis the absolute amplitudes of \((I\otimes K)\Omega\) are the magnitudes of its normalized Pauli expansion coefficients. If these are sorted as \(u_1\ge u_2\ge\cdots\), with zeros appended, then
\[
 |\tau(L^\dagger K)|^2\le U(K):=
 \max_j\,\frac{(\sum_{i\le 2^j}u_i)^2}{2^j}.
\]
This ignores support constraints and phases, so it bounds even candidates not produced by the algorithm. For any complex scalar \(a\),
\[
 \|K-aL\|_{\rm op}^2\ge\tau((K-aL)^\dagger(K-aL))
 \ge1-|\tau(L^\dagger K)|^2.
\]
The exact test finds Clifford cuts only after 0, 1, 2 or 3 backward non-Clifford gates (out of 18). At **every** later cut it gives \(U(K)\le25/32\); at the final cut it gives \(U(K)=313354767961/549755813888<0.5700\) as a bound on Clifford overlap. The final observable has 121,667 Pauli coefficients and normalized bias \(3309/8192\) on the original input. Consequently no single scalar Clifford can approximate any post-third cut in operator norm even to \(1/4\), and the final distance from this class is above \(0.65\). This does not exclude computing the given input's expectation, approximating with a sum of Cliffords, or recompiling a different circuit for the same language.

## 5. Tensor power obstruction (even to entangling Clifford candidates)

The flatness obstruction is not only a finite support comparison. Let a fixed unitary \(K\) have nonconstant nonzero Pauli coefficient magnitudes \(u_i\), and put probabilities \(p_i=u_i^2\), discarding zero entries. Normalized unitarity gives \(\sum_i p_i=1\). For \(m\) copies, the squared amplitudes are \(p^{\otimes m}\); write \(I(x)=-\log p^{\otimes m}(x)\). For every interval of width one,
\[
   \Pr(I(x)\text{ is in the interval})\le A/\sqrt m
\]
with \(A\) depending only on \(p\). To see this without a local limit theorem, choose two symbols with distinct positive probabilities. Condition on their joint occurrence positions and all other symbols. Except with probability \(O(1/m)\) there are at least a fixed positive fraction of \(m\) such positions (Chebyshev suffices). On them the residual information is an affine function of a binomial variable with fixed positive spacing. A width-one interval covers a bounded number of atoms, each \(O(1/\sqrt m)\) by the elementary binomial maximum bound from Stirling's formula.

For a flat normalized vector on a support of size \(s\), its absolute overlap with the tensor amplitudes is at most \(\sum_{x\in S}\sqrt{p^{\otimes m}(x)/s}\). With \(t=\log s\), group terms by \(I(x)-t\in[j,j+1)\). In each bin there are two bounds on its contribution: \((A/\sqrt m)e^{(j+1)/2}\) by the information probability bound, and \(e^{-j/2}\) by counting at most \(s\) elements of the support. Sum the smaller bounds over integer \(j\); splitting near \(e^j=\sqrt m/A\) gives \(O(m^{-1/4})\), uniformly in \(S,s\). Consequently
\[
 \inf_{a\in\mathbb C,\ L\text{ unitary Clifford}}
       \|K^{\otimes m}-aL\|_{\rm op}
 \ge \sqrt{\,1-O(m^{-1/2})\,}.
\]
The conclusion allows entangling \(L\) across all copies. Tensor products of readouts can be made a single \(Z\) by a Clifford parity computation before measurement. This is a statement about operator approximation on that representation, not an asymptotic lower bound for bounded-gap decision; on particular product inputs the original bias can itself tend to zero.

## 6. Verification and related work

Run \(\texttt{python3 verify_factor_relative_clifford_block.py}\) normally, with the central-Pauli checker in the same directory. The script cross-checks 24 relative moment calculations with exact dense rational matrices (including nontrivial relative Cliffords and sharp central trace multiplicity), checks the three-qubit exact and approximate examples, and obtains the full nine-qubit obstruction by exact integer Pauli propagation checked against the independent dense stabilizer-input readout. It does not use floating comparisons for the threshold certificates.

Clifford recognition by generator images, stabilizer overlaps, and stabilizer states' affine support are standard; see [Aaronson and Gottesman](https://arxiv.org/abs/quant-ph/0406196) and [Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0304125). [Low's Clifford learning/testing](https://arxiv.org/abs/0907.2833) studies unknown operations in a quantum access model; here the circuit is classical input, and the certificate uses exact relative-block support and normalized spectral moments rather than estimating a generic unitary with queries. The algebraic central splitting is related to [Gunderman, Jena and Dellantonio](https://arxiv.org/abs/2308.01986). The new analysis here concerns its local application to signed block replacement for one actual readout and the range of the scalar-Clifford target; no novel general Clifford normal form or quantum oracle test is claimed.
