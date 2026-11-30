# Natural boundary of a compact-ratio semiprime Dirichlet series

This note proves a conditional continuation theorem for a Dirichlet series supported on products of two distinct primes. The multiplier is a smooth function of their log ratio and imposes an arbitrarily narrow fixed ratio window. The conclusion includes the exact simple poles and their residues.

**Theorem (assuming the Riemann hypothesis for \(\zeta\)).** For every \(L>0\) there is an even, nonnegative \(W\in C_c^\infty(\mathbb R)\) supported on \([-L,L]\), with \(\int W=1\), such that
\[
 F_W(s)=\sum_{p<q}(\log p)(\log q)\,W(\log(q/p))\,(pq)^{-s}
 \qquad(\Re s>1)
\]
has a meromorphic continuation to \(\Re s>1/2\). Define \(K(z)=\int_{\mathbb R}W(h)e^{-zh}\,dh\). All poles in this half-plane are simple, and they are exactly:

| Pole \(s_0\) | Residue of \(F_W\) |
| --- | --- |
| \(1\) | \(K(0)/4=1/4\) |
| \((1+1/k)/2\), squarefree \(k\ge 2\) | \(K(s_0-1)\mu(k)/(2k)\) |
| \((1+\rho/k)/2\), squarefree \(k\ge 1\), nontrivial zeta zero \(\rho\) | \(-K(s_0-1)\mu(k)m(\rho)/(2k)\) |

Here \(\mu\) is the Möbius function and \(m(\rho)\) is the multiplicity of \(\rho\). The line \(\Re s=1/2\) is a natural boundary for meromorphic continuation: there is no meromorphic continuation across any of its points.

The continuation identity below applies to any even \(W\in C_c^\infty([-L,L])\), interpreted as a smooth function on \(\mathbb R\) supported on the stated interval. The special \(W\) prevents cancellation of candidate poles by the weight. No assumption of simple zeta zeros is used.

## 1. A smooth weight with a nonvanishing Laplace transform off the imaginary axis

For \(n\ge 1\), let \(a_n=L2^{-n}\) and let \(X_n\) be independent and uniform on \([-a_n,a_n]\). The sum \(X=\sum_n X_n\) converges absolutely and belongs to \([-L,L]\). Its even probability law has Fourier transform \(\prod_n\sin(a_nt)/(a_nt)\). For any integer \(A\ge 1\), the first \(A\) factors give a bound \(O_{A,L}((1+|t|)^{-A})\), and all remaining factors have modulus at most one on the real axis. Hence Fourier inversion, with differentiation under the integral, gives a smooth density \(W\) for \(X\), supported on \([-L,L]\). Independence and dominated convergence give
\[
 K(z)=\prod_{n\ge 1}\frac{\sinh(a_nz)}{a_nz},
\]
with factors interpreted by continuity at \(z=0\). The factors differ from \(1\) by \(O_B(a_n^2)\) uniformly on each compact \(B\subset\mathbb C\), so the product is locally uniform. All zeros of any factor are on the imaginary axis. Off that axis the product is nonzero, since the factors are nonzero and the sum of their distances from \(1\) converges. Also \(K(0)=1\).

## 2. Decompose the two-prime series on the log half-axis

Use the following measures on \([0,\infty)\):
\[
 d\nu(u)=\sum_p(\log p)\,\delta_{\log p}(du),\qquad
 d\lambda(u)=e^u\,du,\qquad dM(u)=d\nu(u)-d\lambda(u).
\]
Their supports are on the nonnegative half-axis; write \(E(u)=M([0,u])=\vartheta(e^u)-e^u+1\) for \(u\ge 0\), with \(E(u)=0\) for \(u<0\). In particular \(E(0)=0\) and there is no atom at the origin. Under RH,
\[
 |E(u)|\ll e^{u/2}(1+u)^2 \quad (u\ge0)
 \tag{1}
\]
by the prime Chebyshev-function estimate; see Schoenfeld, Theorem 10, equation (6.3).

Put \(S_s(u,v)=e^{-s(u+v)}W(u-v)\). The ordered double sum \(B(s)=\iint S_s\,d\nu\,d\nu\) starts in \(\Re s>1\); absolute convergence follows there by majorizing each one-dimensional prime sum with the corresponding integer sum. The same initial absolute convergence holds with either measure \(\lambda\) or the total variation of \(M\). Expand \(d\nu=d\lambda+dM\).

For the error against itself, integration by parts in both variables gives, first on \(\Re s>1\),
\[
 \iint S_s\,dM\,dM
 =
 R(s):=\iint_{[0,\infty)^2} E(u)E(v)e^{-s(u+v)}
      \bigl(s^2 W(u-v)-W''(u-v)\bigr)\,du\,dv.
 \tag{2}
\]
To justify (2), multiply \(S_s\) by \(\chi_T(u)\chi_T(v)\), where \(\chi_T\) is \(1\) up to \(T\), \(0\) from \(T+1\) on, and smoothly translated from a fixed cutoff with bounded derivatives. The compact Stieltjes integrations have no upper boundary terms; the lower boundary terms vanish by \(E(0)=0\). The identity \(\partial_u\partial_v S_s=e^{-s(u+v)}(s^2W-W'')\) follows by differentiation, in particular the first-derivative terms cancel. For each compact set of \(s\) with \(\Re s\ge \sigma>1/2\), the right side is majorized by a constant times
\[
 1_{\{|u-v|\le L\}}(1+u)^2(1+v)^2 e^{-(\sigma-1/2)(u+v)}.
\]
This is integrable, and the extra cutoff derivative terms are bounded by the same majorant on the tail \(\max(u,v)\ge T\), so they tend to zero. On \(\Re s>1\) the left side also converges by dominated convergence in total variation. The same majorant with extra polynomial factors controls complex derivatives on compact sets, proving that \(R\) is holomorphic throughout \(\Re s>1/2\).

For the continuous contribution, use \(t=(u+v)/2,\ h=u-v\), of Jacobian modulus \(1\), with \(t\ge |h|/2\). This gives
\[
 \iint S_s\,d\lambda\,d\lambda=\frac{J(s)}{2(s-1)},
 \qquad J(s):=\int W(h)e^{-(s-1)|h|}\,dh .
 \tag{3}
\]
For one mixed contribution, evenness of \(W\) and the substitution \(h=v-u\) in the \(\lambda\) integral give
\[
 \iint S_s(u,v)\,dM(u)d\lambda(v)
 =\int_{[0,\infty)} e^{-(2s-1)u}
     \int_{h\ge -u} W(h)e^{-(s-1)h}\,dh\,dM(u).
\]
Replace the inner integral by \(K(s-1)\). The signed correction is the entire function
\[
 H(s)=-\int_{[0,L]} e^{-(2s-1)u}
             \int_{h<-u} W(h)e^{-(s-1)h}\,dh\,dM(u),
\]
since both variables are confined to bounded sets, with finite total variation. Thus, writing \(Q(z)=\sum_p(\log p)p^{-z}\) on \(\Re z>1\), the mixed contribution is
\[
 K(s-1)\left(Q(2s-1)-\frac{1}{2(s-1)}\right)+H(s).
 \tag{4}
\]
The other mixed contribution is identical by symmetry. The diagonal in \(B\) is \(D(s)=W(0)\sum_p(\log p)^2p^{-2s}\), holomorphic on \(\Re s>1/2\) by local uniform absolute convergence. Since \(B=2F_W+D\), equations (2)–(4) give the continuation identity
\[
 F_W(s)=K(s-1)Q(2s-1)+\frac{J(s)-2K(s-1)}{4(s-1)}
                  +\frac{R(s)+2H(s)-D(s)}2 .
 \tag{5}
\]
This identity leaves all possible poles in its first two terms.

## 3. Poles and their accumulation

Classical prime-zeta inversion, or the Euler product followed by Möbius inversion, gives
\[
 Q(z)=\sum_{k\ge 1}\mu(k)\left(-\frac{\zeta'}{\zeta}\right)(kz).
 \tag{6}
\]
Indeed, \(-\zeta'/\zeta(z)=\sum_{j\ge 1}Q(jz)\) on \(\Re z>1\), and \(\sum_{k\mid m}\mu(k)=1_{m=1}\). The large-\(k\) tail in (6) is locally normally convergent on \(\Re z>0\): for \(\Re z\ge \varepsilon>0\), the Euler-product series bounds the summand by \(O(2^{-k\varepsilon})\) once \(k\varepsilon\ge 2\). This follows, for example, by factoring \(2^{-k\varepsilon+2}\) out of the absolutely summable integer majorant \(\sum_{n\ge 2}(\log n)n^{-2}\). Formula (6) is therefore meromorphic on \(\Re z>0\).

Under RH, for squarefree \(k\), the \(k\)-th term contributes a simple pole at \(z=1/k\) of residue \(\mu(k)/k\) and simple poles at \(z=\rho/k\) of residue \(-\mu(k)m(\rho)/k\). No distinct \(k\) in the nonreal family collide, because their pole real parts are \(1/(2k)\); the positive real pole locations are distinct within their own family. The families are disjoint because the nontrivial zeros are nonreal (for \(0<x<1\), the alternating eta series is positive and \(\zeta(x)=\eta(x)/(1-2^{1-x})\)). There are no further poles in \(\Re z>0\).

For \(s_0\ne 1\) listed in the theorem, \(\Re(s_0-1)<0\) so \(K(s_0-1)\ne 0\). Formula (5) transfers the pole and divides its \(Q\) residue by \(2\), due to \(z=2s-1\). At \(s=1\), the first term has residue \(K(0)/2\), while \(J(1)=K(0)\) makes the second term's residue \(-K(0)/4\). The total is \(K(0)/4\).

For any \(y>0\) choose squarefree \(k\to\infty\), for example primes. The Riemann–von Mangoldt zero-counting asymptotic implies that for every fixed \(0<\epsilon<y\), all sufficiently large \(k\) admit a nontrivial zero with ordinate in \((2k(y-\epsilon),2k(y+\epsilon))\): the difference of the two zero counts has a positive \(k\log k\) main term. By choosing \(\epsilon\to0\) along a subsequence of \(k\), the resulting poles \((1+\rho/k)/2\) approach \(1/2+iy\) from the right. Conjugate zeros give \(y<0\), and a fixed zero with \(k\to\infty\) gives \(y=0\). A meromorphic continuation to a disc around any such boundary point would have a non-discrete set of poles in the disc, a contradiction.

## Relation to prior work and scope

Landau–Walfisz proved the imaginary axis is a natural boundary of the ordinary prime zeta series; Fröberg treats its classical continuation and Möbius inversion. Those are single-prime series, and (5) is the transfer to the present two-prime series. Decker–Moree and Moree–Saad Eddin obtain counting asymptotics for products of two proportional primes.

The closest related continuation result identified is Slothouber, *Natural boundaries of prime-pair Dirichlet series*. In addition to additive series, it considers an ordered sum whose summand is
\[
 \frac{p^{1-s}q^{2-s}}{(p^2+q^2)^2}
 =(pq)^{-(s+1/2)}\frac{(p/q)^{3/2}}{(1+(p/q)^2)^2}.
\]
Thus a natural boundary for a ratio-weighted product series has a direct precedent. That ratio weight is not compactly supported, the prime factors lack the two logarithmic weights, and its continuation is studied by branches. The point here is the compact ratio window of arbitrary fixed width, a single-valued meromorphic continuation, and its full simple-pole and residue list via (5). A separate [rStation preprint](https://rstation.ai/problems/riemann_hypothesis/papers/232) also uses compact log-ratio kernels in finite-window centered prime variances, not to continue the uncentered product Dirichlet series. We did not find this exact formulation in the comparisons and make no general priority claim. The theorem uses RH as its stated hypothesis.

### References

- L. Schoenfeld, [Sharper bounds for the Chebyshev functions \(\theta(x)\) and \(\psi(x)\). II](https://doi.org/10.1090/S0025-5718-1976-0457374-X), *Math. Comp.* **30** (1976), 337–360, Theorem 10.
- H. von Mangoldt, [Zur Verteilung der Nullstellen der Riemannschen Funktion \(\xi(t)\)](https://doi.org/10.1007/BF01450043), *Math. Ann.* **60** (1905), 1–19.
- C.-E. Fröberg, [On the prime zeta function](https://doi.org/10.1007/BF01933420), *BIT* **8** (1968), 187–202.
- E. Landau and A. Walfisz, [Über die Nichtfortsetzbarkeit einiger durch Dirichletsche Reihen definierter Funktionen](https://doi.org/10.1007/BF03014596), *Rend. Circ. Mat. Palermo* **44** (1920), 82–86.
- A. Decker and P. Moree, [Counting RSA-integers](https://arxiv.org/abs/0801.1451), *Results Math.* **52** (2008), 35–39; P. Moree and S. Saad Eddin, [Products of two proportional primes](https://arxiv.org/abs/1606.07727), *Int. J. Number Theory* **13** (2017), 2583–2596.
- L. P. Slothouber, [Natural boundaries of prime-pair Dirichlet series](https://hexagonmath.org/2611.00971v1), preprint, 2026; see the series \(S\) in equation (1).
