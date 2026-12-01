# The secondary angular-gap distribution for two split primes is not a measure

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

Let $\mathcal P_1=\{p:p\equiv1\pmod4\}$, and write the uniquely folded Gaussian prime argument of $p\in\mathcal P_1$ as $\theta_p\in(0,\pi/4)$. Thus $p=a_p^2+b_p^2$ with $a_p>b_p>0$ and $\theta_p=\arg(a_p+ib_p)$. Put $\alpha_p=4\theta_p$, $\beta_p=8\theta_p$, and use $\mathbb T=\mathbb R/(2\pi\mathbb Z)$ with Haar probability $\lambda$.

For distinct $p,q\in\mathcal P_1$, the four angular locations on the circle of squared radius $pq$, after identifying quarter-turns and multiplying angles by 4, are $\pm\alpha_p\pm\alpha_q$. Each sign is independent as a label. They are distinct by unique factorization in the Gaussian integers (the four choices of conjugate Gaussian prime factors are nonassociate and have the same norm). Let $\nu_{pq}$ give mass $1/12$ to each ordered difference of two different locations, with multiplicities in the difference values. Average these probability measures uniformly over $p<q,\ pq\le x$, writing the result as $\nu_x$.

**Theorem.** The measures $\nu_x$ converge weakly to $\lambda$. More precisely, for every $f\in H^1(\mathbb T)$ (using its continuous representative),
$$
 \lim_{x\to\infty}(\log\log x)(\nu_x-\lambda)(f)=\frac23\,T(f),
 \qquad
 T=\sum_{p\in\mathcal P_1}\frac{\sigma_p-\lambda}{p},
 \qquad
 \sigma_p=\frac12(\delta_{\beta_p}+\delta_{-\beta_p}).
 \tag{1}
$$
The sum is taken in increasing prime order and converges on $H^1$. The functional $T$ is a distribution of order exactly one: it is continuous in the $C^1$ norm on smooth tests, but is **not** represented by any finite signed Borel measure on $\mathbb T$. For a smooth bump $f_\epsilon\in[0,1]$ centered at $\beta_{p_0}$ of shrinking width $\epsilon$, with height one at the center, specifically a fixed shape rescaled by $\epsilon$,
$$
 \lim_{\epsilon\downarrow0}T(f_\epsilon)=\frac{1}{2p_0}.
 \tag{2}
$$
The order of limits in (1)–(2) is first $x\to\infty$ for a fixed bump, then shrinking the bump. No uniform claim for a bump whose width changes with $x$ is made.

## 1. Uniform angular-prime input

Use the classical effective Hecke prime-ideal estimate in the form quoted immediately above equation (4.7) in [Kurlberg–Lester, Poisson spacing statistics for lattice points on circles](https://people.kth.se/~kurlberg/eprints/circle-poisson.pdf): the sum of the angular ideal character $\Xi_{4k}$ weighted by $\log \mathrm N\mathfrak p$, over prime ideals of norm at most $y$, is $\mathbf 1_{k=0}y+O((1+|k|)y e^{-c\sqrt{\log y}})$ with an absolute $c>0$. For the weights $c_j(p)=\cos(j\beta_p)$, $p\in\mathcal P_1$, use $k=2j$. The two split ideals contribute $2c_j(p)\log p$. Inert ideals involve primes at most $\sqrt y$ and have total weighted magnitude $O(\sqrt y\log y)$; the ramified ideal contributes only $O(1)$. Partial summation and a smaller absolute $c$ yield, uniformly for $j\ne0$, $y\ge3$,
$$
 \sum_{p\in\mathcal P_1,\ p\le y}c_j(p)
  \ll (1+|j|)\,y e^{-c\sqrt{\log y}} .
 \tag{3}
$$
The same argument with $k=0$ gives $\pi_1(y)=\tfrac12\operatorname{Li}(y)+O(y e^{-c\sqrt{\log y}})$. The unweighted prime harmonic estimate $\sum_{p\in\mathcal P_1,\ p\le y}1/p=\tfrac12\log\log y+O(1)$ follows by another partial summation. In particular the series of split prime reciprocals diverges.

For $j\ne0$, (3) gives a convergent sum $D_j=\sum_{p\in\mathcal P_1}c_j(p)/p$, and a uniform bound
$$
 \left|\sum_{Y<p\le Z,\ p\in\mathcal P_1}\frac{c_j(p)}p\right|
 \ll (1+|j|)(1+\sqrt{\log Y})e^{-c'\sqrt{\log Y}}
 \quad(Z\ge Y\ge3)
 \tag{4}
$$
for an absolute $c'>0$, including $Z\to\infty$. The bound follows by integrating $e^{-c\sqrt{\log t}}/t$ and accounting for both endpoints. Let $L(j)=1+\log\log(|j|+3)$. By splitting at $Y=\exp(A\log^2(|j|+3))$ with $A$ fixed sufficiently large, the absolute harmonic bound below $Y$ and (4) above $Y$ show that every initial partial sum and $D_j$ are $O(L(j))$, uniformly in $j\ne0$.

## 2. Fourier limits at scale $\log\log x$

Use $\widehat \nu(j)=\int e^{-ijt}\,d\nu(t)$. Among the 12 ordered pairs of different sign choices, four flip the sign of $\alpha_p$ alone, four flip the sign of $\alpha_q$ alone, and four flip both. Therefore, for every $j$, 
$$
 \widehat{\nu}_{pq}(j)=\frac{c_j(p)+c_j(q)+c_j(p)c_j(q)}3 .
 \tag{5}
$$
Write $N(x)=\#\{p<q,\ pq\le x,\ p,q\in\mathcal P_1\}$. Uniformly over $p\le\sqrt x$, the large-endpoint count is
$$
 \pi_1(x/p)=\frac{x}{2p\log(x/p)}+O\!\left(\frac{x}{p(\log x)^2}\right).
$$
For all such $p$, $\sum_p\pi_1(p)\le\pi_1(\sqrt x)^2=O(x/(\log x)^2)$. Also
$$
 \sum_{p\le\sqrt x,\ p\in\mathcal P_1}
    \frac1p\left(\frac{\log x}{\log(x/p)}-1\right)
 \le \frac2{\log x}\sum_{p\le\sqrt x}\frac{\log p}{p}=O(1)
$$
by the ordinary prime upper bound and partial summation. Consequently $N(x)\sim x\log\log x/(4\log x)$.

For fixed $j\ne0$, the contribution of the first term $c_j(p)$ in (5) before division by $3N(x)$ is
$$
 U_j(x)=\sum_{p\le\sqrt x,\ p\in\mathcal P_1}
        c_j(p)\big(\pi_1(x/p)-\pi_1(p)\big).
$$
It satisfies
$$
 \frac{2\log x}{x}U_j(x)=
 \sum_{p\le\sqrt x,\ p\in\mathcal P_1}
   \frac{c_j(p)}p\,\frac{\log x}{\log(x/p)}
     +O\!\left(\frac{\log\log x}{\log x}\right)
 \longrightarrow D_j .
 \tag{6}
$$
For this convergence, beyond a fixed cutoff $P$ the supremum of the absolute unweighted partial sums tends to zero as $P\to\infty$ by (4), and the displayed weight increases from at least 1 to at most 2. Summation by parts gives uniform tail control; any fixed initial interval converges term by term. The bound $O(L(j))$ for initial partial sums and the same bounded variation also bound the right side of (6) uniformly by $O(L(j))$.

For each of the $c_j(q)$ and $c_j(p)c_j(q)$ contributions, use (3) for $\sum_{p<q\le x/p}c_j(q)$. The upper endpoints $x/p\ge\sqrt x$ give $O((1+|j|)x\log\log x\, e^{-c_1\sqrt{\log x}})$ after summing $1/p$; for the lower endpoints, split $p\le x^{1/4}$ where the trivial sum of $p$ is $O(\sqrt x)$, and above that use (3) and $\sum_{p\le\sqrt x}p=O(x)$. Hence each contribution is $O((1+|j|)x e^{-c_2\sqrt{\log x}})$ for an absolute $c_2>0$. The unweighted trivial bound $N(x)$ also holds. After multiplication by $\log\log x/N(x)$, the resulting uniform bound is
$$
 O\!\left(\min\{\log\log x,\ (1+|j|)(\log x)e^{-c_2\sqrt{\log x}}\}\right)
 =O(L(j)).
 \tag{7}
$$
Indeed below $\log x=A\log^2(|j|+3)$ the first bound suffices, and above it the second is bounded on increasing $A$. In particular these terms tend to zero for every fixed $j$.

By (5)–(7), $(\log\log x)\widehat{\nu}_x(j)\to 2D_j/3$ for each nonzero $j$, with uniform bound $O(L(j))$. At zero, the centered coefficient vanishes. Similarly the partial sums defining $T$ have coefficient bounds $O(L(j))$. For $f\in H^1$, Cauchy–Schwarz shows $\sum_j L(j)|\widehat f(j)|<\infty$ since $\sum_j L(j)^2/(1+j^2)<\infty$. Hence dominated convergence proves (1) for each such $f$, and bounds the distribution by the $H^1$ norm and thus by the $C^1$ norm on smooth tests. The weak convergence of the original probability measures follows, for example, by testing trigonometric polynomials and then uniformly approximating continuous functions.

## 3. Recovery of the mass of a shrinking test and impossibility of a signed measure

Fix $p_0\in\mathcal P_1$. In a local arc around $\beta_{p_0}$, define $f_\epsilon(t)=\phi((t-\beta_{p_0})/\epsilon)$ with a fixed smooth compactly supported $\phi$ on $(-1,1)$, $0\le\phi\le1$, $\phi(0)=1$. The two angles $\pm\beta_{p_0}$ differ modulo $2\pi$: equality would require $\theta_{p_0}=\pi/8$, whose tangent is irrational, since endpoint angles are excluded. Thus $\sigma_{p_0}(f_\epsilon)=1/2$ for all sufficiently small $\epsilon$. Scale differentiation or substitute into the Fourier integral to obtain
$$
 \big|\widehat f_\epsilon(j)\big|\ll_B
 \epsilon(1+|j|\epsilon)^{-B},\qquad
 \sum_j(1+|j|)|\widehat f_\epsilon(j)|\ll\epsilon^{-1}.
$$
Choose $Y=\exp(A\log^2(1/\epsilon))$ with a fixed sufficiently large $A$. Applying (4) to the nonzero modes bounds the tail $p>Y$ in $T(f_\epsilon)$ by
$O(\epsilon^{-1}(1+\sqrt{\log Y})e^{-c'\sqrt{\log Y}})=o(1)$. In the sum $p\le Y$, the collective subtracted Haar part is $O(\epsilon\log\log Y)=o(1)$.

If $\sigma_p(f_\epsilon)>0$, then the physical angle $\theta_p$ is within $\epsilon/8$ of either $\theta_{p_0}$ or $\pi/4-\theta_{p_0}$ (for sufficiently small $\epsilon$, taking the representatives in $(0,\pi/4)$). Both central directions are rational slopes, represented by the integer vectors $(a_0,b_0)$ and $(a_0+b_0,a_0-b_0)$. The first exact direction can occur only at $p=p_0$, since the Gaussian coordinate vector is primitive. The second exact direction is impossible for an odd rational prime norm: its displayed vector is primitive (the coordinates are odd and their odd gcd divides both $a_0,b_0$), and its squared length is $2p_0$. Away from an exact direction, the determinant of the displayed integer vector and $(a_p,b_p)$ is a nonzero integer. The sine formula for the determinant yields $\sqrt p\,\epsilon\gg_{p_0}1$. Thus only $p\gg_{p_0}\epsilon^{-2}$ other than $p_0$ can contribute.

For $Z<p\le2Z$, there are $O(\epsilon Z+\sqrt Z+1)$ integer lattice vectors in the union of these two sectors of radius $\sqrt{2Z}$, by area plus the unit-width neighborhood of their boundaries. This can be proved by attaching disjoint unit squares to the lattice points; the sector has area $O(\epsilon Z)$ and a bounded number of arcs and lines of total length $O(\sqrt Z)$. Each eligible prime contributes a distinct vector and has weight at most $1/Z$. Summing the bound over dyadic intervals from $Z\asymp_{p_0}\epsilon^{-2}$ through $Y$ gives $O_{p_0}(\epsilon\log Y+\epsilon)=o(1)$. The remaining $p_0$ term is $1/(2p_0)$, proving (2).

The same exact-direction argument shows that the centers $\beta_{p_0}$ are distinct as $p_0$ varies. If $T$ were a finite signed Borel measure, bounded pointwise convergence $f_\epsilon\to\mathbf1_{\{\beta_{p_0}\}}$ and (2) would force a positive atom $1/(2p_0)$ at each such center. Their total diverges. Thus $T$ is not of order zero, because a distribution bounded by the sup norm on a compact space extends to a finite signed measure. Combined with the $C^1$ bound this gives order exactly one.

## 4. Primary-source comparison and scope

- [Kurlberg–Lester, Invent. Math. 240 (2025), 537–585](https://doi.org/10.1007/s00222-025-01324-1), closely related §§3–4, treats spacing statistics and the Fourier means for squarefree numbers with fixed or growing numbers of split prime factors. Equation (4.1), Proposition 4.1, and Lemma 4.2 have the relevant angle sums; Proposition 4.1's displayed mean error is already on the $1/\log\log x$ scale for fixed modes, and the finer generating function method can be specialized to fixed factor count. Thus neither the sign-sum model nor the possibility of extracting fixed-mode secondary terms is claimed as new. The increment here is the centered $H^1$ limit with its explicit positive shrinking-test masses and the resulting obstruction to a finite signed measure.
- [Kurlberg–Wigman, Math. Ann. 367 (2017), 1057–1098](https://arxiv.org/abs/1501.01995), especially §4.1, gives the underlying multiplicative circle measures and Hecke angle input. [Rudnick–Waxman, Angles of Gaussian primes](https://arxiv.org/abs/1705.07498), especially §§1–2, treats fine-scale spacing of the *prime* angles and elementary angular repulsion; the elementary determinant bound above is in the same spirit.
- [Dummit–Granville–Kisilevsky, Mathematika 62 (2016), 502–507](https://arxiv.org/abs/1411.4594) already identifies logarithmic reciprocal-prime secondary biases in semiprime residue-class proportions. The hyperbola and partial-summation mechanism used here is an angular application of that kind of secondary bias, not a novel prime-counting method.
- Targeted search did not locate the nonmeasure conclusion or this shrinking-test statement for the two-split-prime spacing average. No absolute priority claim, no assertion on any individual circle's large-radius limit, no deduction about recovery of primes, and no claim about arbitrary semiprime families.
