# Spectral perturbations modulo a scalar and with two separate budgets

**Yongxian Zhang** · AI-assisted research draft. These norm thresholds are uniform guarantees. APPT implying absolute separability for every spectrum remains open here. No independent review or priority is claimed.

Let $2\le m\le n$, $N=mn$, $K_r=r(r-1)/2$, $J_r=r(r+1)/2$, and use $K=K_m$, $J=J_m$, $R=K/J$. Write $p,q$ for conjugate exponents, including the endpoints. For a Hermitian matrix $X$ put
$$
                  d_q(X)=\min_{t\in\mathbb R}\|X-tI\|_q
$$
in Schatten norm. We take the center to be a free scalar. In particular the perturbation cost of a flat middle part can be zero. Recall the [earlier results for positive perturbations without a free center](en/moments.md).

## 1. Sharp radii

**Theorem 1.** Consider $I+X$ for all $X\succeq0$ satisfying $d_q(X)\le L$. The largest $L$ guaranteeing absolute separability (AS) equals the largest guaranteeing absolute PPT (APPT) in the following ranges. The common radii are
$$
 \boxed{
 \begin{array}{ll}
 \displaystyle \frac{m}{(K+J R^p)^{1/p}},&2\le q\le\infty,\\[6pt]
 \displaystyle \frac{2}{(1+3^{1-p})^{1/p}},&1<q\le4/3,\\[6pt]
 2,&q=1 .
 \end{array}} \tag{1}
$$
For $m\ge3$ the [later cubic argument](cubic-center.md) extends the APPT radius through $q=3/2$. The common-radius question on $4/3<q<2$ remains open here. For two rows see Section 7. For a positive definite matrix $Y$ the sufficient condition is $d_q(Y)\le L\lambda_{\min}(Y)$ by rescaling. At $q=2$ this recovers the [variance condition including its boundary spectrum](compatible-minors.md#5-all-boundary-spectra-of-the-variance-criterion).

**Theorem 2.** Let $a,b\ge0$ and consider the family $I+X_+-X_-$ with $X_\pm\succeq0$ and
$\|X_+\|_{q_+}\le a$, $\|X_-\|_{q_-}\le b$. One may impose orthogonal supports or leave the supports unrestricted. Suppose $2\le q_+,q_-\le\infty$ with conjugates $p_+,p_-$. If
$$
                 \frac{a}{q_+ K^{1/q_+}}
                    \ \ge\ \frac{b}{q_- J^{1/q_-}}, \tag{2}
$$
where terms with an infinite denominator are zero, then the entire family is AS exactly when the entire family is APPT, with test
$$
            a K^{1/p_+}+b J^{1/p_-}\le m . \tag{3}
$$
Here a guarantee includes positivity of every matrix in the family. When $q_+=q_-=2$ the result extends to **all** $a,b$, with the test $a^2+b^2\le1$ on the other side $a\le b\sqrt R$. Both tests agree on their common boundary.

## 2. Two signs in the same optimization

Use trace-one block-positive $W$. Write $\xi_i$ for the strictly positive eigenvalues, $\mu_i$ for the magnitudes of the strictly negative ones, both decreasing and padded with zeros. Put
$$
        \nu=\sum_i\mu_i,\quad v=\sum_i\mu_i^2,\quad
        v_*=\frac{K}{m^2},\quad \nu_*=\frac K m .
$$
We use the [block norm inequality](en/triangular.md#1-local-marginals) and [negative moment bounds](en/moments.md):
$$
 \sum_i\xi_i^2\le1-v,\quad \sum_i\xi_i=1+\nu,\quad
 \nu\le\nu_*,\quad v\le v_*,\quad
 \sum_i\mu_i^3\le1/8.
$$
For the cubic bound the integer maximum is attained at rank two. We will also use the [two-amplitude disk](en/disk.md) for Section 5 only.

For $1\le h\le2$ and a nonnegative vector $z$, interpolation gives
$$
 \|z\|_h\le\|z\|_1^{2/h-1}\|z\|_2^{2-2/h}.
$$
Consequently the largest possible negative contribution in Theorem 2 satisfies
$$
 \begin{aligned}
 a\|\mu\|_{p_+}+b\|\xi\|_{p_-}
 &\le a\nu_*^{2/p_+-1} v^{1/q_+}
    +b(1+\nu_*)^{2/p_--1}(1-v)^{1/q_-}.
 \end{aligned} \tag{4}
$$
A power with exponent zero on the right denotes the constant one. The right side is concave in $v$. Its left derivative at $v_*$ is nonnegative precisely under (2), since $1-v_*=J/m^2$ and $1+\nu_*=J/m$. Its maximum on $[0,v_*]$ is then its endpoint value, the left side of (3) divided by $m$. Equality holds for the partial transpose of the rank-$m$ maximally entangled pure state, with negative and positive lists constant $1/m$ on $K$ and $J$ slots. Place the positive perturbation uniformly on the negative slots and the subtraction uniformly on the positive ones, exhausting their respective budgets. This proves sharpness for APPT. The bound for all $W$ proves AS by duality and Hölder.

For the remaining Frobenius case the maximum of $a\sqrt v+b\sqrt{1-v}$ is $\sqrt{a^2+b^2}$ at $v=a^2/(a^2+b^2)$ if the budgets are not both zero. This value of $v$ is at most $v_*$ under the stated assumption. For a pure partial transpose, $v=(1-\sum_i h_i^2)/2$ with $h_i$ the squared Schmidt coefficients. These values fill the entire interval from zero to $v_*$ by continuity on the probability simplex. Choose such a vector and take the perturbations proportional to the corresponding sign parts, omitting any zero budget. This proves Theorem 2. $\square$

## 3. Zero-trace comparisons

Write $W=W_+-W_-$. Take $0\preceq B\preceq W_+$ with $\mathrm{Tr}\,B=\nu$ and set $Z=W_--B$, so $\mathrm{Tr}\,Z=0$. For $X\succeq0$ and a minimizing scalar $c$,
$$
               -\mathrm{Tr}(WX)\le\mathrm{Tr}(ZX)
                =\mathrm{Tr}(Z(X-cI))\le\|Z\|_p d_q(X) . \tag{5}
$$
If $\nu=0$, use $Z=0$.

For $1\le p\le2$, let $B=\nu W_+/(1+\nu)$. Interpolate as in (4) to get
$$
 \|Z\|_p^p\le
 \nu_*^{2-p}
  \left[v^{p-1}+R^{2(p-1)}(1-v)^{p-1}\right]
 \le \frac{K+J R^p}{m^p}. \tag{6}
$$
Indeed $\nu/(1+\nu)\le R$, and the bracket is nondecreasing up to $v_*\le1/2$ by differentiation. At $p=1$ the bracket is simply two. This proves the first guarantee in (1).

For higher $p$ cap the positive list instead. Assume $\nu>0$ and choose $t>0$ with
$$
           \sum_i(\xi_i-t)_+=1,\qquad b_i=\min(\xi_i,t). \tag{7}
$$
The matrix $B$ with entries $b_i$ in the positive eigenbasis has trace $\nu$. Write $A=1-v$, so $\sum_i \xi_i^2\le A$. The inequality $(z-t)_+\le z^2/(4t)$ gives $t\le A/4\le1/4$. Since $\mu_1\le1/2$, this already gives $\|Z\|_\infty\le1/2$, proving the $q=1$ guarantee.

For all finite $p\ge4$ we shall prove
$$
                   \sum_i(2\mu_i)^p+\sum_i(2b_i)^p
                         \le 1+3^{1-p}. \tag{8}
$$

## 4. Controlling the capped list

Set $w=\sum b_i^2$. Write $l$ for the number of $\xi_i>t$. The excess list $e_i=(\xi_i-t)_+$ has sum one, so
$$
 A\ge w+2t+\sum e_i^2\ge w+2t+1/l
                  \ge w+2t+t^2/w
$$
by $w\ge lt^2$. Thus $t\le\sqrt{Aw}-w$. With $z=\sqrt{w/A}\in[0,1]$,
$$
           \sum_i(2b_i)^4\le16t^2w\le16 A^3 z^4(1-z)^2
                    \le\frac{256}{729} A^3 <0.352 A^3. \tag{9}
$$
The maximum uses $z=2/3$. In particular $2b_i\le1/2$.

Write $x=2\mu_1,\ \delta=1-x$. We claim that if $x\ge0.95$, then
$$
         E=\sum_{i\ge4}\xi_i^2\le2\delta,\qquad
                        t\le1/6+\delta/2. \tag{10}
$$
Let $h_1,h_2$ be the two largest eigenvalues of either local marginal of $W$. The [row scaling inequality (3)](en/disk.md#1-maximization-and-row-scaling) gives $\mu_1\le\sqrt{h_1h_2}$, so at most $\delta$ of each marginal trace lies outside its leading two coordinates. Let $P$ project onto the resulting $2\times2$ space. Either marginal of $W^2$ is bounded by the corresponding marginal of $W$, since in any basis the sum of squared Frobenius norms along row $i$ is at most $d_i\sum_j d_j=d_i$ for row traces $d_j$. Thus
$$
           \mathrm{Tr}((I-P)W^2)\le2\delta.
$$
The squared singular values beyond the first four sum to at most this much by the variational eigenvalue principle. Among the first four one slot must be used by a negative eigenvalue of magnitude $\mu_1$, since $5\mu_1^2>1$. This proves the bound on $E$.

For the cap it suffices to consider $t\ge1/6$. Here $A\le1-0.95^2/4<0.775$. Necessarily $l\ge3$, since otherwise $1\le\sqrt{l A}-lt$ would fail. Thus (7) implies
$$
     1+3t\le\sqrt{3(A-E)}+\frac{E}{4t}.
$$
The tangent line at $3/4$ for $\sqrt{3z}$ gives $\sqrt{3(A-E)}\le1.5+A-3/4-E\le1.5+\delta/2-E$. Since $1/(4t)\le1.5$, this gives (10).

## 5. A comparison at and above the fourth moment

Put $N_p=\sum_i(2\mu_i)^p$, $P_p=\sum_i(2b_i)^p$. For $p\ge4$ both are bounded by their fourth moments. We have
$$
 N_4\le x,\qquad
 N_4\le x^4+(1-x^2)(4v-x^2)
          = 1-(1-x^2)(2x^2-3+4A). \tag{11}
$$
The first bound follows from the cubic bound. For the second use $(2\mu_i)^2\le1-x^2$ for $i\ge2$ by the two-amplitude disk, and sum. Recall $1/2\le A\le 1-x^2/4$.

First let $0\le x\le0.95$. We prove $N_4+P_4\le1$. All decimals are exact rational numbers.

* For $x\le0.64$, use $x+0.352<1$. For $0.64\le x\le0.84$ and $A\le0.75$, use $0.84+0.352(0.75)^3<1$.
* In the rest of $0.64\le x\le0.84$, the subtracted term in (11) is at least $2x^2(1-x^2)>0.352$, by checking the endpoints using concavity in $x^2$.
* For $0.84\le x\le0.95$, compare $(1-x^2)(2x^2-3+4A)$ with $0.352 A^3$. The difference is concave in $A$, so check both endpoints. At $A=1/2$ the first expression is at least $0.078$ by concavity in $x^2$, while the second is $0.044$. At $A=1-x^2/4$ the first is $1-x^4$. For $x\le0.93$ use $1-0.93^4>0.352(1-0.84^2/4)^3$. For $x\ge0.93$ use $1-0.95^4>0.352(1-0.93^2/4)^3$.

This proves (8) in the first range.

Now take $0.95\le x\le1$. Bound the first three capped terms by $3(2t)^p$, and the rest by $4(2t)^{p-2}E$.

* If $A\le0.6$, then $2t\le0.3$, hence $P_p\le3^{1-p}+0.72\delta$ by (10). In (11) the subtracted term is at least $1.95(2\cdot0.95^2-1)\delta>1.5\delta$ for $\delta>0$.
* If $A\ge0.6$, then $2t\le A/2<0.388$. On $0\le z\le0.388$ the derivative $p z^{p-1}$ for $p\ge4$ is at most $4(0.388)^3$, by differentiating in $p$ at the upper endpoint in $z$. Since $2t-1/3\le\delta$, we obtain
$$
 P_p\le 3^{1-p}+\left[12(0.388)^3+8(0.388)^2\right]\delta
           \le 3^{1-p}+2\delta .
$$
In (11) the subtracted term is at least $1.95(2\cdot0.95^2-0.6)\delta\ge2.34\delta$.

Thus (8) holds everywhere. By (5) this proves the guarantee for $1<q\le4/3$.

## 6. Witnesses and spectra attaining the bounds

For the first range of (1) let $r=m$, and for $1<q\le4/3$ let $r=2$. Take $W$ to be the partial transpose of a maximally entangled rank-$r$ pure projector, with $K_r$ negative and $J_r$ positive eigenvalues of absolute value $1/r$ and zeros elsewhere. Put $R_r=K_r/J_r$. In (5) use the comparison $Z$ with values $1/r$ on the negative slots, $-R_r/r$ on the positive slots and zero elsewhere. This is the choice in (6) or (7) as applicable, with $\mathrm{Tr}\,Z=0$.

For $1<p<\infty$ let $T=\mathrm{sign}(Z)|Z|^{p-1}$ by spectral calculus and take
$$
               X=\frac{T+(R_r/r)^{p-1}I}{\|Z\|_p^p}.
$$
Then $X\succeq0$, vanishes on the positive slots, and satisfies $-\mathrm{Tr}(WX)=\mathrm{Tr}(ZX)=1$. The displayed shift gives $d_q(X)\le1/\|Z\|_p$, with equality by (5). This is exactly the claimed radius. For $p=1$ take $X=2P_-/(m-1)$ on the negative projection of the rank-$m$ example. Its operator norm distance to the scalars is $1/(m-1)$. For $q=1$ take $X=2P_-$ for the rank-two example. Its trace norm distance to the scalars is two. In every case scaling $X$ up by any factor greater than one violates the pure partial transpose test. This proves sharpness and completes Theorem 1. $\square$

## 7. The two-row case across the interval

If $m=2$, the formula with numerator two in (1) holds also for $4/3<q<2$. By [Johnston's theorem](https://arxiv.org/abs/1309.2006), it suffices to test pure partial transposes in all orientations. With Schmidt coefficients $a\ge b\ge0$, $a^2+b^2=1$, their sole possible negative magnitude is $u=ab$, and the positive list is $a^2,u,b^2$. When $b\ge a/3$ the cap in (7) equals $u/3$, so the sum of $p$-th powers for the two signs after capping is $u^p(1+3^{1-p})$. Otherwise $u<3/10$ and the sum is at most $2u^p$ since the capped list sums to $u$. For $p>2$ this is less than $2^{-p}$. Section 6 supplies the sharp example.

The [rational checks](centered-schatten-check.py) reproduce the numerical comparisons in Sections 4 and 5 and some equality examples. The analytic inequalities above are independent of that script.
