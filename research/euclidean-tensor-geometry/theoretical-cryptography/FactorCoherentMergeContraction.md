# Bounded coherent merges give a deterministic pure-input receiver

**Positive contraction theorem.** From an explicit list of bounded-local gates, compute one binary rank \(C\) counting which distinct Pauli phases can **coherently merge when the future computational support shrinks**. Under a known true all-cut Pauli \(\ell_1\) bound \(L\), the physical all-zero-input bias is deterministically estimable in
\[
                      \operatorname{poly}(N,L,1/\epsilon,2^C)
\]
bit time to additive \(\epsilon\). In particular \(C=O(\log N)\) and polynomial \(L\) give a deterministic polynomial-time algorithm for the usual acceptance gap. This does not require a small exact quotient width, a common symmetry, known coefficient tables or a normalized trace probe.

The mechanism is to perform the *signed* contractions on computationally unreachable directions **before** sparsification and charge only the binary rank of potentially coherent merges in the remaining Euclidean error. Below is a family whose exact intermediate quotient has \(2^n\) actual nonzero entries and whose individually tiny Pauli coefficients contribute a nonvanishing physical bias, but whose collision budget is zero. The theorem does not prove a logarithmic budget or an equivalent reordering for arbitrary low-norm circuits.

## 1. Gate-table subspaces

Use a specified signed output Pauli \(R_0\); an ordinary single output bit is the special case \(R_0=Z_{\rm out}\). A complete Clifford part immediately next to the output may first be propagated exactly into \(R_0\). Let \(r_0\) denote its unsigned Pauli label. The bounded-local, exactly unitary gates \(G_i\) have fixed-field coefficients (for example in \(\mathbb Q(i,\sqrt2)\)), supplied as a native gate table in **backward** order \(i=1,\ldots,T\). Each gate acts on at most a fixed number \(k_0\) of physical bits. Its short expansion as an operator (not as a superoperator) has a computable set \(A_i\subseteq\mathbb F_2^{2n}\) of nonzero Pauli labels. Use \(X(x,z)=x\) for the shift component. Define
\[
 \begin{split}
       F_i &= \operatorname{span}\{X(a): a\in A_j,\ j>i\},\\
       P_i &= \operatorname{span}\{a+b: a,b\in A_j,\ j\le i\},\\
       K_i &=\{(0,z): z\cdot f=0\ \text{for all }f\in F_i\}.
 \end{split}
\]
The same letter \(P\) in this display denotes a binary space, not one operator. All subspaces come from the written matrices by constant-size gate expansions and binary linear algebra. The \(F_i\) decrease, \(F_T=0\); the \(P_i,K_i\) increase, \(P_0=0\).

Before restrictions, the true \(O_i=G_i^\dagger O_{i-1}G_i\) has support in \(r_0+P_i\): any summand of a conjugation moves a label by \(a+b\) with \(a,b\in A_i\). Let \(\Pi_i\) project onto the span of \(\{|f\rangle:f\in F_i\}\). All gates remaining after cut \(i\) preserve this subspace and the initial ket is in it. In particular \(G_i\) preserves \(\Pi_{i-1}\) and is unitary there. Hence \(\bar O_i=\Pi_i O_i\Pi_i\) is obtained by exact conjugation of \(\bar O_{i-1}\) inside \(\Pi_{i-1}\), then restriction to the narrower \(\Pi_i\). At the end it is the scalar physical bias.

Use a binary basis of \(F_i\) to identify \(\Pi_i\) with an \(f_i=\dim F_i\) qubit space. A physical Pauli restricts to zero if its shift is absent from \(F_i\); otherwise it restricts to a signed logical Pauli, with shift given by the coordinates of \(x\) in \(F_i\) and phase character given by \(z\!\mid_{F_i}\). The sign is computed from its standard fourth-root Pauli phase. Therefore the restriction is an \(\ell_1\) contraction on Pauli coefficients even though several signed coefficients can sum coherently. In particular the promise \(\|O_i\|_{\mathcal P,1}\le L\) gives \(\|\bar O_i\|_{\mathcal P,1}\le L\). The \(\bar O_i\)'s need not be involutions.

## 2. The computed merge budget

Define
\[
 c_i=\dim(P_i\cap K_i)-\dim(P_i\cap K_{i-1}),\qquad
                         C=\sum_{i=1}^T c_i.                    \tag{1}
\]
When moving to \(F_i\), work inside the affine set \(r_0+P_i\) after conjugation by \(G_i\). Two different predecessor quotient labels can coincide in the new restriction only if their physical difference is in \(P_i\cap K_i\); they already coincided at the older quotient if their difference was in \(P_i\cap K_{i-1}\). Thus each successor coefficient is the signed sum of at most \(2^{c_i}\) old ones. Each old coordinate belongs to at most one such row (some are discarded), so its normalized-coefficient Euclidean map norm is at most \(2^{c_i/2}\). The bound is on **all possible written representatives**, and allows arbitrary complex phases internal to the preceding gate. On the quotient each surviving Hermitian Pauli is mapped with sign \(\pm1\).

For intuition,
\[
 C=\dim(P_T\cap K_T)
       -\sum_{i=1}^T
          \bigl(\dim(P_i\cap K_{i-1})-\dim(P_{i-1}\cap K_{i-1})\bigr).
\]
A phase already unobservable when it is created therefore does **not** count against \(C\). It is summed exactly at that same step; only a phase that could still be distinguished before a restriction can enlarge error. Also \(C\le\sum_i(\dim K_i-\dim K_{i-1})\le n\). This need not be equal to, or bounded below by, the maximum number of live shift directions. In particular, on a Pauli-rotation list whose axis span has injective \(X\) projection, one has \(C=0\) even with arbitrary repeated, noncommuting rotations. Injectivity is much stronger than local support and is not asserted for a general circuit.

## 3. Deterministic approximation with the physical normalization

Maintain sparse quotient coefficients, taking the exact restriction of \(R_0\) initially. To advance one step, use one physical representative for each stored quotient label, with phase corrected relative to its quotient basis. Choose lifts in \(r_0+P_{i-1}\) with \(x\in F_{i-1}\); an existing support representative always works, and one can also solve the corresponding affine linear equations. Conjugate each by the written **local** gate using its explicit Pauli transfer. This expands each entry to at most \(4^{k_0}\) terms. Aggregate the old-quotient coefficients (old basis \(F_{i-1}\)), then apply the exact signed restriction to \(F_i\), aggregating collisions **before** any numerical shrinkage. Subspace invariance makes conjugation of a representative agree with conjugation of its restricted action; expansions stay in \(r_0+P_i\). No \(2^{f_i}\)-dimensional matrix is formed.

On the new quotient apply Euclidean projection onto its coefficient \(\ell_1\) ball of radius \(L\), and then the pointwise soft threshold \(S_{\lambda_i}(z)=\operatorname{sign}(z)(|z|-\lambda_i)_+\), as in [constructive threshold propagation](FactorCriticalSoftThreshold.md). Even if the true \(\bar O_i\) has large exact support, projection only sorts the *written* coordinates. Write \(e_i\) for the Euclidean coefficient error. Conjugation inside \(F_{i-1}\) is a normalized Hilbert–Schmidt isometry; (1) multiplies squared error by at most \(2^{c_i}\). The projection fixes the true target \(\bar O_i\) and is nonexpansive. For any real true coordinate \(x\), soft threshold increases the squared distance to it by at most \(2\lambda_i |x|\). Therefore
\[
                      e_i^2\le2^{c_i}e_{i-1}^2+2\lambda_i L.
\]
For rational requested \(\epsilon>0\), choose
\[
                \lambda_i=\frac{\epsilon^2}{2TL\,2^{\sum_{j>i}c_j}}.
\]
Unrolling gives \(e_T\le\epsilon\); at the final zero-dimensional address space this is the actual bias error, with no factor from the pure input's global purity. The retained count is at most \(L/\lambda_i\le2T L^2 2^C/\epsilon^2\). All affine maps, phases and rank budgets are computable in polynomial bit time. The exact fixed-field arithmetic and common threshold divisors enlarge bit lengths only polynomially over \(T\) steps, as for the original two-threshold recurrence; \(\log(2^C)\le n\). Thus this is an explicit deterministic algorithm, not just an existence claim that hashed Pauli coefficients would suffice. As before, it uses the supplied true norm bound and does not certify that promise. In a fixed finite native list one may also exactly group a supplied block of gates on only \(O(\log N)\) sites and apply the same algorithm at block cuts, with polynomial extra matrix cost; the original all-primitive promise already covers those cuts.

## 4. Exponentially wide exact quotient and a real collective signal

For an explicit bounded-local variable-gate family, use a target \(t\), \(n\) control spectators \(s_j\), and \(n\) data bits \(d_j\). Start from the known Pauli \(Z_t\prod_j Z_{d_j}\), implementable by the initial backward Clifford parity block of a usual one-bit measurement. Use angle \(\theta=4\arctan(1/(4n))\), so the elementary rotation coefficients \(\cos(\theta/2),\sin(\theta/2)\) are rational. In backward order use \(n\) rotations about \(Y_t Z_{s_j}\), one each, then twice sweep the \(n\) axes \(X_{d_j}\) with the same sign and angle. Each gate is supported on at most two physical bits. Throughout, each adjoint increases the Pauli \(\ell_1\) by at most \(\cos\theta+\sin\theta\le1+\theta\), so a true all-cut bound \(L=27\) suffices (the total angle is at most 3).

All \(F_i\) omit the control spectators; the only diagonal differences in any \(P_i\) are on those spectators, since an even selection of target axes cancels both target coordinates and data axes are independent pure shifts. Thus \(P_i\cap K_{i-1}=P_i\cap K_i\) for every step, and \(C=0\). After the first data sweep the future still shifts every data bit, and the exact compressed operator has \(2^n\) distinct nonzero data terms. Its target-and-spectator factor has already been summed exactly to \(\cos(n\theta)\). The physical bias at the end is
\[
                                \cos(n\theta)(\cos(2\theta))^n.
\]
In the original uncompressed final Pauli series, the largest diagonal coefficient is \((\cos\theta)^n(\cos(2\theta))^n\); all other contributing control terms have even nonempty control support and each is \(O(1/n^2)\). The physical readout tends to \(\cos 1\), while that largest coefficient tends to 1, a constant aggregate discrepancy. This family just separates the theorem's resource from exact width and from looking at the large original terms. It is not a complexity hardness example.

In comparison with the [exact frontier quotient](FactorPauliFrontierQuotient.md), which counts all live classes, this receiver quantifies error in a possibly exponential quotient using only the coherent merge budget and the declared true norm. The open bridge is still to control that budget (or use some other local contraction) on **general** gate tables under the polynomial-\(\ell_1\) promise. The proof gives neither such structural implication nor \(BQP\subseteq P\). The companion regression independently checks exact restrictions of actual Pauli series, affine merge counts, the charged error recurrence, and the wide signed-tail family.
