# Sharp second-order width for exact comparison of two Gaussian centers

Consider two fixed centers, \(0\) and \(m\), where \(m\) is a positive integer. Define the continuous density and discrete mass by
\[
 g_t(x)=t^{-1}e^{-\pi x^2/t^2},\qquad
 d_s(j)=\frac{e^{-\pi j^2/s^2}}{\sum_{n\in\mathbb Z}e^{-\pi n^2/s^2}}.
\]
The source has densities \(g_t(x)\) and \(g_t(x-m)\) at the respective centers. The target has masses \(d_s(j)\) and \(d_s(j-m)\). A single Markov kernel is required to transform both source laws exactly into their respective targets. The pair of centers is part of the model. No inference about which center was used is the requested output.

**Theorem.** For each fixed \(m\), if \(s_*(t,m)^2\) denotes the infimum of feasible target squared widths, then
\[
             s_*(t,m)^2=t^2+\frac{\pi}{6}
                                  +\frac{\pi^2}{120t^2}
                                  +O_m(t^{-4})\quad(t\to\infty). \tag{1}
\]
More precisely, there is a finite \(C_m\) such that the two explicit squared widths obtained by taking \(+C_m/t^4\) and \(-C_m/t^4\) in (1) bound the threshold at large \(t\): the upper one is feasible and no value at or below the lower one is feasible. In particular the exact first correction \(s^2=t^2+\pi/6\) is not feasible at large \(t\).

The leading squared-width ratio is 1 for two centers. This is different from the sharp leading ratio \(4/3\) in the previously established simultaneous comparison on the whole integer lattice. We prove an abstract existence and obstruction, not an efficient sampler, a claim for three or more centers, or a cryptographic implication.

## 1. Exact binary comparison as a scalar inequality

For \(b\ge0\), the hockey-stick functional of a pair \(P_0,P_m\) is \(\mathbb E_{P_0}[(R-b)_+]\), where \(R=dP_m/dP_0\). A Markov kernel maps the source pair to the target pair exactly if and only if this quantity for the source is at least the target's for every \(b\). Indeed, necessity is data processing, or conditional Jensen for the likelihood ratios. For sufficiency, the ratios have mean one under their respective base laws. These inequalities give the convex order of the two distributions of the ratios. The one-dimensional martingale coupling theorem gives a coupling of the source and target ratios \((R,S)\) under the base laws with \(\mathbb E[R\mid S]=S\). Use its conditional law to map \(R\) to \(S\), then the target observation determined by \(S\). The target ratio here is strictly increasing in its integer observation, so no extra tie randomization is needed. Under the shifted source law the change of measure weights the coupling by \(R\); its target marginal is weighted by \(S\), as required.

The reflections \(x\mapsto m-x\) and \(j\mapsto m-j\) exchange the two states for each experiment. For a likelihood-ratio threshold \(b\in(0,1)\), use
\[
 H_b(P_m,P_0)=1-b+b H_{1/b}(P_0,P_m).
\]
The reflection makes \(H_{1/b}(P_0,P_m)=H_{1/b}(P_m,P_0)\). It is therefore enough to check thresholds \(b\ge1\); threshold zero gives equality.

Write \(b=e^{2\pi m a}\) with \(a\ge0\), and \(c=2\pi a\). At any squared width \(v\), the sign change of \(g_{\sqrt v}(x-m)-b g_{\sqrt v}(x)\) occurs at
\[
                        z_v=m/2+a v.
\]
Let \(H_v\) denote its positive integral. Put \(J_v=(2\pi m/v)g_{\sqrt v}(z_v-m)\), which is the derivative at its zero. For \(y\ge0\), the positive part equals
\[
       J_v F_v(y;c),\qquad
       F_v(y;c)=\frac{\sinh(\gamma_v y)}{\gamma_v}
                         e^{-cy-\pi y^2/v},\qquad \gamma_v=\pi m/v. \tag{2}
\]
This follows by factoring the two Gaussian exponentials about \(z_v\).
Define \(I_v(c)=\int_0^\infty F_v(y;c)\,dy\) and
\(S_v(c,\alpha)=\sum_{n\ge0}F_v(n+\alpha;c)\) for \(0\le\alpha\le1\).
At target width \(s\), with \(v=s^2\) and \(\alpha=\lceil z_v\rceil-z_v\), the discrete hockey-stick quantity is precisely
\[
         C_v J_v S_v(c,\alpha),\qquad
         C_v=\frac{\sqrt v}{\sum_{n\in\mathbb Z}e^{-\pi n^2/v}}
             =1+O(e^{-\pi v}),\qquad C_v\le1. \tag{3}
\]
The last statements are Poisson summation of the Gaussian. If \(z_v\) is an integer its zero summand is harmless.

The continuous comparison across widths is especially simple. Since the Gaussian obeys \(\partial_v g_{\sqrt v}=g_{\sqrt v}''/(4\pi)\), differentiation at the moving sign boundary yields
\[
 \frac{\partial H_v}{\partial v}=-\frac{J_v}{4\pi},\qquad
 \frac{J_{v-u}}{J_v}
     =\left(\frac{v}{v-u}\right)^{3/2}
       \exp\left(\frac{u c^2}{4\pi}
           -\frac{\pi m^2}{4}\left(\frac1{v-u}-\frac1v\right)\right). \tag{4}
\]
The boundary term in the first identity is zero because the integrand vanishes there. In the second identity, expand \((a v-m/2)^2/v=a^2 v-a m+m^2/(4v)\). At width increment \(B=s^2-t^2\ge0\), the normalized continuous loss is therefore
\[
                 \frac{H_{t^2}-H_v}{J_v}
                              =\frac1{4\pi}\int_0^B \frac{J_{v-u}}{J_v}\,du. \tag{5}
\]

## 2. Uniform small-threshold lattice correction

For \(v\) large and \(c\) in a fixed small interval \([0,c_0]\), shifted Euler–Maclaurin gives, uniformly over \(\alpha\),
\[
\begin{split}
 S_v(c,\alpha)-I_v(c)
 ={}&-\frac{B_2(\alpha)}2
       +\frac{cB_3(\alpha)}3\\
    &-\frac{B_4(\alpha)}{24}
             \left(3c^2-\frac{6\pi}{v}+\gamma_v^2\right)\\
   &-\frac{B_5(\alpha)}{120}F_v^{(4)}(0;c)
       +O_m(c^4+v^{-2}).                                  \tag{6}
\end{split}
\]
Here \(B_k\) denotes the usual Bernoulli polynomial, not the width increment \(B\). For completeness, the shifted formula to order six gives boundary terms \(-B_k(\alpha)F_v^{(k-1)}(0;c)/k!\). Its remainder is bounded by a constant times \(\int_0^\infty |F_v^{(6)}|\), using the bounded periodized Bernoulli polynomial. The order-six boundary term can be included in the stated error. The derivatives from (2) are \(F_v(0)=0\), \(F_v'(0)=1\), \(F_v''(0)=-2c\), \(F_v'''(0)=3c^2-6\pi/v+\gamma_v^2\), and \(F_v^{(4)}(0)=-4c^3+24\pi c/v-4c\gamma_v^2\).

Here is a uniform bound on the omitted derivatives. With \(L=(c+v^{-1/2})^{-1}\), write
\[
    L^{-1}F_v(Ly;c)
      =y e^{-cLy-\pi (L^2/v)y^2}\int_0^1\cosh(\gamma_v Lwy)\,dw.
\]
The quantities \(cL\) and \(L/\sqrt v\) add to one. Either \(cL\ge1/2\), yielding an exponential tail, or \(L/\sqrt v\ge1/2\), yielding a Gaussian tail. In both cases \(\gamma_v L\le\pi m/\sqrt v\to0\). Differentiating at most six times gives polynomial factors in \(y\) with uniformly bounded coefficients times one of these tails, with the small cosh growth absorbed. The fifth derivative at zero of the original shape and the \(L^1\) norm of its sixth derivative are both \(O_m(L^{-4})=O_m(c^4+v^{-2})\), proving (6).

Set \(x=\alpha-1/2\). Then
\[
 B_2(\alpha)=x^2-1/12,\quad
 B_3(\alpha)=x^3-x/4,\quad
 B_4(\alpha)=x^4-x^2/2+7/240 .
\]
The displayed boundary polynomial in (6) is strictly concave in \(x\in[-1/2,1/2]\) for small \(c\) and large \(v\): its leading term is \(-x^2/2\), and the second derivatives of all its other \(x\)-dependent terms are \(O_m(c+v^{-1})\) there. Its derivative at \(x=0\) is \(-c/12+O_m(c^3+c/v)\), since \(B_5(1/2)=0\), and its maximum is therefore interior at \(x=O_m(c)\). At such \(x\), all terms involving \(x\) other than \(-x^2/2-(c/12)x\) have size \(O_m(c^4+c^2/v)\): use \(c x^3\), the \(x^2,x^4\) terms in \(B_4\), and \(|B_5(1/2+x)|\le C|x|\) with the exact fourth derivative. The leading quadratic gives at most \(c^2/288\). In the constant part, the term in \(c^2\) is \(-7c^2/1920\). Consequently
\[
       S_v(c,\alpha)-I_v(c)
       \le\frac1{24}+\frac{7\pi}{960v}-\frac{c^2}{5760}
                     +O_m(c^4+c^2/v+v^{-2}).                    \tag{7}
\]
At \(\alpha=1/2,\ c=O(v^{-1})\), (6) itself gives equality to the first two terms of (7), with error \(O_m(v^{-2})\).

For bounded positive \(B\), expand (5) uniformly for small \(c\) and large \(v\):
\[
       \frac{H_{t^2}-H_v}{J_v}
           =\frac{B}{4\pi}+\frac{3B^2}{16\pi v}
                   +\frac{B^2 c^2}{32\pi^2}
                   +O_m(v^{-2}+c^4+c^2/v).                       \tag{8}
\]
This is the Taylor expansion of (4) in \(u/v\) and \(u c^2\), integrated over the bounded interval; the \(m^2\) exponent term is \(O_m(v^{-2})\). These estimates do not assume that \(z_v\) stays in a bounded region.

## 3. Necessity and the two constants

Choose \(z_v=m/2\) when \(m\) is odd, and \(z_v=m/2+1/2\) when \(m\) is even. This sets \(\alpha=1/2\) and \(c=O(v^{-1})\). By (6) the normalized excess \(S_v-I_v\) is
\[
                 \frac1{24}+\frac{7\pi}{960v}+O_m(v^{-2}).
\]
Replacing \(S_v\) by \(C_v S_v\) changes this by \(o(v^{-2})\): (2) gives \(S_v=O_m(v)\) in this range and (3) is exponentially close to one. For \(s\le t\) with \(s\to\infty\), this positive excess and monotonicity in (4) violate the binary inequality. If \(s\) stays bounded as \(t\to\infty\), the target pair's ordinary TV is bounded below: its probability of \(0\) under the two centers differs by \(d_s(0)-d_s(-m)>0\), uniformly for \(s\) in a bounded interval down to zero. The source TV tends to zero. Thus such widths are also impossible.

Consider now a potential feasible \(B\ge0\) at or below \(B_0+\beta_0/t^2\), where \(B_0=\pi/6\), and initially \(\beta_0\) is to be determined. This increment is bounded. Combining the preceding necessary excess with (8) first gives \(B\ge B_0-O_m(v^{-1})\), so a potential width below this cutoff has \(B=B_0+O_m(v^{-1})\). The term \(3B^2/(16\pi v)\) in (8) is therefore \(\pi/(192v)+O_m(v^{-2})\). The remaining necessary inequality is
\[
  \frac{B-B_0}{4\pi}
         \ \ge\ \frac1v\left(\frac{7\pi}{960}-\frac{\pi}{192}\right)
                             +O_m(v^{-2})
          =\frac{\pi}{480v}+O_m(v^{-2}).
\]
This gives \(\beta_0=\pi^2/120\) and excludes every width at or below \(B_0+\beta_0/t^2-C_m/t^4\) for sufficiently large \(C_m\), because \(v=t^2+O(1)\) in this case.

## 4. Sufficiency for all thresholds, not just bounded priors

Take \(B=B_0+\beta_0/t^2+C/t^4\), where \(C\) is a sufficiently large fixed constant to be chosen in terms of \(m\). At small \(c\), use \(C_v\le1\) from (3), and subtract (8) from (7). Since
\[
                         \frac{B_0^2}{32\pi^2}=\frac1{1152},
\]
the difference is bounded above by
\[
       -\frac{C}{4\pi t^4}-\frac{c^2}{960}
          +O_m\left(c^4+v^{-2}+c^2/v\right).
\]
First choose \(c_0>0\) small and \(t\) large to absorb the \(c^4+c^2/v\) errors into the negative \(c^2\) term. The remaining \(O_m(v^{-2})\) is absorbed by choosing \(C\) sufficiently large. The expansion bounds can be taken uniformly for bounded \(B\) in a fixed neighborhood of \(B_0\), and any such fixed \(C\) satisfies that constraint at large \(t\). This includes \(c=0\) and the entire varying window \(c\to0\).

For \(c\) on a compact subinterval of \((0,\infty)\), use (2). Uniformly over such \(c\) and \(\alpha\), \(I_{t^2}(c)\to 1/c^2\) and \(S_v(c,\alpha)\to\sum_{n\ge0}(n+\alpha)e^{-c(n+\alpha)}\) by domination by \(y e^{-c_0 y/2}\). The normalized target/source ratio is at most
\[
          e^{-B_0 c^2/(4\pi)} R(c)+o(1),
 \qquad R(c)=\max_{0\le\alpha\le1}
                 c^2 \sum_{n\ge0}(n+\alpha)e^{-c(n+\alpha)}.
\]
Summing the geometric series and maximizing yields
\[
            R(c)=\frac{c}{1-e^{-c}}\exp\!\left(-1+\frac{c}{e^c-1}\right).
\]
The maximizing offset is \(1/c-1/(e^c-1)\), which is in \((0,1)\): positivity follows from \(e^c-1>c\); for \(c<1\) the upper bound uses \(e^c<1/(1-c)\), and for \(c\ge1\) it is immediate. For all \(c>0\),
\[
             \frac{d}{dc}\log R(c)=\frac1c-\frac{c}{4\sinh^2(c/2)}
                                                     <\frac c{12}.
\]
To see strictness, for \(0<x<\sqrt3\) expand \((\sinh x/x)^2\): its coefficients are \(2^{2j+1}/(2j+2)!\), bounded by those of \(1/(1-x^2/3)\), strictly from \(j=2\) onward. It follows that \(x^{-2}-\sinh^{-2}x<1/3\). For \(x\ge\sqrt3\) the inequality is immediate. Apply this with \(x=c/2\). Since \(R(c)\to1\) at \(c=0\), \(\log R(c)<c^2/24=B_0 c^2/(4\pi)\) for \(c>0\). This gives a strict uniform limiting margin on every compact \(c\)-interval separated from zero.

Finally \(c\) arbitrarily large cannot be discarded by compactness alone. For \(c\ge1\) and \(t\) large, \(\gamma_v\le c/2\). Then from (2), \(F_v(y;c)\le y e^{-cy/2}\), whose shifted lattice sum is \(O(1/c)\) uniformly in \(\alpha\): the \(n=0\) term is at most \(2/(ec)\), and the other terms are a geometric tail. Also \(I_{t^2}(c)\ge C/c^2\) uniformly by integrating \(y e^{-cy-\pi y^2/t^2}\) on \([0,1/c]\). Equation (4) gives \(J_v/J_{t^2}\le C_m e^{-B c^2/(4\pi)}\) for these widths. Thus the full target/source ratio is at most \(C_m c e^{-B c^2/(4\pi)}<1\) for all sufficiently large \(c\), uniformly for large \(t\) since \(B\ge B_0/2\).

The three ranges give the exact binary inequalities. The martingale coupling argument constructs the abstract exact comparison, proving (1).

## Sources and boundaries

- [Blackwell, Equivalent Comparisons of Experiments](https://doi.org/10.1214/aoms/1177729032) and [Strassen, The Existence of Probability Measures with Given Marginals](https://doi.org/10.1214/aoms/1177700153) supply the classical comparison and martingale principles. The shifted Euler–Maclaurin formula and bounded Bernoulli remainder are standard, e.g. [DLMF §2.10](https://dlmf.nist.gov/2.10).
- The previous [four-thirds obstruction](exact-gaussian-four-thirds-obstruction.md) concerns a single kernel required to work for **all** lattice centers, and its translation/alias argument does not imply a necessary \(4/3\) ratio here. Conversely binary comparison does not guarantee a single kernel for more than two states. The powers in (1) use the displayed Gaussian width convention, not variance.
- The increment \(\pi/6\) comes from the half-grid shift of the likelihood decision boundary, not from a fixed nearest-grid rule. The \(\pi^2/120\) correction comes from the comparison between the fourth-order boundary term and the heat loss. No efficiency, uniformity in growing \(m\), deployment, key, or scheme claim is made.

The verifier independently checks the exact formal coefficients and the scalar maximization identities and provides bounded numerical central-threshold sanity values. The uniform analysis above is the proof.
