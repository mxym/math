# Explicit sparse Fourier decision tests and short Ring-SIS search

**Objective.** The goal is still a polynomial-time algorithm for standard Ring-LWE. This note proves a restricted algorithmic equivalence: every polynomial-size, public-label-dependent *explicit Fourier list* that distinguishes random-secret Ring-LWE in expectation exposes a short public Ring-SIS relation. Conversely, a polynomial-time short-relation finder gives such a test. The theorem says nothing about dense Fourier sums represented implicitly, response-adaptive frequency choices, or arbitrary nonlinear algorithms.

## Model

Let $R_q=\mathbb F_q[X]/(X^N+1)$, with $N$ a power of two and $q\equiv1\pmod{2N}$ prime. Draw independent $a_i\leftarrow R_q$ and one uniform secret $s\leftarrow R_q$, then $b_i=a_is+e_i\bmod q$ for $1\le i\le m$. All $mN$ integer error coefficients are independent $D_{\mathbb Z,\sigma}$ with probability proportional to $\exp[-x^2/(2\sigma^2)]$. Compare this distribution with independent uniform $a_i,b_i$. Assume $m$ and $q$ are polynomial in $N$ and $\sigma^2=\omega(\log N)$.

After seeing only $a=(a_1,\ldots,a_m)$, an algorithm emits at most $K$ frequency tuples $u^{(k)}=(u^{(k)}_1,\ldots,u^{(k)}_m)\in R_q^m$ and complex weights $c_k(a)$ with $\sum_k|c_k(a)|\le B$ for every $a$. Both $K$ and $B$ are polynomial in $N$. The statistic is

\[
T(a,b)=\sum_{k=1}^K c_k(a)\,
\exp\!\left(\frac{2\pi i}{q}
  \left[\sum_i u_i^{(k)}b_i\right]_0\right). \tag{1}
\]

Frequency representatives are centered coefficientwise in $[-(q-1)/2,(q-1)/2]$ before defining $Q(u)=\sum_i\|u_i\|_{2,\mathrm{coeff}}^2$. A zero tuple contributes equally under both input laws and can be removed.

## Sparse Fourier-to-SIS theorem

Suppose the expectation gap satisfies

\[
\left|\mathbb E_{\rm RLWE}T-\mathbb E_{\rm unif}T\right|
\ge\varepsilon,\qquad
\varepsilon^{-1}=\operatorname{poly}(N). \tag{2}
\]

Then on a fresh public tuple $a$ with probability at least $\varepsilon/(2B)$, the emitted list contains a nonzero tuple $u$ such that

\[
\sum_i a_i u_i=0\pmod q,\qquad
Q(u)\le\frac{4q^2}{\pi^2\sigma^2}
\left[\log\!\frac{2B}{\varepsilon}
      +3mN e^{-\pi^2\sigma^2}\right]. \tag{3}
\]

For polynomial $B,m$ and $\sigma^2=\omega(\log N)$, this is $Q(u)=O(q^2\log N/\sigma^2)$. The reduction simply executes the test's public-list generator, checks each listed kernel equation and norm, and repeats on fresh public tuples. Its success probability and work are polynomially bounded. Thus a claimed sparse-Fourier polynomial-time distinguisher of this type would **itself** supply the missing short Ring-SIS finder.

**Proof.** For a tuple $u$, write $\chi_u(b)=\exp(2\pi i[\sum_i u_i b_i]_0/q)$. On uniform responses $\mathbb E_b\chi_u=0$ whenever $u\ne0\bmod q$. On Ring-LWE responses,

\[
\chi_u(b)=\exp\!\left(\frac{2\pi i}{q}
  \left[\left(\sum_i u_i a_i\right)s+\sum_i u_i e_i\right]_0\right).
\]

The coefficient-zero pairing $(v,s)\mapsto[vs]_0$ is nondegenerate over $\mathbb F_q$: if $v\ne0$, an appropriate monomial coefficient of $s$ appears with nonzero weight $\pm v_j$. Averaging uniform $s$ therefore annihilates every term with $\sum_i u_i a_i\ne0$. A kernel term has expectation $\Phi_\sigma(u)=\mathbb E_e\chi_u(e)$, a product of $mN$ nonnegative real discrete-Gaussian characteristic factors.

Let $t$ be a centered coefficient divided by $q$. The Poisson theta formula gives $\varphi_\sigma(t)=\sum_{\ell\in\mathbb Z}\exp[-2\pi^2\sigma^2(\ell-t)^2]/\Theta_\sigma(0)$. For $\sigma\ge3$ and $|t|\le1/2$, the direct nearest-term/tail estimate used in `ring-lwe-short-filter-two-row-closure.md` yields

\[
0\le\varphi_\sigma(t)
\le\exp[-(\pi^2/4)\sigma^2t^2+3e^{-\pi^2\sigma^2}].
\]

Multiplying over coefficients gives

\[
0\le\Phi_\sigma(u)
\le\exp\!\left[-\frac{\pi^2\sigma^2Q(u)}{4q^2}
                +3mN e^{-\pi^2\sigma^2}\right]. \tag{4}
\]

For fixed $a$, let $H(a)$ be the maximum $\Phi_\sigma(u)$ among its listed nonzero kernel tuples, or zero if none. The expectation gap is at most $B\mathbb E_a H(a)$ by the triangle inequality. Equation (2) implies $\mathbb E_aH(a)\ge\varepsilon/B$. Since $0\le H\le1$, $\Pr_a[H(a)\ge\varepsilon/(2B)]\ge\varepsilon/(2B)$. For that term, solve (4) for $Q(u)$ to obtain (3). $\square$

## SIS-to-sparse Fourier converse

Suppose a polynomial-time public-row algorithm returns, with inverse-polynomial probability, a nonzero kernel tuple with $Q(u)\le Cq^2\log N/\sigma^2$ for a fixed constant $C$. Set $T(a,b)=\chi_u(b)$ on success and zero on failure. This is one explicit character with $B=K=1$. It has zero uniform expectation, while the discrete-Gaussian Poisson lower bound from `ring-lwe-mske-output-interface.md` gives

\[
\mathbb E_{\rm RLWE}T
\ge\Pr[\text{success}]\,
\exp[-2\pi^2\sigma^2Q(u)/q^2]\,
\Theta_\sigma(0)^{-mN}
\ge\frac1{\operatorname{poly}(N)}. \tag{5}
\]

The positivity of the Gaussian characteristic factors prevents cancellation across successful public batches. Standard bounded-statistic averaging then gives a polynomial-time decision test; the split-cyclotomic search-to-decision interface recovers the secret.

## Consequence for algorithm design

Explicitly listing only polynomially many public-dependent linear characters cannot bypass the short-relation search. The same conclusion holds if the list is generated using more polynomially many public samples: $m$ merely changes the dimension of the SIS tuple and the negligible theta correction. A prospective polynomial-time Ring-LWE algorithm that avoids this search must use something outside the theorem's scope, such as a dense Fourier statistic with a polynomial-size implicit evaluation, a response-adaptive frequency rule, or a non-Fourier decoding method. This is a **model-specific equivalence**, not a general hardness statement for Ring-LWE.
