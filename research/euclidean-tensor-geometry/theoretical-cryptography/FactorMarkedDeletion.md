# A specified gate deletion can reveal a BQP computation from a Pauli-light word

A readout-specific compiler may consider deleting a gate only if the **actual** fixed-input, fixed-output number changes little. The unrestricted test of this seemingly local condition can itself be as hard as quantum acceptance estimation. The example below has a known trivial unmodified output and certifiably low backward Pauli mass at **every native cut** of that unmodified circuit. The hardness is for one specified deletion, not for simulating that circuit or for finding an arbitrary simplification.

## 1. The test

The input to **marked deletion influence** is an explicit native Clifford+T word \(U\), a marked primitive or a marked contiguous block, and a designated single output qubit \(a\). The input state is \(|0^n\rangle\). Let \(U_{\setminus g}\) be obtained by replacing the marked gate or block \(g\) by identity and leaving **all other gates unchanged**, including the input preparation and final bit measurement. Put
\[
p(U)=\Pr[Z_a\text{ reports bit }1],\qquad
\Delta_g(U)=|p(U_{\setminus g})-p(U)|.
\]
The decision problem distinguishes \(\Delta_g(U)\le a_0\) from \(\Delta_g(U)\ge b_0\), with a gap \(b_0-a_0>0\) supplied or fixed. In the supplied-threshold version the gap is promised inverse polynomial in the input length. The unmodified mass promise below means the sum of absolute Hermitian Pauli coefficients of \(U_{\mathrm{suffix}}^\dagger Z_a U_{\mathrm{suffix}}\), at every individual native cut.

**Theorem.** The single-primitive test is PromiseBQP-complete under deterministic polynomial many-one reductions already under each of the following restrictions:
* the marked gate is one \(H\), \(p(U)=1/2\) exactly, unmodified Pauli mass is exactly \(1\) at every native cut, and \((a_0,b_0)=(1/5,3/10)\);
* the marked gate is one \(T\), \(p(U)=1/2\) exactly, unmodified Pauli mass is at most \(\sqrt2\) at every native cut, and \((a_0,b_0)=(1/8,1/5)\).

There is a further version for a contiguous gate block on **one** qubit with distance at most \(2\alpha\) from identity up to phase: for any fixed dyadic \(0<\alpha\le1/128\), take \((a_0,b_0)=(2\alpha/5,3\alpha/5)\). This version is also PromiseBQP-complete, with unmodified \(p(U)=1/2\) and unmodified native mass at most \(\sqrt3\). The construction and quantum gap test are uniform even for an inverse-polynomial \(\alpha\). The thresholds must scale with a perturbation that tends to zero; no nonvanishing absolute effect is claimed in that case.

## 2. The fixed input and exactly one primitive

Let \(C\) be any explicit native Clifford+T instance of circuit acceptance on input zero, with designated flag \(f\) and acceptance \(p_C\). Start an extra qubit \(a\) in a specified local state. Apply \(C\) on its own register, then a controlled-\(S\) gate from \(f\) to \(a\), then a short suffix entirely on \(a\), finally measuring \(Z_a\). No controlled version of \(C\), inverse \(C\), postselection, or coefficient oracle is used.

Controlled-\(S\) has the exact sequential native implementation
\[
T_f,\ T_a,\ {\rm CNOT}_{f\to a},\ T_a^\dagger,\ {\rm CNOT}_{f\to a},
\]
because \(f+a-(f\oplus a)=2fa\). It is diagonal, and its native expansion conjugates diagonal Paulis to diagonal Paulis at every intermediate cut: \(T\) phases commute with a diagonal Pauli, while CNOT changes the associated parity. After the controlled gate, the conditional states on \(a\), for purpose of its reduced density matrix, are \(|v\rangle\) if the flag is 0 and \(S|v\rangle\) if it is 1, with classical weights \(1-p_C,p_C\). This is valid even if the flag remains entangled with the rest of the register; the two orthogonal flag sectors remove the cross terms.

**Marked \(H\).** Prepare \(|v\rangle=|+i\rangle\) with \(H_a,S_a\). The final chronological sequence on \(a\) is \(H,X,\underline H\), where the underline is the designated primitive. The combined unmodified suffix is \(Z\), so the effective backward observable prior to the suffix is \(Z_a\). Thus the controlled gate and \(C\) do not introduce any dependence into the output signal. Both \(|+i\rangle\) and \(S|+i\rangle=|-\rangle\) have \(Z\) expectation zero. All local suffix/preparation gates are Clifford, and the intervening controlled-\(S\) has the diagonal-Pauli property just noted, so the mass is exactly one at all native cuts, even during the hard word \(C\). After deletion the effective observable before the suffix is \(H X^\dagger Z X H=-X\). Its expectations on the two conditional states are 0 and 1, respectively. Hence
\[
p(U_{\setminus g})=\frac12-\frac{p_C}{2},
\qquad \Delta_g(U)=\frac{p_C}{2}.
\]
For \(p_C\le1/3\) and \(p_C\ge2/3\) these satisfy the rational thresholds in the theorem.

**Marked \(T\).** Prepare \(|v\rangle=|+\rangle\), and let \(G=HTH\). Up to phase, \(G=e^{-i\pi X/8}\). Define the independent Clifford
\[
K=S H S^\dagger=\frac{Z+Y}{\sqrt 2}=G^\dagger ZG.
\]
Use the chronological suffix \(G^\dagger,K,G\) and mark the *single* \(T\) inside the final \(G\). There is an intervening Clifford that does not commute with \(G\); there is no adjacent \(T^\dagger,T\) inverse pair in this suffix description. The unmodified product is \(GKG^\dagger=Z\). Backwards the actual \(Z_a\) passes the final \(G\) to \(K_a\), which commutes with itself; native gates forming \(K\) are Clifford. The backward trajectory up to this point has at most two terms with coefficients of magnitude \(1/\sqrt2\), or one term at the ends. The initial \(G^\dagger\) conjugates \(K\) back to \(Z\); in its native implementation its only \(T^\dagger\) collapses the two-term word (the surrounding \(H\)'s are Clifford). Hence the unmodified mass is at most \(\sqrt2\) at all native cuts; outside this suffix the same diagonal argument as above applies. The unmodified probability is \(1/2\).

Deleting the \(T\) makes the final \(H I H\) identity. The suffix observable then becomes \(G K^\dagger Z K G^\dagger=(Z+Y)/\sqrt2\): \(K Z K=Y\) and \(G Y G^\dagger=(Y+Z)/\sqrt2\). The two conditional states \(|+\rangle,|+i\rangle\) give expectations 0 and \(1/\sqrt2\). Therefore
\[
p(U_{\setminus g})=\frac12-\frac{p_C}{2\sqrt2},\qquad
\Delta_g(U)=\frac{p_C}{2\sqrt2}.
\tag{1}
\]
In particular \(1/(6\sqrt2)<1/8<1/5<1/(3\sqrt2)\). The two primitive constructions add one qubit and a constant number of gates and do not use the answer to choose any gate.

**Why the low-mass promise cannot be moved to the edited word.** In the \(T\) construction, let \(P_j=C_{\mathrm{suffix},j}^\dagger Z_f C_{\mathrm{suffix},j}\) at any native cut inside \(C\). Backward propagation of the *edited* observable gives, up to the placement of the local initial preparation on \(a\),
\[
\frac{Z_a}{\sqrt2}+\frac{X_a+Y_a}{2\sqrt2}
+\frac{(Y_a-X_a)\otimes P_j}{2\sqrt2}.
\tag{2}
\]
This follows from \(S^\dagger Y S=X\). \(P_j\) is traceless, so no Pauli term in its part can coincide with a term from the first two parts. The edited actual mass at that cut, before a possible local Clifford on \(a\), is exactly \(\sqrt2+\|P_j\|_{P1}/\sqrt2\). A local Clifford on \(a\) preserves that value. The unmodified small norm says nothing about this distinct observable. The analogous \(H\) formula has edited mass \(1+\|P_j\|_{P1}\). In particular, choose \(C\) with a layer of \(m\) local \(T\)'s followed by a Clifford taking \(Z_f\) backwards to \(X^{\otimes m}\). Such a parity Clifford is obtained by CNOT parity accumulation and one-qubit Hadamards. At the cut just before the \(T\) layer, \(P_j\) contains \(2^m\) signed terms of magnitude \(2^{-m/2}\). A single allowed edit can therefore change genuinely constant native mass into exponential mass. An explicit list of the one- or two-term unmodified observables is also a polynomial-size norm certificate in these examples; no search for the mass bound is needed.

## 3. Marking a genuinely weak native group

Still use \(|v\rangle=|+\rangle\) and the same controlled-\(S\). Let \(G\) be a fixed one-wire native Clifford+T word approximating \(e^{-i\alpha X}\) to operator error at most \(\alpha/1000\), after choosing a global phase representative. Inverse-closed one-qubit [Solovay–Kitaev synthesis](https://arxiv.org/abs/quant-ph/0505030) yields this uniformly to inverse-polynomial precision. The exact native word and its inverse are used, not the target rotation. Apply \(G^\dagger\), followed by the marked group \(G\). Their unmodified product is identity; the known unmodified output and all early native-cut norm bounds hold as above. Inside either group only one-qubit unitaries act on a one-qubit Pauli, whose Pauli mass is at most \(\sqrt3\). The marked group is within \(2\alpha\) of identity up to phase.

For the edited word the suffix observable is \(G Z G^\dagger=z Z+x X+y Y\). Its two conditional expectations are \(x,y\), with \(x,y\) efficiently known by multiplying the given one-qubit gate matrices. Thus
\[
p(U_{\setminus g})-p(U)=-\frac{x+(y-x)p_C}{2}.
\tag{3}
\]
Since \(|x|\le2\alpha/1000\), \(|y+\sin(2\alpha)|\le2\alpha/1000\), and \(|\sin(2\alpha)-2\alpha|\le (2\alpha)^3/6\),
\[
\left|\frac{\Delta_g(U)}{\alpha}-p_C\right|<1/100
\qquad(0<\alpha\le1/128).
\]
This proves the robust thresholds. The sign-resolved formula (3) also gives an exact affine inverse; the known gain has magnitude \(|y-x|/2=\Theta(\alpha)\). More generally, propagating the edited observable through \(C\) gives actual mass \(|z|+\max(|x|,|y|)(1+\|P_j\|_{P1})\), by the same tracelessness argument and \((|x+y|+|x-y|)/2=\max(|x|,|y|)\). The coefficient of the source mass is \(\Theta(\alpha)\), so inverse-polynomial edits do not prevent the exponential spill in the parity example. The near-identity guarantee alone can rule out absolute changes larger than \(O(\alpha)\). Hardness enters when the requested precision resolves a fixed fraction of that gain. In this version the two consecutive groups can of course be canceled **together** without evaluating \(p_C\); the requested operation is deletion of the indicated group alone.

## 4. Computational meaning and what is not implied

PromiseBQP membership uses independent bounded-error estimates of the two defined probabilities at a fraction of the specified gap; an inverse-polynomial additive accuracy suffices. Computational-basis outcomes and their classical comparison can also be implemented coherently with final measurement only. Membership does not require certifying the mass promise. The usual single-output circuit acceptance problem at \(1/3\) versus \(2/3\) is PromiseBQP-complete. The constructions above prove completeness even on an explicit promised family with an easy known p(U); standard quantum promise-class conventions are as in [Watrous's survey](https://cs.uwaterloo.ca/~watrous/Papers/QuantumComputationalComplexity.pdf).

The affine reduction is stronger than a decision-only observation: (1) turns any additive estimate of designated influence to accuracy \(\eta/(2\sqrt2)\) into an acceptance estimate to accuracy \(\eta\), for **every** \(p_C\in[0,1]\) and without requiring that \(C\) itself have a threshold promise. Conversely, an additive acceptance estimator on arbitrary words estimates an arbitrary influence by evaluating the two words to half its requested error. This is a deterministic computational equivalence of the two approximation tasks at matched precision (and also a bounded-error randomized equivalence, with usual amplification if using two calls).

A deterministic polynomial-time procedure required to approve all small-influence deletions and reject all large ones on this promised family would therefore put PromiseBQP in PromiseP and, on total languages, imply \(\mathrm P=\mathrm{BQP}\). A randomized one with bounded error would imply the respective promise containment in PromiseBPP and the language equality \(\mathrm{BPP}=\mathrm{BQP}\), **not** a deterministic collapse. No separation is proved, and these promise statements do not assert completeness for a promise-free total language.

The theorem identifies an obstacle to installing an **unrestricted semantic oracle for local pruning** inside a proposed [weak-core compiler](FactorWeakCoreReadout.md). It does not prohibit sufficient (one-sided) proof rules that leave some safe deletions unrecognized; it does not prohibit algebraically changing several gates at once, choosing another output, or a general compiler that never asks about these edited words. The unmodified circuit here can be replaced trivially by a fair-coin circuit even on hard instances. The edited circuit is not promised to be in the weak-core class or to keep the original mass bound; in fact (2) gives the exact mass leak. This is also distinct from operator/diamond-norm circuit equivalence for all inputs, such as [identity check](https://arxiv.org/abs/quant-ph/0305050), and from the operator/trace optimization metrics in [Kjelstrøm, van de Pol, and Pavlogiannis](https://arxiv.org/abs/2611.04381).

For comparison, merely asserting the existence of a small weak-core replacement for a **fixed** input/output proves no computational bridge. Given the acceptance probability \(p\), a one-qubit rotation of \(|0\rangle\) provides a replacement, and uniform single-qubit synthesis makes it a native one-wire strong core at any specified additive accuracy. On \(1/3\) versus \(2/3\) promise inputs, either of the trivial circuits giving the correct deterministic bit is enough if the requirement is *decision gap*, not probability error. A uniform efficient procedure that finds a readout-preserving target of the efficiently simulable class would solve the corresponding approximation task; conversely, an efficient approximation algorithm can emit the one-qubit target. For a randomized compiler that produces a valid approximation with probability at least \(2/3\), compose each output with the deterministic target evaluator and take a median of independent trials to obtain a bounded-error approximation. The converse just uses a randomized acceptance estimator to synthesize the target. This does not turn randomized generation into a deterministic algorithm. Choosing a replacement separately for every instance is not a uniform procedure or even polynomial-size advice per length. These distinctions leave genuinely answer-independent readout-specific rewrites open.

## Reproduction

Run `python3 verify_factor_marked_deletion.py` with Python 3.10+ and no external packages. The checker uses exact arithmetic over the field generated by the Gaussian rational numbers and square root of two. It tests the native controlled gate, both primitive affine reductions, the original native trajectories, the edited operator expression, and the exactly calibrated weak-group identity on rational test gates. The asymptotic weak native synthesis uses the cited theorem, not a finite numerical fit.
