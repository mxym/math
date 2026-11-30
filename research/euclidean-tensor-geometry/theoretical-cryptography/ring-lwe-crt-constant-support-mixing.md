# Constant-support CRT projections of coefficient-Gaussian Ring-LWE are asymptotically uniform

**Status, 2026-11-30.** This closes the fixed-size CRT-block Fourier algorithm in `ring-lwe-crt-block-fft-recovery.md` for polynomial split prime moduli and coefficient Gaussian width growing faster than \(\sqrt{\log N}\). It also covers *unequal* weights and arbitrary fixed-size CRT slot sets. It is a statement about the specified coefficient-error law and observations of at most a fixed number of CRT slots per row, not a Ring-LWE solver or a lower bound against algorithms that use a growing number of slots together. Translating a canonical/dual-ideal Ring-LWE parameter to the coefficient width used here requires its exact normalization.

## 1. Model and theorem

Let \(N=2^a\to\infty\), let \(q\) be prime with \(q\equiv1\pmod{2N}\) and \(q\le N^C\) for a fixed \(C\), and put \(R_q=\mathbb F_q[X]/(X^N+1)\). Let \(\zeta\) have order \(2N\) in \(\mathbb F_q^*\), and \(\rho_j=\zeta^{2j+1}\), \(0\le j<N\). Each coefficient of an error polynomial is drawn independently from the integer discrete Gaussian with mass proportional to \(\exp(-x^2/(2\sigma^2))\). Write \(e_S=(e(\rho_j))_{j\in S}\).

**Theorem.** Fix an integer \(r\ge1\). If \(\sigma=\omega(\sqrt{\log N})\), then, uniformly over all \(S\subseteq\{0,\ldots,N-1\}\) with \(1\le |S|\le r\),

\[
\operatorname{TV}(\mathcal L(e_S),U_{\mathbb F_q^{|S|}})
\le \tfrac12 q^{r/2}\exp\!\left(-\frac{\sigma^2N}{4r}\right)
=\operatorname{negl}(N) \tag{1}
\]

for all sufficiently large \(N\), where the threshold may depend on \(r,C\). If \(m=\operatorname{poly}(N)\) rows are independent and each row reveals at most \(r\) CRT response slots, selected independently of that row's error (for example from its public multiplier and past rows), their joint law is within \(m\) times the right side of (1) from the law in which every revealed response is independent uniform. Thus such per-row views have negligible information about the secret, even with arbitrary nonlinear or quantum postprocessing of the resulting classical data. This does not apply if many different views of the *same* row together reveal more than \(r\) slots.

## 2. One coefficient's character

For \(v\in\mathbb F_q\), write \(\|v/q\|=\min_{z\in\mathbb Z}|v/q-z|\). Poisson summation gives the positive character

\[
\varphi_\sigma(v)=\mathbb E\,e^{2\pi i ve/q}
=\frac{\sum_{z\in\mathbb Z}e^{-2\pi^2\sigma^2(z-v/q)^2}}
        {\sum_{z\in\mathbb Z}e^{-2\pi^2\sigma^2z^2}}.
\]

For \(\sigma\ge1\), put \(A=2\pi^2\sigma^2\), shift \(v/q\) to \(d=\|v/q\|\in[0,1/2]\), and divide the numerator by \(e^{-Ad^2}\). The terms at \(z=0,1\) total at most 2; the remaining terms are at most \(\sum_{j\ge1}e^{-Aj^2}+\sum_{j\ge1}e^{-Aj(j+1)}<2\). The denominator is at least 1. Hence

\[
0<\varphi_\sigma(v)\le4e^{-2\pi^2\sigma^2\|v/q\|^2}. \tag{2}
\]

## 3. Uniform cancellation for every sparse CRT character

Fix a nonzero character vector \(t=(t_j)_{j\in S}\), discard its zero entries, and denote the remaining support size by \(s\le r\). For \(0\le k<2N\), set

\[
V_k=\sum_{j\in S}t_j\rho_j^k\in\mathbb F_q,
\qquad D_{ij}=\operatorname{ord}(\rho_i/\rho_j)
=\frac{N}{\gcd(N,i-j)}. \tag{3}
\]

Every \(D_{ij}\) is a power of two. Consider the at most \(s(s-1)/2\) distinct numbers \(\log_N D_{ij}\) strictly between 0 and \(1/2\), together with the endpoints 0 and \(1/2\). Some consecutive pair \(a<b\) has gap

\[
b-a\ge\kappa_s:=\frac{1}{s(s-1)+2}. \tag{4}
\]

Let \(h=1\) if \(a=0\), and otherwise let \(h\) be the pair order with \(\log_N h=a\). It is a power of two with \(h\le\sqrt N\). Every pair order is either at most \(h\) or at least \(hN^{\kappa_s}\). Group the indices by \(i\sim j\) when \(D_{ij}\le h\). This is an equivalence relation because all the orders are powers of two.

For each residue \(0\le u<h\), write \(k=u+hv\), \(0\le v<2N/h\). In each group \(g\), all \(\rho_j^h\) agree; call the common value \(\theta_g\), and put \(C_g(u)=\sum_{j\in g}t_j\rho_j^u\). Then

\[
V_{u+hv}=\sum_g C_g(u)\theta_g^v. \tag{5}
\]

Each \(\theta_g\) has order \(2N/h\ge2\sqrt N\); for distinct groups, \(\operatorname{ord}(\theta_g/\theta_{g'})\ge N^{\kappa_s}\). Since \(q\le N^C\), these orders and the progression length \(2N/h\) exceed \(q^\epsilon\) for some constant \(\epsilon>0\) depending only on \(s,C\). Bourgain's [Theorem 3.2 on incomplete sparse exponential sums](https://www.numdam.org/item/10.1016/j.crma.2004.06.013.pdf) therefore gives, uniformly whenever at least one \(C_g(u)\ne0\),

\[
\left|\frac{h}{2N}\sum_{v=0}^{2N/h-1}
e^{2\pi i V_{u+hv}/q}\right|\le O(q^{-\delta}) \tag{6}
\]

for some \(\delta>0\). A shift from \(v=0\) to the source's \(v=1\) convention is absorbed into the nonzero coefficients.

At least \(h/s\) residue classes \(u\) have a nonzero \(C_g(u)\). To see this, choose any group \(g\) and divide \(C_g(u)\) by one nonzero factor \(\rho_j^u\). The result is an \(|g|\)-term Fourier sum of distinct \(h\)-th roots. It cannot vanish on \(|g|\) consecutive \(u\)'s: those equations form a nonsingular Vandermonde matrix. On the cyclic sequence of length \(h\), every run of \(|g|\) positions therefore contains a nonzero value, so at least \(h/|g|\ge h/s\) positions are nonzero.

Average (6) over all \(u\). The remaining progressions contribute at most 1 to the real part. For sufficiently large \(N\),

\[
\frac1{2N}\operatorname{Re}\sum_{k=0}^{2N-1}e^{2\pi i V_k/q}
\le1-\frac{1}{2s}. \tag{7}
\]

Because \(V_{k+N}=-V_k\), the left side is the average of \(\cos(2\pi V_k/q)\) over \(0\le k<N\). Using \(\sin^2(\pi x)\le\pi^2\|x\|^2\), (7) yields

\[
\sum_{k=0}^{N-1}\|V_k/q\|^2\ge\frac{N}{4\pi^2s}. \tag{8}
\]

The independent coefficient errors and (2) now imply that every nonzero joint character has bias

\[
\widehat P_S(t)=\prod_{k=0}^{N-1}\varphi_\sigma(V_k)
\le\exp\!\left[N\log4-\frac{\sigma^2N}{2s}\right]
\le\exp\!\left[-\frac{\sigma^2N}{4s}\right] \tag{9}
\]

once \(\sigma^2\ge4s\log4\). Finite Fourier Parseval gives

\[
\chi^2(P_S\Vert U_S)=\sum_{t\ne0}|\widehat P_S(t)|^2
\le(q^s-1)e^{-\sigma^2N/(2s)},
\qquad
\operatorname{TV}(P_S,U_S)\le\tfrac12q^{s/2}e^{-\sigma^2N/(4s)}. \tag{10}
\]

This proves (1). The row-batch statement follows by translation invariance of uniform \(b_S=a_Ss_S+e_S\), data processing, and a hybrid over independent rows.

## 4. What remains for the polynomial-algorithm goal

The conditional constant-block FFT recovery theorem remains a valid *finite-parameter implication*, but its required inverse-polynomial bias is asymptotically impossible under this theorem's hypotheses. Exhaustive finite search can still find better unequal-weight characters than equal-weight ones; their improvements do not survive at fixed support and growing coefficient width. For example, `joint_crt_bias.py --n 8 --q 17 --sigma 3 --max-support 3` returns maximal \(\log_{10}\) biases approximately \(-54.46,-22.16,-9.88\) for supports one, two, and three. These numbers only check a small instance; (1) is the asymptotic result.

The next algorithmic opening is a method that processes a growing number of CRT coordinates jointly in polynomial time while using the shared short-error structure. The theorem does not bound such global processing, composite or nonsplit moduli, nonproduct error laws, or the quantum preparation of a different input state. Any proposed recovery must still account for the exact Ring-LWE error normalization and give a polynomial sample and time bound.

