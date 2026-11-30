# A one-sided Mellin criterion from the semiprime class 1

Fix \(m\ge3\), write \(\chi_0\) for the principal character modulo \(m\), and let \(\Omega\) count prime factors with multiplicity. Define the unsmoothed, real discrepancy
\[
 E_m(x)=\varphi(m)\#\{n\le x:\Omega(n)=2,\ n\equiv1\bmod m\}
          -\#\{n\le x:\Omega(n)=2,\ (n,m)=1\}.
\]
Thus this is the excess of a single reduced residue class from the reduced-class mean, multiplied by \(\varphi(m)\). Repeated prime factors are included. Put
\[
 \Theta_m=\max\left\{\tfrac12,\ 
       \sup_{\substack{\chi\bmod m,\ \chi\ne\chi_0\\L(\rho,\chi)=0,\ 0<\Re\rho<1}}
                        \Re\rho\right\}.
\]
No assumption is made that the supremum is attained; the modulus is fixed throughout. An imprimitive character is allowed. Its extra Euler factors have no zeros in \(\Re s>0\).

For a real number \(v\), let \(v_+=\max(v,0)\), \(v_-=\max(-v,0)\). Define \(\sigma_\pm\) to be the convergence abscissae of the nonnegative Mellin integrals
\[
 G_\pm(s)=\int_1^\infty (E_m(x))_\pm x^{-s-1}\,dx.
\]
In particular \(\sigma_\pm\) refer to convergence on the real axis, with holomorphy on the open convergence half-plane. Convergence at the endpoint is not built into this definition.

**Theorem.** One has
\[
 \boxed{\sigma_+=\Theta_m.}
\]
Also \(\sigma_-=\Theta_m\) if \(\Theta_m>1/2\) and \(\Theta_m\), considered as a real point, is not a zero of any of the nonprincipal functions. In general \(|E_m(x)|=O_{m,\epsilon}(x^{\Theta_m+\epsilon})\) for every \(\epsilon>0\).

Consequently an eventual bound \(E_m(x)\le Cx^\theta\) in **one direction** already implies \(\Theta_m\le\theta\), without any restriction on the negative excursions. For \(1/2\le\theta\le1\), each of the following is equivalent to \(\Theta_m\le\theta\):
1. For every \(\epsilon>0\), \(E_m(x)\le C_{m,\epsilon}x^{\theta+\epsilon}\) for large \(x\).
2. For every \(\epsilon>0\), \(G_+(\theta+\epsilon)<\infty\).

At \(\theta=1/2\) this is the critical-line assertion for the nonprincipal characters modulo \(m\), by the Dirichlet functional equation. It does not include the principal zeta function, and is an equivalence rather than a proof of zero-freeness. In particular, if \(\theta<\Theta_m\) the signed positive excess is not \(O(x^\theta)\). All counts in this note are ordinary sharp prefix counts, not counts after exponential averaging.

## 1. Twisted prime series and the sign of the first singularity

For \(\Re s>1\) put
\[
 P_\chi(s)=\sum_p\frac{\chi(p)}{p^s},\qquad
 D_\chi(s)=\sum_{\Omega(n)=2}\frac{\chi(n)}{n^s}
   =\tfrac12\bigl(P_\chi(s)^2+P_{\chi^2}(2s)\bigr).
\]
The second term corrects the diagonal: distinct prime products are counted twice in the square, and a prime square once. The Dirichlet series of the coefficients of \(E_m\) is
\[
 D(s)=\sum_{\chi\ne\chi_0}D_\chi(s)
\]
by orthogonality. The coefficients of all retained character series have the same multiplier \(+1\) since the distinguished residue is \(1\). This is the crucial choice. For \(\Re s>1\) Abel summation gives
\[
 \mathcal F(s):=D(s)/s=\int_1^\infty E_m(x)x^{-s-1}\,dx
                       =G_+(s)-G_-(s).                       \tag{1}
\]
The Euler product identity gives
\[
 P_\chi(s)=\log L(s,\chi)
          -\tfrac12 P_{\chi^2}(2s)
          -\sum_{j\ge3}\frac{1}{j}P_{\chi^j}(js).              \tag{2}
\]
The last sum is holomorphic in \(\Re s>1/3\) by absolute convergence on compact sub-half-planes. Also \(P_{\chi^2}(2s)\) is holomorphic in \(\Re s>1/2\). Thus (2) gives local continuations there, away from zeros of \(L(s,\chi)\), by continuation of the indicated logarithms from \(\Re s>1\).

At any zero \(\rho\) with \(\Re\rho>1/2\) of at least one nonprincipal \(L\)-function, set
\(m_\chi(\rho)=\operatorname{ord}_\rho L(\cdot,\chi)\), zero if it does not vanish. On a slit neighbourhood, each continued branch has
\[
 D(s)=\tfrac12\left(\sum_{\chi\ne\chi_0}m_\chi(\rho)^2\right)
                 \log^2(s-\rho)
                  +O_\rho(1+|\log(s-\rho)|).
                                                               \tag{3}
\]
Changing a logarithm branch changes only the lower-order terms. The leading coefficient is positive, even if several characters share the zero or it is multiple. It cannot cancel. Consequently neither \(D\) nor \(\mathcal F\) has a holomorphic continuation across this zero along any such branch. For a real zero \(\rho=\beta>1/2\) with no zeros strictly to the right of its line, follow the real axis from the right; in particular \(\mathcal F(\beta+h)\to+\infty\) as \(h\downarrow0\).

The real point \(1/2\) also has a positive leading coefficient when approached from a zero-free half-plane on its right. Let \(\delta_\chi=1\) for a nonprincipal real character (equivalently \(\chi^2=\chi_0\)), and \(0\) otherwise. The prime series at \(2s=1\) satisfies
\[
 P_{\chi^2}(2s)=-\delta_\chi\log(s-\tfrac12)+O(1)
 \qquad(s\downarrow\tfrac12,\ s\text{ real}).                  \tag{4}
\]
Indeed, near \(w=1\) the difference \(P_{\chi^2}(w)-\log L(w,\chi^2)\) is holomorphic by the absolutely convergent prime power correction. If \(\chi^2\) is principal its \(L\)-function has a simple pole at \(w=1\), and otherwise it is nonzero there. In (2), the minus sign before the prime power correction consequently gives
\[
 P_\chi(s)=\bigl(m_\chi(\tfrac12)+\delta_\chi/2\bigr)
                       \log(s-\tfrac12)+O(1).
\]
The diagonal term in \(D_\chi\) itself is only of first logarithmic order. Substituting gives
\[
 D(s)=\tfrac12\left(\sum_{\chi\ne\chi_0}
              (m_\chi(\tfrac12)+\delta_\chi/2)^2\right)
              \log^2(s-\tfrac12)+O(1+|\log(s-\tfrac12)|).      \tag{5}
\]
The sum is strictly positive: the unit group has even order for \(m\ge3\), so its character group has a nontrivial real character. Central zeros, if present, have the **same** sign in the coefficient of the first logarithm in \(P_\chi\) as the \(1/2\) correction. This explains why they do not cancel it.

All these expansions concern the singularities of the analytic continuations; no linear independence of zeros, zero simplicity, or nonvanishing at the central point is used.

## 2. Sharp prefix upper bound by Perron

If \(\Theta_m=1\) the asserted upper bound follows from the trivial \(O_m(x)\) estimate. Suppose \(\Theta_m<1\), and choose \(\sigma_0=\Theta_m+\epsilon/2<1\); if \(\Theta_m+\epsilon\ge1\) the trivial bound already suffices. In the simply connected half-plane \(\Re s>\Theta_m\), every nonprincipal \(L(s,\chi)\) has a holomorphic logarithm agreeing with the absolutely convergent Euler logarithm at \(\Re s=2\). Uniformly for \(\sigma_0\le\Re s\le2\),
\[
 |\log L(s,\chi)|\ll_{m,\epsilon}\log(3+|\Im s|).
\]
For a direct justification, the bounded partial sums of a nonprincipal periodic character give \(L(s,\chi)=O_m((1+|s|)/\Re s)\) for \(\Re s>0\) by partial summation. Use Borel–Carathéodory on disks about \(2+i\Im s\), with an outer radius reaching to \(\Theta_m+\epsilon/4\) and an inner radius reaching to \(\sigma_0\). The real part of the holomorphic logarithm has the required upper bound on the outer disk, and its center value is bounded by the Euler logarithm. In (2) all prime power corrections are bounded on \(\Re s\ge\sigma_0\) by absolute convergence. Thus
\[
 D(s)\ll_{m,\epsilon}(\log(3+|\Im s|))^2
 \qquad(\sigma_0\le\Re s\le2).
\]

It is enough to bound \(E_m(x)\) at half integers since it is a step function. For large such \(x\), take \(c=1+1/\log x\) and \(T=x^2\). The truncated Perron formula for the bounded coefficients gives
\[
 E_m(x)=\frac1{2\pi i}\int_{c-iT}^{c+iT}D(s)x^s\frac{ds}{s}
                    +O_m(x\log x/T).
\]
For definiteness, in the usual remainder sum separate \(x/2<n<2x\), where
\(|\log(x/n)|^{-1}\ll x/|n-x|\), from its complement, where \(|\log(x/n)|\gg1\). The half-integer distance makes the first sum harmonic with total \(O(x\log x/T)\); the second is bounded by \(x^c\zeta(c)/T\). Shifting to \(\Re s=\sigma_0\) crosses no singularities. The horizontal contributions are \(O_{m,\epsilon}(x(\log T)^2/T)\), and the vertical one is \(O_{m,\epsilon}(x^{\sigma_0}(\log T)^3)\). Absorb the logarithms into \(x^{\epsilon/2}\). This proves the stated upper bound and shows \(\sigma_\pm\le\Theta_m\).

## 3. Positivity forces the abscissa of the positive part

We will use the classical Landau principle for a nonnegative Mellin integral: if \(G(s)=\int_1^\infty g(x)x^{-s-1}\,dx\), \(g\ge0\), has finite abscissa of convergence \(\sigma_c\), then \(G\) cannot extend holomorphically to a neighbourhood of the **real** point \(\sigma_c\). To see this, if it did, expand \(G(s_1-h)\) in \(h\) at a real \(s_1>\sigma_c\) close to \(\sigma_c\). The Taylor coefficients
\(\int_1^\infty g(x)x^{-s_1-1}(\log x)^j\,dx/j!\) are nonnegative. Holomorphy gives convergence for some \(h>s_1-\sigma_c\); monotone convergence of the exponential series then forces convergence of the integral at \(s_1-h<\sigma_c\), a contradiction.

First, \(\max(\sigma_+,\sigma_-)=\Theta_m\). Otherwise both transforms in (1) are holomorphic on a larger half-plane than \(\Re s>\Theta_m\). If \(\Theta_m>1/2\), by definition of supremum there is some zero \(\rho\) with
\[
 \Re\rho>\max(1/2,\sigma_+,\sigma_-).
\]
A path from the absolutely convergent region to a slit neighbourhood of \(\rho\) can be chosen entirely to the right of that last maximum and avoiding the other zeros. Equality (1) continues along it. This contradicts (3) and the holomorphy of \(G_+-G_-\) at \(\rho\). The same argument works when the supremum is not attained, as it uses only one zero above any candidate smaller boundary. If \(\Theta_m=1/2\), (5) directly contradicts holomorphy at \(1/2\) from both transforms. This proves the maximum claim.

Suppose now \(\sigma_+<\Theta_m\). Then \(\sigma_-=\Theta_m\), so Landau's principle makes the **real** point \(\Theta_m\) singular for \(G_-\), whereas \(G_+\) is holomorphic there. There are two cases.
- If \(\Theta_m>1/2\) and the real point \(\Theta_m\) is no zero of any retained \(L\)-function, then (2) makes \(\mathcal F\) holomorphic in a neighbourhood of that point, by choosing the logarithms to agree on the right. This includes \(\Theta_m=1\), since all nonprincipal \(L(1,\chi)\ne0\). This neighbourhood need not be uniform; zeros approaching the supremum at unbounded height cannot prevent such local continuation. Equation (1) extends \(G_-=G_+-\mathcal F\) to the same neighbourhood, a contradiction.
- If the real point is a zero, or if \(\Theta_m=1/2\), equation (3) or (5) gives \(\mathcal F(\sigma)\to+\infty\) as real \(\sigma\downarrow\Theta_m\). But \(G_-(\sigma)\ge0\) and \(G_+(\sigma)\) remains bounded, so \(\mathcal F(\sigma)=G_+(\sigma)-G_-(\sigma)\le G_+(\sigma)\). Again a contradiction.

Thus \(\sigma_+=\Theta_m\). In the case where \(\mathcal F\) is holomorphic at the real point \( \Theta_m>1/2\), exchanging the roles of the two transforms and using Landau's principle shows that \(\sigma_-\) also equals \(\Theta_m\). The stated pointwise and integral criteria now follow immediately.

## 4. A quantitative lower bound when the right edge is real

If \(\beta=\Theta_m>1/2\) is itself a real zero, set \(a_\chi=m_\chi(\beta)\). If \(\beta=\Theta_m=1/2\), set \(a_\chi=m_\chi(1/2)+\delta_\chi/2\). Then
\[
 \limsup_{x\to\infty}
   \frac{E_m(x)\log x}{x^\beta\log\log x}
        \ \ge\ \frac{\sum_{\chi\ne\chi_0}a_\chi^2}{\beta}>0.  \tag{6}
\]
In either case (3) or (5) gives
\(\mathcal F(\beta+h)\sim(\sum a_\chi^2/(2\beta))\log^2(1/h)\).
If \(c\) is an eventual upper bound for the ratio on the left of (6), then (1), which converges for \(\Re s>\beta\) by §2, shows
\[
 \mathcal F(\beta+h)\le O(1)+
       c\int_{x_0}^\infty x^{-1-h}\frac{\log\log x}{\log x}\,dx
       =\tfrac c2\log^2(1/h)+O_c(1+\log(1/h)).
\]
For the equality, put \(u=\log x\) and split at \(u=1/h\): below the split replacing \(e^{-hu}\) by 1 costs \(O(\log(1/h))\), and the contribution above is of the same error order. Comparing leading terms proves (6). It does not give an asymptotic at individual \(x\) or an exact logarithmic density of either sign.

## 5. Prior results and scope

[Ford and Sneed, *Chebyshev's bias for products of two primes*](https://arxiv.org/abs/0908.0093) and [Meng, *Chebyshev's bias for products of k primes*](https://doi.org/10.2140/ant.2018.12.305) study the conditional distribution of almost-prime race discrepancies. Meng's §2B includes the twisted prime-series formula underlying (2); §4, including (4-5), retains the quadratic-character correction at \(1/2\). The local logarithmic singularity and the sign of that underlying correction are not claimed as new. [Aymone, *A note on prime number races and zero free regions for L functions*](https://arxiv.org/abs/2001.00764) also uses Landau's method to infer a zero-free region from sign restrictions for a weighted prime sum for one real character. Here the conclusion is the exact convergence boundary of a **one-sided** integral for a single unweighted semiprime discrepancy, detecting the full nonprincipal family simultaneously and avoiding cancellation even at common zeros. No directly matching fixed-modulus criterion was found in the sources checked. Nothing here is uniform as \(m\) grows or estimates the location of any zero beyond the stated equivalence.
