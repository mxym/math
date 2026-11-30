# Where joint CRT error information must reappear

**Status, 2026-11-30.** The [constant-support mixing theorem](ring-lwe-crt-constant-support-mixing.md) makes every fixed-size CRT view asymptotically uniform at the target coefficient width. This note gives a converse at a growing, often sublinear, number of slots: sufficiently many CRT coordinates of the *same error polynomial* are almost maximally far from uniform. The sharp counting threshold below approaches the entropy of the original error vector. This identifies an information window, not an efficient distinguisher or Ring-LWE solver. The model is the coefficientwise integer discrete Gaussian; canonical/dual-ideal widths must be converted before applying the formulas.

## 1. A support-counting converse

Let \(N=2^a\), let \(q\equiv1\pmod{2N}\) be prime, and let \(e\in R=\mathbb Z[X]/(X^N+1)\) have independent coefficient errors \(E_k\sim D_{\mathbb Z,\sigma}\), with mass proportional to \(\exp(-x^2/(2\sigma^2))\). For any set \(S\) of \(r\) split CRT slots, write \(P_S\) for the law of \((e(\rho_j))_{j\in S}\in\mathbb F_q^r\), and \(U_S\) for uniform on that space. For any integer \(B\ge0\),

\[
\operatorname{TV}(P_S,U_S)
\ge 1-\Pr[\max_k|E_k|>B]-\frac{(2B+1)^N}{q^r}. \tag{1}
\]

Indeed the coefficient cube \([-B,B]^N\) has at most \((2B+1)^N\) elements, so its image under *any* map to \(\mathbb F_q^r\) has uniform probability at most \((2B+1)^N/q^r\). The true law assigns that image probability at least \(1-\Pr[\max|E_k|>B]\). Taking this image as a total-variation test event proves (1). No independence of the CRT coordinates is assumed.

The discrete Gaussian is \(\sigma\)-subgaussian: completing the square in its moment-generating function leaves a shifted Gaussian theta sum, maximal at an integer shift by Poisson summation. Thus \(\Pr(|E_k|>B)\le2e^{-B^2/(2\sigma^2)}\). For any fixed \(A>0\), put

\[
B_A=\left\lceil\sigma\sqrt{2(A+2)\log N}\right\rceil.
\]

The union bound and (1) give the explicit uniform-in-\(S\) inequality

\[
\operatorname{TV}(P_S,U_S)
\ge 1-2N^{-(A+1)}-\exp\bigl(N\log(2B_A+1)-r\log q\bigr). \tag{2}
\]

In particular, if

\[
r\log q\ge N\log(2B_A+1)+(A+2)\log N, \tag{3}
\]

then \(\operatorname{TV}(P_S,U_S)\ge1-O(N^{-A})\) for **every** such slot set. The threshold is a counting statement; it does not make membership in the image of the short-error cube computationally easy.

## 2. An entropy-sharp typical-set converse

Write \(Z(\sigma)=\sum_{z\in\mathbb Z}e^{-z^2/(2\sigma^2)}\). For \(\varepsilon>0\), define the energy-typical set

\[
T_\varepsilon=\left\{x\in\mathbb Z^N:\sum_kx_k^2\le N\sigma^2(1+\varepsilon)\right\}.
\]

Poisson summation gives \(Z(\sigma)=\sqrt{2\pi}\sigma\Theta(\sigma)\), where \(\Theta(\sigma)=\sum_{z\in\mathbb Z}e^{-2\pi^2\sigma^2z^2}\) decreases with \(\sigma\). Consequently, for \(0<t<1\),

\[
\mathbb E\exp\!\left(\frac{tE_k^2}{2\sigma^2}\right)
=\frac{Z(\sigma/\sqrt{1-t})}{Z(\sigma)}
\le(1-t)^{-1/2}.
\]

Chernoff optimization at \(t=\varepsilon/(1+\varepsilon)\) yields

\[
\Pr[e\notin T_\varepsilon]
\le\exp\!\left[-\frac N2\bigl(\varepsilon-\log(1+\varepsilon)\bigr)\right]. \tag{4}
\]

Every \(x\in T_\varepsilon\) has probability at least \(Z(\sigma)^{-N}e^{-N(1+\varepsilon)/2}\). Since total probability is at most one,

\[
|T_\varepsilon|\le Z(\sigma)^N e^{N(1+\varepsilon)/2}.
\]

The image of \(T_\varepsilon\) in any \(r\) CRT slots is a test event. Therefore, uniformly for every slot set \(S\),

\[
\operatorname{TV}(P_S,U_S)\ge
1-\exp\!\left[-\frac N2(\varepsilon-\log(1+\varepsilon))\right]
-\exp\!\left[N\log Z(\sigma)+\frac N2(1+\varepsilon)-r\log q\right]. \tag{5}
\]

For fixed \(A>0\), take \(\varepsilon=\sqrt{8(A+2)\log N/N}\le1\). The elementary inequality \(\varepsilon-\log(1+\varepsilon)\ge\varepsilon^2/4\) makes the first error at most \(N^{-(A+2)}\). If

\[
r\log q\ge N\left(\log Z(\sigma)+\frac{1+\varepsilon}{2}\right)+(A+2)\log N, \tag{6}
\]

then \(\operatorname{TV}(P_S,U_S)\ge1-2N^{-(A+2)}\). This improves the box threshold (3): for \(\sigma\ge1\), \(\log Z(\sigma)=\log(\sqrt{2\pi}\sigma)+O(e^{-2\pi^2\sigma^2})\), so the leading per-coefficient threshold is \(\log(\sqrt{2\pi e}\sigma)\), up to \(O(\sqrt{\log N/N})\) and the exponentially small theta correction.

## 3. The sublinear window for polynomial moduli

When \(q=N^{\Theta(1)}\) and \(\sigma=\operatorname{polylog}(N)\), the sharper condition (6) holds for a sufficiently large choice of

\[
r=O\!\left(\frac{N\log\log N}{\log N}\right)=o(N), \tag{7}
\]

with a sufficiently large constant in the \(O\)-term depending on the modulus and width exponents. For example, \(\sigma=\log N\) lies in the requested \(\omega(\sqrt{\log N})\) regime. The companion theorem says every **fixed** \(r\) has negligible total variation; (5) says an explicitly sublinear growing \(r\) has total variation tending to one. Therefore the shared short-error information necessarily reappears between these two scales.

The test event in the sharper proof asks whether an observed \(r\)-slot vector has a preimage in the coefficient Euclidean ball \(T_\varepsilon\). Finding or recognizing such a preimage is a modular short-solution problem. Ring-LWE adds a hidden secret shift in each row. Neither (5) nor the entropy gap produces a polynomial-time algorithm; they identify the type of joint CRT object on which a global algorithm could plausibly act.

## 4. What one actual Ring-LWE row reveals

The statistical gap is present in the public Ring-LWE sample, not just in an error vector handed to the analyst. Let the projected secret \(s_S\) and public multiplier \(a_S\) be independent uniform vectors in \(\mathbb F_q^r\), and let \(b_S=a_S\odot s_S+e_S\), where \(\odot\) denotes coordinatewise multiplication. Conditional on any \(a_S\) with no zero coordinates, \(a_S\odot s_S\) is uniform, so \(b_S\) is uniform. Also \(H(b_S\mid a_S,s_S)=H(P_S)\). Hence the **exact** one-row information identity is

\[
I(s_S;b_S\mid a_S=a)=r\log q-H(P_S)
\ge r\log q-N\bigl(\log Z(\sigma)+1/2\bigr) \tag{8}
\]

for every all-nonzero \(a\). Entropy is measured in nats. The last inequality follows from \(H(P_S)\le H(e)=N(\log Z(\sigma)+\mathbb E E_k^2/(2\sigma^2))\) and the moment-generating bound above, which implies \(\mathbb E E_k^2\le\sigma^2\). Since \(q\ge2N+1\), an independent uniform \(a_S\) has all coordinates nonzero with probability at least \(1-r/q\), tending to one for the sublinear \(r\) in (7).

At the sufficient threshold (6), (8) is at least \(N\varepsilon/2+(A+2)\log N\). Thus this growing projection already contains many bits about a uniform secret in a *single* public row, even though every fixed-size projection is asymptotically useless. Mutual information does not provide a polynomial-time way to extract those bits. The concrete computational task remains efficient hidden-shift recovery for the projected short-error law.

## 5. Two-row elimination exposes a decision signal

There is also a secret-free *observable* with a sharp statistical gap. Take two independent rows \((a_i,b_i=a_i\odot s_S+e_{i,S})\), and condition on \(a_{1,j}\ne0\) for every \(j\in S\). Compute in polynomial time

\[
c_j=a_{2,j}/a_{1,j},\qquad
z=b_2-c\odot b_1=e_{2,S}-c\odot e_{1,S}.
\]

Under the uniform-response null model, \(z\) is exactly uniform conditional on the public labels. Under Ring-LWE, both coefficient errors lie in \(T_\varepsilon\) except with probability at most twice (4). The set

\[
W_c=\{P_S(x_2)-c\odot P_S(x_1):x_1,x_2\in T_\varepsilon\}
\]

has size at most \(|T_\varepsilon|^2\). Thus, for **every** public multiplier ratio \(c\),

\[
\operatorname{TV}(\mathcal L(z\mid c),U_S)\ge
1-2e^{-N(\varepsilon-\log(1+\varepsilon))/2}
-e^{2N\log Z(\sigma)+N(1+\varepsilon)-r\log q}. \tag{9}
\]

With the same \(\varepsilon\) as above and \(r\log q\ge2N(\log Z(\sigma)+(1+\varepsilon)/2)+(A+2)\log N\), the distance is at least \(1-3N^{-(A+2)}\). For polynomial \(q\) and polylogarithmic \(\sigma\), this still needs only \(r=O(N\log\log N/\log N)=o(N)\) slots. The proof supplies a distinguishing *event*, but recognizing membership in \(W_c\) is a two-short-preimage problem. It is not a polynomial-time test.

For all \(N\) CRT slots, the same identity is the familiar normal-form transformation \(z=e_2-(a_2/a_1)e_1\): it produces a Ring-LWE instance with the first error as a short secret. Partial projection does not remove that computational core. A polynomial-time test for the law in (9) versus uniform would solve the split-prime decision problem from two samples; constructing that test is the concrete open step.

## 6. The high-noise endpoint of the stated parameter class

The condition \(\sigma=\omega(\sqrt{\log N})\) alone also contains information-theoretically unsolvable widths unless an upper relation to \(q\) is imposed. From the positive Poisson character formula in the companion theorem, every nonzero Fourier coefficient of one coefficient error modulo \(q\) is at most \(4\exp(-2\pi^2\sigma^2/q^2)\) for \(\sigma\ge1\). Fourier Parseval and Cauchy--Schwarz yield

\[
\operatorname{TV}(D_{\mathbb Z,\sigma}\bmod q,U_{\mathbb F_q})
\le2\sqrt q\,e^{-2\pi^2\sigma^2/q^2}. \tag{10}
\]

For \(m=\operatorname{poly}(N)\) independent Ring-LWE rows, tensorization gives distance at most \(2mN\sqrt q\,e^{-2\pi^2\sigma^2/q^2}\) from uniformly random responses even when the public labels and secret are fixed. At \(\sigma/q=\omega(\sqrt{\log N})\), this is negligible for polynomial \(q,m\); no classical or quantum postprocessing of those classical rows can recover the secret. The algorithmic target should therefore be read in its nontrivial range, such as \(\omega(\sqrt{\log N})\ll\sigma\ll q\), with the exact convention for \(\sigma\) specified.

