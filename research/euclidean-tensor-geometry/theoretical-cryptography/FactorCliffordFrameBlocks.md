# Stable Clifford-frame pure-block simulation and its uniform obstruction

**Results.** (i) The [stable pure-block simulator](FactorStableBlockRounding.md) extends to arbitrarily changing, explicitly supplied *global Clifford frames* at each gate cut. It only needs local Pauli marginals of the updated state, not a temporary product decomposition of that state. (ii) An explicit uniform family of cubic-phase circuits has a state at a cut with exponentially small overlap against every bounded-block product in **every** Clifford frame, even with arbitrarily many clean or stabilizer ancillas. Thus the frame freedom does not make the condition general. The two statements concern a specified circuit trajectory or a supplied representation, never a lower bound on alternative classical algorithms.

The Clifford dressing idea is classical prior art; see [stabilizer tensor networks](https://doi.org/10.1103/PhysRevLett.133.230601), [Masot-Llima et al.'s limits of Clifford disentangling](https://arxiv.org/abs/2602.15942), and [code-compiled tensor networks](https://arxiv.org/abs/2607.08396). What is used here is a different stable marginal-based update for the promised pure-block regime. The trace monomial and its small derivative radicals are also known ([Gao–Kan–Li–Xu–Wang](https://arxiv.org/abs/2309.11229), Section 3); the calculation is included to pin the size bound. The lower-bound application concerns weighted combinations of small blocks, arbitrary Clifford choices and ancilla mixing, not the invention of the trace monomial or of a magic measure.

## 1. A known arbitrary Clifford frame costs polynomial time in the stable update

Let the physical circuit have \(T\) gates \(U_j\) of fixed arity \(g\) on \(N\) qubits. For each \(j\), provide a Clifford \(C_j\) by a polynomial length Clifford circuit or signed symplectic tableau and a partition with blocks of size at most \(b\). Suppose \(C_j^\dagger|\psi_j\rangle\) is within sine distance \(\delta_*\) of some pure product \(v_j\) on that partition. Here \(|\psi_j\rangle\) is the actual circuit trajectory, sine distance is \(d(u,v)=\sqrt{1-|\langle u|v\rangle|^2}\), and \(\delta_*\) may be the inverse-polynomial tolerance of the stable pure-block theorem. The block vectors are not supplied. One can take \(C_0=I\) for computational-basis input. More generally the initial framed state is a known stabilizer state, so its local marginals and initial retraction are computed in the same way; choosing \(C_0=I\) avoids a separate initialization error in the numerical constants below.

With the prior step represented as \(C_{j-1}w_{j-1}\) for a computed pure block product \(w_{j-1}\), put
\[
 w'=C_j^\dagger U_j C_{j-1}w_{j-1}.
\]
Do not form its exponentially many amplitudes or ask that it factor. For any Pauli \(Q\) supported on any prospective block of the new partition, compute
\[
 \langle w'|Q|w'\rangle
  =\langle w_{j-1}| C_{j-1}^\dagger U_j^\dagger
                  (C_j Q C_j^\dagger)
                 U_j C_{j-1}|w_{j-1}\rangle.
\]
The middle operator \(C_jQC_j^\dagger\) is a signed Pauli string. Its conjugation by \(U_j\) expands only its \(g\)-site portion into at most \(4^g\) Paulis. Conjugate each resulting full string by \(C_{j-1}^\dagger\); all expectation values then factor over the known blocks of \(w_{j-1}\). This gives every desired marginal by its \(4^b\)-character reconstruction. When needed, a fixed sufficiently accurate unitary approximation of the local gate is used as a conceptual reference, or local matrix entries are rounded directly in the expectation calculation. In the latter case the rational Hermitian estimate can be symmetrized and shifted positively with trace renormalization; entrywise accuracy \(\eta/\operatorname{poly}(2^b,N)\) gives operator error \(O(\eta)\), and the top-eigenvector error is \(O(\eta)\) due to the constant gap. For example project the estimated eigenvector equation off the true top eigenspace, and use the true gap minus the operator error as the inverse denominator. These errors can be charged in the same \(\delta_*\) per-step budget, choosing precision with polynomially many bits. For an explicit positive rational shift, if \(\|\widehat\rho-\rho\|\leq u\), use \((\widehat\rho+uI)/\operatorname{Tr}(\widehat\rho+uI)\), which is positive semidefinite and within \(O(2^b u)\) of \(\rho\); the required smaller \(u\) again uses only \(O(b)\) extra bits.

The near-nonexpansive lemma of the earlier note applies to arbitrary pure \(w'\), regardless of its temporary entanglement. Thus the same \(d_{\rm new}\leq d+6d^3\) and end-to-end error bounds give a deterministic forward simulation in \(\operatorname{poly}(N,T,2^b,\text{input bits},\log 1/\delta_*)\) for fixed \(g\). At readout the designated physical Pauli pulls back by \(C_T\) to a Pauli string, again evaluated by a block product. For fixed \(b\), one may omit the provided block partitions if the same internal cut gap \(\kappa\) of the earlier theorem is promised: enumerate all subsets of at most \(b\) wires, get their marginal cut distances from the formula above, and threshold at \(\kappa/2\). Estimate the corresponding largest eigenvalues to error below \(\kappa^2/16\), which preserves the cut separation. The minimal nonempty accepted subsets are exactly the unknown blocks by the separation lemma. This variant costs \(N^{O(b)}\); it is **not** a logarithmic-width partition finder without extra structure. No claim is made to find Clifford frames.

## 2. A uniform cubic state with an exponentially small nonidentity Pauli spectrum

For \(n=2^j\geq 8\), make a deterministic finite-field model of \(\mathbb F_{2^n}\) by repeated quadratic extensions. For any current field \(K\), compute the absolute trace of each basis vector and take one of trace one, say \(d\); \(z^2+z+d\) is irreducible on \(K\), since the image of \(y\mapsto y^2+y\) is the trace-zero hyperplane. The trace is a nonzero linear map: the trace polynomial has degree below \(|K|\) and is not zero. Using the natural tensor-doubled basis, field arithmetic and the search over the basis use polynomial bit time. In coordinates over \(\mathbb F_2\) take
\[
 f(x)=\operatorname{Tr}(x^7),\qquad
 |\Phi_n\rangle=2^{-n/2}\sum_{x\in\mathbb F_{2^n}}(-1)^{f(x)}|x\rangle.
\]
Squaring is linear and \(x^7=x\,x^2\,x^4\), so this sign is Boolean degree at most three. It is uniform to extract its \(O(n^3)\) monomial coefficients by probing at inputs of weight at most three. Thus ordinary Hadamards, Z, CZ and CCZ prepare it in polynomial gates, without extra work space.

For a Pauli with nonzero shift \(a\), the magnitude of its expectation equals a normalized Walsh coefficient of \(x\mapsto f(x+a)+f(x)\). Write \(x=ay\) and \(c=a^7\ne0\). The quadratic terms in the trace are \(c(y^6+y^5+y^3)\). Its polar bilinear form equals
\[
 \operatorname{Tr}c\,(y^4z^2+y^2z^4+y^4z+yz^4+y^2z+yz^2).
\]
Move the three powers of \(z\) to linear using trace invariance under Frobenius. The result is \(\operatorname{Tr}(L_c(y)z)\). Nondegeneracy of the trace pairing says a radical vector is exactly \(L_c(y)=0\), equivalently \(L_c(y)^4=0\). An explicit rearrangement gives
\[
 L_c(y)^4=c^4 y^{16}+(c^4+c^2)y^8+(c+c^2)y^2+c y.
\]
The nonzero polynomial has at most 16 roots, so the quadratic rank is at least \(n-4\). The usual quadratic Gauss bound follows directly by squaring the normalized sum and averaging over shifts: only radical shifts survive the base-point average, hence squared magnitude is at most \(2^{-r}\) if the rank is \(r\). Paulis with zero shift and nonzero Z label have zero expectation by the flat coordinate magnitudes. In all cases,
\[
 \max_{P\ne I} |\langle\Phi_n|P|\Phi_n\rangle|\leq 2^{-(n-4)/2},
\]
where \(P\ne I\) means nonidentity Pauli label, ignoring scalar phases.

## 3. From the Pauli bound to an all-Clifford small-block overlap obstruction

One can append any \(a\)-qubit stabilizer pure state \(|\sigma\rangle\), including clean ancillas. Put \(|\Phi\rangle=|\Phi_n\rangle|\sigma\rangle\). In any Clifford frame its Pauli expectations of modulus one are precisely the signed stabilizer group of the ancilla factor transported to that frame. All other nonidentity labels, whether or not they anticommute with those stabilizers, have absolute expectation at most \(\mu=2^{-(n-4)/2}\). Fix **any** Clifford frame and **any** vector \(v\) that is a product of blocks of size at most \(b\) in that frame. Consider a subsystem \(S\) that is a union of those blocks, and let \(g_S\) be the rank of the stabilizer subgroup supported entirely inside \(S\). The framed marginal of \(|\Phi\rangle\) is supported on their joint signed eigenspace. Decompose this code by a local Clifford within \(S\) into a fixed basis vector on \(g_S\) qubits and a density matrix \(\rho\) on \(r=|S|-g_S\) logical qubits. Each nonidentity Pauli of the logical state is represented by a local physical Pauli outside that supported stabilizer subgroup, and cannot belong to the full stabilizer group because it is supported in \(S\). It therefore has expectation at most \(\mu\). Pauli orthogonality gives
\[
 \left\|\rho-\frac{I}{2^r}\right\|_\mathrm{op}
 \leq\left\|\rho-\frac{I}{2^r}\right\|_2
 \leq \mu\,2^{r/2}.
\]
Consequently the entire marginal on \(S\) has its largest eigenvalue at most \(2^{-r}+\mu\,2^{r/2}\). The candidate \(v\) has a pure marginal on \(S\). Its squared overlap with \(|\Phi\rangle\) in that frame is at most this largest eigenvalue: project the target onto the candidate's pure vector on \(S\), discarding the complement's rank-one condition.

To choose \(S\), add the candidate's blocks in any order from empty to all qubits. The integer \(r\) starts at zero and ends at \(n\). On adding a block it increases by at most \(b\), because the supported stabilizer rank cannot decrease. Monotonicity of \(r\) is not needed. At the first crossing of \(r_0=\lfloor n/3\rfloor\) obtain \(r_0\leq r\leq r_0+b-1\). The result, for every candidate frame \(C\), is
\[
 \boxed{\quad
 |\langle\Phi|C v\rangle|^2
 \leq 2^{-r_0}+2^{(r_0+b+3-n)/2}.
 \quad}
\]
For \(b=O(\log n)\) this is \(2^{-n/3+O(\log n)}\), uniformly over all block shapes, arbitrary mixing of the ancillary and data wires, and frame choices. If a coherent combination of such vectors (each with an independent Clifford and block partition) approximates \(|\Phi\rangle\) to Euclidean error \(\eta<1\), its total absolute coefficient weight is at least \( (1-\eta)2^{\,n/6-O(b+1)}\). This is weight, not a bound on the bare number of terms with arbitrary coefficients. The field family can be followed by its inverse preparation and a deterministic output, so it is a physical cut of a bounded-error circuit with a proper readout, not a rescaled exponentially small amplitude. That particular circuit is nevertheless easy to simplify; the proof only rejects a ubiquitous small-block Clifford **state** language, not alternative representations, recompilation, or simulation of its decision bit.

The stable extension in Section 1 and this counterexample distinguish two tasks: when suitable frames really exist the simulator does not need to guess the block vectors, but the compact state promise cannot be assumed for general circuits. Nothing here settles \(P=BQP\).

**Checks.** Run `python3 verify_factor_clifford_frame_blocks.py` without `-O`, next to the existing central-Pauli checker it imports for signed Clifford arithmetic. The exact checks cover 350 complex framed local observables against dense states, every nonzero shift and all Walsh coefficients in dimension eight, exact radical-polynomial membership for all 65,280 shift–point pairs there, 64 dimension-sixteen rank instances, and twelve Clifford-transported clean-ancilla marginals with zero, one and two local code constraints.
