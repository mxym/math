# Closed Pauli padding cannot reset the paired CCZ interface and keep its spectrum sparse

The [universal transfer normal form](FactorTransferMaskSampler.md) preserves the ideal decision gap but may spread a terminal readout over exponentially many physical fault characters. This note tests a potential repair: replace its independent transfer errors by a cleverly correlated logical identity gadget, so that the paired data still reset to an easily propagated \(X\)-diagonal state without spreading the terminal signal. The answer is negative for the precisely stated interface, including approximate joint reset at constant trace error.

## 1. A closed identity gadget and its translation law

A **closed Pauli pad** has independent fresh physical Hadamard \(Z\)-fault bits, a fixed computational-basis ancillary input, and only the explicit real primitives \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\), with some wires retired at the end. For every fixed physical mask \(w\), its logical channel on the retained wires must act as the same specified Pauli \(Z^{z(w)}X^{x(w)}\) on all input states, with the all-zero mask implementing identity. The gadget has no access to earlier masks or an external nonlinear classical control. No assumption that \(x(w)\) itself is linear is made.

With all fresh masks uniform, the distribution of \(x(w)\) is uniform on a binary **linear** subspace \(R\). To prove this, apply the gadget to a logical computational zero. Each fixed mask gives the basis output \(x(w)\) by the Pauli hypothesis. Alternatively average the mask at each Hadamard in chronological order: the Hadamard followed by full output dephasing replaces its acted-on bit by a new independent fair bit in an otherwise diagonal state. The other primitives act on the diagonal distribution by affine updates or do not change it. Thus the retained distribution is uniform on the affine image of a list of independent fair bits. This image contains zero because the ideal gadget is identity, so it is linear. Tracing retired wires just projects this affine image. In particular a highly nonuniform mixture of an almost-always fault-free logical branch with a broad rare branch cannot arise as an arbitrary proposed \(X\)-translation law in this model.

## 2. The exact conditional reset distance

Use \(n=3m\) initial \(|+\rangle\) wires, with the usual exposed preparation faults, and apply CCZ on each disjoint triple. Write \(F(a)=\sum_j u_jx_jy_j\). At zero relative mask shift, the shared uniform-mask pair in coordinates \((a,d)=(x,x+y)\) has \(d\) uniform, and conditioned on \(d\) its base is the pure real quadratic phase state
\[
         |\phi_d\rangle=2^{-n/2}\sum_a(-1)^{F(a)+F(a+d)}|a\rangle.
\]
This is the same physical prefix studied in [the reference-frame limit](FactorPairedReferenceLimit.md). Let \(B_d\) be the alternating polar matrix of the quadratic and put \(W_d=\operatorname{im} B_d\). In the \(X\)-eigenbasis the support of \(\phi_d\) is an affine coset \(E_d\) of \(W_d\), and all its nonzero coordinates have the same absolute value, by the quadratic Walsh formula.

Apply a closed Pauli pad, with the same fresh mask in the two copies. At fixed \(d\), the common \(X^{x(w)}\) translates the base while leaving \(d\) unchanged, and the two \(Z\)'s contribute only a phase depending on \(d\). Thus the conditional density is the mixture of \(X^x|\phi_d\rangle\) for uniform \(x\in R\). Translation multiplies an \(X\)-basis coordinate \(e\) by \((-1)^{x\cdot e}\). Two such state vectors are equal up to phase iff the two translations have the same restriction as a linear functional on \(W_d\); otherwise their inner product is zero by summing the nontrivial character over \(E_d\).

Let \(r_d=\dim W_d\), let \(s_d\) be the rank of the restriction map \(R\to W_d^*\), and set \(v_d=2^{s_d-r_d}\). The mixed state \(\rho_d\) is the normalized projector onto the \(2^{s_d}\) orthogonal orbit states for these restrictions. Let \(P_d\) denote that support projector. Each \(X\)-basis cell in \(E_d\) has \(\langle e|P_d|e\rangle_X=v_d\), and the other cells have zero. Hence any normalized \(X\)-diagonal state meets \(P_d\) with probability at most \(v_d\), whereas \(\rho_d\) meets it with probability one. The uniform \(X\)-diagonal state on \(E_d\) attains the resulting trace distance \(1-v_d\): it is maximally mixed on a \(2^{r_d}\)-dimensional support containing that of \(\rho_d\), so their eigenvalues give that distance. Here trace distance is \(\tfrac12\|\cdot\|_1\).

This proves the exact conditional formula
\[
                            \min_{\sigma_d\ \text{\(X\)-diagonal}}
              \tfrac12\|\rho_d-\sigma_d\|_1=1-2^{s_d-r_d}.      \tag{1}
\]
Phase-only identity gadgets have \(R=0\), so they do not remove the conditional quadratic state. If one asks for distance strictly below \(1/2\) on **every** \(d\), the integer rank gap in (1) forces \(s_d=r_d\) for all \(d\), equivalently \(R^\perp\cap W_d=0\) for all \(d\). For a single nonzero difference on a triple, \(W_d=d^\perp\) in that triple, and \(W_0=0\). Across disjoint triples their direct sums cover every vector as the block differences vary: for any nonzero specified component choose a nonzero perpendicular difference on that block. Therefore \(R^\perp=0\) and the full logical \(X\)-pad must be uniform. The conclusion concerns the joint law, not just uniform marginals on individual wires.

## 3. An average joint-reset versus terminal sparsity tradeoff

A compiler might only require the whole classical-quantum state after the pad to be close to some state \(X\)-diagonal on the base conditioned on its displayed difference. Allow an approximant to use **any** probability law \(p_d\) on \(d\). Let \(q\) be the dimension of the projection of \(R\) onto the \(2m\) control coordinates \(x_j,y_j\) (the non-probe wires). Write \(V\) for the coordinate subspace of directions supported only there. Restricting \(R\) to test functionals on \(W_d\cap V\) has rank at most \(q\), since these tests depend only on the control projection. Thus
\[
            r_d-s_d\ge\dim(W_d\cap V)-q,\qquad
            v_d\le 2^{q-\dim(W_d\cap V)}.
\]
On each triple with a uniform difference: \(W_d\cap V\) has dimension zero if \(d=0\), two if \(d=e_u\), and one on the other six cases. Independence of the uniform difference blocks gives
\[
                     \mathbb E_{d\ \mathrm{unif}} v_d
                   \le 2^q\left(\frac{17}{32}\right)^m.        \tag{2}
\]
Indeed its factor is \(1/8+(1/8)2^{-2}+(6/8)2^{-1}=17/32\).

For a joint approximant, measure \(d\) and the test projector \(P_d\). The true law has only successful outcomes, with mass \(2^{-n}\) on each \(d\); the approximant's success at \(d\) is at most \(p_d v_d\). The overlap of the two measured laws is at most
\[
        \sum_d\min\{2^{-n},p_d v_d\}
       \le\sum_d\sqrt{2^{-n}p_d v_d}
       \le\sqrt{\mathbb E_{\rm unif}v_d}.
\]
Measurement cannot increase trace distance. If the approximant has trace distance at most \(\epsilon<1\), its overlap must therefore be at least \(1-\epsilon\), and (2) yields
\[
                           2^{-q}
              \ \le\ \frac{(17/32)^m}{(1-\epsilon)^2}.          \tag{3}
\]
This holds without assuming the approximant preserves the true difference probabilities.

Now place a second identical layer of CCZs after this same closed pad and read the parity of \(X_{u_j}\) on the probe wires, by ordinary terminal Hadamards and affine CNOTs if desired. The ideal circuit has output expectation \(+1\). At each fixed physical mask, move its logical Pauli through the second cubic layer. Apart from a Pauli, the combined phase is \(F(a)+F(a+x(w))\). Differentiating in each probe direction gives a linear form on the two control basis bits with coefficients the two corresponding \(X\)-fault bits of the pad. The initial state was an \(X\)-product (the preparation faults only change its signs), so the absolute parity expectation is one precisely when **every** control translation vanishes, and zero otherwise. Terminal probe-H faults and additional terminal Pauli signs do not change its square. Therefore the exact normalized scalar square mass is
\[
                             \mathbb E_w g(w)^2=2^{-q}.
\]
By Parseval and Cauchy–Schwarz, any selection of \(K\) physical Walsh coefficients with weights of magnitude at most one has sum in absolute value at most \(\sqrt{K\,2^{-q}}\). With (3), a fixed nonzero margin \(\gamma\) from such a sum requires \(K\ge\gamma^2(1-\epsilon)^2(32/17)^m\). This remains exponential for any fixed reset error \(\epsilon<1\) and fixed margin.

Thus neither correlated closed Pauli padding nor approximate reset of this full paired interface removes the spectral obstruction. Assumptions matter: the gadget must have a state-independent fixed-mask Pauli action, use independent fresh masks, and the approximant must reset the **whole conditioned base** to \(X\)-diagonal form. This does not rule out a state-dependent or non-Pauli rewrite, a circuit optimized to remove the displayed identity, a compact variable-polarization state representation, or an evaluator that never resets the intermediate state because it only needs the final scalar. It is not a lower bound against a general deterministic BQP simulation.

Run `python3 verify_factor_transfer_reset_tradeoff.py` in ordinary mode for exact finite orbit, projection and square-mass comparisons.
