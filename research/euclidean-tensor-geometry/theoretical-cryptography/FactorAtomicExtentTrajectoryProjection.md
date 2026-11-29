# Stable deterministic simulation of low-extent quantum trajectories

This is an ordinary, explicit-circuit theorem. The known data at each simulation stage are a short coherent sum of stabilizer states of the simulator, not a decomposition of the true state. An unknown low-extent condition on the true states suffices for quasipolynomial classical simulation, even if there is no single small stabilizer code containing the interesting part of any intermediate state.

The two ingredients are a deterministic classical **additive stabilizer overlap oracle** for an explicitly given sum of stabilizers, and approximate metric projection onto a convex atomic ball. Exact metric projections have an additive squared-error recurrence; blindly replacing a state with an arbitrary nearby low-rank approximation does not have that property.

## The theorem

Let the initial pure state be given as an exact sum of stabilizer states with sum of coefficient moduli at most a supplied rational \(C\ge1\). The input is a list of \(T\) explicit stages, each comprising a Clifford followed by a unitary written as a finite sum of Pauli words with binary coefficients in the fixed field \(\mathbb Q(i,\sqrt2)\). The number and weight of its Pauli terms are unrestricted beyond the explicit input size. Define the balanced atomic ball
\[
 K_C=\left\{\sum_j c_j s_j:\ s_j\ \text{unit stabilizer states},\ \sum_j|c_j|\le C\right\}.
\]
The vectors in \(K_C\) need not have unit norm. For the true pure state \(u_t\) after a stage, let \(d_t=\operatorname{dist}(u_t,K_C)\) in the Euclidean Hilbert norm. Assume
\[
 D=\left(\sum_{t=1}^T d_t^2\right)^{1/2},\qquad D+\zeta\le 1/2
\]
for a rational precision input \(0<\zeta<1/2\). No witnesses for the distances are supplied.

There is a deterministic classical simulation returning a normalized pure-state description as a stabilizer sum, within trace distance \(D+\zeta\) of \(u_T\). The bit time is
\[
 \operatorname{poly}(N)\,
     \exp\!\bigl(O(\log^2(2+N C/\zeta))\bigr),                 \tag{1}
\]
where \(N\) is the explicit input size, including \(T,n\). The number of terms in the pre-normalized output is polynomial in \(C,T,1/\zeta\). Every specified joint computational-basis marginal of the output is exactly evaluable in polynomial additional time in that representation, and estimates the actual marginal within \(D+\zeta\). This is a deterministic quasipolynomial rather than polynomial time bound when \(C\) and \(1/\zeta\) are polynomial in the input. Output sampling uses classical randomness, and no relative approximation for rare true events is claimed.

The same model permits a supplied trace-preserving channel with explicit Pauli-sum Kraus operators, **provided the low-extent condition is imposed on the specific joint purified trajectory** obtained by adjoining standard basis Kraus-index registers at each step. An initial purification must be supplied in the same encoded form. The predicted system marginals then satisfy the same additive guarantee. Low extent of the system marginal alone does not supply this hypothesis.

## 1. Exact operations on sparse stabilizer sums

Retain each stabilizer state with an explicit Clifford preparation and a tracked phase. Two such states have a polynomial-time exact overlap in the fixed field: their overlap is a computational matrix element of a Clifford. Inserting a specified computational-prefix projector between them is likewise polynomial. Both statements follow by writing one binary path variable per Hadamard gate. Computational wires become affine binary functions, while phase powers of \(i\) are quadratic modulo four with even cross coefficients. Equalities specifying final output or an intermediate measured prefix are affine constraints. For a cross-prefix term one can sum two Clifford paths jointly, equating their output labels and assigning the measured prefix. The resulting binary quadratic Gauss sum is exactly computable by elimination. An odd linear coefficient permits summing its variable with factor \(1+i^{\pm1}\) and a remaining affine parity phase; when the remaining phase is real, use a quadratic pair or linear cancellation. This gives the same polynomial arithmetic for the norm of any prefix projection of a coherent stabilizer sum by pairwise expansion. In particular cross phases are not dropped.

Conjugating a stabilizer state or multiplying by one Pauli preserves the class and updates the preparation exactly. Every stabilizer vector in a computational frame has an affine binary support of size \(2^b\), with coefficient magnitude \(2^{-b/2}\) on the support and phases given up to a global phase by a quadratic modulo four with even quadratic terms. Conversely every such affine quadratic vector is a stabilizer state: prepare a uniform superposition on the free binary coordinates, apply phase and controlled-phase gates in those coordinates, and use an affine Clifford encoding. Restricting to an affine subspace of the support and renormalizing remains in this class. These are the standard affine stabilizer descriptions, e.g. [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125).

## 2. An additive classical oracle for the entire stabilizer atom set

Suppose \(q=\sum_{j=1}^J a_j s_j\) is the current exact sum, \(\sum_j|a_j|\le A\), \(A\ge1\). Given \(0<\epsilon\le1\), we find a stabilizer with absolute correlation at least
\[
 \max_s|\langle s,q\rangle|-\epsilon .
 \tag{2}
\]
The runtime is \(\operatorname{poly}(N',J)\exp(O(\log^2(2+A/\epsilon)))\) for the explicit input length \(N'\). Zero may be used as the reported optimum estimate when all correlations are below the threshold; the returned atom itself can be arbitrary if the additive guarantee is then vacuous.

If the list is empty, return the computational all-zero atom. Otherwise set \(B=\min(n,\lceil 2\log_2(2A/\epsilon)\rceil)\). If \(s_*\) has correlation greater than \(\epsilon/2\), some supplied anchor satisfies
\[
 |\langle s_*,s_j\rangle|\ge \epsilon/(2A).
\]
In the Clifford frame where \(s_j\) is the computational all-zero basis ket, this is a nonzero zero-coordinate amplitude of \(s_*\). Therefore its **entire** affine support has dimension at most \(B\). Apply this argument to a maximizing atom when its maximum is nontrivial. We will try all supplied anchor frames; the useful one is not known.

In each anchor frame collect all heavy coordinates \(x\) of \(q\), meaning \(|q_x|>b_0=\epsilon/(8\,2^{\lceil B/2\rceil})\). Use deterministic binary prefix search on squared mass: an insufficient-mass prefix cannot contain a heavy coordinate. There are at most \(A^2/b_0^2\) surviving prefixes per depth since \(\|q\|\le A\). The prefix tests use the exact cross effects in Section 1; no sampling is needed.

Consider the support \(V\) of the maximizing atom in a useful anchor. It must meet the heavy set if the optimum is greater than \(\epsilon/2\), because otherwise its whole overlap is at most \(b_0\sqrt{|V|}\le\epsilon/8\). Let \(W\) be the affine span of the heavy points that lie in \(V\). Then \(W\subseteq V\). Removing \(V\setminus W\) loses at most \(\epsilon/8\) **in complex amplitude**, and renormalizing the restricted atom multiplies the remaining magnitude by a factor at least one. Thus this restricted stabilizer already witnesses all but \(\epsilon/8\) of the optimum. The sign of the discarded part is immaterial to the triangle bound.

Enumerate all affine spaces spanned by at most \(B+1\) of the heavy points, and all allowed quadratic phase polynomials on the resulting coordinates. Evaluate every such normalized candidate against the **whole** \(q\), not just the heavy coordinates. The enumeration includes the required restriction to \(W\); if the optimum was at most \(\epsilon/2\), any atom already satisfies (2). The number of phase choices is \(2^{O(B^2)}\) and the number of coordinate tuples is at most \((1+A^2/b_0^2)^{B+1}\) per anchor. This proves the time bound. All comparisons can be made on squared moduli in the fixed real subfield, avoiding algebraic extension. This procedure is a deterministic additive *single-atom* oracle, not an improper learner.

## 3. Stable projection and implementable optimization

Treat the complex Hilbert space as a real Hilbert space when projecting onto \(K_C\). It is compact and convex: it is the convex hull of all unit-phase versions of the finitely many stabilizer rays, scaled by \(C\), together with zero. Write \(p=\operatorname{proj}_{K_C}(q)\), \(w=\operatorname{proj}_{K_C}(u)\). The variational inequality \(\operatorname{Re}\langle q-p,w-p\rangle\le0\) gives
\[
 \begin{split}
 \|q-u\|^2
 &=\|p-u\|^2+\|q-p\|^2+2\operatorname{Re}\langle q-p,p-u\rangle\\
 &\ge\|p-u\|^2+\|q-p\|^2-2\|q-p\|\,\|w-u\|\\
 &\ge\|p-u\|^2-\operatorname{dist}(u,K_C)^2 .
 \end{split}                                                  \tag{3}
\]
This is the source of the squared accumulation and does not require \(u\in K_C\).

To approximate \(p\) with a short sum, minimize \(g(z)=\frac12\|q-z\|^2\) over \(K_C\) by conditional-gradient (Frank–Wolfe) updates from \(z_0=0\). At step \(i\), use Section 2 for the residual \(q-z_i\), and rotate and scale the returned stabilizer to \(s=C\nu s_{\rm atom}\), with \(|\nu|\le1\), to make it an additive \(\eta\)-accurate linear minimizer for \(\operatorname{Re}\langle z_i-q,s\rangle\). For example use an atom-correlation error \(\eta/(4C)\), and approximate the maximizing phase by a complex dyadic number inside the unit disk with phase-vector error at most \(\eta/(4C(1+\|q-z_i\|))\). Such a number is obtained by approximating the unit phase and shrinking the resulting approximation slightly into the disk; a zero correlation needs no phase calculation. Then set \(z_{i+1}=(1-\gamma_i)z_i+\gamma_i s\), \(\gamma_i=2/(i+2)\). Its coefficient sum is at most \(C\) at every step, hence the residual expansion is also bounded.

As the diameter of \(K_C\) is at most \(2C\),
\[
 g(z_{i+1})-g(p)
 \le (1-\gamma_i)[g(z_i)-g(p)]+\gamma_i\eta+2C^2\gamma_i^2 .
\]
It follows by induction, starting after the first update, that this objective gap is at most \(\eta+8C^2/(i+2)\). The exact projection inequality also gives \(g(z)-g(p)\ge\frac12\|z-p\|^2\) for \(z\in K_C\). To achieve vector error at most \(b\), take \(\eta=b^2/8\) and at least \(64C^2/b^2\) stages of this optimization. The stored result has at most one term from each step and coefficient sum at most \(C\).

In the circuit simulation take \(b=\zeta/T\) when \(T\ge1\). If the maintained vector is \(z_{t-1}\), form \(q_t=U_tz_{t-1}\) exactly, then use the approximate projection above to obtain \(z_t\). Since \(U_t\) is isometric, (3) yields
\[
 e_t=\|u_t-z_t\|\le\sqrt{e_{t-1}^2+d_t^2}+b
      \le \left(\sum_{j\le t}d_j^2\right)^{1/2}+tb .
\]
This starts with \(e_0=0\). Normalizing once at the end is safe: the pure trace distance to the normalized vector is the Euclidean distance from \(u_T\) to the complex line through \(z_T\), at most \(e_T\).

## 4. Uniform bit cost and mixed channels with a specified purification

After consolidating Pauli labels, a unitary expansion with \(K\) terms has sum of squared coefficient moduli one by Hilbert–Schmidt orthogonality, so its coefficient sum is at most \(\sqrt K\). The residual given to the oracle thus has an explicit list of polynomial length and coefficient budget \((\sqrt K+1)C\). A rational upper bound such as \((K+1)C\) suffices. In the channel extension the canonical dilation adds computational-basis Kraus labels, which are stabilizer states; trace preservation likewise gives sum of squared coefficients one across the list of all Kraus terms. The environment size is at most the sum of the binary label widths. Each intermediate use of the oracle therefore has the stated quasipolynomial bound.

The update of stored coefficients is linear with supplied fixed-field coefficients, fixed-field Clifford phases, rational \(\gamma_i\), and dyadic \(\nu\) of polynomial bit precision in the number of executed steps and logarithmic tolerance. A common rational denominator grows by multiplying finite supplied and update denominators, adding their bit lengths. Transient inner products and cross-prefix effects involve only fixed-field arithmetic and products of pairs of stored coordinates, so they do not feed increasing algebraic degrees into later state descriptions. Exact comparisons and dyadic phase approximations are polynomial per local arithmetic operation. Combining the polynomial iteration count and the oracle yields (1). Final output probabilities are ratios of two exactly evaluable pairwise expressions; the vector normalization need not be written as an additional field square root. For the channel extension trace out the environments after the error argument and use contractivity.

## 5. Connection to approximate stabilizer rank and prior work

The stabilizer extent of a unit vector is the square of its minimum coefficient sum. [Sinha–Lovitz](https://arxiv.org/abs/2610.06819) show extent at most \(2^{O(\sqrt{r\log(r+1)})}\) for rank at most \(r\). Thus the theorem applies to approximate low-rank trajectories with witnesses of norm at most one when their squared distances sum to a small budget. In particular ranks \(O(\log^2 N/\log\log N)\) fit a polynomial coefficient budget and the deterministic quasipolynomial conclusion. The rank-to-extent bound is used here as an existing theorem; this note does not claim a new estimate for it.

[Bravyi et al.](https://quantum-journal.org/papers/q-2019-09-02-181/) study sparsification of supplied low coefficient-sum decompositions. Here no true-state decomposition is known, the procedure classically approximates a metric projection at every stage, and the projection proves stable global error. [Arunachalam–Dutt](https://arxiv.org/abs/2606.07425) and the [algorithmic PFR work](https://arxiv.org/abs/2609.20771) give related agnostic or bounded-extent **quantum-copy** learning algorithms. An improper learned hypothesis does not by itself give the additive single-stabilizer linear oracle needed for the constrained projection above. Conversely the classical oracle here starts with an explicit sparse stabilizer sum, not copies of an unknown input.

This promise can differ substantially from low code width. Start from \(|+\rangle|0^n\rangle\) and apply a controlled Hadamard from the first qubit to each work qubit, one stage at a time. Every state is a superposition of two stabilizer vectors with coefficient sum \(\sqrt2\), and each gate has a fixed-size Pauli expansion. The final state is \((|0\rangle|0^n\rangle+|1\rangle|+^n\rangle)/\sqrt2\). For any nonidentity Pauli, the sum of its two diagonal branch expectations has magnitude at most one: nontrivial work axes cannot stabilize both branches, and the two signs of the control-only \(Z\) cancel. Each cross-branch work amplitude is at most \(2^{-n/2}\) by direct product evaluation. Hence every nonidentity expectation has magnitude at most \(1/2+2^{-n/2}\). Any code imposing even one nontrivial signed Pauli has mass at most \(3/4+2^{-n/2-1}\). The constant-leakage small-width promise thus fails at this endpoint for large \(n\), while this bounded-extent theorem has zero intrinsic leakage. This is a strict structural example, not a hardness claim. The runtime remains quasipolynomial in general and no unrestricted P versus BQP conclusion follows.
