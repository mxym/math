# Maximal fixed-radical fibres and the near-maximizer profile

Research note, December 2026. The argument below is unconditional and internally checked; it has not been externally refereed. The asymptotic is for the value of the maximum and for near-maximal supports, not for the exact transition locations or exact maximizers.

For a real \(X\ge 1\) and a squarefree positive integer \(r\), put
\[
M_r(X)=\#\{n\in\mathbb N:n\le X,\ \operatorname{rad}(n)=r\},\qquad
M_*(X)=\max_r M_r(X).
\]
Use natural logarithms, and set \(L=\log X\) and \(a=\log 2\). For sufficiently large \(X\), let \(s\) be the unique minimizer on \((0,\infty)\) of
\[
G_X(s)=sL+\sum_p[-\log(p^s-1)]_+,
\qquad [y]_+=\max(0,y).
\]
Write \(G=G_X(s)\), \(Y=2^{1/s}\), \(\ell=\log Y\),
\(P=\{p:p<Y\}\), and \(K=|P|\). For a finite prime support \(S\) define
\[
D(S)=\sum_{p\in S\triangle P}|\log(p^s-1)|.
\]
In particular a prime exactly at \(Y\) has cost zero.

**Theorem.** As \(X\to\infty\), \(Y\sim L/2\), \(K\sim L/(2\log L)\), and
\[
M_*(X)\sim\frac{e^G}{2a\sqrt{\pi K}}.                                      \tag{1}
\]
More precisely, uniformly over all squarefree \(r\) with support \(S\) and \(D(S)\le\log K\),
\[
M_r(X)=\frac{e^{G-D(S)}}{2a\sqrt{\pi K}}
       \left(\exp\!\left(-\frac{(|S|-K)^2}{K}\right)+o(1)\right).            \tag{2}
\]
The error inside parentheses is absolute, not a relative estimate when the Gaussian factor tends to zero. For every sequence of squarefree \(r=r(X)\),
\[
\frac{M_r(X)}{M_*(X)}\longrightarrow 1
\quad\Longleftrightarrow\quad
D(S)\longrightarrow 0 \quad\hbox{and}\quad |S|-K=o(\sqrt K).                \tag{3}
\]
For example, every such support satisfies
\[
\sum_{p\in S\triangle P}|\log(p/Y)|=o(\log Y).
\]

## 1. The kink in the common saddle

The sum defining \(G_X\) is locally finite on \(s>0\). Each summand is the maximum of zero and a convex function. For \(X>1\), \(G_X\) tends to infinity at both endpoints of \((0,\infty)\) (use the prime \(2\) as \(s\downarrow0\)). For any fixed \(d\in(0,1)\), the negative derivatives of the active terms on \([d,\infty)\) are uniformly bounded in sum, since these primes are at most \(2^{1/d}\). The subderivatives there are therefore positive for all sufficiently large \(L\). This gives \(s\to0\); uniqueness for large \(L\) follows from strict convexity of the prime \(2\) term on \((0,1)\).

Put \(u_p=s\log p\). The right derivative at the minimum is
\[
L-E_P,\qquad E_P=\sum_{p<Y}\frac{\log p}{1-e^{-u_p}}.
\]
Unless \(Y\) is prime, this derivative is zero. If \(Y\) is prime, the left derivative differs from the right derivative by \(-2\log Y\), from that prime. In either case
\[
0\le L-E_P\le 2\ell.                                                       \tag{4}
\]
The prime number theorem gives \(K\sim Y/\ell\) and \(E_P\sim2Y\). For the latter, write a summand as \(h(u_p)/s\) with \(h(u)=u/(1-e^{-u})\). The function \(h\) extends continuously to \(0\), and for each fixed \(\delta>0\) all but \(o(K)\) primes in \(P\) satisfy \(p\ge Y^{1-\delta}\). Thus \(K^{-1}\sum_{p\in P}h(u_p)\to h(a)=2a\), by letting \(\delta\downarrow0\). Since \(1/s=\ell/a\), (4) gives \(Y\sim L/2\).

## 2. Exact exponential tilting and the active supports

For \(p\in S\), let \(A_p\) be independent positive geometric variables:
\[
\mathbb P(A_p=j)=(1-e^{-u_p})e^{-(j-1)u_p},\qquad j=1,2,\ldots.
\]
Define \(W_S=\sum_{p\in S}u_p A_p-sL\) and \(b(w)=e^w{\bf1}_{w\le0}\). Each tuple of exponents indexed by \(S\) has probability
\(\prod_{p\in S}(p^s-1)e^{-s\log n}\), where \(n=\prod p^{A_p}\). Consequently, including the empty support,
\[
M_r(X)=e^{G-D(S)}\,\mathbb E\,b(W_S).                                      \tag{5}
\]
Here \(G-D(S)=sL-\sum_{p\in S}\log(p^s-1)\), since including precisely the primes below \(Y\) maximizes the latter sum with its negative sign. If \(D(S)>\log K\), (5) and \(b\le1\) give \(M_r(X)\le e^G/K\).

From now on suppose \(D(S)\le\log K\). Since \(u\mapsto\log(e^u-1)\) vanishes at \(a\) and has derivative at least \(1\),
\[
\sum_{p\in S\triangle P}|u_p-a|\le D(S).                                  \tag{6}
\]
Fix \(0<\delta<1/2\). Outside \([(1-\delta)Y,(1+\delta)Y]\), each differing prime costs at least \(c_\delta/\ell\) by (6), so there are \(O_\delta(\ell\log K)=o(K)\) of them. The number of primes inside this interval is \((2\delta+o(1))K\) by the prime number theorem. Taking \(X\to\infty\) first and then \(\delta\downarrow0\) yields
\[
|S\triangle P|=o(K)                                                        \tag{7}
\]
uniformly. In particular \(S\) contains \(\gg K\) primes from each of \([Y/4,Y/3]\) and \([3Y/4,9Y/10]\) for all sufficiently large \(X\), uniformly in the support.

For a positive geometric at parameter \(u\), the mean of \(uA\) is \(h(u)\) and its variance is \(v(u)=u^2e^{-u}/(1-e^{-u})^2\). The inequality \(0\le h'(u)\le1\) follows from \(e^u\ge1+u\) and \(e^{-u}\ge1-u\). The variance is bounded on \(u>0\), with \(v(a)=2a^2\). The centered absolute third moments are bounded by an absolute constant: if \(u\le1\), then \(\mathbb P(uA>x)\le e e^{-x}\) for \(x\ge0\); if \(u>1\), then \(\mathbb P(u(A-1)>x)\le e^{-x}\), and subtracting a deterministic shift does not change the centered moment. It follows from (4), (6), (7), and the same concentration of \(u_p\) about \(a\) on \(P\) as in section 1 that
\[
\begin{split}
\mu_S:=\mathbb E W_S&=2a(|S|-K)+O(1+D(S)),\\
V_S:=\operatorname{Var}W_S&=(2a^2+o(1))K,                                 \tag{8}
\end{split}
\]
uniformly. In the first line, the error relative to \(h(a)\) at each differing prime is at most \(|u_p-a|\), and the base mean \(\sum_{p\in P}u_p/(1-e^{-u_p})-sL\) is in \([-2a,0]\).

## 3. Fixed-band local limit, with the discontinuity retained

Let \(\phi_S(t)=\mathbb E e^{itW_S}\). A single geometric term has squared characteristic modulus
\[
\frac{(1-q)^2}{(1-q)^2+2q(1-\cos(tu_p))},\qquad q=e^{-u_p}.                 \tag{9}
\]
From either retained band of primes in section 2, \(u_p\) stays in a fixed compact subinterval of \((0,\infty)\). Hence for a sufficiently small absolute \(t_0>0\), (9) gives
\[
|\phi_S(t)|\le e^{-cKt^2}\quad (|t|\le t_0).
\]
For a fixed \(T>t_0\), consider \(t_0\le |t|\le T\). For any retained \(p\) in the first band and \(q'\) in the second, \(|t(u_p-u_{q'})|\) is between \(c_1/\ell\) and \(C_T/\ell\). For large \(X\) the upper bound is less than \(\pi\). If one prime in the first band has \(t u_p\) within \(c_1/(3\ell)\) of \(2\pi\mathbb Z\), every prime of the second band has distance at least \(c_1/(3\ell)\) from \(2\pi\mathbb Z\); otherwise the whole first band already has this property. Indeed, two distances both smaller than this would contradict the lower bound on the distance of their phase difference to \(2\pi\mathbb Z\). Applying (9) to that whole band yields
\[
\sup_{t_0\le|t|\le T}|\phi_S(t)|\le e^{-c_T K/\ell^2}.                     \tag{10}
\]
This step controls the possible nonzero resonances from the fact that most \(u_p\) are close to \(a\). No control at frequencies growing with \(X\) is required.

For each bounded real \(v\),
\[
e^{-iv\mu_S/\sqrt{V_S}}\phi_S(v/\sqrt{V_S})\ \longrightarrow\ e^{-v^2/2}
\]
uniformly on bounded \(v\)-sets and in \(S\). The centered log-characteristic expansion has quadratic term \(-v^2/2\) and a remainder \(O(|S||v|^3/V_S^{3/2})=o(1)\), using the absolute third moments and (7), (8).

Use the Fourier convention \(\widehat f(t)=\int_\mathbb R f(w)e^{-itw}\,dw\). For Schwartz \(f\) with compactly supported transform, inversion, (10), and the small-frequency bound imply
\[
\sqrt{V_S}\,\mathbb E f(W_S)
=\frac{e^{-\mu_S^2/(2V_S)}}{\sqrt{2\pi}}\int_\mathbb R f(w)\,dw+o(1)         \tag{11}
\]
uniformly. In detail, in the Fourier integral change variables \(t=v/\sqrt{V_S}\), and keep \(e^{iv\mu_S/\sqrt{V_S}}\) on both sides of the approximation. On the small-frequency range, the other factors converge in \(L^1(dv)\) to \(\widehat f(0)e^{-v^2/2}\) by the Gaussian bound. On the remaining compact range, the original normalized integral is \(O_f(\sqrt K e^{-c_fK/\ell^2})\), and the corresponding Gaussian tail is \(o(1)\). The phase has modulus one, so this argument does not require \(\mu_S/\sqrt{V_S}\) to be bounded.

To apply (11) to \(b\), including the closed endpoint, fix \(\eta>0\). The function
\[
w\longmapsto
\left(\frac{\sin((w-z)/\eta)}{(w-z)/\eta}\right)^2
\]
is bounded below by an absolute positive constant on \([z-\eta,z+\eta]\). Its Fourier transform is supported on \([-2/\eta,2/\eta]\) and bounded in modulus by \(C\eta\), independent of \(z\). Applying inversion with the same small- and fixed-band modulus bounds gives
\[
\limsup_{X\to\infty}\ \sup_{S,z}\sqrt{V_S}\,\mathbb P(|W_S-z|\le\eta)
\le C'\eta,                                                               \tag{12}
\]
where \(C'\) is absolute (the \(X\) threshold can depend on \(\eta\)). In particular the normalized mass possibly sitting at a jump is controlled. Taking \(\eta=1\) gives a uniform \(O(1)\) bound on the scaled mass of each unit interval for all large \(X\).

Replace \(b\) by a smooth compactly supported function that agrees on \([-R,-\eta]\), smooths its jump within \([-\eta,\eta]\), and cuts the negative tail below \(-R\), with the cutoff over a unit interval. The normalized expectation of the absolute error has limsup \(O(\eta+e^{-R})\), by (12) and summing the exponential tail against the unit interval bound. The integral error has the same order. For this smooth compact function, approximate its transform by a smooth compact cutoff of the transform. As the cutoff expands, the inverse transforms converge in the norm
\(\sum_{j\in\mathbb Z}\sup_{w\in[j,j+1]}|f(w)|\) applied to the difference: the transform difference and its second derivative converge to zero in \(L^1\), which bounds \(\sup_w(1+w^2)|f(w)|\) for the difference. The unit interval bound then controls the normalized expectation of that difference, and the same norm controls its integral. This proves (11) for \(b\), with \(\int b=1\), by taking \(X\to\infty\) at fixed approximations before removing the cutoff, shrinking \(\eta\), and increasing \(R\).

## 4. The global maximum and stability

By (8) and \(D(S)\le\log K\),
\[
\frac{\mu_S}{\sqrt{V_S}}=(\sqrt2+o(1))\frac{|S|-K}{\sqrt K}+o(1)
\]
uniformly, in the sense that both the coefficient and the additive error are uniform. The normal kernel is uniformly stable under multiplicative scales tending to one and additive shifts tending to zero; this follows by compact uniform continuity and a uniform Gaussian tail bound. Inserting (8) and (11) in (5) proves (2), including the denominator \(\sqrt{2\pi(2a^2)K}=2a\sqrt{\pi K}\).

At \(S=P\) the loss and rank displacement vanish, and (2) gives the lower bound in (1). In the whole active region (2) bounds the ratio to this lower bound by \(1+o(1)\); outside it the bound \(e^G/K\) is negligible. This proves (1). If the ratio in (3) tends to one, the inactive region cannot occur infinitely often. In the active region, the ratio is the product of \(e^{-D(S)}\) and \(\exp(-(|S|-K)^2/K)\), up to a uniform \(o(1)\). Both factors are at most one and nonnegative; the product tends to one exactly when both do. This proves (3) and, by (6), its weighted support-distance consequence.

## 5. Expansion on the logarithmic scale

For comparison with estimates that do not retain the exact Euler product, put \(t=\log L\). Then
\[
\log M_*(X)
=\frac{aL}{t}+\frac{a(a+1)L}{t^2}
 +\frac{a(a+1)(a+2)L}{t^3}+O(L/t^4).                                     \tag{13}
\]
To see this, use the standard prime number theorem with an arbitrary fixed log-power remainder and partial summation against \(\theta(z)=\sum_{p\le z}\log p\). The primes below \(\sqrt Y\) contribute \(O(\sqrt Y\,\ell)\) to \(E_P\) and \(O(\sqrt Y\log\ell)\) to the Euler logarithm, since \(h(u)\) is bounded on \(0<u\le a\) and \(-\log(e^u-1)\ll1+\log\ell\) there for \(u\ge s\log2\). On \([\sqrt Y,Y]\), the two weights against \(d\theta(z)\) are \(f(s\log z)\) and \(g(s\log z)/\log z\), where
\[
f(u)=(1-e^{-u})^{-1},\qquad g(u)=-\log(e^u-1).
\]
On this interval the weights are bounded and their derivatives are \(O(1/z)\), so replacement of \(d\theta(z)\) by \(dz\) costs \(O_B(Y/\ell^B)\) for any fixed \(B\), by partial summation. Omitting a prime exactly at \(Y\) affects \(E_P\) by at most \(2\ell\) and the Euler logarithm by zero.

Substitute \(z=Ye^{-w}\), \(0\le w\le\ell/2\). Since \(s\log z=a-aw/\ell\), use \(f(a)=2,\ f'(a)=-2\) for the first weight, and \(g(a)=0,\ g'(a)=-2,\ g''(a)=2\) together with \(1/\log z=1/(\ell-w)\) for the second. The terms integrate against \(Ye^{-w}\,dw\), and the first three moments of \(e^{-w}\,dw\) on \([0,\infty)\) are \(1,1,2\). Uniform Taylor remainder bounds on \([a/2,a]\) and the exponential tails give
\[
\begin{split}
E_P&=Y\big(2+2a/\ell+O(\ell^{-2})\big),\\
\sum_{p<Y}g(u_p)&=Y\big(2a/\ell^2+(4a+2a^2)/\ell^3+O(\ell^{-4})\big).
\end{split}
\]
Now (4) gives \(Y=(L/2)(1-a/\ell+O(\ell^{-2}))\) and
\(\ell=t-a-a/t+O(t^{-2})\). The Euler sum is \(L(a/\ell^2+2a/\ell^3+O(\ell^{-4}))\). Adding \(sL=aL/\ell\), replacing \(\ell\) by its expansion, and subtracting \(\log(2a\sqrt{\pi K})=O(\log L)\) gives (13). The error in (13) is much larger than the logarithm of the prefactor in (1); (1) and (13) describe different precisions.

## Relation to prior work

- Salem Eid, *Primorial Maximizers in Fixed-Radical Integer Families: Exact Reduction, Certified Adjacent Transitions, and a Saddle-Point Transition Framework* (July 2026), explicitly studies this extremal functional. The [indexed author abstract](https://globalresearchspace.com/space?star=W7167332209) states the fixed-cardinality primorial reduction, the identity with a friable count, computed adjacent transitions, and a conditional higher-order adjacent-transition framework. The elementary reduction uses \(p_i\le q_i\) for the first \(k\) primes and any ordered support \(q_1<\cdots<q_k\), by comparison of positive exponent tuples. Thus one maximizer can always be selected along the primorial chain, but this reduction alone does not describe nonprimorial near-maximizers.
- Eid, *Exponent Profiles at Adjacent Primorial Transitions: Exact Renewal Structure, an Unconditional Geometric Limit, and a Conditional 3/8 Law* (July 2026; [DOI](https://doi.org/10.5281/zenodo.21204428), [indexed author abstract](https://globalresearchspace.com/space?star=W7167427064)), studies the exponent of the newly entered prime at adjacent reference crossings. Its abstract states the unconditional limiting single-exponent geometric law and a conditional rate. The result above concerns the global maximum and a common-tilt count across all competitive supports; it does not settle the adjacent-crossing rate. For these two recent notes the indexed author abstracts were available, but the full source text was not confirmed, so this comparison makes no claim of priority or of exhaustive separation.
- A. Hildebrand and G. Tenenbaum, [*On integers free of large prime factors*](https://tenenb.perso.math.cnrs.fr/PPP/Psi%2B.pdf), Trans. Amer. Math. Soc. **296** (1986), 265–290, Theorem 1, is the classical saddle-point precedent for the count with consecutive prime support, after imposing the required first copy of each prime. The proof here uses a common, possibly kinked saddle and a fixed-band local limit uniform over nonconsecutive competitive supports.
