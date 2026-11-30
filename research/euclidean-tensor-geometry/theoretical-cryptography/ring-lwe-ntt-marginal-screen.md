# The one-coordinate NTT recovery criterion and its smoothing obstruction

**Status, 2026-11-30.** This identifies a genuine polynomial-time search algorithm under an explicit marginal-bias condition, then shows why that condition fails for the standard split, power-of-two cyclotomic family with polynomial modulus and independent coefficient Gaussian error. The conclusion concerns **one NTT coordinate at a time**. Joint NTT coordinates retain the full error structure and remain a possible route toward the main polynomial-time Ring-LWE goal.

## 1. Conditional polynomial-time search algorithm

Let \(N\) be a power of two, \(q\) a prime with \(q\equiv1\pmod{2N}\), and \(R_q=\mathbb F_q[X]/(X^N+1)\). Fix a root \(\rho\in\mathbb F_q\) of \(X^N+1\). For independent Ring-LWE samples \(b_i=a_i s+e_i\), evaluation gives scalar samples

\[
B_i=A_iS+E_i\pmod q,\qquad
(A_i,B_i,S,E_i)=(a_i(\rho),b_i(\rho),s(\rho),e_i(\rho)). \tag{1}
\]

Since \(a_i\) is uniform in \(R_q\), \(A_i\) is uniform in \(\mathbb F_q\), independently of \(E_i\). For \(u\in\mathbb F_q\) and \(t\in\mathbb F_q^*\), form

\[
C_{\rho,t}(u)=\frac1m\sum_{i=1}^m
\exp\!\left(\frac{2\pi i t(B_i-uA_i)}q\right). \tag{2}
\]

Write \(\Phi_\rho(t)=\mathbb E\exp(2\pi i tE_i/q)\). Then

\[
\mathbb E C_{\rho,t}(u)=
\begin{cases}\Phi_\rho(t),&u=S,\\0,&u\ne S.\end{cases} \tag{3}
\]

Thus, if the public error law has a known \(t\ne0\) with \(|\Phi_\rho(t)|\ge\epsilon\), enumerating the \(q\) candidate values of \(u\) and taking the largest \(|C_{\rho,t}(u)|\) recovers \(S\) using \(m=O(\epsilon^{-2}\log(Nq/\delta))\) samples, with failure probability at most \(\delta/N\). Apply this to all \(N\) roots and invert the NTT to recover \(s\). The total running time is polynomial in \(N,q,1/\epsilon,\log(1/\delta)\). In particular, \(q=\operatorname{poly}(N)\) and \(\epsilon\ge1/\operatorname{poly}(N)\) give a polynomial-time Ring-LWE solver for that parameter family. This is the standard evaluation-attack mechanism in Fourier form; special weak Ring-LWE/PLWE instances have long been studied by [Elias–Lauter–Ozman–Stange](https://eprint.iacr.org/2015/106.pdf).

## 2. Exact error-character formula

Now assume the coefficients \(e_k\) are independent centered discrete Gaussians with mass proportional to \(\exp(-\pi z^2/\sigma^2)\), and let \(\rho\) have multiplicative order \(2N\). Put \(\psi_\sigma(x)=\mathbb E\exp(2\pi ixe_k)\). Independence and Poisson summation give

\[
\Phi_\rho(t)=\prod_{k=0}^{N-1}\psi_\sigma(t\rho^k/q),\qquad
\psi_\sigma(x)=
\frac{\sum_{j\in\mathbb Z}e^{-\pi\sigma^2(j-x)^2}}
     {\sum_{j\in\mathbb Z}e^{-\pi\sigma^2j^2}}. \tag{4}
\]

Residues inside \(\psi_\sigma\) are represented in \([0,q)\). All factors are positive and invariant under \(x\mapsto-x\). The powers \(\rho^0,\ldots,\rho^{N-1}\) contain exactly one member of each pair \(\{h,-h\}\) of the size-\(2N\) subgroup \(H=\langle\rho\rangle\). Consequently \(\Phi_\rho(t)\) is constant as \(t\) varies over a multiplicative coset of \(H\); it is also the same for every primitive \(2N\)-th root \(\rho\).

## 3. Why the condition fails for the standard asymptotic family

Assume \(q\le N^C\) for a fixed \(C\) and \(q\equiv1\pmod{2N}\). Then \(|H|=2N\ge q^{1/C}\). The [Bourgain–Glibichuk–Konyagin multiplicative-subgroup exponential-sum theorem](https://doi.org/10.1112/S0024610706022721) gives, for some \(\nu(C)>0\), a uniform bound \(|\sum_{h\in H}e^{2\pi i a h/q}|\le O_C(|H|q^{-\nu(C)})\) for every \(a\ne0\); see also [Kowalski's proof exposition](https://arxiv.org/abs/2401.04756). Fourier expansion of a half-length interval then implies that every coset \(tH\) has \((1/2+o(1))|H|\) elements whose centered residue has magnitude at least \(q/4\). Because this interval is invariant under negation, at least \((1/2+o(1))N\) of the *half-orbit* \(t\rho^k\), \(0\le k<N\), have that property.

For \(\sigma\ge3\), the theta quotient in (4) satisfies \(\psi_\sigma(x)\le\exp(-\pi\sigma^2/32)\) whenever the distance of \(x\) to the nearest integer is at least \(1/4\). Hence, uniformly over nonzero \(t\),

\[
|\Phi_\rho(t)|\le \exp(-\Omega_C(N\sigma^2)). \tag{5}
\]

Parseval and Cauchy–Schwarz turn (5) into an actual marginal-distribution bound:

\[
\operatorname{TV}\bigl(\mathcal L(e(\rho)),U(\mathbb F_q)\bigr)
\le \tfrac12\sqrt{\sum_{t\ne0}|\Phi_\rho(t)|^2}
\le \tfrac12\sqrt q\,e^{-\Omega_C(N\sigma^2)}. \tag{6}
\]

Thus under \(q=\operatorname{poly}(N)\) and \(\sigma=\omega(\sqrt{\log N})\), every **single** NTT error coordinate is exponentially close to uniform. The projected scalar samples \((A_i,B_i)\) are equally close to uniform pairs, independently of \(S\). Even polynomially many scalar samples have negligible distinguishing information. This closes the one-coordinate version of (2) in the target regime, but says nothing comparable about the **joint vector** of all NTT coordinates: the inverse NTT maps that vector back to a small coefficient error.

## 4. Finite checks

Run `python ring_lwe_ntt_marginal_screen.py`. The script evaluates (4) using the Poisson-summation theta series, checks coset invariance, and independently computes the marginal by cyclic convolution where double precision permits.

| \(N,q,\sigma\) | \(\max_{t\ne0}|\Phi_\rho(t)|\) | Parseval TV upper bound | direct-convolution TV |
|---|---:|---:|---:|
| \(4,17,1.5\) | \(2.12\times10^{-1}\) | \(3.23\times10^{-1}\) | \(1.95\times10^{-1}\) |
| \(8,97,2.0\) | \(5.38\times10^{-3}\) | \(1.19\times10^{-2}\) | \(7.27\times10^{-3}\) |
| \(16,193,3.0\) | \(9.96\times10^{-12}\) | \(2.82\times10^{-11}\) | \(2.39\times10^{-11}\) |
| \(32,257,3.5\) | \(1.07\times10^{-39}\) | \(4.27\times10^{-39}\) | below double precision |

These are finite numerical screens, not estimates of asymptotic constants in (5). The open algorithmic task is to use **cross-coordinate correlations** of the NTT error vector, or an equivalent dense feature of the full \((a,b)\) sample, in polynomial time.

## 5. Exact cross-coordinate cancellation and its scale

Cross-coordinate information is real. For the two roots \(\rho\) and \(-\rho\), the joint character with equal frequency \(t\) satisfies

\[
t\bigl(e(\rho)+e(-\rho)\bigr)
=2t\sum_{k\text{ even}} e_k\rho^k. \tag{7}
\]

This cancels half of the coefficient errors, so its Fourier bias is generally much larger than either one-coordinate bias. More generally, for any power-of-two \(r\mid N\), choose \(\zeta=\rho^{2N/r}\), roots \(\rho_j=\rho\zeta^j\), and frequencies \(t_j=t\zeta^{-jk_0}\), \(0\le j<r\). Orthogonality of the order-\(r\) roots gives the exact identity

\[
\sum_{j=0}^{r-1}t_j e(\rho_j)
=rt\sum_{k\equiv k_0\;({\rm mod}\;r)}e_k\rho^k. \tag{8}
\]

The right side contains \(N/r\) independent error coefficients. Its bias equals the one-coordinate bias of a degree-\(N/r\) cyclotomic NTT error at a rescaled frequency. If \(N/r\ge N^\eta\) for a fixed \(\eta>0\) and \(q\le N^C\), the subgroup argument of Section 3 still gives \(\exp(-\Omega_{C,\eta}(\sigma^2N/r))\) bias for these structured joint characters. Thus this cancellation becomes a potential polynomial-sample signal only when the number of joined NTT coordinates approaches \(N\) closely enough that \(N/r=N^{o(1)}\). This is a statement about the explicit family (8), not about every possible \(r\)-coordinate statistic.

The separate exhaustive script `ring_lwe_ntt_pair_scan.py` searches all nonzero frequency pairs for adjacent roots and for \((\rho,-\rho)\):

| \(N,q,\sigma\) | largest adjacent-root bias | largest opposite-root bias |
|---|---:|---:|
| \(8,97,2.0\) | \(1.43\times10^{-1}\) | \(1.86\times10^{-1}\) |
| \(16,193,3.0\) | \(1.88\times10^{-6}\) | \(2.27\times10^{-5}\) |
| \(32,257,3.5\) | \(3.97\times10^{-24}\) | \(5.47\times10^{-16}\) |

The pair gain is substantial at these sizes, but the observed bias still decays rapidly. Equation (8) explains how to obtain larger signals by joining more coordinates; a polynomial-time solver would also need to recover the corresponding unknown secret vector without enumerating \(q^r\) possibilities.
