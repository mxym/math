# Finite width order and the continuum clock over Frobenius rings

Uniform rectangular matrix chains over finite chain rings have an exact width-permutation symmetry on their final image type. This symmetry fails for every non-chain commutative local Frobenius ring, and the failure can be measured exactly on just two maps from a cyclic initial module. Nevertheless, all such local Frobenius rings admit a continuum extinction clock: when the widths diverge, the limiting process deletes one socle line at a time. Its state is the actual module isomorphism type, not a tuple of Smith invariants, and its law can remember how the ring branches.

These are forward laws of fully specified, uniformly drawn linear maps. There is no recovery problem, sample analysis of a concrete scheme, or claim about other matrix ensembles.

## 1. Setup and results

Let \(R\) be a finite commutative local ring, with maximal ideal \(\mathfrak m\), residue field \(F\) of size \(q\), and \(\dim_F\operatorname{soc}R=1\), the local Frobenius condition. Write \(e=\log_q|R|\). For any finite \(R\)-module \(H\), put \(\ell(H)=\log_q|H|\) and \(s(H)=\dim_F\operatorname{soc}H\), where the socle consists of the elements killed by \(\mathfrak m\). These lengths are integers. In the chain \(H_i=A_iH_{i-1}\subset R^{m_i}\), each \(A_i\) is an independent matrix of independent uniform entries with \(m_i\) rows and \(m_{i-1}\) columns. The initial submodule in \(R^{m_0}\) is given. Let \(T_m\) denote the transition on abstract module types for output width \(m\).

**Exact finite result.** The kernels \(T_m\) commute for all positive widths precisely when \(R\) is a chain ring. If \(R\) is not a chain ring, put \(g=\dim_F\mathfrak m/\mathfrak m^2\ge2\). There is a specified ideal \(K\) of length three such that, starting from \(H_0=R\) and using widths \(m,k\),
\[
\begin{split}
 &\Pr_{m,k}[K\subseteq\operatorname{Ann}(H_2)]
     -\Pr_{k,m}[K\subseteq\operatorname{Ann}(H_2)]\\
 &\hspace{35mm}=q\,\delta\epsilon(\delta-\epsilon)(1-\delta)(1-\epsilon),
       \qquad \delta=q^{-m},\quad\epsilon=q^{-k}.                       \tag{1}
\end{split}
\]
Thus every pair of unequal widths gives different final isomorphism-type laws. The observable is determined by that type, not by coordinates in the final ambient space. For a finite commutative Frobenius ring not assumed local, the exact commutation criterion is that all its local factors are chain rings.

**Continuum result.** Keep \(R\) fixed and let the minimal output width of a triangular chain tend to infinity. A step of width \(m_i\) uses clock length \(\delta_i=q^{-m_i}\). From any fixed initial type, at finite accumulated clocks the chain converges to the continuous-time process with generator
\[
      \mathcal Q f(H)=\sum_{\substack{L\le H\\\ell(L)=1}}
                         \bigl[f(H/L)-f(H)\bigr].                      \tag{2}
\]
If the initial types contain embedded free ranks tending to infinity, the law at any positive clock \(t\) instead converges to the entrance law from infinite free rank for (2). These statements hold in TV for every fixed finite list of finite clock observations (strictly positive for the entrance result). Widths need not be comparable to one another or to the starting dimension. In contrast with kernels at finite widths, the limiting dynamics on an interval depend on its accumulated clock; they need not be determined by \(q,e\) alone.

## 2. Uniform restriction and the polynomial transition

Every nonzero submodule of a finite module contains a simple submodule, and every simple submodule lies in the socle. Fix an additive character \(\lambda\) of \(R\) that is nontrivial on its socle. No nonzero ideal lies in the kernel of \(\lambda\): any such ideal contains the whole one-dimensional socle. It follows that \(r\mapsto[x\mapsto\lambda(rx)]\) identifies \(R\) with its additive character module \(\widehat R\). For any finite \(R\)-module \(H\), composing a linear map \(H\to R\) with \(\lambda\) identifies \(\operatorname{Hom}_R(H,R)\) with \(\widehat H\). An explicit inverse sends a character \(\chi\) on \(H\) to the linear map whose value at \(h\) represents the character \(r\mapsto\chi(rh)\) of \(R\). This also shows that every linear map from a submodule into \(R\) extends, since an additive character of a finite abelian subgroup extends to the ambient group. This is the standard Frobenius character duality (compare [Wood](https://doi.org/10.1353/ajm.1999.0024)).

Consequently a uniform ambient matrix restricts to a uniform homomorphism \(f:H\to R^m\); every fiber of the restriction has the same size. For any \(J\le H\), the maps killing \(J\) are the maps from \(H/J\), so
\[
                         \Pr[J\subseteq\ker f]=\delta^{\ell(J)},
                      \qquad \delta=q^{-m}.                            \tag{3}
\]
This proves that the type transition is Markov even given the preceding ambient submodules. By Möbius inversion on the finite submodule lattice,
\[
                 \Pr[\ker f=J]=\sum_{U\ge J}\mu(J,U)\delta^{\ell(U)}.   \tag{4}
\]
The finite-state kernel for a fixed bounded length is thus a polynomial in \(\delta\), with coefficients determined by submodule inclusions and quotient types. It is not a Smith-type formula for a non-chain ring.

We will also use \(\ell(H)\le e\,s(H)\), and in fact \(H\) embeds in \(R^{s(H)}\). Choose an injection of its socle into the socle of that free module and extend each coordinate. The extended map is injective, since any nonzero kernel would meet the socle. It follows also that every abstract finite type is an allowable initial submodule.

## 3. The exact two-width order defect

A commutative finite local ring with \(\dim_F\mathfrak m/\mathfrak m^2\le1\) is a chain ring. Indeed a generator modulo \(\mathfrak m^2\) generates \(\mathfrak m\) by repeatedly using nilpotence; every power is then principal, and an ideal with least occurring valuation \(a\) contains a unit times the \(a\)-th power of that generator, so is precisely that power. For a chain ring, commutation is the [uniform generator/Smith-transpose argument](https://github.com/mxym/math/blob/31855b764d934cb96a21c7ee8e0a52c5d5f0b678/research/euclidean-tensor-geometry/theoretical-cryptography/chain-ring-width-clock.md#3-why-the-exact-finite-kernels-commute). In brief, on dual module types a width-\(m\) map produces the submodule generated by \(m\) uniform independent elements; the extension property identifies all linear combinations of its coordinates with the dual image. For two such samples compose a uniform map \(R^m\to H^\vee\) with a uniform \(m\times k\) coefficient matrix. Conditional on the latter, its Smith form says the outcome is generated by independent uniform points in the corresponding fixed powers of the maximal ideal times \(H^\vee\). The transpose preserves the Smith diagonal list and exchanges the two widths. This proves sufficiency.

Suppose now \(g\ge2\). Let \(L=\operatorname{soc}R=\operatorname{Ann}(\mathfrak m)\). The socle of \(R/L\) equals \(\operatorname{Ann}(\mathfrak m^2)/L\); indeed \(\mathfrak m x\subseteq L\) is equivalent to \(\mathfrak m^2 x=0\). By the character duality the annihilator of \(\mathfrak m^2\) has order \(|R/\mathfrak m^2|=q^{1+g}\). Thus \(\operatorname{soc}(R/L)\) is a \(g\)-space over \(F\). Take \(K\) to be the preimage of a chosen two-dimensional subspace in that socle. Then \(K\) has length three and any nonzero submodule of \(K\), being also a nonzero ideal of \(R\), contains \(L\). The remaining proper submodules are the \(q+1\) distinct length-two preimages of lines in \(K/L\).

Start from \(R\), restrict the first map to \(K\), and denote its kernel there by \(U\). By (3) the probabilities for \(U=0,L,\text{a specified length-two ideal},K\) are respectively
\[
       1-\delta,\quad \delta-(q+1)\delta^2+q\delta^3,\quad
                        \delta^2-\delta^3,\quad \delta^3.             \tag{5}
\]
Conditional on the first image of \(K\), the second map kills it with probability \(\epsilon^{\ell(K/U)}\), again by (3). The final image of \(R\) is cyclic, and its annihilator is exactly the kernel of the composite map out of \(R\). Its probability of containing \(K\) is therefore
\[
       (1-\delta)\epsilon^3+
       (\delta-(q+1)\delta^2+q\delta^3)\epsilon^2+
       (q+1)(\delta^2-\delta^3)\epsilon+\delta^3.
\]
Subtract the expression with \(\delta,\epsilon\) exchanged to obtain (1). In particular its noncommutation occurs already at the term of total degree three, and has the indicated sign at all finite unequal widths. A finite commutative Frobenius ring decomposes by its local factors. Each factor is Frobenius by the character-module criterion, and uniform entries give independent factor chains. If any factor is not a chain ring, project onto it and use (1); otherwise exact commutation holds factorwise.

## 4. From polynomial steps to the clock

For any fixed length bound \(B\) there are only finitely many types with \(\ell(H)\le B\). Uniformly on them, (3)–(4) give
\[
               T_m=I+q^{-m}\mathcal Q+O_{R,B}(q^{-2m})                \tag{6}
\]
in row TV. A kernel of length at least two contains some submodule of length two, and a finite union bound with (3) makes its probability \(O_{R,B}(\delta^2)\). Thus each socle line is the full kernel with probability \(\delta+O_{R,B}(\delta^2)\), yielding (2) and (6). The process with generator (2) is well-defined from a finite start, each jump removing exactly one unit of length. The sum of the one-step error bounds in comparing discrete and continuous laws up to a bounded clock is \(O_{R,B}(\max_i\delta_i)\), using \(e^{\delta\mathcal Q}=I+\delta\mathcal Q+O_{R,B}(\delta^2)\) on that finite state set and \(\sum_i\delta_i^2\le(\max_i\delta_i)\sum_i\delta_i\). A clock position between discrete endpoints may use the preceding endpoint at another \(O_{R,B}(\max_i\delta_i)\) cost. These couplings handle joint observations.

The uniform tightness argument for large starts requires care: in a non-chain ring, quotienting can **increase** the socle dimension, so it is not legitimate to sum all steps whose width is below current socle dimension as a decreasing sequence of widths. Instead let \(Z_B\) be the clock used until first entering length at most \(B\), or until the list of widths ends, including its crossing step. We claim
\[
                    \mathbb E Z_B\le C_Rq^{-B/e}
                                  +\frac{\delta_*}{1-q^{-1}},
                         \qquad \delta_*=\max_i q^{-m_i}.              \tag{7}
\]
At length \(\ell>B\), put \(s=s(H)\ge\ell/e\). Restriction to the socle gives an independent uniform \(m\times s\) matrix over \(F\). A map is injective exactly when it is injective there. If \(m\ge s\), survival without a drop is at most \(\exp(-q^{s-1}\delta)\) by the standard full-column-rank product; if \(m<s\), survival without a drop is zero. Hence in either case it is at most \(\exp(-q^{\ell/e-1}\delta)\). After entering length \(\ell\), the expected total clock charged to steps ending without a drop is at most \(q^{1-\ell/e}\): for clock points \(u_i\) counted from entry, sum
\(\sum (u_i-u_{i-1})e^{-q^{\ell/e-1}u_i}\) and bound by the decreasing exponential's integral. This applies conditional on the entry information.

For the leaving step, if \(m\ge\ell/e\), charge its clock at most \(q^{-\ell/e}\) at that same length. These charges can all be summed over integer lengths \(\ell>B\), each entered at most once. Only steps with \(m<\ell/e\) need another bound. After such a step the length is at most \(em\), since the image lies in \(R^m\), and length never increases. Thus at the next step of that kind its width is strictly less than the previous such width, even if in the meantime the socle rank went up. Their clocks sum to at most \(\delta_* /(1-q^{-1})\). This proves (7), using length rather than monotonicity of socle rank.

In continuous time the exit rate at length \(\ell\) is \((q^{s(H)}-1)/(q-1)\ge q^{\ell/e-1}\), so the expected time to reach length at most \(B\) is \(O_R(q^{-B/e})\), uniformly over finite starting types. By Markov's inequality, (7) and its continuous counterpart give uniform tightness at every clock bounded away from zero, for both discrete and continuous chains.

## 5. Entrance law and ring dependence

Partially order module types by embeddability. The kernels \(T_m\) are monotone: for an embedding \(H\subseteq H'\), restrict a uniform homomorphism of \(H'\) to \(H\); the resulting images remain nested, and the smaller map is uniform. Their continuous-time limit from bounded starts is monotone by (6). Start the continuous process at \(R^b\) and let \(b\to\infty\). The laws at each \(t>0\) increase in this order and are tight by (7)'s continuous form. They have a unique TV limit \(\mu_t\) on the countable type space: every upper set has a monotone limit, upper sets determine the law (a singleton is the difference of its principal upper set and the strict upper set), and tightness yields TV-convergent subsequences. The Markov semigroup gives \(\mu_{t+u}=\mu_t e^{u\mathcal Q}\), and the laws are TV-continuous for \(t>0\), by truncating the start at \(t/2\) to bounded length and using finite-state continuity. This constructs the entrance law.

For a discrete chain with diverging embedded free rank, at a target positive clock \(t\) a fixed \(R^b\) gives a stochastic lower comparison for all sufficiently large chains. Its limit is the bounded-start continuous chain by (6); take \(b\to\infty\). For the upper comparison take a small \(a\in(0,t)\). At the last endpoint before \(a\), (7) bounds length by a fixed \(B\) with arbitrarily high probability once the mesh is small; on this good event the type embeds in \(R^B\) by Section 2. The remaining chain is stochastically at most the one starting there from \(R^B\), whose limit over clock \(t-a\) is at most \(\mu_{t-a}\). Send the exceptional probability to zero, then \(a\to0\) using continuity. This proves convergence on every upper-set test; tightness gives convergence in TV. Bounded-length truncation at the first of several positive clocks and (6) on the remaining intervals give joint convergence. These arguments also cover terminal clocks that merely converge to the chosen positive time.

The entrance extinction probability is strictly between zero and one at every positive \(t\), tends to zero at zero and to one as \(t\to\infty\). The upper limit at zero and strict nonextinction use the lower comparison with one simple module of survival \(e^{-t}\). Positive extinction at time \(t\) follows by bounded-state tightness at \(t/2\) and the positive probability of finishing the finitely many remaining jumps in time \(t/2\). The large-time limit follows from the uniform mean bound with \(B=0\). Already from the finite start \(R\), the limiting dynamics can distinguish rings with the same \(q,e\). The first jump has rate one and produces \(R/L\), whose socle dimension is \(g\); reaching length at most \(e-2\) by small time \(t\) has probability
\[
                         \frac{q^g-1}{2(q-1)}\,t^2+O_R(t^3).
\]
This is the two-exponential holding-time calculation, not a claim that \(g\) classifies the whole entrance law.

## 6. Prior scope and finite checks

[P-adic random matrix product laws](https://arxiv.org/abs/2011.09356) and [reflecting Poisson edge walks](https://arxiv.org/abs/2312.11702) give the chain-ring/integer antecedents. The finite width-transposition mechanism for chain rings and its nonstationary clock were established in the pinned companion cited above. The additional claims are the exact failure for every unequal width pair over non-chain local Frobenius rings, and an entrance law on actual module types even though the finite kernels fail to commute. In particular the new tightness estimate cannot rely on nonincreasing Smith-generator counts. The verifier checks (1), (3) and the local socle structure in the equal-characteristic ring \(\mathbb F_2[x,y]/(x^2,y^2)\) and the mixed-characteristic ring \((\mathbb Z/4)[x]/(x^2)\), and also checks the length-based narrow-width accounting. These forward model examples are not specific scheme parameters.
