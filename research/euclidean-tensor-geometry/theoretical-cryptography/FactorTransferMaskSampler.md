# A universal Hadamard-transfer normal form with an exact scalar-square sampler

This gives a uniform, gap-preserving compilation to a variable-polarization paired model, not a general deterministic simulator. The physical faults and their exact basis-input Walsh coefficients use the convention of [the cubic mask route](FactorCubicFaultMasks.md). The new paired update keeps true cubic phase gates and does not require the fixed-reference [stabilization condition](FactorPairedReferenceLimit.md).

**Result.** Every explicit real \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\) circuit on a basis input has a uniformly constructed, polynomial-size equivalent circuit in this normal form, with exactly the same ideal terminal \(Z\) expectation. It exposes every physical Hadamard fault. For the compiled scalar \(g(w)=\sum_d a_d(-1)^{w\cdot d}\), there is a classical random procedure of polynomial time giving a character or an explicit failure symbol, with unconditioned probabilities
\[
                  \Pr[\text{outputs }d]=a_d^2,\qquad
                  \Pr[\text{failure}]=1-\sum_d a_d^2.
\]
It needs only binary linear propagation after drawing independent fair bits for cubic blocks. The probability of a character is not promised polynomially large: an exact family below has \(\sum_d a_d^2=4^{-m}\) and \(g(0)=1\). For that family no polynomial-size subset of physical coefficients retains a constant readout. Thus this particular universal compiler solves gap preservation and gives structured access to squares, but does not solve the required sparsification or deterministic evaluation.

## 1. The ordinary compilation

A one-bit Hadamard transfer uses a fresh \(|+\rangle\) target \(v\), applies ideal \(\mathrm{CZ}(u,v)\), then \(H_u\) and \(\mathrm{CNOT}_{u\to v}\), and retires \(u\). Conditional on the old wire's basis outcome \(m\), the new state before the CNOT is \(X^m H|\psi\rangle\) up to the same factor \(1/\sqrt2\). The CNOT corrects \(X^m\). This identity holds on inputs entangled with other data, because the branch map is the same linear map times that scalar. A physical fault after the resource preparation \(H_v\) acts on the survivor as an extra \(Z_v\) after the logical \(H\), up to a phase on the retired wire. A physical fault after the old wire's \(H_u\) has no effect on the survivor: it is a phase on a retired computational branch. No intermediate measurement is required; the branch can be used as a coherent control and then ignored.

Perform the following deterministic rewrite, keeping track of the current data wires.
* Prepare each data wire by \(H|x_i\rangle\) and apply one Hadamard transfer to initialize the intended basis input \(|x_i\rangle\) exactly when faults are zero.
* Replace each source \(H\) by a Hadamard transfer. Implement affine and quadratic diagonal source gates directly.
* Immediately after each displayed source CCZ, transfer all three participating wires once, and then once more. The two logical Hadamards on each wire compose to identity at zero faults. One can also treat several CCZs on disjoint triples as a batch.
* Measure the same specified terminal \(Z\) on its current data wire.

All work starts in computational basis zero, with \(X\)-loads for a nonzero basis input if desired. Each transfer uses a fresh ancillary wire and constant gates, and retired wires are never reused. The rewrite is exact at zero faults; it works for uniform families as well as explicit circuits, and therefore retains the ordinary decision margin of a real universal circuit (e.g. [Shi](https://arxiv.org/abs/quant-ph/0205115)). No robustness under arbitrary fixed positive physical fault rates is asserted for this particular rewrite.

## 2. Closing a variable quadratic polar term by a batched transfer

In the usual paired coordinates \((a,d)=(x,x+y)\), feed the two circuits masks \(w,w+t\), averaging the common part \(w\) uniformly. By the [paired Hadamard identity](FactorPairedSymbolicSupport.md), \(d\) is classical, an ordinary paired \(H\) measures the old base wire in \(X\), writes the outcome as its new difference bit, and resets its base phase according to the old difference and \(t\). A paired diagonal of phase \(F\) has phase \(G_d(a)=F(a)+F(a+d)\).

At the boundaries of the compiled controls, all active base wires are products of \(X\)-eigenstates, with sign vector \(z\). The active pair is therefore specified by binary vectors \(d,z\) on each conditional trajectory. A fresh resource \(H|0\rangle\) gives an independent uniform difference and base sign \(\theta=t_{\rm resource}\). A paired CZ between an old data wire and its fresh transfer resource adds \(d_{\rm fresh}\) to the old base phase and \(d_{\rm old}\) to the fresh one, which is still a product.

For a CCZ triple with \(F(a)=a_1a_2a_3\) and old difference \(d\), the quadratic \(G_d\) has alternating polar matrix
\[
 B_d=\begin{pmatrix} 0&d_3&d_2\\ d_3&0&d_1\\d_2&d_1&0\end{pmatrix}.
\]
If \(d\ne0\) its rank is two and radical is \(\langle d\rangle\). Since \(G_d(a+d)=G_d(a)\), its linear restriction to the radical relative to its constant value is zero. If \(d=0\), \(G_d=0\) and the same assertion holds. Consequently the \(X\)-measurement outcome of the whole quadratic phase state, without additional linear phases, is uniform on \(\operatorname{im} B_d\) by the quadratic Gauss-sum formula. With the old linear phases and the transfer couplings it is exactly
\[
                          e=z+d_{\rm fresh}+B_d r,
\]
with \(r\in\mathbb F_2^3\) an independent fair vector. This samples every possible rank without a symbolic rank test or a variable pivot.

After all three old measurements and their CNOT controls into the fresh wires, the new active difference is \(d_{\rm fresh}+e\); the fresh base phase remains \(d+\theta\). Thus the first transfer on the triple gives
\[
                            (d,z)\longmapsto
                         (z+B_r d,\ d+\theta),                \tag{1}
\]
where \(B_d r=B_r d\). The newly retired base wires are product \(X\)-eigenstates after the rank-one measurements, and the CNOTs between products of \(X\)-eigenstates preserve that form. There is no untracked entanglement with the active base. The second transfer uses the same formula with \(B_r=0\); a single ordinary transfer does likewise. Disjoint triples factor before transfer, and unaffected active wires are unchanged.

A source affine gate of linear part \(A\) sends \((d,z)\) to \((Ad,A^{-\mathsf T}z)\); a quadratic diagonal adds its fixed polar times \(d\) to \(z\). These are linear. The prepared starting active \(H|x\rangle\) blocks have \(d=\xi\) with independent fair bits, and \(z=t_{\rm prep}\). The difference distribution is independent of the basis value \(x\) because measuring a basis cell in \(X\) is fair. Fresh-resource differences cancel in (1), and shift bits on old, retiring Hadamards never enter the active recurrence.

## 3. An exact subprobability law on the full exposed characters

For fixed \(r\)'s all updates are binary linear in the initial \(\xi\) and all physical shift bits \(t\). Thus the terminal difference has the form
\[
                            d_o=\lambda(r)\cdot\xi+\alpha(r)\cdot t.
\]
The equality has no constant term; the formal zero input stays zero. Coefficients in the irrelevant old-H positions of \(\alpha\) are naturally zero. Since the measured paired parity is \((-1)^{d_o}\), averaging the initial \(\xi\) gives
\[
 C(t)=\mathbb E_w g(w)g(w+t)
     =\mathbb E_r\big[{\bf1}_{\lambda(r)=0}(-1)^{\alpha(r)\cdot t}\big].
\]
The Walsh transform of a real autocorrelation is \(a_d^2\). This proves the sampler: compute the two explicit rows by binary propagation (or back-propagate the terminal row), report \(\alpha(r)\) if \(\lambda(r)=0\), otherwise report failure. Each signed \(a_d\), if supplied, still has the [ordinary exact Gauss evaluator](FactorMaskStabilizerSectors.md).

This differs from sampling squared joint Pauli coefficients in normalized Hilbert–Schmidt space: the probability here is the square of the **specified basis-input scalar coefficient**, with the input overlap handled by the check on \(\lambda\). It differs also from exactly evaluating a general prefix mass, which [can be counting-hard](FactorFaultMassCounting.md). No deterministic support recovery or lower bound on the success probability follows from the sampler.

## 4. Exact failure of automatic sparsification

Take a displayed source module \(H^{\otimes3}\), two identical CCZs on \(u,x,y\), and \(H_u\) with \(Z_u\) readout. Its ideal value is \(+1\). In the compiled circuit the two CCZs are separated by two Hadamard transfers on each wire. For fixed physical masks the corresponding logical gate between CCZs is, up to phase, \(Z^bX^a\), where \(a\) consists of the first transfer resource faults, \(b\) of the second. Under uniform physical masks \(a_x,a_y\) are independent fair bits. All operations before the first CCZ put \(u,x,y\) into some product of \(X\) eigenstates, and all operations after the second CCZ except the terminal probe are Paulis on those wires.

Pushing the intermediate Pauli through a CCZ shows that the state before this terminal Pauli and probe differs from an \(X\)-product by the quadratic phase \(F(v)+F(v+a)\). Its derivative in the probe's \(u\) direction has linear coefficients \(a_x\) on \(y\) and \(a_y\) on \(x\); the other terms are constant in the averaged basis coordinates. Thus \(|g(w)|=1\) iff \(a_x=a_y=0\), and is zero otherwise. In one module \(\mathbb E_w g(w)^2=1/4\) exactly.

Use \(m\) disjoint copies and finish with affine CNOTs adding the other readout bits into the first. The ideal readout stays \(+1\), the physical masked readout is the product of the module values, and Parseval gives \(\sum a_d^2=4^{-m}\). For a selection of \(K\) of the original physical coefficients, even with weights of magnitude at most one, the retained absolute value is at most \(\sqrt{K}\,2^{-m}\). A constant-size margin from such a truncation therefore needs \(K=\Omega(4^m)\). The logical identity in this example can of course be optimized before compiling; the example disproves an automatic sparsity guarantee for the stated displayed-gate rewrite, not any possible global rewrite.

The underlying transfer operation is standard [one-bit teleportation](https://arxiv.org/abs/quant-ph/0002039). The claim here is the exact batched quadratic update for its shared-mask circuit, its scalar-square law and its matching limitation. Achieving deterministic polynomial total cost and a polynomial-size character set for arbitrary BQP remains open.

Run `python3 verify_factor_transfer_mask_sampler.py` in ordinary mode for exact logical, physical and scalar-square comparisons.
