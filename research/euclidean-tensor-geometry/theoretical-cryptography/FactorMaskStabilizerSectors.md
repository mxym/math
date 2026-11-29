# Stabilizer trajectories for Hadamard fault signatures

Consider an explicit real circuit over \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\), ending in a specified \(Z\) readout. At every physical Hadamard position record a possible following \(Z\) fault. For a chosen binary fault mask \(w\), put \(O(w)=U(w)^\dagger Z_{\mathrm{out}}U(w)\). Write its **operator-valued** Boolean Fourier expansion and the Pauli expansion of each coefficient as
\[
 O(w)=\sum_{d\in\mathbb F_2^h}(-1)^{w\cdot d}O_d,\qquad
 O_d=\sum_{x,z}c(d,x,z)\,X^xZ^z .
\]
These real Pauli monomials may be skew-Hermitian; they are orthonormal for the normalized Hilbert–Schmidt inner product. Thus
\[
                           \sum_{d,x,z}|c(d,x,z)|^2=1 .
\]

**Results.**
1. There is an exact classical randomized polynomial-time sampler of \((d,x,z)\) with probabilities \(|c(d,x,z)|^2\), together with a deterministic polynomial-time evaluator of any specified \(c(d,x,z)\). Neither uses an oracle for \(O(w)\).
2. If the operator-valued Fourier support consists of a **single unknown character**, there is a deterministic polynomial-time algorithm for the exact readout on any specified basis input, in the noiseless circuit or with independent specified rational fault probabilities. The support is not supplied. This is a promise on the operator, not a claim to recognize the promise and not a promise solely on one basis expectation.
3. At fixed positive bias \(\eta<1\), a fixed bound on the *scalar* support size also permits deterministic fixed-gap estimation by bounded Hamming-weight enumeration. For a polynomial rather than constant bound this gives only quasipolynomial time by that argument. The [known universal majority compiler](FactorCubicFaultMasks.md) preserves a constant gap but fails even polynomial-term Fourier truncation at physical bias \(\eta\); an exact family is given in §4.

These statements supply one concrete component of a possible positive route to \(P=BQP\), not a universal compiler or a solution of the class equality.

## 1. Record the character before splitting a Pauli orientation

Propagate the terminal \(Z\) backwards, maintaining an already recorded **suffix** mask character and one flip label \(x\). Within that sector regard the coefficient list over \(z\) as an unnormalized vector on \(n\) auxiliary qubits. The vector is zero or a scalar times a stabilizer state.

* For a Boolean diagonal phase \(D_F|a\rangle=(-1)^{F(a)}|a\rangle\) of degree at most three, its conjugation preserves \(x\). On the computational matrix element \(\langle a+x|O|a\rangle\) it multiplies by \((-1)^{F(a+x)+F(a)}\), a quadratic phase at fixed \(x\). The Fourier transform between \(a\) and \(z\) is \(H^{\otimes n}\); consequently its action on the \(z\)-coefficient vector is exactly Clifford. For input gates \(Z,\mathrm{CZ},\mathrm{CCZ}\) the polynomial has only the gate variables, though arbitrary explicitly represented Boolean cubics also work.
* \(X\) and CNOT preserve or permute flip sectors and act by affine permutations or linear signs on \(z\). The action on the latter is Clifford. In particular every such step maps the full old \((d,x)\) sectors injectively.
* Just before propagating backward through a physical \(H_i\), the designated fault conjugation contributes the character bit \(d_i=x_i\) in the current sector. Record it. Now \(H_i\) swaps \(x_i,z_i\) with sign \((-1)^{x_i z_i}\). Split by the outcome of a computational measurement of \(z_i\) in the normalized stabilizer vector; use the outcome as the new \(x_i\), and reset the new coefficient-coordinate \(z_i\) to the old \(x_i\). The swap's phase is constant within each chosen child, so the conditional vector is still a stabilizer state up to its scalar.

The crucial absence of cancellation is **between sectors with the recorded character included**. From a new sector \((d_{\rm old},d_i,x_{\rm new})\) there is at most one old \(x\): its outside-\(i\) bits are those of \(x_{\rm new}\), and its \(i\)-bit is \(d_i\). So different old sectors cannot merge into the same new Fourier sector. Within a sector, all Clifford interference is tracked exactly by its stabilizer. Thus recursive sector selection according to squared norms is precisely the stated sampling law. A final computational measurement of the coefficient-label state supplies \(z\). Stabilizer measurement probabilities are exactly \(0,1/2,1\) at each binary draw, and the per-trajectory number of gates and table sizes are polynomial. Nonzero scalar phases need not be tracked for sampling.

This is not path-by-path Pauli sampling in which interfering paths might be treated as independent. The sampling uses exact Clifford interference *within* every selected sector and the injectivity argument *between* sectors.

## 2. Exact specified entries and the single-character algorithm

The real [path expansion](FactorCubicFaultMasks.md) can include a variable initial basis word \(a\). The output label \(L(a,p)\) is affine in initial word \(a\) and Hadamard path choices \(p\in\mathbb F_2^h\); the phase \(F(a,p)\) has Boolean degree at most three. The final readout sign \((-1)^{\ell(a,p)}\) has affine exponent. Given \(d,x\), the output match of paths from \(a\) and \(a+x\), whose Hadamard choices are \(p,p+d\), is independent of \((a,p)\), by affinity of \(L\). If it fails, the \((d,x)\) coefficient sector is zero. If it holds, the Pauli coefficient is
\[
 c(d,x,z)=2^{-(n+h)}
      \sum_{a,p}(-1)^{F(a,p)+F(a+x,p+d)+\ell(a,p)+z\cdot a}.       \tag{1}
\]
The match is why either path can be used for the diagonal readout sign. The \(2^{-h}\) is the physical two-path factor, and \(2^{-n}\) converts the matrix entries with the specified input shift into Pauli coefficients. The exponent is quadratic in the jointly free \((a,p)\), so (1) is exactly computable by Gaussian elimination.

Under the one-operator-character promise, execute the procedure of §1 but replace every stochastic choice by **any** measurement outcome of nonzero probability. The resulting sector is real in the sense that it occurs in the exact Fourier expansion, by the no-merger proof. Its recorded character therefore has to be the unique one. For the specified basis input \(a_*\), evaluate
\[
 A_d(a_*)=\langle a_*|O_d|a_*\rangle
  =2^{-h}\sum_p(-1)^{F(a_*,p)+F(a_*,p+d)+\ell(a_*,p)}
\]
with the same affine match test with \(x=0\). This is another exact quadratic sum. It is the noiseless readout. For independent faults of biases \(\eta_i\), multiply it by \(\prod_{i:d_i=1}\eta_i\). Arithmetic for rational biases and the dyadic expectation has polynomial bit complexity.

An equivalent operator promise is that the true noiseless backward observable at every fault location is an eigenvector, with eigenvalue \(\pm 1\), of conjugation by that fault-axis \(Z_i\). Indeed, a single isolated fault can be moved through the corresponding noiseless prefix: if the full Heisenberg operators differ by a sign, so do these suffix observables. Conversely all these local sign relations imply the whole operator character by backward induction. The bit values and a list of eigenrelations are not inputs to the algorithm.

## 3. Polynomially many characters: distinct obligations

If a polynomial-size *list* of possible characters is supplied, the individual exact coefficients suffice. A bound on the number of characters is not the same as a supplied list. For operator Fourier blocks, the §1 sampler will find every block whose squared normalized Hilbert–Schmidt norm exceeds a supplied inverse-polynomial threshold, with randomized high probability. This is neither deterministic support recovery nor a guarantee on a pure-input contribution: \(|\langle a|O_d|a\rangle|\) can be much larger than the normalized Hilbert–Schmidt norm.

If the scalar spectrum has at most \(K\) nonzero coefficients, and all fault biases have magnitude at most a fixed \(0<\eta<1\), discarding all \(|d|>k\) changes the expectation by at most \(K\eta^{k+1}\), since every scalar coefficient has magnitude at most one. Enumerate all \(|d|\le k\) and evaluate them by the quadratic formula. This gives deterministic fixed-error polynomial time for fixed \(K\), and a quasipolynomial bound by this enumeration for \(K=\operatorname{poly}(N)\). It makes no \(P\)-claim in the latter range.

## 4. The universal majority compiler does not sparsify signatures

In the [noisy-Hadamard compiler](FactorCubicFaultMasks.md), each logical \(H\) receives an independent resource purified by a depth-\(t\) ternary tree. All other physical Hadamard faults in that compiler are inert on already retired computational-control wires. For a **fixed** raw mask pattern, the retained resource sign is exactly the recursive majority \(M_t\) of its leaf signs, not merely correct on average. Hence the compiled scalar response to physical masks is the logical response with each of its fault-sign variables replaced by \(M_t\) on an independent block.

If \(K_t\) is the number of nonzero Fourier coefficients of \(M_t\), then
\[
             K_0=1,\qquad K_{t+1}=3K_t+K_t^3.
\]
Indeed \(M_1(s_1,s_2,s_3)=(s_1+s_2+s_3-s_1s_2s_3)/2\), each child expansion has no constant, and the four terms use distinct sets of active child blocks. No cancellation is possible across those sets. The largest absolute coefficient after multiplying each by \(\eta^{|\text{support}|}\) is exactly \(\eta/2^t\): at each parent the largest single-child value is divided by two, and the product term cannot be greater. This includes depth zero. More generally, distinct logical Fourier monomials activate different collections of resource blocks, so their compiled expansions have disjoint supports.

For an explicit separating family, let the logical circuit have \(n\) fresh wires with a consecutive pair \(HH\) on each and a CNOT parity into the final readout. A fault between the two \(H\)'s is read as a classical bit; the second fault on that wire is inert. Thus the logical readout is one parity character on \(n\) active positions, and the compiled response has exactly \(K_t^n\) nonzero scalar terms. Every compiled coefficient's absolute weighted contribution is at most \((\eta/2^t)^n\). For fixed \(0<\eta<1\), choose the least \(t\) such that each purified resource has error \(p_t\le1/(100n)\). The actual bias of the parity is \((1-2p_t)^n\ge49/50\), but a sum of **any polynomial number of individual weighted terms** tends to zero. The equalities are exact, not a worst-case estimate against a particular selection scheme. Negative bias follows by flipping the measured output and has the same truncation obstruction.

For fixed initial error \(0<p_0<1/2\), the requirement \(p_t\le1/(100n)\) implies \(2^t=\Omega(\log n)\): the exact recursion \(p_{j+1}=3p_j^2-2p_j^3\ge2p_j^2\) gives \(2p_t\ge(2p_0)^{2^t}\). Also \(K_t\ge2^{2\cdot3^{t-1}}\) for \(t\ge1\). The usual upper convergence gives polylogarithmically many leaves, so the compiled description itself has polynomial size. The argument separates preservation of the gap from compression of the spectrum, even for a source of known, single-character form. Grouping whole majority blocks computes this parity example readily; the claim only rules out termwise Fourier sparsity or truncation in this compiler, not other compilers or algorithms.

## 5. Why a shared phase label is not an immediate replacement

One possible modification is to make many logical Hadamard resources carry only a single common uncertain sign instead of independent signs. There is an obstruction to doing this **for every raw mask** using the retirement-only resource preparation of §4.

Suppose the raw product phase-state resources are the only noncomputational inputs. Between them and \(k\) retained output resources use computational-basis permutations and diagonal phases, and \(X\)-basis measurements of retired wires with subsequent use of the outcomes as classical controls. Classical random choices and discarding are harmless. Under **uniform** input phase labels the starting density matrix is computational-basis diagonal. Every such operation preserves diagonality, including the conditional state on the retained wires after any retired \(X\) measurement. Thus measuring the retained \(k\) wires in \(X\) produces a uniform \(k\)-bit word. In particular, if the prepared resources are exact products of \(X\)-eigenstates on every raw-mask and measurement branch, their sign vector has full support. It cannot range over just two common-sign words or a fixed polynomial-size catalogue when \(k\) is superlogarithmic.

The quantitative version does not require products on individual branches. Let \(P,Q\) be the independent biased and uniform laws of the raw signs, with biases \(\eta_i\). For any fixed set of \(K\) retained \(X\)-measurement labels, let \(f(z)\in[0,1]\) be its conditional probability at raw label \(z\). The uniform argument gives \(\mathbb E_Q f=K2^{-k}\). Cauchy–Schwarz and \(f^2\le f\) give
\[
 \mathbb E_P f \le
       \left(\mathbb E_Q[(P/Q)^2]\ \mathbb E_Q f\right)^{1/2}
       =\sqrt{\,K2^{-k}\prod_i(1+\eta_i^2)\,}.
\]
Consequently a logarithmic squared-bias budget cannot place constant probability in a polynomial-size sign catalogue of superlogarithmically many simultaneous resources. This does not forbid an approximate preparation at a larger budget, general coherent gadgets, or a small **readout** Fourier support despite a large resource-sign support.

## Prior scope

[Montanaro](https://arxiv.org/abs/1607.08473) supplies the cubic phase path language. [Aharonov, Gao, Landau, Liu and Vazirani](https://arxiv.org/abs/2211.03999) use Pauli paths for noisy circuit sampling; the present exact sector rule retains a whole Clifford coefficient state when a flip label is fixed. The earlier [two-cubic fidelity estimator](FactorCubicPauliFidelity.md) also samples a squared Pauli spectrum by quadratic calculations, there for restricted cubic phase states rather than arbitrary-depth operator spectra with fault signs recorded. The resource majority and teleportation primitives are credited in the [noisy-Hadamard note](FactorCubicFaultMasks.md); no novelty is asserted for them.

The principal missing step is a uniform ordinary BQP compilation simultaneously keeping the decision gap, attaining a tractable character representation, and obtaining all needed representation data deterministically in polynomial time. The sampler alone and exact evaluation of one specified coefficient do not give those guarantees.

Run `python3 verify_factor_mask_stabilizer_sectors.py` in ordinary mode for exact finite comparisons of full matrix transforms, sector propagation, fixed-coefficient path calculations and majority coefficients.
