# Rank-splitting simulation in moving Heisenberg sector frames

**Result.** An explicit circuit has a deterministic nontruncating receiver if its true backward observables are block diagonal in supplied, possibly different, Clifford sector frames, with only \(k=O(\log N)\) active qubits per frame. The gates themselves need not preserve, or even sparsely mix, these sectors. For a stabilizer input in a definite sector the computation is exact. For an arbitrary stabilizer input, a known polynomial bound on the true Pauli \(\ell_1\) at the input cut suffices for deterministic additive approximation. No Pauli coefficients, computed observable columns, states, or stochastic oracle are given. Polynomial Pauli \(\ell_1\) **alone** is not shown to provide the moving frames.

This addresses the costly column-evaluation step of the [one-cut quadrature](FactorLowPauliColumnQuadrature.md) by a different form of exact compression. It is not the static [small gate-algebra symplectic rank](FactorPauliSymplecticRank.md): the supplied observables, rather than every gate, share the relevant sector structure, which can change at every primitive. The theorem is a uniform conditional simulation result, not a bound proved for all ordinary circuits.

## 1. Model and intertwiner

Let \(O_0=Z_{\mathrm{out}}\), and index the explicitly listed unitary gates in backward order:
\[
                    O_j=G_j^\dagger O_{j-1}G_j.
\]
At every cut supply a Clifford \(C_j\) and a computational split into a center address \(z\) and at most \(k\) active bits. The promise is that \(B_j=C_j O_j C_j^\dagger\) is block diagonal in the address, with Hermitian active blocks \(B_j(z)\). Neither the blocks nor their spectra are supplied. A separate label per cut can be used for the number of active bits. The native gates may be fixed finite bounded-local gates, or more generally be explicit finite Pauli sums in the fixed field \(\mathbb Q(i,\sqrt2)\); polynomial-bit coordinates are assumed. In the bounded-local case the Pauli lists are computed in constant dimension. The full \(G_j\) is unitary. The actual desired readout is \(\beta=\langle\psi|O_T|\psi\rangle\) for a specified stabilizer \(\psi\).

Write \(\Gamma_j=C_{j-1}G_j C_j^\dagger\), and for addresses \(z,z'\) let \(K_{z',z}=\langle z'|\Gamma_j|z\rangle\) denote its rectangular **active** block. The promised structure gives
\[
                B_{j-1}(z')K_{z',z}=K_{z',z}B_j(z),
             \qquad \sum_{z'} K_{z',z}^\dagger K_{z',z}=I.       \tag{1}
\]
The first identity is an intertwining, not an averaging formula for the expectation. The second follows from unitarity. A single address \(z\) may have exponentially many nonzero neighbors, and their blocks may all be singular.

## 2. Exact evaluation inside one chosen sector

A recursion node specifies \(j,z\) and a subspace \(S\) of the active space promised invariant under \(B_j(z)\). Its task is to recover the restriction of \(B_j(z)\) to \(S\). At the root use the full active space. A leaf \(j=0\) is explicit Pauli action. At an internal node start with \(S^0=S\); choose any address \(z_i'\) whose \(K_i=K_{z_i',z}\) does not vanish on \(S^{i-1}\). Set
\[
                     Y_i=K_i S^{i-1},\qquad
                     S^i=S^{i-1}\cap\ker K_i.
\]
Create a child \((j-1,z_i',Y_i)\), and keep filtering the residual \(S^i\) until it is zero. Equation (1) guarantees an available address for every nonzero residual. It also guarantees both invariances: the kernel of an intertwiner inside an invariant domain is invariant there, and the image is invariant under the target operator. **Rank is conserved across the children:**
\[
                                \sum_i\dim Y_i=\dim S .
\]
Thus at a fixed recursion depth at most \(2^k\) nonzero nodes are processed in total. This bound is independent of the number of addresses and of the smallest nonzero transition weight.

The restrictions returned by the children determine the parent's restriction uniquely. In reverse order of \(i\), suppose the action on \(S^i\) and the child's action \(A_i\) on \(Y_i\) are known. Recover the unique self-adjoint action \(X\) on \(S^{i-1}\) that extends the given restriction on \(S^i\) and satisfies \(K_i X=A_i K_i\). The true restriction supplies existence. If two choices differ by \(D\), then \(D\) vanishes on \(S^i\) and has range in \(S^i\); self-adjointness forces its range also to be orthogonal to \(S^i\), hence \(D=0\). This does not divide measurement probabilities or choose the largest-amplitude branch. It keeps all the active rank but only a small number of representative addresses.

## 3. Find addresses without listing them, and bound bit complexity

For a nonzero \(v\in S^{i-1}\), find one address \(z'\) for which \(K_{z',z}v\ne0\). Use a binary prefix search on the nonnegative quantity
\[
     \|\Pi_{\rm prefix}\,\Gamma_j(|z\rangle\otimes v)\|^2 .
\]
Its value is positive at the empty prefix; at least one child of a positive prefix stays positive. Compute it **exactly**, without any unknown \(B_j\). Decompose \(v\) on at most \(2^k\) active computational labels; expand the listed \(G_j\) as its short Pauli sum. The tested state becomes a sum of polynomially many explicit Clifford preparations applied to computational kets. Expand the squared norm into pairwise projected overlaps of those states. To compute one overlap, use the affine stabilizer supports of the two states, intersect them with the prefix equations, and sum their relative quadratic phase on the resulting affine space. This is polynomial-time binary Gauss elimination with fixed-field arithmetic. For example a variable with coefficient \(a\bmod4\) and even cross part \(2\ell\) sums to \(1+i^a(-1)^\ell\); for odd \(a\) this equals \((1+i^a)i^{-a\ell}\), and for even \(a\) it imposes an affine constraint. Repeating eliminates the sum. Fixed global Clifford phases can be kept by the same gate-list phase calculation. A coordinate of the selected block \(K\) is likewise a short sum of ordinary exact Clifford matrix elements. No enumeration of all nonzero addresses is required.

The algebra need not use repeated quotients with unchecked precision. To bound heights on a recursion path, write its current subspace as \(S=B E\), where \(B\) is a product of the selected rectangular \(K\)'s applied to a starting basis matrix, and \(E\) is a kernel of constraints in the **root** coordinates. A filter \(S\mapsto S\cap\ker K\) appends the constraint \(KBx=0\); forming a child left-multiplies \(B\) by the newly selected block. Thus all constraint rows are products of at most \(T+1\) block matrices, and there are polynomially many written rows per node and path. The algebraic bit lengths of these products and nullspace bases are polynomial in \(N,2^k\), by common denominators for fixed-field products and exact linear elimination. This tracks images and kernels without nested orthogonal-projector denominators.

At the end one may solve a **single** exact linear system for the coordinate action on each written node and nested residual subspace. Use fixed bases with Gram matrix \(H\) and impose \(HX=X^\dagger H\), the nested-subspace restriction equations, the block equations in (1) on the chosen domains, and the explicit leaf actions. These are real-linear equations in the fixed field coordinates and have the unique relevant restrictions proved above. Their total number, bit length, and solution time are polynomial in the explicit input and \(2^k\). This provides deterministic exact per-sector evaluation, including the cases of singular blocks and exponentially small nonzero transition strengths.

For a simple sharp branching illustration, let one active bit control a CNOT to a center bit, and between the two frames choose Hadamards on \(r\) other center bits. The observable \(Z\) on the active control remains block diagonal in both frames. Each input center address has \(2^{r+1}\) nonzero outgoing blocks, all rank one and split between the two active basis subspaces. Only two selected blocks are needed. Raw gate or frame symmetry does not make the address list small.

## 4. Physical averaging without sampling or rows of the original operator

The framed pure stabilizer input \(C_T|\psi\rangle\) has a uniform distribution on a computable affine center support \(z(u)\), with normalized stabilizer fibers \(|\phi_u\rangle\) of dimension at most \(2^k\). Obtain the affine description and fibers by restricting the standard stabilizer support and phase polynomial. Because \(B_T\) is block diagonal,
\[
                        \beta=\mathbb E_u
                  \langle\phi_u|B_T(z(u))|\phi_u\rangle .
\]
For each chosen \(u\) evaluate this scalar by the rank recursion. For the deterministic choice of \(u\), let \(L\) be a numerical upper bound on the actual \(\|O_T\|_{\mathcal P,1}\). Clifford conjugation preserves the bound. Every Pauli of \(B_T\) can contribute only with diagonal center factors (equivalently the others have zero coefficient); such a center phase is a binary character of \(u\). The expectation of an active Pauli in the conditional stabilizer fiber is either zero for every \(u\), or a constant unit phase times a binary character of \(u\). Indeed the conditional active support is a coset of the same linear subspace for all \(u\). An active Pauli either shifts outside that subspace or has a fixed translation in its free coordinates. Differencing the joint affine quadratic phase under that translation gives an affine parity in \(u\) and the remaining fiber coordinates; their uniform sum vanishes or leaves the claimed character. Hence the Fourier \(\ell_1\) of the scalar function of \(u\) is at most \(L\). Nothing is computed by expanding these Paulis.

Average over an explicit \(\epsilon/(2L)\)-biased multiset (for instance the finite-field trace construction in the [integration lemma](FactorLowPauliColumnQuadrature.md)). It has \(O((1+nL/\epsilon)^2)\) elements and produces absolute physical bias error at most \(\epsilon\). With a definite input address the mean is already one value and \(L\) is unnecessary. With general stabilizer input, polynomial \(L\) and \(2^k\) give deterministic polynomial time for a constant promise gap. This algorithm does not check the promised moving block diagonalities or the norm bound; it neither expects nor computes the Pauli spectrum of the true trajectory. In particular it does not replace small norm by a claim that it supplies these frames.

### Small norm does not by itself give exact sector frames

There are even Clifford+\(T\) gate lists with \(\|O_j\|_{\mathcal P,1}<2\) at every real primitive and **no** nonidentity Pauli commuting with the input-cut observable. First in the backward word spread the measured \(Z\) to \(Z^{\otimes n}\) by a Clifford parity calculation. Then on each site tilt its axis by small rotations about \(X\) and \(Y\), each of angle \(\delta=1/(100n)\). The intended final one-site axis has all three Pauli coordinates nonzero, and its \(\ell_1\) is at most \(1+2\delta\). Synthesize each site's complete one-qubit unitary to operator-norm precision \(\delta^2/100\), using a fixed Clifford+\(T\) alphabet with no extra qubits as in [constructive Solovay–Kitaev](https://arxiv.org/abs/quant-ph/0505030). The true final axis on each site still has all three coordinates nonzero and \(\ell_1\le1+3\delta\). Complete sites have this weak tilt, untouched sites have norm one, and the sole unfinished site has axis \(\ell_1\le\sqrt3\) at every primitive of its synthesis. By tensor multiplicativity, the full true norm is at most \(\sqrt3(1+3\delta)^n\le\sqrt3 e^{3/100}<2\). The support of the final tensor product contains every string in \(\{X,Y,Z\}^n\). Differences of two such labels that differ at only one site generate both local symplectic axes there; the labels span the full Pauli space. A Pauli commutes with the observable only if it commutes with every label of nonzero coefficient, so the commutant contains no such nonidentity Pauli. A Clifford sector center with any nonzero number of center bits would give a commuting Pauli. This is an obstruction to inferring **exact** frames, not to an approximation or to simulating these easy product observables.

**Remaining bridge.** A standard-BQP compiler preserving the decision gap into polynomially readable moving frames with \(k=O(\log N)\) and known polynomial input-cut Pauli norm would imply ordinary \(BQP\subseteq P\). An alternative is to derive such frames or a robust rank-limited substitute from the **full** polynomial-norm promise. Neither statement follows from the present result. Approximate diagonalities are not silently treated as exact intertwining; small absolute errors can be magnified when a selected block is singular or nearly singular. No complexity inference is made from the bounded arithmetic regressions.
