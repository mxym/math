# Deterministic gap-free simulation from an approximate stabilizer trajectory

This is a restricted ordinary circuit result. No oracle, intermediate frames, or Pauli-expectation gap is supplied. The method uses an explicit nonnegative Fourier quadrature for Bell differences, a robust binary span, and soft block truncation. The promise is a sufficiently small aggregate leakage into the complement of unknown stabilizer codes, not just small leakage for the final state. It does not solve P versus BQP.

## Theorem

Take \(n,T\ge1\). The input is a known stabilizer encoding and an explicit initial density matrix in at most \(k\) logical qubits. Each of \(T\) listed stages is a supplied Clifford followed by an exactly specified trace-preserving channel with Kraus operators given as finite Pauli sums. Coefficients are in the fixed field \(\mathbb Q(i,\sqrt2)\), with binary rational coordinates. This permits nonunitary channels and arbitrary Pauli weights, and imposes **no** bound on commutation syndrome rank or total number of terms beyond the explicit input size.

Let \(\rho_t\) be the exact physical state. Assume there exist unsupplied signed stabilizer groups \(S_t\) whose code projectors \(\Pi_{S_t}\) have dimension at most \(2^k\), and let
\[
 d_t^2=\operatorname{Tr}[(I-\Pi_{S_t})\rho_t],\qquad
 D=\left(\sum_t d_t^2\right)^{1/2}\le r_n:=\frac{1}{100\lceil\sqrt n\rceil}. \tag{1}
\]
There is no uniqueness or separation assumption on the \(S_t\). For any rational \(0<\zeta\le1\), a deterministic algorithm using bit time polynomial in the explicit input size, \(2^k\), and \(1/\zeta\) returns a sparse encoded density \(\widehat\rho_T\) with
\[
 \tfrac12\|\rho_T-\widehat\rho_T\|_1\le D+\zeta .
 \tag{2}
\]
It exactly evaluates any specified joint computational-basis marginal of the encoded density, giving the corresponding additive estimate of the true marginal. In particular this promises deterministic polynomial-time bounded-error decision when \(k=O(\log(\text{input size}))\). Sampling the encoded readout distribution requires classical random bits and has the usual additional prefix rounding error. Neither exact readout of the original state nor a relative approximation of rare events is asserted.

## 1. A positive finite quadrature for Bell differences

Let \(\chi\) be an exact normalized density with computational-basis support \(A\) of cardinality \(M\). Its Bell measurement on \(\chi\otimes\chi\) uses eigenvectors
\[
 |B_{x,z}\rangle=2^{-n/2}\sum_a (-1)^{z\cdot a}|a,a+x\rangle ,
\]
over binary vectors. With \(c_x(d)=\sum_{a+b=d}\chi_{a,b}\chi_{a+x,b+x}\), all absent entries zero, its probability is \(2^{-n}\sum_d c_x(d)(-1)^{z\cdot d}\). Each \(c_x(d)\) is real, by exchanging \(a,b\). The XOR of two independent such Bell labels has distribution
\[
 \pi(x,z)=2^{-n}\sum_d b_x(d)(-1)^{z\cdot d},
 \qquad b_x(d)=\sum_u c_u(d)c_{u+x}(d). \tag{3}
\]
This follows by orthogonality in the convolution over the second coordinate. All coefficients are accessible by polynomially many operations in \(M,n\), and \(x\) belongs to \(A+A+A+A\). Positivity of \(\chi\) gives \(\sum_{a,b}|\chi_{a,b}|\le M\), since \(|\chi_{a,b}|\le\sqrt{\chi_{a,a}\chi_{b,b}}\) and the trace is one. Every term of \(c\) is one ordered pair of entries with identical binary index difference, so
\[
 \sum_{x,d}|c_x(d)|\le M^2,\qquad \sum_{x,d}|b_x(d)|\le M^4. \tag{4}
\]

For \(0<\varepsilon_b<1\), construct a multiset \(W\) of binary \(z\)'s with all nonzero parity biases at most \(\varepsilon_b\). Explicitly choose \(F=\mathbb F_{2^h}\) of order at least \(n/\varepsilon_b\) and less than \(2n/\varepsilon_b\), and enumerate the points \(z_j=\operatorname{Tr}_{F/\mathbb F_2}(ab^j)\), \(0\le j<n\), for \(a,b\in F\). The nonzero parity polynomial has at most \(n-1\) roots, and averaging over \(a\) kills the bias for every other \(b\). Field construction by searching irreducibles costs polynomial time in its order.

On every explicit pair \(x\in A+A+A+A,\ z\in W\), place weight
\[
 w(x,z)=|W|^{-1}\sum_d b_x(d)(-1)^{z\cdot d}.
\]
These weights are nonnegative **exactly**, even though their Fourier representation is signed. For every character \((x,z)\mapsto(-1)^{[g,(x,z)]}\), where \([\cdot,\cdot]\) is the binary symplectic pairing, the weighted sum differs from the true characteristic function by at most \(\varepsilon_b M^4\); apply the parity bias to each Fourier term using (4). This includes the zero character and the total weight. Normalizing thus makes the error at most \(3\varepsilon_b M^4\) if \(\varepsilon_b M^4\le1/4\). In particular it uniformly approximates the probability of **every** linear subspace, because its indicator is an average of such characters. The true and quadrature distributions need not be close in total variation.

Write \(\xi=1/(4000n)\). Choose \(\varepsilon_b\) so the preceding character error is \(\le \xi/2\). Quantize the normalized weights by multiplying by a common integer \(R\), rounding each down and keeping that many occurrences. For \(J\) entries choose \(R\ge\max(2000n,4J/\xi)\). The empirical distribution \(\nu\) of the remaining multiset has \(N\ge1000n\) points and subspace-probability error \(\le\xi\) relative to \(\pi\). Indeed at most \(J/R\) total mass was dropped before renormalization, which bounds the normalization's total-variation change. Distinct grid entries with the same point are counted with multiplicity.

## 2. Robust span and an unknown stabilizer code

Let \(v\) be a unit purification of \(\chi\), and \(S\) any signed stabilizer group with \(\mu=\|(I-\Pi_S)v\|^2\). Use \(S^\perp\) for the symplectic annihilator of its unsigned binary labels. One has
\[
 \pi(S^\perp)\ge(1-\mu)^4,\qquad
 \mathbb E_{\pi}(-1)^{[g,(x,z)]}=(\operatorname{Tr} P_g\chi)^4. \tag{5}
\]
For the second identity, a Bell character is the eigenvalue of \((-1)^{x_g\cdot z_g}P_g\otimes P_g\) on the Bell state, for the canonical Hermitian representative \(P_g\); the sign cancels after taking the XOR of two independent labels. For the first identity, view the XOR measurement on four purified copies. Its good-event projector is identity on the fourfold tensor code: each \(g\in S\) has its Pauli sign raised to the fourth power, so each syndrome character is \(+1\) on that code. Its good probability is at least the squared norm of the fourfold code projection, namely \((1-\mu)^4\). This argument remains valid for mixed \(\chi\). In particular the bad probability is at most \(4\mu\).

Here is a robust span extraction on the explicit multiset. Put \(b=1/(200n)\); remove a vector basis of the current span \(\lfloor bN\rfloor+1\) times, using disjoint occurrences. Let \(L\) be the span of the points remaining. Its empirical mass before removal is at least \(1-2n(b+1/N)\), since there were at most \(2n\) occurrences per basis. Whenever \(\nu(S^\perp)\ge1-b\), at least one removed basis contains **no** outlier, as there are at most \(\lfloor bN\rfloor\) outliers. The final \(L\) is inside that previous span, so \(L\subseteq S^\perp\). This conclusion holds simultaneously for every such \(S\). An empty basis causes no difficulty.

By the uniform quadrature error, \(\pi(L)\ge1-2n(b+1/N)-\xi>0.98\). For any \(g\in G:=L^\perp\), (5) therefore gives \((\operatorname{Tr}P_g\chi)^4\ge2\pi(L)-1>0.96\). The binary group \(G\) is isotropic: if two corresponding Paulis anticommute, the sum of their squared expectations is at most one by squaring any real linear combination of the two operators. If \(\nu(S^\perp)\ge 1-b\), then \(G\) contains every unsigned label of \(S\), and has dimension \(\ge n-k\) when the witness has width \(\le k\). No optimization over codes, testing exponentially many Paulis, or sampling is needed. We can choose arbitrary consistent signs of a basis of \(G\) for a common Clifford diagonalization. The signs of \(S\) only select which of its syndrome bins may be occupied.

## 3. Online sparse compression

Maintain one Clifford frame and a subnormalized density supported on a polynomial list of its computational-basis labels, including their coherences. Initially the known code gives at most \(2^k\) labels. A supplied Clifford simply transports the frame. In that frame each Pauli is a signed monomial matrix (with powers of \(i\)); each Kraus term shifts the old list by one known binary vector. Thus the whole channel applied to the maintained density gives another exact, explicitly sparse, subnormalized \(\sigma_t\), with support multiplied by at most the number of supplied terms. For extraction in Sections 1–2 use the normalized \(\chi=\sigma_t/\operatorname{Tr}\sigma_t\) in the current frame, not an exponentially large physical matrix.

For clarity use purifications \(u_t,q_t\) of \(\rho_t,\sigma_t\): \(u_t\) follows the true dynamics, while \(q_t\) follows the same step isometry from the previous filtered vector \(z_{t-1}\). Environments are retained only in the proof. Let \(e_{t-1}=\|u_t-q_t\|\), equal to the preceding step's error. If \(e_{t-1}\le 1.5r_n\), then, for the unknown current \(S_t\),
\[
 \sqrt{\mu}\le\frac{d_t+e_{t-1}}{\|q_t\|}
      \le\frac{2.5r_n}{1-1.5r_n}.
\]
Thus \(\mu\le7r_n^2\), and \(4\mu+\xi<b\). The extracted \(G\) contains the unsigned labels of \(S_t\) and has rank at least \(n-k\). Since the representation is allowed to abort if \(G\) is not isotropic or its rank is too small, resources remain bounded off the promise.

Conjugate the commuting \(G\) to individual \(Z\)'s by a tableau frame update. Its simultaneous eigenspaces (syndrome bins) each have dimension at most \(2^k\). The \(S_t\)-code is a direct sum of some of these bins: its constraints are signed elements of the diagonal group, hence precisely linear syndrome equations. The number of its bins is at most \(2^k\) since the code dimension is at most \(2^k\). The restriction of \(u_t\) to the other bins has squared norm \(d_t^2\), with the environments tensored as spectators.

Set
\[
 h=\min(\zeta,r_n),\qquad
 \tau=\frac{h}{4T\,2^{\lceil k/2\rceil}},\qquad
 \kappa=\frac{h}{4T}.
\]
For each syndrome bin with mass \(p_j=\|(q_t)_j\|^2\), apply the scalar attenuation
\[
 \alpha_j=(1-\tau/\sqrt{p_j})_+ ,
\]
defined as zero when \(p_j=0\). Find just the bins \(p_j>\tau^2\) by prefix search: at each node of the binary syndrome tree, evaluate its mass, and prune at \(\le\tau^2\). Since the norm of \(q_t\) is at most one, there are at most \(1/\tau^2\) retained nodes at each depth. In every retained bin, keep all its at most \(2^k\) basis coordinates and all coherences between retained coordinates. Approximate each \(\alpha_j\) to absolute error \(\kappa\) by a dyadic number in \([0,1]\), choosing zero exactly for the pruned bins. Both sides of the density are filtered by this same diagonal operator; do not normalize during the iteration.

We give a squared error induction, rather than a triangle estimate adding all \(d_t\). Let \(A_t\) denote the union of the true code bins, and temporarily use the ideal real attenuations. On \(A_t\), the filter moves the vector by at most \(\tau\sqrt{2^k}\). Outside \(A_t\), for any one bin and \(0\le\alpha\le1\),
\[
 \|\alpha q-u\|^2
 =\alpha\|q-u\|^2+(1-\alpha)\|u\|^2-\alpha(1-\alpha)\|q\|^2
 \le\|q-u\|^2+\|u\|^2 .
\]
Summation over orthogonal bins bounds the new error by
\[
 e_t\le \sqrt{e_{t-1}^2+d_t^2}+\tau\sqrt{2^k}+\kappa .
\]
Here \(\kappa\) bounds the norm change from rounding the attenuations, since the filter is diagonal and \(\|q_t\|\le1\). The induction yields
\[
 e_t\le\left(\sum_{j\le t}d_j^2\right)^{1/2}+t(\tau\sqrt{2^k}+\kappa)
 \le D+h/2\le1.5r_n .
\]
It starts with zero error and follows by the triangle inequality on the two-component norm \(\sqrt{x^2+d_t^2}\). This validates the extraction at every stage. Finally normalize the maintained density once. Pure trace distance to the normalized simulator purification is at most the unnormalized vector error, by projecting the exact unit vector onto the line through the simulator; partial trace then gives (2).

## 4. Effective exact arithmetic

The only potentially huge objects in the proof, the actual quantum state and the purifying registers, are not formed. For a syndrome prefix projector in the current frame, fix two sparse basis labels \(x,y\). Expanding the product of the prefix's commuting Pauli projectors, the terms with matrix element from \(x\) to \(y\) are those whose binary \(X\)-mask equals \(x+y\). This is an affine system in the expansion bits. Each allowed term has phase \(i^{Q}\), where \(Q\) is a quadratic mod-4 polynomial with even cross coefficients (these products only introduce pairwise Pauli commutation phases). Exact evaluation reduces to a binary quadratic Gauss sum on the affine solution space. Between old and new frames, a Clifford basis matrix element is equally a normalized affine quadratic sum, by introducing one path bit per Hadamard gate and recording affine basis changes and phases of the Clifford gates.

Both Gauss sums can be evaluated in polynomial time by eliminating affine constraints first. For an odd linear coefficient, its variable's sum equals \(1+i^{\pm1}(-1)^{\ell}\) for affine binary \(\ell\); factoring the constant \(1+i^{\pm1}\) leaves a power of \(i\) with affine bit exponent and preserves mod-4 quadratic form. When all linear coefficients are even, the usual binary quadratic elimination uses a nonzero cross pair or a remaining linear term. Thus neither prefix mass evaluations nor the new sparse density entries require physical dimension \(2^n\). Partial computational-basis outcomes are handled by the same prefix-projector routine on the final sparse density.

Per stage the supported matrix size, number of terms in (3), small-bias order, multiset length, elimination work, and retained support are polynomial in \(n\), the previous stage's sparse input or the explicit coefficient list, \(2^k,T,1/h\). Crucially the **post-filter support bound** \(2^k/\tau^2\) is independent of the pre-filter support, so these bounds do not compound exponentially through the stages. Every retained state update is linear in the old matrix, with fixed-field Kraus coefficients, exact Clifford entries and rounded dyadic filter entries. A common denominator is obtained by multiplying the denominators of the finite supplied coefficients once per operation, and a power of two for Clifford/Gauss and dyadic factors. The state update heights therefore grow by the sum of polynomial per-stage budgets, not by repeatedly multiplying two independently large evolving objects. All transient Bell calculations use only a constant number of products of evolving coordinates and single normalizations. Fixed-degree algebraic comparisons, threshold tests and dyadic roundings take polynomial time. Abort before a zero normalization on off-promise instances.

## The missing Pauli gap is a real distinction

For example, fix width \(k=1\) and two physical qubits. For \(m\ge8\) let \(|\psi_m\rangle=c_m|0\rangle+s_m|1\rangle\) with \(c_m=(m^2-1)/(m^2+1)\), \(s_m=2m/(m^2+1)\). Take \(J=10\), \(\delta=s_{8\cdot 2^J}\), and prescribe stage states
\[
  |\psi_{8\cdot 2^{J-t+1}}\rangle\otimes|\psi_{8\cdot 2^J}\rangle,
  \qquad 1\le t\le J+1 .
\]
They are realized by rational rotations, first on both qubits and thereafter on the first qubit only. Freezing the second qubit at zero gives \(D=\sqrt{J+1}\,\delta< r_2\).

There is no common threshold \(0<a\le1/4\) that realizes the separated-trajectory promise of the companion result at this same width. Indeed any group with leakage amplitude \(\le a/2\) can use only the three positive diagonal nonidentity Paulis: one involving \(X\) or \(Y\) has absolute expectation at most \(2s_8<1/2\), and a negative diagonal one has nonpositive expectation. Its rank is at least one and its leakage amplitude is at least \(\delta\), so \(a\ge2\delta\). It must contain the second-qubit \(+Z\), or that omitted Pauli would violate the required outside amplitude \(\ge2a\). Let \(s\) be the first-qubit amplitude at the stage. If the first-qubit \(+Z\) is omitted, the outside bound requires \(s\ge2a\); if included, the leakage bound requires \(s\le a/2\). The \(s\)'s range from \(\delta\le a/2\) to \(s_8>a/2\) with consecutive increasing ratio \(<2\), so there is a stage with \(a/2<s<2a\). Both choices fail there. This small example separates the promises at fixed width; it is not a hardness example.

## Relation to prior work

- [Grewal, Iyer, Kretschmer, and Liang, *Efficient Learning of Quantum States Prepared With Few Non-Clifford Gates*](https://arxiv.org/abs/2305.13409) use Bell difference information and recover high stabilizer dimension from quantum copies. Here the Bell distribution is computed by classical finite quadrature from the current sparse state, and a robust **span containment**, not exact recovery of the witness, suffices.
- [Gu, Oliviero, and Leone, *Magic-Induced Computational Separation in Entanglement Theory*](https://arxiv.org/abs/2403.19610) consider exact and approximate stabilizer nullity; [Liu–Clark](https://arxiv.org/abs/2412.17209) use Clifford-augmented matrix product states and optimization-free disentangling. The condition here is leakage along an explicit circuit trajectory and does not require access to quantum copies or code witnesses.
- The trace-polynomial small-bias construction is the standard powering construction, as in [Alon, Goldreich, Håstad, and Peralta](https://johanhastad.se/almostindep.pdf). For binary quadratic descriptions of Clifford phases see [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125).
- The companion separated-trajectory theorem requires a Pauli gap and small syndrome rank, but handles larger leakage and recovers exact witness groups. The criterion here trades that gap and rank condition for \(D=O(n^{-1/2})\) with the explicit constant in (1). It never claims to identify the unknown groups.

The scopes are finite explicit circuits, additive error, and the stated uniform promise only. In particular even arbitrarily small inverse-polynomial leakage does not warrant arbitrary additive precision below that leakage; this theorem is not an FPTAS for the original density independent of its error floor.
