# Why a short subfactor filter does not directly distinguish two Ring-LWE rows

**Status, 2026-11-30.** The [short-subfactor construction](ring-lwe-short-subfactor-filter.md) makes a high-bias error character from \(r=\Theta(N\log\log N/\log N)\) NTT slots in polynomial time. Here a counting theorem shows why directly applying that filter to the public two-row secret-elimination observable does not produce a polynomial-time decision test. For a random public row ratio, with overwhelming probability **none** of the polynomially many short filters on one chosen factor fiber remains short after the ratio acts. This is a limitation of the specified linear-character route, not of nonlinear decoding or all adaptive algorithms.

## 1. The precise observable and necessary shortness

Use the split-prime power-of-two model \(R_q=\mathbb F_q[X]/(X^N+1)\), \(q\equiv1\pmod{2N}\), with independent integer coefficient errors of mass proportional to \(\exp(-x^2/(2\sigma^2))\). Conditional on the first public multiplier \(a_0\) being a unit, two samples give the public ratio \(c=a_1a_0^{-1}\), uniform in \(R_q\), and the secret-free observable

\[
z=b_1-cb_0=e_1-ce_0\pmod q. \tag{1}
\]

For an integer coefficient vector \(v\), let \(\ell_v(w)=\sum_jv_jw_j\bmod q\), and let \(v_c\) be the centered coefficient lift of \(M_c^Tv\bmod q\), where \(M_c\) is negacyclic multiplication by \(c\). Then

\[
\mathbb E\exp\left(\frac{2\pi i}{q}\ell_v(z)\right)
=\Phi(v)\overline{\Phi(v_c)},\qquad
\Phi(v)=\prod_j\mathbb E\exp(2\pi i v_jE_j/q). \tag{2}
\]

The conjugate appears because the second error has a minus sign. The one-dimensional theta estimate proved in the [arithmetic-uncertainty note](ring-lwe-ntt-arithmetic-uncertainty.md), after converting its Gaussian width to standard deviation \(\sigma\), yields for all sufficiently large \(\sigma\)

\[
|\Phi(v)|\le
\exp\left[-\frac{\pi^2\sigma^2}{4q^2}\|v\|_2^2
       +3N e^{-\pi^2\sigma^2}\right]. \tag{3}
\]

For clarity, the estimate follows coordinatewise from \(\psi(x)\le\exp[-(\pi^2/4)\sigma^2\|x\|^2+3e^{-\pi^2\sigma^2}]\): for \(\|x\|\le1/4\), factor out the nearest Poisson-Gaussian term and bound the remaining tails; for \(\|x\|\ge1/4\), use the stronger uniform bound \(e^{-\pi^2\sigma^2/16}\). Thus an inverse-polynomial bias \(|\Phi(v)|\ge N^{-B}\) forces

\[
\|v\|_2\le T_B:=\frac q\sigma
  \sqrt{\frac{8(B+2)\log N}{\pi^2}} \tag{4}
\]

for large \(N\) when \(\sigma^2=\omega(\log N)\). The constant in (4) has slack; if \(\|v\|>T_B\), (3) is at most \(N^{-2(B+2)+o(1)}\). Since each factor in (2) has modulus at most 1, a two-row character of inverse-polynomial bias must have **both** \(\|v\|\le T_B\) and \(\|v_c\|\le T_B\).

## 2. Random public ratios destroy a fixed short filter

Fix any nonzero \(v\bmod q\) whose split-NTT support has \(r\) slots. In the Fourier coefficient-pairing convention,

\[
\ell_v(w)=N^{-1}\sum_{\rho^N=-1}v(\rho^{-1})w(\rho).
\]

Multiplication of \(w\) by random uniform \(c\) therefore multiplies the \(r\) nonzero Fourier weights by independent uniform field elements \(c(\rho)\). Consequently \(v_c\bmod q\) is uniform in the \(r\)-dimensional coefficient subspace with that NTT support. Every \(r\)-dimensional subspace of \(\mathbb F_q^N\) has a set of \(r\) coefficient positions on which projection is injective. Hence for every \(0\le T<q/2\),

\[
\Pr_c[\|v_c\|_2\le T]
\le\left(\frac{2\lfloor T\rfloor+1}{q}\right)^r. \tag{5}
\]

This uses only field linear algebra and a coefficient cube count; it makes no Gaussian assumption. At \(T=T_B\) and \(\sigma/\sqrt{\log N}\to\infty\), the base in (5) is \(o(1)\).

## 3. Uniform closure over all short filters on one factor fiber

Let \(N=hr\), with \(h\) a power of two, and fix one \(\eta^h=-1\). The short-subfactor filters form the \(h\)-dimensional lattice

\[
\Lambda_\eta=\{g\in\mathbb Z^h:g_k\equiv d\eta^k\pmod q
\text{ for some }d\in\mathbb F_q\}.
\]

Write \(\widehat g\in\mathbb Z^N\) for \(g\) embedded in the coefficient positions \(0,r,\ldots,(h-1)r\). Every usable nonzero vector of norm below \(q\) has exactly \(r\) NTT support slots. The [arithmetic uncertainty theorem](ring-lwe-ntt-arithmetic-uncertainty.md) gives the first-minimum bound \(\lambda_1(\Lambda_\eta)\ge q^{1-1/h}\): it also covers nonzero \(q\)-multiples, whose norm is at least \(q\). A sphere-packing count of lattice points in the radius-\(T\) ball gives

\[
K_\eta(T):=|\{g\in\Lambda_\eta:\|g\|_2\le T\}|
\le\left(1+\frac{2T}{q^{1-1/h}}\right)^h. \tag{6}
\]

Union bounding (5) over every nonzero \(g\) in that ball, and over all \(h\) choices of \(\eta\) if desired, yields

\[
\Pr_c\!\left[\exists\eta,g:\ 0<\|g\|_2\le T<q/2,
\ \|M_c^T\widehat g\|_{2,\mathrm{centered}}\le T\right]
\le h\left(1+2Tq^{-1+1/h}\right)^h
       \left(\frac{2\lfloor T\rfloor+1}{q}\right)^r. \tag{7}
\]

Take the near-entropy-scale \(h\) of the previous note, assume \(q\le N^C\), \(\sqrt{\log N}\ll\sigma\le(\log N)^A\), and set \(T=T_B\) for fixed \(B\). Because \(h=\Theta(\log N/\log\log N)\), the prefactor \(h(1+2Tq^{-1+1/h})^h\) is at most \(N^{O_{A,B,C}(1)}\). Meanwhile \((2T+1)/q=O(\sqrt{\log N}/\sigma)=o(1)\) and \(r=\Theta(N\log\log N/\log N)\), so the right side of (7) is negligible. Thus, even after inspecting the random ratio \(c\), an algorithm cannot find an inverse-polynomial-bias two-row character **within this entire one-fiber short-filter family**, except with negligible probability.

More explicitly, since \(h\) is the largest power of two below (6) in the previous note, \(h>H/2\) and \(q^{1/h}\le(\log N)^{2(A+1)}\). Thus \(Tq^{-1+1/h}=O((\log N)^{2(A+1)+1/2})\), and the logarithm of the prefactor is \(O(h\log\log N)=O(\log N)\). This justifies the polynomial factor used in the negligible-probability conclusion.

The conclusion does not cover filters with other NTT support shapes, nonlinear functions of \(z,c\), or joint processing of more rows. It isolates the next computational problem: exploit the enumerable short-error alphabet or another global invariant without reducing the task to a simultaneously short pair of linear characters.

## 4. Exact finite check

Run `python verify_short_filter_two_row.py` (SymPy is used by its imported short-filter constructor). At \(N=4,q=17,h=2\), it enumerates all \(17^4\) public ratios, verifies that the transpose action on a fixed filter is uniform on exactly \(17^2=289\) image vectors with 289 preimages each, and enumerates the four nonzero subfactor filters of norm at most 5. For the fixed filter, \(\Pr(\|v_c\|_2\le5)=9/289\approx0.03114\), below the coefficient-cube bound \((11/17)^2\approx0.41869\). These toy numbers check the linear-algebra count; the asymptotic theorem comes from (3)--(7), not from this experiment.
