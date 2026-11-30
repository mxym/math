# A diagonal transition in a boxed semiprime race

When two prime-factor intervals begin to overlap, removing the square diagonal affects the difference between the two quadratic-character classes of their products. The critical overlap length for the logarithmic limiting law is \(H/\log H\). The statement below counts **distinct products**, not ordered factor pairs.

## Statement

Fix a primitive nonprincipal real quadratic Dirichlet character \(\chi\) of fixed conductor, and assume the Riemann hypothesis for \(L(s,\chi)\). Fix \(0<a<b<c\) and \(\lambda\ge0\). For large \(H\), use the two prime intervals
\[
 I_H=(aH,bH],
 \qquad J_{H,\lambda}=\bigl((b-\lambda/\log H)H,cH\bigr].
\]
Let \(T_\lambda(H)\) be the number of distinct squarefree products of one prime in \(I_H\) and one prime in \(J_{H,\lambda}\) on which \(\chi\) is \(+1\), minus the number on which \(\chi\) is \(-1\). Each integer is counted once, regardless of whether both orientations of its two primes lie in the two intervals.

Use \(y=\log H\). A logarithmic limiting law is a weak limit of the law obtained by choosing \(y\) uniformly from \([y_0,Y]\), with fixed sufficiently large \(y_0\) and \(Y\to\infty\). Let \(\Gamma_\chi\) be the set of distinct positive ordinates of the nontrivial zeros of \(L(s,\chi)\), and write \(m_\gamma\) for the multiplicity at \(1/2+i\gamma\), including \(m_0=\operatorname{ord}_{s=1/2}L(s,\chi)\). Take the phases \((U_\gamma)_{\gamma\in\Gamma_\chi}\) with Haar measure on the compact subgroup
\[
 \mathcal K_\chi=\overline{\{(e^{i\gamma y})_{\gamma\in\Gamma_\chi}:y\in\mathbb R\}}
             \ \subset\ \mathbb T^{\Gamma_\chi}.
\]
For fixed \(0<r<s\), put
\[
 d_{r,s}(\gamma)=\frac{s^{1/2+i\gamma}-r^{1/2+i\gamma}}{1/2+i\gamma},
 \qquad
 Z_{r,s}=-(1+2m_0)(\sqrt s-\sqrt r)
       -2\Re\sum_{\gamma\in\Gamma_\chi}m_\gamma d_{r,s}(\gamma)U_\gamma .
 \tag{1}
\]
The series is interpreted in \(L^2\) of Haar measure, and all \(Z_{r,s}\) use the **same** phases.

**Theorem.** The logarithmic limiting law of \((\log H)^2 T_\lambda(H)/H\) is
\[
 Z_{a,b}\,Z_{b,c}-\lambda/2.
 \tag{2}
\]
No linear-independence assumption is required for this limit. If the distinct positive ordinates of \(L(s,\chi)\) are linearly independent over \(\mathbb Q\), the logarithmic density of a positive lead exists and equals
\[
 \Pr(Z_{a,b}Z_{b,c}>\lambda/2).
 \tag{3}
\]
Under that independence hypothesis the law in (2) has no atoms.

By contrast, for two fixed scaled intervals \(H I,H J\) with overlap length \(|I\cap J|=d>0\), and the same signed distinct-product count \(T(H)\), one has
\[
 \frac{\log H}{H}T(H)\ \longrightarrow\ -d/2
 \quad\text{in logarithmic probability}.
 \tag{4}
\]
Thus the negative character class then leads for a set of \(H\) of logarithmic density one, under the stated Riemann hypothesis alone. This is not a claim of eventual pointwise dominance.

## 1. Logarithmic prime errors and moving endpoints

Write \(\theta_\chi(x)=\sum_{p\le x}\chi(p)\log p\) and \(E(y)=e^{-y/2}\theta_\chi(e^y)\). The standard Besicovitch mean-square form of the explicit formula gives
\[
 E(y)\ \sim_{B^2}\ -1-2m_0
       -2\Re\sum_{\gamma>0}
             \frac{m_\gamma e^{i\gamma y}}{1/2+i\gamma}.
 \tag{5}
\]
Here \(\|f\|_{B^2}^2=\limsup_{Y\to\infty}Y^{-1}\int_{y_0}^Y|f(y)|^2\,dy\), and (5) means that the difference between the left side and the truncation to \(\gamma\le M\) tends to zero in that seminorm as \(M\to\infty\). To identify the exact input, apply the degree-one case of [Akbary–Ng–Shahabi](https://arxiv.org/abs/1306.1657), Proposition 4.2 and the proof of Corollary 1.5, with their mean-square approximation in the proof of Theorem 1.2. It gives (5) for the normalized von Mangoldt sum with constant \(-2m_0\). In passing to \(\theta_\chi\), the sum over prime squares is \(\sum_{p\le e^{y/2}}\chi(p)^2\log p=e^{y/2}(1+o(1))\) by the classical prime number theorem and the finite conductor. The higher powers cost \(O(e^{y/3}(1+y)^2)\). This supplies the additional \(-1\) in (5). In particular \(\|E\|_{B^2}<\infty\).

The moving endpoint requires stability of (5) under a small change of log time. In the present case
\[
 \phi_\lambda(y)=y+\log(b-\lambda/y)
         =y+\log b+o(1),\qquad \phi_\lambda'(y)\longrightarrow1.
\]
For all large \(y\), this map is increasing and \(\phi_\lambda(y)=y+O(1)\). For any locally square-integrable \(f\) with finite \(B^2\) seminorm, change of variables shows \(\|f\circ\phi_\lambda\|_{B^2}\le\|f\|_{B^2}\): ignore a fixed initial interval, bound the inverse derivative by \(1+\epsilon\) past that interval, and let \(\epsilon\downarrow0\). The same holds for a fixed translation. For a finite trigonometric polynomial, its evaluations at \(\phi_\lambda(y)\) and \(y+\log b\) differ by a bounded function tending to zero. Approximating \(E\) by the polynomials in (5) therefore gives
\[
 \| E(\phi_\lambda(y))-E(y+\log b)\|_{B^2}=0 .
 \tag{6}
\]
In particular this step uses the controlled endpoint map, not a claim that arbitrary \(o(1)\) shifts preserve the mean-square approximation.

Let \(S(A)\) denote \(\sum_{p\in A}\chi(p)\). For any of the intervals of primes used below, with endpoints \(u(y)H,v(y)H\) in a fixed positive compact multiple of \(H\), partial summation gives
\[
 y H^{-1/2}S((u(y)H,v(y)H])
 =\sqrt{v(y)}E(y+\log v(y))-\sqrt{u(y)}E(y+\log u(y)) + R(y),
 \qquad \|R\|_{B^2}=0.
 \tag{7}
\]
For the endpoint terms in this assertion, the partial-summation factors \(y/\log(u(y)H)\) and \(y/\log(v(y)H)\) differ from \(1\) by \(O(1/y)\); the endpoint \(E\)-functions have bounded \(B^2\) norm by translation or the change of variables just proved. The integral term after normalizing is bounded by \(C y^{-1}\int_{s_0}^{s_1}|E(y+t)|\,dt\) for fixed \(s_0,s_1\) enclosing the logarithms of all endpoints. The integral without \(y^{-1}\) has bounded \(B^2\) norm by Cauchy–Schwarz and integration in \(t\). Multiplying a function of bounded \(B^2\) norm by a bounded factor tending to zero gives zero seminorm, by splitting off a fixed initial interval. This proves (7) for the fixed and the moving endpoints needed here.

Put \(O_{H,\lambda}=I_H\cap J_{H,\lambda}\), empty if \(\lambda=0\). Equations (5)–(7) give joint mean-square trigonometric approximations for \(yS(I_H)/\sqrt H\) and \(yS(J_{H,\lambda})/\sqrt H\) with the coefficients of \(Z_{a,b}\) and \(Z_{b,c}\) in (1). The factor \(\sqrt{b-\lambda/y}-\sqrt b\) in the moving term tends to zero and can also be discarded in that seminorm. For the overlap itself the two upper-scale endpoints have vanished into the same fixed log shift, so
\[
 \left\|y e^{-y/2} S(O_{H,\lambda})\right\|_{B^2}=0 .
 \tag{8}
\]

## 2. The joint law of the fixed-window errors

For distinct positive ordinates \(\gamma,\gamma'\), the phase characters \(U_\gamma,U_{\gamma'}\) are orthogonal on \(\mathcal K_\chi\), since they are different on the orbit. The standard local zero bound \(O_\chi(\log(T+2))\) for the number of zeros in a unit height interval (counting multiplicity) gives
\[
 \sum_{\gamma>0}\frac{m_\gamma^2}{1+\gamma^2}<\infty .
\]
For example the sum of the squares of the multiplicities in each unit interval is at most the square of its total count. The coefficients \(d_{r,s}(\gamma)\) are \(O_{r,s}((1+\gamma)^{-1})\), so the series in (1) does converge in \(L^2\).

On any fixed finite set of ordinates, averaging the exponential orbit in \(y\) converges to Haar measure on its closed orbit subgroup: each nontrivial restriction of a torus character has nonzero frequency and has vanishing mean. This follows for continuous test functions by trigonometric approximation. For the simultaneous trigonometric truncations in (7), this supplies their joint limiting law. The \(B^2\) errors tend to zero as the cutoff grows, so bounded Lipschitz test functions admit the same limit as the joint \(L^2\) Haar limits of the truncations. Hence the two normalized prime sums converge jointly in logarithmic law to \((Z_{a,b},Z_{b,c})\); in particular they do not use independent copies of the prime error.

Under the stated linear independence, the finite orbit subgroups are entire tori, so the \(U_\gamma\) are independent uniform circle variables. To see non-atomicity of the product, condition on all phases except any one positive ordinate. The two variables in (1) are then each a constant plus the real part of a nonzero multiple of that same circle variable; the coefficient is nonzero for each interval because the two endpoints have different square-root moduli. Their product has a nonzero second harmonic (the coefficient is a nonzero multiple of \(d_{a,b}(\gamma)d_{b,c}(\gamma)\)), regardless of the conditioned constants. A nonconstant trigonometric polynomial takes each fixed value on a finite set of circle points. Thus its conditional, and hence its unconditional, law has no atoms.

## 3. Removing both the diagonal and repeated orientations

For any two prime intervals \(I_H,J_H\) and their overlap \(O_H\), the signed count with distinct products satisfies exactly
\[
 T(H)=S(I_H)S(J_H)-\frac12 S(O_H)^2-\frac12 D(H),
 \qquad
 D(H)=\#\{p\in O_H:\ p\text{ prime}\}.
 \tag{9}
\]
Indeed, the product of the sums first counts the ordered pairs, together with the diagonal \(D(H)\), since all primes are coprime to the conductor for large \(H\). After deleting that diagonal, a distinct product can still be counted twice, and this occurs precisely when both primes lie in \(O_H\). Their unordered signed sum is \(\tfrac12(S(O_H)^2-D(H))\); subtracting this gives (9).

When \(\lambda>0\), the overlap interval has length \(\lambda H/\log H\). The prime number theorem with its classical exponential-type remainder at the two endpoints gives \(D(H)\sim\lambda H/(\log H)^2\); the subtraction is valid uniformly along this scale since the PNT remainder is smaller than \(H/(\log H)^2\). For \(\lambda=0\), \(D(H)=0\) exactly. By (8), \((\log H)^2 S(O_H)^2/H\) tends to zero in logarithmic probability. Now joint convergence in Section 2, followed by the continuous map of multiplication, proves (2) from (9). Non-atomicity under linear independence gives (3), since the origin is then a continuity point of the translated law.

For fixed scaled intervals with overlap length \(d>0\), the PNT instead gives \(D(H)\sim dH/\log H\). Equations (5) and (7) give bounded second log moments for the normalized signed sums on both boxes and their fixed overlap. The product of the first two normalized sums and the square of the overlap's normalized sum therefore have bounded first log moments. When normalizing (9) by \((\log H)/H\), those terms have an additional factor \(1/y\) and tend to zero in logarithmic probability: discard a fixed initial interval and use the moment bound and Markov's inequality. This proves (4).

## Relation to prior work

[Rubinstein–Sarnak](https://www.math.uwaterloo.ca/~mrubinst/publications/Chebyshev.pdf) and [Akbary–Ng–Shahabi](https://arxiv.org/abs/1306.1657) provide the zero-phase method and mean-square control for prime number races; these are inputs, not new here. [Ford–Sneed](https://arxiv.org/abs/0908.0093) treat product-residue races for all semiprimes up to a product bound. [Meng](https://msp.org/ant/2018/12-2/ant-v12-n2-p04-s.pdf) compares multiplicity conventions for analogous unrestricted product-bound races. [Moree–Saad Eddin](https://arxiv.org/abs/1606.07727), Section 5, specifically propose the proportional-prime product-residue race. The present special geometry fixes two factor intervals and moves the overlap by \(H/\log H\), isolating a diagonal transition with the shift in (2); it does not settle their whole \(pq\le x,\ q/p\le r\) problem. The directly compared work does not state this moving-overlap law.
