# Polynomial-time short filters for split cyclotomic subfactors

**Status, 2026-11-30.** This gives a constructive, same-modulus reduction from degree-\(N\) split-prime Ring-LWE to a degree-\(N/h\) *twisted* ring instance, using a short filter computed in only \(h\) integer dimensions. For polylogarithmic coefficient noise, a polynomial-time exact-SVP subroutine allows \(h=\Theta(\log N/\log\log N)\): the reduced degree is \(\Theta(N\log\log N/\log N)\), and each output error coefficient has standard deviation \(o(q)\). This reaches the scale of the earlier [CRT information window](ring-lwe-crt-support-entropy-window.md) constructively. It is **not** a polynomial-time Ring-LWE solver: the reduced instance still has growing dimension and a nonstandard error law.

## 1. Exact quotient and short-filter theorem

Let \(N\) and \(h\mid N\) be powers of two, \(r=N/h\), and let \(q\equiv1\pmod{2N}\) be prime. Work in \(R_q=\mathbb F_q[X]/(X^N+1)\). Choose \(\eta\in\mathbb F_q\) with \(\eta^h=-1\). The factor map

\[
\pi_\eta:R_q\longrightarrow Q_\eta:=\mathbb F_q[X]/(X^r-\eta)
\]

is surjective. If \(v=\sum_{j<N}v_jX^j\), its output coefficient at \(0\le j<r\) is

\[
P_\eta(v)_j=\sum_{k=0}^{h-1}\eta^k v_{j+kr}\pmod q. \tag{1}
\]

Consider the integer lattice

\[
\Lambda_\eta=\{g\in\mathbb Z^h:\exists c\in\mathbb F_q,
\ g_k\equiv c\eta^k\pmod q\text{ for all }k\}.
\]

It has determinant \(q^{h-1}\): modulo \(q\), it is the one-dimensional span of \((1,\eta,\ldots,\eta^{h-1})\). For any \(g\in\Lambda_\eta\) with associated \(c=g_0\bmod q\), define the public coefficient filter

\[
T_g(v)_j=\sum_{k=0}^{h-1}g_kv_{j+kr}\pmod q
=cP_\eta(v)_j. \tag{2}
\]

Given a Ring-LWE sample \(b=as+e\), output \(a'=\pi_\eta(a)\), \(b'=T_g(b)\), and \(s'=c\pi_\eta(s)\). Since \(\pi_\eta\) is a ring homomorphism,

\[
b'=a's'+e'\pmod q\quad\text{in }Q_\eta,
\qquad e'_j=\sum_{k=0}^{h-1}g_ke_{j+kr}. \tag{3}
\]

If \(c\ne0\), \(a'\) is fresh uniform in \(Q_\eta\); a uniform original secret also gives a uniform \(s'\). When the original error coefficients are iid, the \(r\) output error coefficients in (3) are iid because they use disjoint groups of \(h\) coefficients. For input coefficient variance \(v_\sigma\), their exact variance is \(v_\sigma\|g\|_2^2\). If the input coefficient law is \(\sigma\)-subgaussian, each output coefficient is \(\sigma\|g\|_2\)-subgaussian. The law is a convolution of integer Gaussians, generally **not** exactly a discrete Gaussian.

The filter polynomial \(G(X)=\sum_{k<h}g_kX^{kr}\) has nonzero split-NTT values on exactly the \(r\) roots satisfying \(X^r=\eta^{-1}\), and zero on the other \(N-r\) roots. Indeed \(G(X)\equiv c\sum_k(\eta X^r)^k\pmod q\); for any root \(x\) of \(X^N+1\), the geometric sum is \(h\) when \(x^r=\eta^{-1}\), and zero otherwise. The inverse fiber appears because (2) pairs coefficient vectors rather than multiplying them. The finite verifier checks the support count.

## 2. Finding a usable short filter in polynomial time

Let \(B=\lceil q^{1-1/h}\rceil\). The cube \(\{0,\ldots,B\}^h\) has more than \(q^{h-1}\) points, so two points have the same image under the quotient map \(\mathbb Z^h\to\mathbb F_q^h/\langle(1,\eta,\ldots,\eta^{h-1})\rangle\). Their nonzero difference belongs to \(\Lambda_\eta\) and has norm at most \(\sqrt h B\). Therefore an exact shortest-vector algorithm finds \(g\ne0\) with

\[
\|g\|_2\le\sqrt h\,\lceil q^{1-1/h}\rceil. \tag{4}
\]

Whenever the right-hand side is below \(q\), this \(g\) cannot be a nonzero vector of \(q\mathbb Z^h\), so \(c\ne0\) and (3) is valid. The lattice basis is computable by integer Hermite normal form from \(qI_h\) and the column \((1,\eta,\ldots,\eta^{h-1})^T\). The [Micciancio--Voulgaris exact-SVP algorithm](https://cseweb.ucsd.edu/~daniele/papers/Voronoi.pdf) takes \(2^{O(h)}\operatorname{poly}(h,\log q)\) time and space. Thus (4) is *algorithmic* when \(h=O(\log N)\), although it does not solve the resulting Ring-LWE instance.

The required \(\eta\) can be found by scanning field elements and checking \(\eta^h=-1\). This takes at most \(q\operatorname{poly}(\log q,h)\) time, which is polynomial in \(N\) under the stated polynomial-modulus regime; a random search is faster on average. No unproved deterministic primitive-root algorithm is needed for the complexity claim.

The arithmetic uncertainty bound in the companion note gives the reverse inequality \(\|g\|_2\ge q^{1-1/h}\) for every usable filter of this form. Thus (4) is within a factor \(\sqrt h(1+q^{-(1-1/h)})\) of the best possible coefficient norm for this support size. The reduction does not obtain a hidden extra noise saving from the quotient structure.

There is also an LLL-only version: for \(\delta=3/4\), its first basis vector obeys

\[
\|g_{\rm LLL}\|_2\le 2^{(h-1)/4}q^{1-1/h}. \tag{5}
\]

This gives a polynomial-time usable filter for, for example, \(h=\Theta(\sqrt{\log q})\) with a sufficiently small constant, since then \(2^{(h-1)/4}q^{-1/h}\to0\). It yields degree \(N/\Theta(\sqrt{\log N})\) for polynomial \(q\), with a noise-width bound that can be made \(o(q)\) for polylogarithmic \(\sigma\). The exact-SVP version reaches a smaller degree.

## 3. A near-entropy-scale asymptotic corollary

Suppose \(2N+1\le q\le N^C\) and \(\sigma\le(\log N)^A\) for fixed \(A>1/2,C>0\), with iid centered **\(\sigma\)-subgaussian** coefficient errors. In particular their variance is at most \(\sigma^2\), and this assumption includes the usual discrete Gaussian with standard-deviation parameter \(\sigma\). Choose the largest power-of-two \(h\) not exceeding

\[
H=\frac{\log q}{(A+1)\log\log N}. \tag{6}
\]

For large \(N\), \(h=\Theta(\log N/\log\log N)\), exact SVP is polynomial-time, and \(q^{1/h}\ge(\log N)^{A+1}\). Equation (4) gives

\[
\frac{\sigma\|g\|_2}{q}
\le\sigma\sqrt h\left(q^{-1/h}+q^{-1}\right)
=O\!\left(\frac1{\sqrt{\log N\log\log N}}\right)=o(1). \tag{7}
\]

Consequently \(c\ne0\), the output degree is

\[
r=N/h=\Theta\!\left(\frac{N\log\log N}{\log N}\right), \tag{8}
\]

and each output coefficient's first additive character has real bias at least \(1-2\pi^2\sigma^2\|g\|_2^2/q^2=1-O(1/(\log N\log\log N))\), by \(\cos x\ge1-x^2/2\). The coefficient error remains nontrivial: its absolute width can approach \(q/\sqrt{\log N\log\log N}\). This construction therefore gives an explicit high-bias **error** character at the same *order* of CRT support where the earlier entropy counting argument said information must reappear. Its phase becomes observable only after the correct projected secret is canceled; it is not a secret-free distinguisher and does **not** give an efficient search over the \(q^r\) possible projected secrets.

The output error also has an **enumerable typical alphabet**, despite its large numerical width. For any fixed \(D>0\), take \(T=\lceil\sigma\sqrt{2(D+2)\log N}\rceil\) and form

\[
\mathcal E_g=\left\{\sum_{k<h}g_kz_k\bmod q:|z_k|\le T\right\}. \tag{9}
\]

The subgaussian tail puts one output coefficient in this set with probability at least \(1-2hN^{-(D+2)}\). It can be enumerated in \((2T+1)^h\operatorname{poly}(h,\log q)\) time, and (6) implies

\[
|\mathcal E_g|\le(2T+1)^h
\le q^{\frac{A+1/2}{A+1}+o(1)}=\operatorname{poly}(N),
\qquad |\mathcal E_g|/q\le q^{-\frac1{2(A+1)}+o(1)}. \tag{10}
\]

Thus every proposed projected secret can be checked against a sparse, explicitly known error alphabet in polynomial time. Finding the secret without enumerating \(q^r\) candidates remains the unresolved step; the large alphabet does not meet the constant-degree conditions of small-support algebraic elimination.

The usual normal-form transformation can also be applied **after** this quotient map. A first reduced public multiplier \(a'_0\) is a unit with probability \((1-1/q)^r\), which tends to one here because \(r/q\le1/(2h)\). Conditional on that event and its first response, the new secret is \(e'_0\), with independent coefficients in \(\mathcal E_g\) except for the stated Gaussian tail. The later errors have the same independent law. This yields a precise degree-\(r\) **short-secret, short-error** twisted instance with a polynomial-time enumerable per-coefficient alphabet. It still has \(r\to\infty\) unknown coefficients and no known polynomial-time decoder.

## 4. What this does and does not reduce

For \(h=2\), the construction recovers the earlier \(c+dX^{N/2}\) rank-half character from the [arithmetic uncertainty note](ring-lwe-ntt-arithmetic-uncertainty.md). For larger \(h\), it gives a whole degree-\(r\) quotient sample with iid coefficient errors, instead of just one scalar character. Keeping one coefficient of each reduced sample is ordinary scalar LWE in \(r\) uniform secret coordinates; retaining all \(r\) coefficients preserves constacyclic coupling. This is a concrete remaining algorithmic target.

The output ring \(Q_\eta=\mathbb F_q[X]/(X^r-\eta)\) is *twisted*: for \(h>1\), \(\eta\ne-1\), so it is not literally the standard negacyclic \(\mathbb F_q[X]/(X^r+1)\) with the same coefficient-noise law. An abstract field-algebra isomorphism can change coefficient noise, so it cannot be used silently to iterate the reduction or invoke a standard Ring-LWE solver. The construction reduces polynomial degree, not the module rank of the earlier same-modulus MSKE problem.

The lower bound \(\|g\|_2\ge q^{1-1/h}\) also quantifies the price of a growing compression factor. If \(h\to\infty\) and \(q=N^{O(1)}\), then \(q^{-1/h}=N^{-o(1)}\): this one-filter construction cannot give an output standard-deviation ratio \(\sigma_{\rm out}/q\le N^{-\epsilon}\) for any fixed \(\epsilon>0\) when the input coefficient variance is bounded below by a positive constant. A downstream polynomial-time solver would have to work with the subpolynomial relative-noise gap in (7), or use information beyond this quotient instance.

The companion [two-row filter theorem](ring-lwe-short-filter-two-row-closure.md) shows that a random public ratio almost surely destroys the shortness of **every** filter on one such factor fiber. Thus the enumerable alphabet above is the remaining useful object for this quotient route; applying one of these filters directly to a two-row secret-elimination observable does not yield a decision algorithm.

The [lossless normal-form reduction](ring-lwe-lossless-subfactor-normal-form.md) proves that this filter is injective on the typical short-error cube at the chosen asymptotic parameters. Applying normal form before filtering makes the degree reduction search-preserving: recovery of the projected short secret permits polynomial-time recovery of the original uniform secret.

## 5. Finite algebra verification

Run `python verify_short_subfactor_filter.py` (SymPy required). It constructs \(\Lambda_\eta\), LLL-reduces it, checks its determinant and \(g_k\equiv c\eta^k\), counts the exact NTT support, verifies (3) on forty seeded samples per case, and checks the disjoint error-coordinate groups.

| \(N,q,h\) | output degree \(r\) | LLL filter \(g\) | \(\|g\|_2^2\) |
|---|---:|---|---:|
| \(4,17,2\) | 2 | \((4,1)\) | 17 |
| \(8,97,4\) | 2 | \((35,9,-6,4)\) | 1,358 |
| \(64,257,4\) | 16 | \((-64,16,-4,1)\) | 4,369 |
| \(128,12289,8\) | 16 | \((2194,714,2316,1213,630,-848,-3267,-167)\) | 23,975,839 |

These are finite identity checks. Their LLL filters need not attain the exact-SVP asymptotic width (7), and the small parameter values do not demonstrate an asymptotic Ring-LWE attack.
