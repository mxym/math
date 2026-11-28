# Sharp reverse relative-entropy retention for arbitrary finite reset laws

Let \(\pi\) be a strictly positive law on a finite alphabet of size at least two, let \(m=\min_i\pi_i\), and let
\[
 T_\lambda p=\lambda p+(1-\lambda)\pi,\qquad
 -\frac{m}{1-m}\le\lambda\le1.
\]
These are exactly the parameters for which \(T_\lambda\) is a stochastic channel. Write \(D_\pi(p)=D(p\Vert\pi)\), with natural logarithms. The negative parameters are valid stochastic maps but are not probabilistic mixtures of reset and identity. The constant and identity channels, and the uniform binary exchange channel (\(\lambda=-1\)), are understood separately: their divergence ratios are identically \(0,1,1\), respectively. Exclude these cases below.

**Results.** The sharp constant in
\[
 D_\pi(T_\lambda p)\ge \gamma_\pi(\lambda)\,D_\pi(p)
\tag{1}
\]
is attained precisely at the laws obtained by deleting one least-probable symbol and renormalizing \(\pi\) on the others, apart from the trivial equality \(p=\pi\). Its value is
\[
 \gamma_\pi(\lambda)=
 \frac{D_{\rm B}\big(\lambda+(1-\lambda)(1-m)\ \Vert\ 1-m\big)}
      {-\log(1-m)},
\tag{2}
\]
where \(D_{\rm B}\) is binary KL in the first coordinate convention. The same sharp constant holds for \(I(U;Y)\ge\gamma_\pi(\lambda)I(U;X)\) for \(U-X-Y\) with \(X\sim\pi\), \(X\to Y=T_\lambda\); positive-information equality in this mutual-information form is impossible for nonuniform \(\pi\). We also give an exact finite prescription for the smallest \(D_\pi(T_\lambda p)\) at every fixed input divergence, and describe the largest value and its scalar envelope for completeness.

The uniform reverse output-entropy/conditional polygon results in our [previous note](FactorPottsEntropyEnvelopes.md) are **not** new claims here. For the forward side Gu–Polyanskiy [Theorem 4 and Proposition 18](https://people.lids.mit.edu/yp/homepage/data/nlsi_potts.pdf) already give the sharp uniform scalar profile and abstract concavification, and Benger–Asoodeh–Chen [Lemma 2 and Theorem 4](https://arxiv.org/abs/2305.07000) give the precise uniform one-tangent interior phase. Kripner, Rozhoň, Šámal, Šindelář and Zámečník [Theorem 3.1 and Proposition 7.3](https://hexagonmath.org/pdf/2611.00051v1) establish the more general least-atom moment comparison, including the KL maximum at fixed divergence for \(0<\lambda<1\) by passage to the KL endpoint. We recover that side, extend its explicit KL formulas to the full negative stochastic interval, and use the curvature method for the **minimum** and its sharp ratio. The mutual-information upper envelope discussed in §3 is only the envelope of a scalar KL profile, not an assertion of saturation at a prescribed nonuniform input marginal.

Reproduce the adjacent exact coefficient and rational log-enclosure checks with `python3 verify_factor_weighted_reset_reverse_entropy.py`. The general proof below is analytic and does not depend on a numerical search.

## 1. The smallest output divergence at a fixed input divergence

Fix \(0<c\le\log(1/m)\). For each nonempty proper subset \(A\) of symbols put \(r=\pi(A)\). Keep the subset only if \(r\le e^{-c}\) and there is an index \(j\notin A\) with
\[
 w=\pi_j,\qquad r+w\ge e^{-c}.
\tag{3}
\]
For each retained \(A\) it suffices to choose a \(j\) of the smallest possible \(\pi_j\) satisfying (3). Define
\[
 p_i=\frac{1-t}{r}\pi_i\ (i\in A),\qquad
 p_j=t,\qquad
 p_i=0\ (i\notin A\cup\{j\}),
\tag{4}
\]
where \(t\) is the unique solution in \([0,w/(r+w)]\) of
\[
 t\log(t/w)+(1-t)\log((1-t)/r)=c .
\tag{5}
\]
Uniqueness follows from strict decrease between endpoints, with the endpoint conventions \(0\log 0=0\) and coincident distributions allowed. The exact minimum is the least \(D_\pi(T_\lambda p)\) over these finitely many candidates. At \(c=0\) the only distribution is \(\pi\). Every minimizer with two positive levels is of form (4), with a least eligible \(j\) for its high set \(A\). Uniform-density supports, including singletons, are represented by endpoint choices. This prescription involves at most \(2^{|\operatorname{supp}\pi|}-2\) scalar inversions and is not claimed to be efficient in alphabet size.

To prove the assertion, use the density \(f_i=p_i/\pi_i\), set \(\phi(x)=x\log x\), \(\psi(x)=\phi(1-\lambda+\lambda x)\), and constrain \(\sum\pi_i f_i=1,\ \sum\pi_i\phi(f_i)=c\). The objective is \(\sum\pi_i\psi(f_i)\). A minimizer exists by compactness. At \(c=\log(1/m)\), \(D_\pi(p)=\sum p_i\log(1/\pi_i)-H(p)\) shows that only point masses on least atoms are feasible, so all possible singular output coordinates at the negative endpoint have been covered. For smaller \(c\), even there the objective is smooth on each positive support face: a zero output coordinate at that parameter would require a point mass on a least atom.

Work on the positive support of a nonconstant-density minimizer. The mass and divergence gradients are independent, and Lagrange multipliers put every positive density at a root of
\(\psi'(x)-\theta\phi'(x)=\xi\). The ratio
\[
 h(x)=\frac{\psi''(x)}{\phi''(x)}
      =\frac{\lambda^2 x}{1-\lambda+\lambda x}
\tag{6}
\]
is strictly increasing on its interior domain. Thus the stationary equation has at most two roots \(d<a\); when there are two, \(h(d)<\theta<h(a)\) by integrating the derivatives between the roots. If \(d\) occurred twice, a weighted transfer between the two coordinates would be tangent to both constraints. Its second variation is strictly negative, since
\(\psi''(d)-\theta\phi''(d)<0\), contradicting the minimum. Thus the lower level is a singleton. If all positives have equal density, the law is \(\pi\) conditioned on a subset; it is an endpoint of (4). Enumerating these possibilities proves the prescription with all eligible \(j\). Notice that (5) ranges between \(-\log(r+w)\) and \(-\log r\); these yield exactly (3), with no feasibility relaxation.

For the restriction to a least eligible \(j\), keep \(r\) and \(c\) fixed and vary the medium reference mass \(w\) continuously with outside mass \(1-r-w\). On the interior of the branch, the group weights are \(r,w,1-r-w\) at densities \(a,d,0\). Choose \(\theta,\xi\) so the function
\(L(x)=\psi(x)-\theta\phi(x)-\xi x\) has \(L'(a)=L'(d)=0\). Differentiating the objective while enforcing the two constraints cancels the changes of \(a,d\), leaving the derivative \(L(d)-L(0)\) with respect to \(w\). Equation (6) gives \(L''(x)<0\) on \((0,d]\), so \(L'(x)>0\) for \(0<x<d\). This derivative is therefore strictly positive. The comparison extends continuously to the endpoints; when \(c=-\log r\), all choices reduce to the same endpoint law. The continuous comparison stays in the stochastic density domain because the high group has reference mass \(r\ge m\) and the medium mass lies below the high density. This proves the claimed restriction without forcing equal reference masses.

## 2. The exact reverse ratio

For simplicity let \(b=1-\lambda\). If \(p\) is obtained by conditioning \(\pi\) on a subset of reference mass \(W\), its input deficit is \(u=-\log W\), its output mass on the subset is \(M=\lambda+b W\), and its output deficit is
\[
 G(u)=M\log(M/W)+(1-M)\log b,\qquad W=e^{-u}.
\tag{7}
\]
This holds also at \(M=0\) by continuity. Direct differentiation in the open admissible range gives, with \(z=\lambda/(bW)>-1\),
\[
 G'(u)=\lambda-bW\log(1+z),\qquad
 G''(u)=bW\left(\log(1+z)-\frac{z}{1+z}\right)>0.
\tag{8}
\]
Indeed the expression in parentheses is positive unless \(z=0\), since its derivative in \(z\) is \(z/(1+z)^2\) and it vanishes at zero. Thus \(G(u)/u\) is strictly increasing for \(u>0\) and \(G(0)=0\). We will also need
\[
                 \frac{\lambda^2}{M}-G'(u)
            = bW\left(\log(1+z)-\frac{z}{1+z}\right)>0 .
\tag{9}
\]

Take a candidate (4) with a genuinely positive smaller mass, put \(S=A\cup\{j\}\), \(W=\pi(S)\), \(u_0=-\log W\), \(M=\lambda+bW>0\). On \(S\), passing to the probability law \(\pi|S\) collapses the input to a binary deviation between \(A\) and \(j\). Its divergence from \(\pi|S\) is \(v=c-u_0\). The normalized output on \(S\) is the binary reset with parameter \(\ell=\lambda/M\) and the same reference weights; the output outside \(S\) is fixed. Thus the divergence ratio on this branch equals
\[
                \frac{G(u_0)+M s(v)}{u_0+v},
 \qquad s(v)=D_{\pi|S}(T_\ell p).
\tag{10}
\]
The map within \(S\) is stochastic because \(\lambda+b\pi_i\ge0\) on each original symbol. It remains stochastic after collapsing \(A\) to one symbol. The endpoint \(v=0\) is conditioning on \(S\); the other endpoint is conditioning on \(A\).

Here is the elementary binary curvature fact used in (10). For reference weights \((r,1-r)\) with \(0<r\le1/2\), set \(a=(1-r)/r\ge1\) and
\[
 F(t)=r(1+at)\log(1+at)+(1-r)(1-t)\log(1-t),\quad
 L(t)=\log\frac{1+at}{1-t},\quad
 P(t)=(1+at)(1-t).
\]
This binary density family is defined for \(-1/a\le t\le1\); \(F'(t)=(1-r)L(t)\). The reset profile is \(s(F(t))=F(\ell t)\). On each branch,
\[
 R(t)=s'(F(t))=\frac{\ell L(\ell t)}{L(t)},\qquad
 K(t)=\ell^2\frac{P(t)}{P(\ell t)},\qquad
 K'(t)=\frac{\ell^2(1-\ell)}{P(\ell t)^2}
 \big[(a-1)-2a(1+\ell)t-a(a-1)\ell t^2\big].
\tag{11}
\]
The derivative \(R\) is governed by \(J(t)=K(t)L(t)-\ell L(\ell t)\), with \(J'=K'L\). Equivalently \(R\) is the weighted average of \(K\) from 0 to \(t\), or from \(t\) to 0 if \(t<0\), with positive weight \(L'\). In particular \(s'(0^+)=\ell^2\).

* On the negative branch \(t<0\), if the rarer symbol is lowered, \(s\) is strictly concave as a function of \(v=F(t)\). To see this, the bracket in (11) is positive: for \(\ell\ge0\), use \(a\ell t^2\le\ell/a<1\) in the sum of constant and quadratic terms; for \(\ell<0\) the three terms are nonnegative. The linear term makes the sign strict also at \(a=1\), except at the binary swap \(a=1,\ell=-1\). Then an average of an increasing \(K\) on \([t,0]\) is increasing in \(t\), but \(F(t)\) decreases in \(t<0\). At the binary swap \(s(v)=v\).
* On the positive branch \(t>0\) with \(a>1\), the bracket in (11) is positive first and then negative for \(-1/a<\ell<1\). Its derivative is strictly negative on \([0,1]\), and the endpoint values are \(a-1\) and \(-(a+1)(1+a\ell)\). The quantity \(J(t)\) increases then decreases from zero to \(-\ell L(\ell)<0\), since \(K(t)L(t)\to0\) at the right endpoint. It has exactly one interior zero. Hence \(s\) is strictly convex, then strictly concave. At \(\ell=-1/a\) the bracket is \((a-1)(1-t)^2\) and \(s\) is strictly convex throughout. If the binary reference weights are equal, use the negative branch by swapping symbol names.

For a sparse-support branch \(u_0>0\), the numerator controlling the derivative of (10) is
\[
 B(v)=(u_0+v)M s'(v)-G(u_0)-M s(v),\qquad
 B'(v)=(u_0+v)M s''(v).
\]
Here \(B(0)=u_0\lambda^2/M-G(u_0)>0\) by (8)–(9), since \(G'(u_0)\ge G(u_0)/u_0\). Therefore \(B\) is initially positive and can change sign only once, from positive to negative: use each of the curvature cases in (11), including the affine swap. The ratio at any interior point is strictly larger than its smaller endpoint value; in the affine case the derivative is positive throughout. For full support \(u_0=0\), the initial limit is \(\lambda^2\) and \(B(0)=0\). Strict concavity gives a decreasing ratio; strict convexity gives an increasing ratio; in the one-inflection case the ratio first increases and then may decrease. Again the minimum is at an endpoint with strictness in the interior. A full-support swap is one of the excluded degenerate cases.

Consequently all candidate ratios are bounded below by the least among \(\lambda^2\) and the ratios for conditioned laws. Conditioning away a least atom gives a proper support of largest possible reference mass \(1-m\); by (8) it is strict among different proper support masses. On the full-support branch lowering that least atom, strict concavity from (11) makes its endpoint ratio strictly less than \(\lambda^2\). This proves (1)–(2) and all equality cases. Endpoint arguments remain valid by continuity even if some output coordinate is zero.

For \(U-X-Y\) with \(X\sim\pi\), \(Y\sim\pi\) as well, so applying (1) to each posterior gives the mutual-information inequality. Equality at positive information would require a nonzero total weight of posteriors obtained by deleting a least atom. If \(\pi\) is nonuniform, each of these posteriors strictly increases the mass of each nonleast atom, impossible when their mixture together with \(\pi\) must have mean \(\pi\). Sharpness without attainment follows by taking a single such posterior \(p^\star\) at weight \(\epsilon\) and the posterior \((\pi-\epsilon p^\star)/(1-\epsilon)\) at weight \(1-\epsilon\). The second posterior contributes \(O(\epsilon^2)\) to both divergences by Taylor expansion at the full-support \(\pi\), and the first contributes linearly with ratio \(\gamma_\pi(\lambda)\). In the uniform case mixing the deletion posteriors symmetrically attains the bound, and adding any weight of \(\pi\) covers the whole initial chord. No reverse tensorization for correlated inputs is asserted.

## 3. The largest output divergence and its scalar envelope

For completeness, at fixed \(D_\pi(p)=c\), the maximum is attained by
\[
                    p=(1-t)\pi+t e_j,\quad \pi_j=m,\quad
                    D_\pi(p)=c,\quad 0\le t\le1 ,
\tag{12}
\]
and only these laws maximize when \(c>0\). As specified above, the positive-parameter profile is prior art. We give the comparison also for the negative interval and the uniqueness and shape details.

At an interior optimum on its support, the Lagrange calculation of §1 now excludes a repeated high level by a positive second variation. A support of size at least two cannot be proper at a maximum for \(0<c<\log(1/m)\). Indeed, put a small new mass \(\epsilon\) at a missing coordinate, scaling existing masses by \(1-\epsilon\). The input deficit decreases by \(\epsilon\log(1/\epsilon)+O(\epsilon)\), and the output deficit changes by \(O(\epsilon)\) by smoothness at this nonterminal \(c\). If two existing densities differ, transfer mass from the lower to the higher one to restore the input deficit. Both input and output derivatives of the transfer are strictly positive at the unperturbed point by the strict convexity of \(\phi,\psi\). The output gain is therefore of order \(\epsilon\log(1/\epsilon)\) and dominates its original \(O(\epsilon)\) change. If all existing densities are equal, the same transfer has first derivatives zero and strictly positive second derivatives for both quantities; Taylor expansion with a uniform positive lower and upper quadratic bound on that face gives the same conclusion. Existence of a sufficiently small restoring transfer in each case follows from the intermediate value theorem and the strict increase in the direction chosen. Thus each nonsingleton optimum at nonterminal \(c\) has full support and its high level occupies a single symbol.

To compare reference masses, write \(r\) for the reference weight of the high symbol and vary it continuously with \(c\) and the mean fixed. The low density \(d\) and high density \(a\) satisfy \(0<d<1<a\) for \(0<c<-\log r\); they are smooth in \(r\) there by the distinct input derivatives. Choose \(L\) as in §1 and differentiate the output objective with respect to \(r\); the two constraint derivatives cancel the changes of \(a,d\), giving \(L(a)-L(d)<0\). Indeed \(L''\) changes from negative to positive strictly between \(d\) and \(a\), so \(L'\) vanishes at both ends and is negative in between. This also strictly compares the limiting singleton case \(r=e^{-c}>m\) by continuity. The entire path \(r\ge m\) obeys \(a\le1/r\le1/m\), so the negative-noise argument does not leave its stochastic domain. The best choice is therefore \(r=m\), proving (12), including the terminal case already considered above.

In the notation of (11) with reference mass \(r=m\), the profile is \(s(F(t))=F(\lambda t)\) on \(0\le t\le1\). If \(m<1/2\) and \(\lambda\) is nonzero and in the open stochastic interval, the profile has exactly one inflection by (11). Its derivative tends to zero at the upper endpoint. Hence \(W(x)=x s'(x)-s(x)\) starts at zero, first strictly increases, then strictly decreases to a negative value, and has exactly one positive zero \(x_*\). The least concave majorant is the chord from zero to \(x_*\), then \(s\); its initial slope \(s(x_*)/x_*\) is the exact largest nonzero KL ratio. At the negative stochastic endpoint the profile is strictly convex and the least concave majorant is the full chord, so the largest ratio is attained only at the terminal divergence. At \(m=1/2\) the nondegenerate binary profile is strictly concave and its largest ratio is the unattained initial limit \(\lambda^2\). These comparisons concern the scalar reset profile. They do not supply the nonlinear mutual-information upper boundary at a fixed nonuniform marginal.
