# Symbolic signed aggregation of phase-port paths

The [coherent copy-syndrome bins](FactorCopySyndromeAggregation.md) are individually computable and their squares have an efficient exact sampler. This note aggregates **signs** on a checkable class without enumerating those bins. It also gives a gap-preserving construction where arbitrary single-bin importance sampling has exponential second moment, and even a histogram of the signed sample **conditioned on successful, fixed-activity samples** can miss the sign exponentially often. The two results distinguish a failure of stochastic summation from a failure of exact symbolic summation.

## 1. A local affine-pivot identity

Use the real gate set \(H,X,Z,\mathrm{CNOT},\mathrm{CZ},\mathrm{CCZ}\), computational zero input and a single signed real Pauli at output (a final Clifford can convert it to your chosen physical output \(Z\)). We track Hermitian real monomials \(P=X^x Z^z\) with a separate real sign. The non-Clifford gates are \(\mathrm{CCZ}\). At one such gate let \(\ell\in\mathbb F_2^3\) be the restriction of the current backwards \(x\) to its three ports. In the paired syndrome description the local table is
\[
 J(d,0)=\mathbf1_{d=0},\qquad
 J(d,\ell)=\frac12\mathbf1_{d\cdot\ell=0}
               (-1)^{d\cdot{\bf1}+\mathbf1_{d\ne0}}
               \quad(\ell\ne0).
\tag{1}
\]
The monomial becomes \(X^x Z^{z+d}\) on this choice, embedding \(d\) on the three ports. To derive (1), let \(g(y)=(-1)^{y_1y_2y_3}\); the derivative \(g(y)g(y+\ell)\) for \(\ell\ne0\) is negative exactly at \({\bf1},{\bf1}+\ell\). Its Walsh coefficients are (1). This is an identity for exact gate conjugation, including the sign at \(d=0\).

Suppose the three functions \(\ell\) on the currently introduced path bits have a constant binary linear functional \(v\) with
\[
                         v\cdot\ell\equiv1.
\tag{2}
\]
This is a **uniform identity**, not a condition on a sampled trajectory. Choose a fixed invertible three-dimensional matrix \(R\) with first row \(v\), and put \(\ell'=R\ell=(1,\alpha,\gamma)\). All four allowed choices in (1) are generated without a constraint:
\[
 t=(\alpha u+\gamma w,\ u,\ w),\qquad d=R^\mathsf T t,
 \qquad u,w\in\mathbb F_2 .
\]
Their signed weights are exactly \(2^{-1}(-1)^{s}\), where
\[
          s=(R{\bf1})\cdot t+u+w+uw.
\tag{3}
\]
Indeed \(d\cdot\ell=t\cdot R\ell=0\), and \(d=0\) iff \(u=w=0\), so its nonzero indicator is \(u+w+uw\). Crucially \(\alpha,\gamma\) need not be constant or be known to the compiler in advance. They enter as polynomial register values, and a signed sum can be kept symbolically instead of sampling a product of local signs.

## 2. A deterministic signed-sum certificate from the gate table

Fix a constant polynomial degree budget \(D\ge2\). Starting from the output label, process the gates backwards, keeping reduced Boolean ANFs for **one symbolic trajectory** over all the branch bits introduced so far. Keep the label coordinates as polynomials of degree at most \(D\); keep the accumulated sign exponent, allowing degree up to \(2D\) before final substitution. Here ANF always means the reduced Boolean ring, including \(u^2=u\).

* A real Clifford primitive maps the labels by a binary linear transform and changes the sign by a polynomial of degree at most two in the incoming labels. For example \(H_j\) exchanges \(x_j,z_j\) and adds \(x_jz_j\) to the sign; \(\mathrm{CZ}_{ij}\) changes \(z_i,z_j\) by \(x_j,x_i\) and adds \(x_ix_j\). CNOT acts linearly separately on \(x,z\), with no additional phase in this ordered \(X^x Z^z\) convention. \(X,Z\) change only the sign.
* At a CCZ, if \(\ell\equiv0\) there is no branch. Otherwise search the seven possible \(v\)'s in (2), verifying the identity by coefficient comparison. If none works, report **not certified**. If one works, introduce two fresh bits and use (3) for the exact label and phase update, increasing the active count \(K\) by one. If the reduced label exceeds degree \(D\), report not certified.
* At the input impose all coordinate conditions \(x_j=0\). First solve the ones that are affine and substitute a parametrization of their solution space into **all** remaining equations and the phase. Repeat if this makes more equations affine. Contradiction means zero. If a non-affine equation remains unresolved, report not certified. If the final sign polynomial on the surviving affine space is at most quadratic, evaluate its signed sum by binary Gauss elimination; otherwise report not certified.

For a passing word the physical value is exactly
\[
                 2^{-K}\sum_{x(\eta)=0}(-1)^{s(\eta)}.
\tag{4}
\]
Proof: induction on the word using (1)–(3) gives exactly the complete Pauli paths, with no small-term truncation. The linear functional test guarantees that the two introduced bits enumerate every supported choice exactly once at that occurrence. It also makes \(K\) independent of the sampled values in this chart. The final test is precisely \(\langle0|X^{x(\eta)}Z^{z(\eta)}|0\rangle=\mathbf1_{x(\eta)=0}\). After elimination every remaining solution appears once, and a Boolean quadratic sign sum is computable exactly by polar-radical Gaussian elimination. The amplitude \(2^{-K}\) remains the same physical normalization; no exponentially accurate estimate of a unit-normalized Boolean mean is used.

With \(D\) fixed, the number of monomials is polynomial in the gate count even with transient products, and the sign degree never exceeds \(2D\) in this computation as long as the label cap succeeds. Hence the test, certificate, and evaluation are uniform deterministic polynomial bit time on passing instances. This is a gate-list test, not an assumed table of correct transition types. It differs from the [affine activity rank of single-axis rotations](FactorPauliActivityRank.md): at a CCZ the active plane itself can depend on path bits, and the nonlinear feedback in \(z\) and the sign must be checked explicitly. The standard [sum-over-paths viewpoint](https://arxiv.org/abs/2003.05678) is used for the final exact sum, not claimed as new.

### A passing family with changing plane and constant physical bias

Take a common target \(a\) and \(m\) distinct pairs \(b_i,c_i\). Prepare \(a\) and every \(c_i\) in plus states by Hadamards, \(b_i\) in zero. Apply on each pair the chronological block \(H_bH_c,\mathrm{CCZ}_{a,b,c},H_bH_c,\mathrm{CCZ}_{a,b,c}\), and read \(X_a\). The \(a=0\) branch applies identity to the leaves. On the \(a=1\) branch both the computational \(CZ\) and its full local Hadamard conjugate fix \(|0+\rangle\): the state is orthogonal to both reflection vectors \(|11\rangle,|--\rangle\). Thus the physical readout is exactly 1.

Backwards, the first CCZ in a block introduces free bits \(r,s\) on the leaf \(z\)'s with sign exponent \(rs\). The two intervening Hadamards move them to the leaf \(x\)'s. The second CCZ therefore has local \(\ell=(1,r,s)\), so the active plane varies over **four** choices and has the fixed pivot \(x_a=1\). Its new bits \(u,w\) add \(ru+sw\) to \(z_a\), and its sign is \(uw+ru+sw\). The next pair of Hadamards adds \(ru+sw\) again, canceling that phase. The prep \(H_c\) adds \(sw\), and final basis conditions on the leaves give \(u=s=0\). Under these affine equations the root \(z_a=\sum_i(r_i u_i+s_i w_i)\) vanishes before its final backward prep-H, and all signs vanish. The certificate accepts with \(D=2\). There are \(4^m\) surviving bins of magnitude \(4^{-m}\) each and \(4^{2m}\) paths before terminal checking; (4) contracts them exactly. The squared-bin sampler on its own returns a contributing bin with probability only \(4^{-m}\). This is a constant-bias example with branch-dependent transition planes, not a reduction of an arbitrary circuit into the passing class.

## 3. Full-gap sign dilution without relying on rejection of the guarded bits

The difficulty of signed sampling is not only that the squared-bin law may produce a failure symbol. Start with any real bounded-error circuit \(C\) on zero and flag \(f\), prepare an additional root \(a\) as \(|+\rangle\), and after \(C\) apply \(\mathrm{CZ}_{f,a}\). Measuring \(X_a\) has bias \(A=1-2p_C\). Append \(m\) guard gates \(\mathrm{CCZ}_{a,b_i,c_i}\) with fresh \(b_i,c_i\) left in zero, measuring the same root. These gates are attached to the decision wire, not a disconnected unmeasured circuit. At zero shift they act as identity on the actual initialized guard, so the original signed gap is unchanged. All phase ports may be shifted exactly as before; unmarked Cliffords remain deterministic.

At fixed shifts, with the two private leaf bits actually zero, the shifted guard sign acts on \(a\) by a \(Z\) if and only if both leaf shifts equal one (up to a scalar that cancels in a measurement). Thus the coherent phase-shift readout function is the original core \(h(s)\) times
\[
              \prod_{i=1}^m(-1)^{e_{i1}e_{i2}}
\]
as a function of independent leaf shifts \(e\). The \(a\)-port shift has no effect on this readout. Its Fourier coefficients are the core coefficients times independent two-bit tables with three \(+1/2\) entries and one \(-1/2\). The squared sampling law first contains uniform successful guard choices, independent of the core's success. It does **not** reject any of the guard choices. Their combined sign is a bit of mean \(2^{-m}\). Every guard gate is active, so their contribution to an activity count is the constant \(m\).

There are two consequences, both scoped to sampling.

1. For **any** importance proposal \(p_j>0\) on the nonzero resolved coefficients \(b_j\) of this enlarged physical sum, the unbiased single-term estimator \(b_j/p_j\) has variance at least
\[
 (\sum_j|b_j|)^2-A^2\ \ge\ (4^m-1)A^2 .
\]
The first inequality is Cauchy–Schwarz, and is tight over proposals. The second uses the exact factor \(2^m\) in total absolute mass from the appended guard tables and \(\sum|\text{core}|\ge|A|\). For \(|A|\ge1/3\) this is exponential even with an optimal proposal. A second-moment lower bound alone does not prohibit all nonlinear sample postprocessing.
2. Consider the **signed activity histogram** interface: an exact squared-bin sample returns failure or the core-bin identifier, the total activity, coefficient magnitude, and overall sign, but it discards the actual choices inside the guard tables. The individually inspectable source words \(C=I\) versus \(C=X_f\) have one common supported core character (the copied flag's shift bit), magnitude 1 and opposite signs, so there is **no failure at all**. Under this interface all observed fields other than the sign agree; the sign is a coin of mean \(\pm 2^{-m}\). The fidelity (Hellinger affinity) of the two one-draw laws is \(\sqrt{1-4^{-m}}\). By multiplicativity and Cauchy–Schwarz, the total variation of \(r\) draws is at most \(\sqrt{1-(1-4^{-m})^r}\le\sqrt r\,2^{-m}\). Thus drawing only these summaries to distinguish the signs with constant advantage needs \(\Omega(4^m)\) samples, even conditional on success and every measured activity field. A method retaining the guard choices, or using the known gate words, need not obey this lower bound.

The guard's signed sum can instead be removed **exactly**: its two-bit choices are unconstrained, with the quadratic sign \(u w\) in (3), and \(2^{-1}\sum_{u,w}(-1)^{u w}=1\) per guard. Its leaf labels never change the core labels or enter the input test. This is why the amplified sampling obstruction is **not** an obstruction to a white-box simplifier. More generally the test of §2 finds usable quadratic identities through varying planes and cancellations without waiting for a sample to see them.

For unrestricted circuits, the missing step is to preserve enough of these sign identities when a nonzero pivot no longer exists uniformly or its bilinear update feeds back into later live labels. Neither the passing test nor the explicit failure of sampling the resolved paths yields a general deterministic estimator of the physical sum. A uniform one would settle the unrelativized PromiseBQP-complete gap of \(1-2p_C\) and imply \(P=BQP\) on languages; no such algorithm or separation is claimed.

## Reproduction

Run `python3 verify_factor_symbolic_phase_path_signs.py` with Python 3.10+ and no external dependencies. The finite checks replay every local pivot-coordinate table, retain and verify the exact symbolic label/phase on changing-plane words, compare with direct real native state evolution at the physical normalization, and test the guard's exact signed histogram laws. These checks do not replace the general derivations.
