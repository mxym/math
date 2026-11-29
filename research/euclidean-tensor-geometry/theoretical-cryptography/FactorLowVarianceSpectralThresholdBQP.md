# A vanishing-variance BQP-complete local spectral threshold

The high-variance results for [one spectral threshold](FactorFixedLocalityGaussianLaw.md) and [ordered threshold branches](FactorSharpSpectralBranchThresholds.md) do not give a statement for arbitrary low-variance measurements at shrinking energy resolution. The following is a complementary boundary with one cutoff, already on an all-zero input.

**Theorem.** There is a uniformly described \(4\)-local positive semidefinite qubit Hamiltonian family \(H\) with the following properties:
* each term has rational complex entries and norm at most two, and each qubit is incident on a bounded number of terms;
* the all-zero computational state has energy variance \(\Theta(N^{-4})\) for \(N\) total qubits, while the full local incidence is bounded independently of \(N\);
* at one explicitly described cutoff \(\theta\), at distance \(\Theta(N^{-2})\) from the spectrum, the promise that the cumulative spectral probability is at least \(3/5\) versus at most \(9/20\) is BQP-complete.

Thus the margin is of the same order as the actual standard deviation, despite vanishing variance. The construction is not a uniform rescaling of the Hamiltonian: the list contains fixed norm-two positive terms. A deterministic polynomial algorithm estimating all these sharp probabilities to sufficiently small fixed additive error would imply P \(=\) BQP. The ground energy itself is known, and no separation or unconditional classical lower bound is claimed.

## 1. A bounded-incidence work circuit

Start from a uniform BQP circuit on all-zero work qubits, with the classical instance preparation included. Amplify its acceptance probability \(p_{\rm acc}\) to at least \(99/100\) or at most \(1/100\). We can choose a fixed universal set of one- and two-qubit exact rational complex unitaries and their inverses. For instance the real one-qubit rotation with entries \(3/5,4/5\), the phase \(\operatorname{diag}(1,(3+4i)/5)\), and CNOT give a dense universal set up to global phases: the single-axis rotations have dense powers (the corresponding rational complex unit phase is not a root of unity), and the two different axes generate all single-qubit rotations projectively. The phase fails to be a root of unity because the rational trace \(6/5\) would then be an algebraic integer. Standard uniform finite-gate compilation applies, with slack in the amplification if necessary.

Unroll the work wires: after each original gate, SWAP each of its used logical wires into a fresh initially zero physical qubit, recording its new location. The forward work circuit \(V\) then has at most one incoming SWAP, one original gate and one outgoing SWAP per work site, with polynomial overhead. Unused original sites can be removed. Let \(-Z_{\rm out}\) be the final accept reflection on the actual output site. Use the circuit for
\[
                       W=V^\dagger(-Z_{\rm out})V,\qquad W^2=I .
\tag{1}
\]
Its chronological list of gates has length \(s\), each work site incident on at most seven of them counting the inverse and reflection. On the work vacuum \(u_{\rm w}\), \(W\)'s \(+1\) eigenspace weight is \(p_{\rm acc}\).

## 2. A positive hopping cycle

Choose \(M=(128(s+1))^2\) physical clock qubits on a cycle and reserve an active interval of \(s+1\) consecutive clock positions at its end. Put \(r=M-s-1\), so the idle sites are \(0,\ldots,r-1\). Chronological gates \(W_t\) of (1) are on the internal active edges \(t=r,\ldots,M-2\), with identity on all other edges including the wrap. Thus \(W_{M-1}\cdots W_0=W\), and the history unitary before each idle position is exactly identity. The clock pair \((t,t+1\bmod M)\) supports the term
\[
 h_t=P_{\rm one}\otimes I-
        \bigl(|01\rangle\langle10|\otimes W_t
                      +|10\rangle\langle01|\otimes W_t^\dagger\bigr),
 \qquad P_{\rm one}=|01\rangle\langle01|+|10\rangle\langle10| .
\tag{2}
\]
On the one-occupation pair subspace the block matrix is
\(\bigl(\begin{smallmatrix}I&-W_t^\dagger\\-W_t&I\end{smallmatrix}\bigr)\), with eigenvalues zero and two; elsewhere it is zero. This is at most \(4\)-local, positive, and has norm two. Let
\[
          H_0=\sum_t h_t+\gamma N_{\rm c},\quad
 N_{\rm c}=\sum_t |1\rangle\langle1|_t,\quad
          \gamma=2/M^2,\quad \theta=3/M^2 .
\tag{3}
\]
This uses only one-body clock shifts, not a global occupation-penalty Hamiltonian. Each clock site belongs to two hopping terms and one field.

In the sector \(N_{\rm c}=1\), \(\sum_t h_t=2I-S-S^\dagger\), where
\(S=\sum_t |t+1\bmod M\rangle\langle t|\otimes W_t\). Conjugating by the clock-controlled prefix \(U_t=W_{t-1}\cdots W_0\) gauges away the edges except the final twist \(W\). Thus on the \(+1\) and \(-1\) work eigenspaces we have respectively periodic and antiperiodic clock shifts. The \(+\) sector alone has a zero propagation eigenvalue, with uniform clock vector. All other propagation eigenvalues are at least \(4/M^2\): their absolute phase modulo \(2\pi\) is at least \(\pi/M\), and \(2-2\cos x\ge4x^2/\pi^2\) for \(|x|\le\pi\). Hence the only \(N_{\rm c}=1\) eigenspace at or below \(\theta\) is the gauged periodic zero mode, of energy \(\gamma\). The full clock vacuum has energy zero for every work state; all sectors \(N_{\rm c}\ge2\) lie at energy at least \(2\gamma=4/M^2\) by positivity. This proves
\[
                       \operatorname{dist}(\theta,\operatorname{Spec}H_0)
                                        =1/M^2 ,
\tag{4}
\]
using also that the \(+1\) eigenspace of (1) is nonzero.

## 3. A smooth product clock with exact cumulative weight

Choose a rational profile \(q_i\in[0,1]\) on clock sites, vanishing on the active interval, and equal to one on at least \(97M/100\) idle sites. Use a smooth taper at the two boundaries. Here is one explicit choice. Use
\(g(x)=3x^2-2x^3\) on \(0\le x\le1\), extended by zero below zero and one above one. Set \(B=\lfloor M/100\rfloor\), and put \(q_i=g(i/B)g((r-1-i)/B)\) on idle sites and zero otherwise. For the chosen \(M\), \(s+1+2B\le3M/100\), so the stated plateau property holds. This profile is \(C^1\) under real interpolation around the circle with Lipschitz first derivative. Its first differences are \(O(M^{-1})\) and second differences \(O(M^{-2})\).

With the rational stereographic parameter \(t_i=q_i/(2\sqrt M)\), set
\[
 a_i=\frac{1-t_i^2}{1+t_i^2},\quad b_i=\frac{2t_i}{1+t_i^2},\quad
 c_i=\frac{b_i}{a_i}=\frac{q_i/\sqrt M}{1-q_i^2/(4M)} .
\tag{5}
\]
The physical product for the moment is \(u=\bigotimes_i(a_i|0\rangle+b_i|1\rangle)\otimes u_{\rm w}\); active clock sites are exactly zero. The probability of the clock vacuum is \(\omega_0=\prod_i a_i^2\). The amplitude of the one-occupation configuration at \(i\), before normalization, is \(\sqrt{\omega_0}\,c_i\), supported only in the idle interval. The history gauge acts as identity on this portion. Projecting onto the uniform clock vector therefore gives **exactly** the cumulative probability
\[
            q_{\rm low}=\omega_0+
                \omega_0\frac{(\sum_i c_i)^2}{M}\,p_{\rm acc}.
\tag{6}
\]
This is a probability of one spectral half-line on the original full product state, with a known clock-vacuum contribution, not a conditional probability after selecting sector one.

For useful elementary bounds, \(b_i^2\le1/M\), while on the plateau \(M b_i^2=(1+1/(4M))^{-2}\ge127/128\). Thus
\[
 \omega_0\ge (1-1/M)^M\ge e^{-M/(M-1)}>1/3,\qquad
 \omega_0\le \exp[-(97/100)(127/128)]<2/5 .
\tag{7}
\]
Also \(\sum_i c_i\ge (97/100)\sqrt M\). Hence the second coefficient in (6) is at least \((97/100)^2/3\), and is at most one since it is a projection weight on a component of a normalized input. Equations (6)–(7) and the amplified work promise give \(q_{\rm low}>3/5\) in the yes case and \(q_{\rm low}<9/20\) in the no case.

## 4. Exact source accounting and the small variance

Write the real single-site clock vector as \(\phi_i=(\cos\alpha_i,\sin\alpha_i)\), where \(\alpha_i=2\arctan(t_i)\). Its adapted orthogonal vector is \(\phi_i^\perp=(-\sin\alpha_i,\cos\alpha_i)\). The smooth profile gives, uniformly around the cycle,
\[
    |\alpha_{i+1}-\alpha_i|=O(M^{-3/2}),\qquad
    |\alpha_{i+1}-2\alpha_i+\alpha_{i-1}|=O(M^{-5/2}).
\tag{8}
\]
Indeed the interpolated \(q_i\) has derivative of size \(O(M^{-1})\) and a derivative with Lipschitz constant \(O(M^{-2})\); the smooth stereographic angle map has bounded derivatives on the relevant compact interval. Periodic extension is valid because the active interval and taper endpoints are zero with zero derivative.

On \(u\), every nonidentity work edge in (2) acts exactly as the idle edge, i.e. as zero, because both its clock sites are active vacuum. Consequently the vector \((\sum h_t)u\) equals the vector obtained from the homogeneous clock operator \(\sum_i (I-\operatorname{SWAP}_{i,i+1})\), since (2) with identity gate is \(I-\operatorname{SWAP}\) on that pair. This is an equality of source vectors on the particular state only; their spectra can differ.

Let \(\Delta_i=\alpha_{i+1}-\alpha_i\), \(e_i=\sin\Delta_i\cos\Delta_i\). Expand an idle edge on \(\phi_i\otimes\phi_{i+1}\) in the two adapted bases. The reference scalar is \(\sin^2\Delta_i\), the single-site source coefficients at \(i,i+1\) are \(-e_i,+e_i\), and the two-site coefficient is \(\sin^2\Delta_i\). This follows by expanding the swapped product as
\[
 (\cos\Delta_i\,\phi_i+\sin\Delta_i\,\phi_i^\perp)
 \otimes
 (\cos\Delta_i\,\phi_{i+1}-\sin\Delta_i\,\phi_{i+1}^\perp).
\]
One-site sources add from neighboring edges, while different two-site supports are orthogonal. Therefore the actual propagation variance is exactly
\[
          \operatorname{Var}_u\Bigl(\sum_t h_t\Bigr)
             =\sum_i(e_{i-1}-e_i)^2+\sum_i\sin^4\Delta_i .
\tag{9}
\]
The derivative of \(\sin x\cos x\) has absolute value at most one, so (8) bounds the two sums by \(O(M^{-4})\) and \(O(M^{-5})\) respectively. The clock shift has variance \(\gamma^2\sum_i b_i^2(1-b_i^2)=O(M^{-4})\), and the norm triangle inequality for centered source vectors gives the same upper bound for their sum. This stronger small-variance estimate uses the cancellation of adjacent one-site deviations, not just local overlap counting.

For the matching lower order, energy zero has probability \(\omega_0\), while every nonvacuum occupation has energy at least \(\gamma\). For two independent copies of the measured energy \(E,E'\), \(2\operatorname{Var}(E)=\mathbb E(E-E')^2\ge2\omega_0(1-\omega_0)\gamma^2\). Equation (7) gives \(\operatorname{Var}_u H_0=\Theta(M^{-4})\). The work site count is \(O(s+1)\), so \(N=\Theta(M)\).

Finally pull \(H_0\) back by the product of local rational rotations \(\bigl(\begin{smallmatrix}a_i&-b_i\\b_i&a_i\end{smallmatrix}\bigr)\). The input is now all zero, and norm, support, spectrum, rationality and positivity of each term are unchanged. No Hamiltonian-wide scale factor has been applied.

The construction, amplitudes in (5), and threshold have polynomial bit descriptions. BQP membership follows by local Hamiltonian simulation and phase estimation at energy accuracy below a constant fraction of \(1/M^2\), using (4) and the polynomial sum of term norms. A constant number of repetitions suffices given the probability promise gap. No membership claim is made for arbitrary instances having energies exponentially close to their cutoff.

[Janzing–Wocjan–Zhang, arXiv:0710.1615](https://arxiv.org/abs/0710.1615) already reduce BQP to energy measurements on a computational basis input in a translationally invariant chain, with an output partition of the energy axis. [Cifuentes et al., arXiv:2410.13937](https://arxiv.org/abs/2410.13937) discuss the cyclic phase-reflection spectrum in matrix-function reductions. Those are precedents for clock encodings, spectral grids and broad energy-measurement hardness. Here the narrower simultaneous conditions are **one monotone cutoff with constant cumulative gap**, \(\Theta(N^{-4})\) actual variance and bounded incidence on a rational local list with fixed norm-two terms. A smoothly tapered weak product clock attains both constant cumulative weight and the low true variance. There is no claim of translational invariance or priority for circuit-to-Hamiltonian reductions.

The companion checks verify the exact periodic projection and weak product overlaps, positivity of the local hopping terms, and the cancellation in (9) on finite rational fixtures.
