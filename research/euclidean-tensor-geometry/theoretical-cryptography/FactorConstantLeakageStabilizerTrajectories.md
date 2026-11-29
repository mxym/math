# Constant aggregate leakage in gap-free stabilizer trajectories

This is a deterministic restricted simulation theorem for explicit circuits. It strengthens the [gap-free Bell-quadrature construction](FactorGapFreeStabilizerTrajectories.md): the permitted aggregate error is now a positive constant, independent of the number of qubits; circuit simulation no longer needs Bell distributions, small-bias sets, or subspace peeling.

The key static fact is that the Pauli labels one must retain in an unknown nearly occupied stabilizer code have only logarithmically many independent computational shifts **relative to the known sparse representation**. Their remaining phase masks are handled by an absolute-value bound on small conditional density blocks. Neither exact stabilizer recovery nor a Pauli gap is assumed.

## The result

Use the ordinary explicit circuit model of the companion note: a known initial stabilizer code and an explicit encoded density of width at most \(k\), followed by \(T\) listed stages on \(n\) qubits. Each stage is a given Clifford followed by a trace-preserving channel whose Kraus operators are given as finite Pauli sums. Entries have exact binary coordinates in the fixed field \(\mathbb Q(i,\sqrt2)\). Arbitrary weights and arbitrary commutation syndrome ranks of the Pauli terms are allowed.

Suppose there exist unsupplied signed stabilizer groups \(S_t\), with code projectors \(\Pi_{S_t}\) of dimension at most \(2^k\), such that the true states satisfy
\[
 d_t^2=\operatorname{Tr}[(I-\Pi_{S_t})\rho_t],\qquad
 D=\left(\sum_t d_t^2\right)^{1/2}\le1/4 . \tag{1}
\]
For rational \(0<\zeta\le1\) one can deterministically return a succinct density \(\widehat\rho_T\) satisfying
\[
 \tfrac12\|\rho_T-\widehat\rho_T\|_1\le D+\zeta, \tag{2}
\]
in bit time polynomial in the explicit input size, \(2^k\), and \(1/\zeta\). The algorithm exactly evaluates specified joint computational-basis marginals of the returned density. Thus the corresponding bounded-error decision task is in P for \(k=O(\log(\text{input size}))\) whenever the fixed promise margin about the threshold exceeds the leakage plus the chosen slack. For example, an input promise \(D\le 1/7\) lets the algorithm resolve \(2/3\) versus \(1/3\). For the whole range up to \(D=1/4\), a larger initial probability margin is needed. Encoded-output sampling uses classical randomness, and no relative accuracy for rare true events is implied.

## 1. A common commuting frame from a single sparse density

Let \(\chi\) be a normalized density with a known computational support of size \(M\). All labels below are in this basis. Write \(p(a)=\chi_{a,a}\), zero off support, and define the affinity for a binary translation \(x\) by
\[
 F_x=\sum_a\sqrt{p(a)p(a+x)} .
\]
A Pauli with computational shift \(x\) has absolute expectation at most \(F_x\): the formula for its expectation uses only the entries \(\chi_{a,a+x}\), bounded in modulus by \(\sqrt{p(a)p(a+x)}\) by positivity. Nonzero affinities can occur only on pair differences of the support. Estimate each such affinity to additive \(1/200\) by approximating its individual square roots to \(1/(200M)\), and take the span \(W\) of those shifts whose estimates are at least \(18/25\). This is exact binary elimination after fixed-precision comparisons. Every selected shift has true affinity at least \(143/200\); any physical Pauli of absolute expectation \(>29/40=18/25+1/200\) has shift in \(W\).

### The entropy bound on \(W\)

Let \(x_1,\ldots,x_b\) be an independent basis chosen from the selected shifts. Extend it to a binary coordinate basis. For \(A\sim p\) written in those coordinates, flipping bit \(i\) is translation by \(x_i\). Condition on all coordinates except \(i\); if the conditional bit probability is \(u\), the conditional overlap is \(2\sqrt{u(1-u)}\). Binary entropy obeys \(H_2(u)\ge4u(1-u)\). For instance, on putting \(r=1-2u\), the Taylor series for \(1-H_2(u)\) is an even-power series in \(r\) with nonnegative coefficients summing to one, hence it is at most \(r^2\). Endpoint values follow by continuity. Jensen gives
\[
 H(A_i\mid A_{-i})\ge F_{x_i}^2 .
\]
Conditioning reduces entropy, so the chain rule gives
\[
 b(143/200)^2\le\sum_{i=1}^b H(A_i\mid A_{-i})\le H(A)\le\log_2 M .
\]
In particular \(4^b\le M^4\), since \((143/200)^2>1/2\). There is no claim that every vector of \(W\) has high affinity. The rank argument uses only generators from the original list.

### Forget external phases, without losing commutativity

A binary linear change of computational basis, implemented by a Clifford of CNOTs and wire swaps, puts \(W\) on an internal register of \(b\) bits. Write \(y\) for the computational label of the remaining bits and \(\chi_y\) for the unnormalized diagonal block on the internal register at label \(y\). For every internal Hermitian Pauli \(P\) compute
\[
 B(P)=\sum_y|\operatorname{Tr}(P\chi_y)| .
\]
The list of \(4^b\) Pauli labels is polynomial. If the original Pauli has shift in \(W\), it becomes, up to sign, \(P\otimes Z^z\), so its absolute expectation is at most \(B(P)\) for **every possible external phase mask** \(z\). This avoids solving for \(z\).

All internal labels with \(B(P)\ge18/25\) commute pairwise. Indeed if \(P,Q\) anticommute then in each nonzero block the two normalized expectations have squared sum at most one: \((aP+bQ)^2=(a^2+b^2)I\). The weighted triangle inequality, with weights \(\operatorname{Tr}\chi_y\), gives \(B(P)^2+B(Q)^2\le1\). Two selected values therefore cannot anticommute. Take their binary span \(H\), choose arbitrary generator signs for its Clifford diagonalization, and adjoin all external \(Z\) labels. The resulting commuting binary group \(G\) contains **every physical Pauli label with absolute expectation \(>29/40\)**. Their signs need not agree with the arbitrary choices for \(G\); a signed subgroup instead selects a union of the simultaneous eigenspaces.

Consequently from a single sparse density we can find, deterministically in polynomial time, one common diagonalizing frame containing every code group whose stabilizers all exceed this threshold. The diagonalizing Clifford after the CNOT change acts **only** on \(b\) qubits. Even an arbitrary basis change there expands the support to at most \(M\,2^b\), since external labels are untouched. This lets us form all nonzero syndrome bins directly, rather than by a global prefix search.

## 2. Applying the frame without an accumulated multiplicative error

Maintain a subnormalized sparse density in one known Clifford frame. Initially its support has at most \(2^k\) labels. The supplied Clifford transports the frame for free at the tableau level. In that frame each Pauli is monomial, so the channel's Kraus sums expand the support by at most their total number of supplied terms. Denote the resulting density by \(\sigma_t\), before truncation. Apply the static extraction to its **normalized** density \(\chi=\sigma_t/\operatorname{Tr}\sigma_t\).

For analysis purify the true state and maintain the simulator's unnormalized purification using the same Stinespring isometries. At stage \(t\) denote the true unit purification by \(u\), the pre-filter simulator vector by \(q\), and the previous error by \(e=\|u-q\|\). Here \(q\) represents \(\sigma_t\). Treat all system projectors as tensored with the environment identity. There is a useful normalization inequality: write \(v=q/\|q\|\), choosing a global phase so that \(v=c u+s w\), \(c\ge0\), \(w\) a unit orthogonal vector. Then \(s\le e\) because the distance from \(u\) to the line through \(q\) is at most \(\|u-q\|\). Thus
\[
 \|(I-\Pi_{S_t})v\|\le d_t+e. \tag{3}
\]
The bound does not divide the error by \(\|q\|\).

Set \(h=\min(\zeta,1/100)\). We inductively have
\[
 e\le D_{t-1}+(t-1)\frac{h}{2T},
 \qquad D_{t-1}=\left(\sum_{j<t}d_j^2\right)^{1/2}.
\]
Indeed below we prove a squared-leakage update. Consequently \(d_t+e\le \sqrt2 D+h/2\le0.359\), by the two-variable Cauchy–Schwarz inequality. The normalized \(\chi\) gives expectation at least \(1-2(0.359)^2>29/40\) to every signed \(P\in S_t\), by (3) and containment of the code in its \(+1\) eigenspace. The static extraction therefore finds \(G\) containing all the unsigned labels of \(S_t\), so \(G\) has rank at least \(n-k\). Its simultaneous eigenspaces are bins of dimension at most \(2^k\), and the true \(S_t\)-code is the union of at most \(2^k\) bins. This union is not computed.

Let \(\tau=h/(4T2^{\lceil k/2\rceil})\) and \(\kappa=h/(4T)\). For each bin \(j\) of pre-filter mass \(p_j=\|q_j\|^2\), attenuate by \(\alpha_j=(1-\tau/\sqrt{p_j})_+\), zero if \(p_j=0\), using a dyadic approximation within \(\kappa\) in \([0,1]\) and selecting zero exactly whenever \(p_j\le\tau^2\). Filter **both sides** of the density; all retained coherences are kept. The bin count is at most \(1/\tau^2\), because the subnormalized simulator has norm at most one. Hence the retained support is at most \(2^k/\tau^2\), independent of pre-filter support.

On bins inside the true code the exact radial shrink moves \(q\) by at most \(\tau\sqrt{2^k}\). Outside them the exact state has squared mass \(d_t^2\). For one such bin and any \(0\le\alpha\le1\), the identity
\[
 \|\alpha q_j-u_j\|^2
 =\alpha\|q_j-u_j\|^2+(1-\alpha)\|u_j\|^2
       -\alpha(1-\alpha)\|q_j\|^2
\]
bounds the new squared error there by the old squared error plus \(\|u_j\|^2\). Combine orthogonal bins before adding the move on the true-code bins and the global norm error \(\kappa\) from dyadic rounding. The resulting error satisfies
\[
 e_{\rm next}\le\sqrt{e^2+d_t^2}+\tau\sqrt{2^k}+\kappa
 \le D_t+t\frac{h}{2T}.
\]
That is the induction, initially with zero error. The simulator vector has norm bounded away from zero on the promise; normalize only at the end. Trace distance of normalized pure states is the distance to the complex line, bounded by the unnormalized error, and partial trace is contractive. This gives (2), in fact with slack at most \(h/2\).

## 3. Bit complexity and scope

Support shifts, CNOT changes, and all internal Pauli expectations are exact binary/fixed-field computations. Computing the square-root affinity estimates uses only comparison of dyadic squares with the exactly stored positive products. Phase-blind block expectations use exact absolute values of real algebraic numbers of fixed degree. The Clifford which diagonalizes \(H\) is synthesized by binary symplectic elimination in \(b\) qubits; one can implement its entire action on the sparse list enlarged within those internal qubits, leaving external labels fixed. The next step can therefore use exact stored coefficients in the same fixed field. A tableau retains the full physical frame. Each stage's matrix update is linear on the old density, with exact finite Pauli, elementary Clifford, and dyadic coefficients, so common denominator exponents and coefficient heights grow additively by polynomial per-stage budgets. Work done on the normalized density is transient and its normalization is never fed into the stored state. The post-filter size cap prevents compounding pre-filter polynomial factors. Off-promise one can abort on excessively small rank of \(G\) or zero trace to enforce the same resource cap.

A computational-basis marginal in the final physical register is a joint commuting Pauli projector in the stored frame. For two explicitly stored basis labels, expand that product and restrict the expansion bits to the affine system whose total flip equals the desired difference of labels. The remaining phases are a mod-4 quadratic with even cross terms; elementary binary quadratic Gauss elimination evaluates the matrix element exactly in polynomial time. This is the same sparse readout routine as in the companion note, independent of the new compression. Normalizing and taking the matrix expectation hence gives exact encoded probabilities. Full encoded-output sampling by rounded conditional probabilities adds any desired \(\epsilon\) of total variation, at polynomial cost in \(\log(1/\epsilon)\).

The preceding two-qubit comparison family from the Bell-quadrature note also separates the regimes at the same fixed width: using \(J=5\) there gives \(D=\sqrt6\,s_{256}>1/(100\lceil\sqrt2\rceil)\) but \(D<1/4\), and still no joint threshold satisfies the separated-trajectory theorem at width one. The new guarantee is not for arbitrary circuits merely having a close final state, and does not settle P versus BQP.

## Relation to prior algorithms

- [Masot-Llima and Garcia-Saez](https://arxiv.org/abs/2403.08724) and [Tarabunga, Frau, Haug, Tirrito and Piroli](https://arxiv.org/abs/2411.05766) use stabilizer-frame representations or basis sparsity and provide related Clifford and Pauli update rules. The theorem here identifies a frame without being given any frame witness along the trajectory, under an aggregate approximate-code promise.
- [Liu and Clark](https://arxiv.org/abs/2412.17209) use Clifford-augmented matrix product states and optimization-free Pauli-string disentangling. Their supplied circuit criterion is different from the intrinsic leakage condition here.
- [Grewal, Iyer, Kretschmer and Liang](https://arxiv.org/abs/2305.13409), [stabilizer bootstrapping](https://arxiv.org/abs/2408.06967), and [Tang–Steckmann](https://arxiv.org/abs/2610.03307) treat learning models with access to quantum copies or measurements. This algorithm uses only the explicitly computed sparse density. Its goal is a common commuting extension for projection, not agnostic recovery of one best code.

No unconditional separation, generic speedup, or characterization of which unrestricted BQP programs satisfy (1) is asserted.
