# Interior-alias cancellation for all positive finite residue-to-circle width ratios

This supplements the [finite-residue to circular Gaussian comparison](https://github.com/mxym/math/blob/305600385e98e992fc0a9e2518f24342e8b342ee/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-discrete-circle-heat-frontier.md). Its direct edge estimate requires \(\pi\sigma^2/q>\pi/2\) in the growing modulus, and gives the distinct shifted logarithmic window at the first exact resonance \(\sigma^2=q\). The obstruction to continuing below \(\pi/2\) is genuine at the level of absolute sums: contributions from interior frequencies may outweigh the edge term before cancellation. Subtracting complete Gaussian sums removes them. We obtain the moving threshold for every positive limiting width ratio away from its odd resonances, and an entire ladder of exact resonances.

The comparison is between specified finite-state location laws, not an inference task, actual implementation, or a cryptographic reduction. No efficiency or deployed parameter claims are made.

## 1. Statements

Retain the earlier notation: \(q=2N-1\) is odd, \(\sigma>0\), \(t_0=\pi\sigma^2/q^2\), \(\rho=\pi\sigma^2/q\), and \(T(q,\sigma)\) is the least continuous heat time allowing exact comparison of the given discrete residue family to the given circular family, simultaneously at every grid location. Put
\[
     R_\eta=\max_{\theta\ge0}\eta\cos\theta/\cosh\theta,\qquad
     \varepsilon_N=(-1)^N ,
\]
as in the earlier result. For \(\rho>0\), define the analytic continuation of the edge coefficient by
\[
 {\cal S}(\rho,\gamma)=
       \frac{(Q;Q)_\infty^2\vartheta(Az;Q)}
             {\vartheta(A;Q)\vartheta(z;Q)},\qquad
 Q=e^{-2\rho},\quad A=-e^{-\rho},\quad z=-e^{-\gamma},
 \quad \vartheta(u;Q)=(u;Q)_\infty(Q/u;Q)_\infty.
                                                                    \tag{1}
\]
At \(\gamma=\pi\) write \(S(\rho)={\cal S}(\rho,\pi)\). This coincides with the earlier absolutely convergent bilateral series when \(\rho>\pi/2\), and its only zeros on \(\rho>0\) are
\[
                        \rho_h=\frac{\pi}{2h+1},\qquad h=0,1,2,\ldots .
\]
At each such zero define \(D_h=-\partial_\gamma{\cal S}(\rho_h,\gamma)|_{\gamma=\pi}\), a nonzero real number of sign \((-1)^h\).

**Nonzero limit.** For any fixed \(\rho_*>0\) with \(S(\rho_*)\ne0\), if \(\rho\to\rho_*\) as \(q\to\infty\), then
\[
 T(q,\sigma)-t_0=
       \frac{\pi}{2N}-\frac{\log N}{4N^2}
        +\frac{1}{2N^2}\log
          \!\left(\frac{|S(\rho_*)|
                 R_{\varepsilon_N\operatorname{sgn}S(\rho_*)}}{\sqrt2}\right)
        +o(N^{-2}).                                                 \tag{2}
\]
There is no exception at a positive ratio where \(\pi/(2\rho_*)\) happens to be an integer (these are subtraction boundaries, not zeros of (1)).

**Resonant window.** Fix \(h\ge0\). Suppose
\(\rho=\rho_h+\lambda(\log N)/N+o((\log N)/N)\) and
\(A_\lambda=3/2+(2h+1)\lambda\ne0\). Then
\[
 T(q,\sigma)-t_0=
       \frac{\pi}{2N}-\frac{3\log N}{4N^2}
       +\frac{\log\log N}{2N^2}
       +\frac{1}{2N^2}\log
          \!\left(\frac{|A_\lambda D_h|
               R_{\varepsilon_N\operatorname{sgn}(A_\lambda D_h)}}{\sqrt2}\right)
       +o(N^{-2}).                                                   \tag{3}
\]
In particular this covers every exact resonance \(\sigma^2=q/(2h+1)\) by setting \(\lambda=0\). For \(h=0\), \(D_0=S_1\) of the previous paper and (3) includes its \(\sigma^2=q\) statement. The more finely tuned regime \(A_\lambda=0\) and regimes with \(\rho\to0\) are not asserted here.

## 2. Subtract complete sums before moving to the edge

By the uniqueness and Fourier inversion in the earlier work, positivity of the compensated kernel at time \(t=t_0+a>0\) is equivalent to positivity of
\[
         K(a,x)=\sum_{k\in\mathbb Z}
                    \frac{e^{-ak^2}}{1+B_q(k)}e^{\mathrm{i}kx},
          \qquad
         B_q(k)=\sum_{m\ne0}e^{-\rho q m^2-2\rho m k}.
                                                                    \tag{4}
\]
The omitted normalization is positive and has no effect on the sign. We compare \(K\) with the positive full heat kernel \(\Theta_a(x)=\sum_k e^{-ak^2}e^{\mathrm{i}kx}\). Throughout the proof \(a=\pi/(2N)+O((\log N)/N^2)\), with \(\rho\) in a compact subinterval of \((0,\infty)\). Choose an integer \(H\ge0\) satisfying
\[
                     2H\rho\le\pi\le 2(H+1)\rho.
\]
Only boundedly many \(H\)'s arise in the stated limits. The following exact algebraic split is valid for every \(B\ge0\):
\[
     \frac{B}{1+B}
        =\sum_{s=1}^H(-1)^{s+1}B^s+r_H(B),\qquad
          r_H(B)=(-1)^H\frac{B^{H+1}}{1+B}.                          \tag{5}
\]

Each full Fourier sum with a \(B_q(k)^s\) term, \(s\le H\), is exponentially small **relative to \(\Theta_a\)**, uniformly in the angle. Indeed expand the \(s\) aliases, writing \(M=\sum_{i=1}^s m_i\), and apply complex-shifted scalar Poisson to the sum of \(e^{-ak^2-2\rho M k}e^{\mathrm{i}kx}\). Its modulus is at most \(e^{\rho^2 M^2/a}\Theta_a(x)\) by the positive Gaussian representation and the triangle inequality on the resulting phases. Cauchy–Schwarz gives \(M^2\le s\sum m_i^2\), so the total relative bound is at most
\[
     \sum_{m_1,\ldots,m_s\ne0}
            \exp\!\left[-(\rho q-s\rho^2/a)\sum_i m_i^2\right]
                     =O(e^{-c q}).
\]
Here \(s\rho\le\pi/2\) and \(aq\to\pi\). These same estimates with the unshifted absolute Gaussian sum justify absolute interchange of the alias and frequency series before applying Poisson. The use of *complete* shifted heat sums, rather than estimating them coefficientwise, is essential.

For the residual Fourier sum in (5), away from the origin and before \(k=q\), replace \(B_q(k)\) by the nearest alias
\[
                  B=e^{\rho(2k-q)},\qquad k=N+j.
\]
This gives the edge profile
\[
 r_H(B)=(-1)^H
             \frac{e^{H\rho(2j+1)}}{1+e^{-\rho(2j+1)}}.             \tag{6}
\]
The replacement error in the residual sum is \(e^{-aN^2}O(e^{-c q})\), uniformly in the angle. Here are bounds throughout the ranges:
* If \(q/4\le k<q\), all other aliases have sum \(B\,O(e^{-c q})\); the opposite nearest alias contributes \(B e^{-4\rho k}\). For \(|m|\ge2\) the relative gaps are already at least of order \(q\), and then quadratic in \(|m|\). The logarithmic derivative of \(|r_H(B)|\) in \(B\) is at most \(H+1\). The relative residual error per coefficient is therefore \(O(e^{-c q})\).
* If \(0\le k<q/4\), then \(B_q(k)\le C B\), and \(j=k-N\le-cN\). Divide the coefficient by \(e^{-aN^2}\). Its absolute size is at most a constant times \(e^{(2aN-2(H+1)\rho)|j|-aj^2}\); the linear coefficient is at most \(O(\log N/N)\), so this range is exponentially small. This includes \(k=0\).
* For \(k\ge q\), \(B_q(k)\le C e^{t_0 k^2}\) by estimating the periodic Gaussian sum in (4) after moving to its nearest residue. Since \(|r_H(B_q(k))|\le B_q(k)^H\), and \(a-Ht_0\ge(\pi/2-o(1))/q\), summing \(e^{-(a-Ht_0)k^2}\) from \(q\) onward gives an exponentially small ratio to \(e^{-aN^2}\).

For the first item the sum of the absolute normalized residuals from (6) is at most polynomial in \(N\), even at an equality \(2H\rho=\pi\) or \(2(H+1)\rho=\pi\); after removing constant factors it is bounded by \(e^{O(\log N/N)|j|-a j^2}\). Thus the stated replacement error follows. For convenience the edge series in \(j\) may now be extended to all of \(\mathbb Z\) with exponentially small normalized error by that same Gaussian envelope outside the retained interval. Reflection accounts for the negative \(k\)'s.

## 3. The edge coefficient at and between subtraction boundaries

At \(x=\pi-\theta/N\) the residual, after dividing by \(2e^{-aN^2}\varepsilon_N\), is the real part of
\[
 \sum_{j\in\mathbb Z} (-1)^j e^{-\mathrm{i}(1+j/N)\theta}
              e^{-2aNj-aj^2} r_H(e^{\rho(2j+1)}).                  \tag{7}
\]
When both subtraction inequalities stay strict in the limit, there is a uniform summable geometric majorant on both tails, so (7) gives \(\cos\theta\,S_H(\rho_*)\) at compact \(\theta\), where
\[
 S_H(\rho_*)=(-1)^H e^{H\rho_*}
       \sum_{j\in\mathbb Z}
        \frac{(-e^{-\pi+2H\rho_*})^j}
                    {1+e^{-\rho_*}e^{-2\rho_*j}} .
\]
The [same Ramanujan specialization](https://dlmf.nist.gov/17.8.E2) used in the earlier work identifies this with \(S(\rho_*)\): set \(z_H=z Q^{-H}\), use \(Q<|z_H|<1\), and shift both theta factors by \(Q^{-H}\). Their ratio is multiplied by \(A^H\) because \(\vartheta(Qu;Q)=-u^{-1}\vartheta(u;Q)\). This cancels precisely the prefactor \((-1)^H e^{H\rho_*}\). The theta products at negative arguments \(A,z\) are positive; the zeros of the numerator \(Az=e^{-(\rho+\pi)}\) are exactly \(Az=Q^{h+1}\), giving the listed \(\rho_h\).

Here is the boundary case \(\pi/(2\rho_*)\in\mathbb Z\). Passing to a subsequence, we may take \(H\) constant; one of the two geometric margins can then vanish, but the other stays positive. In the endangered tail of (6) subtract its pure exponential asymptote, which is \((-1)^H e^{H\rho(2j+1)}\) at \(j\ge0\), or \((-1)^H e^{(H+1)\rho(2j+1)}\) at \(j<0\). The remainder gains a further geometric factor \(e^{-2\rho|j|}\) up to constants and is uniformly summable after the edge scaling. The pure tail is of the form, after indexing by \(k\ge0\) and multiplying by a convergent constant and phase,
\[
     \sum_{k\ge0}(-1)^k e^{\pm\mathrm{i}k\theta/N} g_N(k),\qquad
        g_N(x)=\exp(-a x^2-\delta_N x),
        \quad \delta_N\to0,\quad
        (\delta_N)_-=O((\log N)/N).
\]
(The negative tail uses \(j=-k-1\); its shift changes \(\delta_N\) by \(2a\) and the constant by a factor tending to one.) This converges to \(1/2\) for compact \(\theta\). To see this, the smooth envelope has uniformly bounded supremum and total variation, \(\int_0^\infty g_N=O(\sqrt N)\), and
\(\int_0^\infty|g_N''|=O(|\delta_N|+\sqrt a)=o(1)\).
The latter follows by integrating \(g_N''=((2ax+\delta_N)^2-2a)g_N\) and then bounding the negative term by \(2a\int g_N\). Multiplication by \(e^{\pm\mathrm{i}x\theta/N}\) preserves the \(o(1)\) second-derivative integral uniformly on compact \(\theta\). Two applications of the alternating finite-difference identity give half the initial value plus an error bounded by the first difference and the sum of absolute second differences, which is \(o(1)\). Thus this tail equals its Abel geometric limit. Taking \(\rho\) toward the boundary from the side on which the corresponding geometric series converges gives the same half-sum; by continuity of (1) the full coefficient is still \(S(\rho_*)\).

These arguments also give the uniform large-angle bound needed to maximize the ratio to the full heat kernel. Away from a subtraction boundary, the scaled series (7) is uniformly \(O(1)\) in \(\theta\). At a boundary use summation by parts for the pure term, giving a bound by a constant times \(1/|1+e^{\pm\mathrm{i}\theta/N}|\) from its bounded variation. This is uniformly \(O(1)\) for \(0\le\theta\le\pi N/2\); beyond that, the absolute sum is \(O(\sqrt N)\). The earlier Poisson estimate \(\Theta_a(\pi-\theta/N)\ge\sqrt{\pi/a}e^{-\pi^2/(4a)}e^{\theta/3}\) suppresses both tails. The already-subtracted full sums are \(O(e^{-cq})\) relative to \(\Theta_a\) on the whole circle. Thus the same antipodal bracketing as before at \(a=\pi/(2N)-\log N/(4N^2)+c/N^2\) gives (2).

## 4. Resonant cancellation and the shifted logarithmic window

At \(\rho=\rho_h+O((\log N)/N)\), the choice \(H=h\) has strict geometric margins on both sides. Pair \(j\ge0\) with \(-j-1\) in (7). From (6) the second residual weight is the first times \(e^{-(2h+1)\rho(2j+1)}\); their antipodal phases are opposite. The paired bracket is therefore
\[
 \cos((N+j)\theta/N)
      -e^{[aq-(2h+1)\rho](2j+1)}\cos((N-1-j)\theta/N),             \tag{8}
\]
multiplying the leading residual weight for \(j\ge0\). For
\(a=\pi/(2N)-3\log N/(4N^2)+\log\log N/(2N^2)+c/N^2\) and the resonant assumptions,
\[
       aq-(2h+1)\rho=-(A_\lambda+o(1))(\log N)/N .
\]
For fixed \(j\), dividing (8) by \((\log N)/N\) gives
\(A_\lambda(2j+1)\cos\theta+o(1)\) on compact angles. For global domination, the cosine difference is at most \((2j+1)\theta/N\); the exponential difference is at most \(C(2j+1)(\log N)/N\) times \(e^{O((\log N)/N)(2j+1)}\), which the strict residual geometric margin absorbs. Consequently the paired coefficient is
\[
 \frac{\log N}{N} A_\lambda D_h \cos\theta,\qquad
 D_h=\sum_{j\ge0}(-1)^j e^{-\pi j}
                          (2j+1)r_h(e^{\rho_h(2j+1)}),
\]
in the scaled compact limit. The sum equals the derivative in §1: differentiate the bilateral edge expression in \(\gamma\) at \(\gamma=\pi\) with the same \(H=h\); paired terms produce the factor \(-(2j+1)\). Formula (1) has a simple zero in \(\gamma\) there because \(Az=Q^{h+1}\); as \(\gamma\) increases, the number of negative factors in \(\vartheta(Az;Q)\) rises from \(h\) to \(h+1\). The denominator factors at negative arguments stay positive, so \(D_h\) has sign \((-1)^h\).

The global estimate on (8) after dividing by \((\log N)/N\) is \(O(1+\theta/\log N)\) after summation and gives a vanishing large-angle tail against the positive Poisson lower bound. The other-alias errors and the subtracted complete sums stay negligible at this finer scale. At the resonant \(a\), \(aN^2-\pi^2/(4a)=-3\log N/2+\log\log N+2c+o(1)\). The factor \((\log N)/N\) then cancels the extra normalized amplification, leaving the limiting supremum
\[
    e^{-2c}|A_\lambda D_h|\,
              R_{\varepsilon_N\operatorname{sgn}(A_\lambda D_h)}/\sqrt2.
\]
Bracketing positivity, which is upward closed in time by heat convolution, proves (3). No inference beyond the fully specified finite-to-continuous comparison is used.
