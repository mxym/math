# A relative distribution law at growing levels for powerful numbers between squares

**Research note.** This note proves a relative, rather than absolute, estimate for rare powerful-number counts between successive squares. It applies on local ranges of starting indices and at thresholds growing with the range. It does not give a bound on the largest number in any one square gap. The proof has been checked internally, but is not formalized or externally peer-reviewed.

An integer is called powerful if the exponent of every prime dividing it is at least two. Let \(h(n)\) count such integers strictly between \(n^2\) and \((n+1)^2\). For a squarefree integer \(b\ge2\) write \(p_b=b^{-3/2}\), and let
\[
S=\sum_{\substack{b\ge2\\b\ {\rm squarefree}}}\xi_b,\qquad
\mathbb P(\xi_b=1)=p_b
\]
with independent Bernoulli variables. Since \(\sum_b p_b<\infty\), this is finite almost surely. It is the classical limiting random variable of Shiu and of Xiong–Zaharescu. All logs are natural except \(\log_2\).

**Theorem.** Let \(K=K(X)\) be positive integers tending to infinity with
\[
2^K K^2\log(2K)=o(\log X).
\tag{1}
\]
For every interval \(I\) of consecutive integer starting indices contained in \([X,2X]\) with length \(|I|\ge X^{1/3}\), both of the following comparisons hold, uniformly for \(0\le k\le K\) and for all such \(I\):
\[
\frac{\#\{n\in I:h(n)=k\}}{|I|}
    =(1+o(1))\mathbb P(S=k),\qquad
\frac{\#\{n\in I:h(n)\ge k\}}{|I|}
    =(1+o(1))\mathbb P(S\ge k).
\tag{2}
\]
In particular one may take
\[
K=\left\lfloor \log_2(\log X)-4\log_2(\log\log X)\right\rfloor
   \sim\log_2(\log X).
\]
Moreover, fix any \(0<\eta<1\). With at most \(O(Xe^{-(5/2)K\log(2K)})\) exceptions among the integer starting indices \(a\in[X,2X]\), (2) holds uniformly for all intervals \(I=\{a,\ldots,a+L-1\}\) with \(X^\eta\le L\le X\), simultaneously at all levels \(k\le K\). This almost-every-start part does not use a square-full counting asymptotic.

The tail of the limiting law satisfies
\[
\log\mathbb P(S\ge k)
 =-\frac32 k\log k+
   \frac32\left(1+\log\frac{8\sqrt3}{3\pi}\right)k+
   O(\sqrt{k})\qquad(k\to\infty).
\tag{3}
\]
The same expansion holds for \(\log\mathbb P(S=k)\) and, in the range of (2) with \(k\to\infty\), for the logarithms of the two empirical frequencies. The half-open square-gap convention adds the left square to each count and is obtained by translating the level by one.

## 1. Existing results and the change of scale

[Shiu (1980)](https://doi.org/10.1112/S0025579300010056) treats the original fixed-count problem for successive squares. [Xiong–Zaharescu (2011)](https://doi.org/10.1016/j.indag.2011.08.003) give the product generating function and an explicit global error. For example, [Narumi–Tachiya, equations (3)–(4)](https://arxiv.org/html/2512.07438v2#S1) reproduce their absolute error \(O(X/(\log\log X)^{1/4})\) in the square-full case for each fixed level, and treat fixed levels in adjacent gaps. That absolute error, even if uniform in the level, would not directly give the relative estimate at the probabilities in (3) when \(k\) has order \(\log\log X\). The nearby [Narumi–Tachiya large-value paper](https://arxiv.org/html/2611.20656v1) and the [unequal-box lower-bound construction](https://github.com/mxym/math/blob/20aafde94fc33a035b01dc0cf3e972476b4cf444/research/euclidean-tensor-geometry/theoretical-cryptography/erdos942-unequal-boxes-powerful-window-frequency.md) give lower counts at much larger levels, without a relative asymptotic. These scopes are different; no maximum-order or priority claim is made here. The [variance of total square-full counts in short intervals](https://arxiv.org/abs/2311.13463) is also a different statistic from the frequency of individual gap levels. [Trifonov (2026), Theorem 1](https://arxiv.org/html/2609.17715v1#S1) gives a short-interval asymptotic for the total square-full count; this note does not optimize the every-interval length using that result.

The argument below estimates only rectangles corresponding to *at most \(K+1\) selected kernels*. It does not take a discrepancy estimate on every coordinate up to the kernel cutoff at once.

## 2. Indicators and the discarded kernel mass

Every powerful integer has a unique expression \(a^2b^3\) with \(a\ge1\) and \(b\) squarefree, by assigning the odd prime exponents to \(b^3\). The case \(b=1\) consists exactly of squares and contributes nothing. For \(b\ge2\) there is at most one \(a\) with \(np_b<a<(n+1)p_b\), because \(p_b<1\). No endpoint is an integer. Thus
\[
Y_b(n)=\mathbf 1_{\{\{np_b\}>1-p_b\}},\qquad h(n)=\sum_bY_b(n).
\tag{4}
\]
Equivalently \(Y_b(n)=\lfloor(n+1)p_b\rfloor-\lfloor np_b\rfloor\).
Write \(h_B(n)=\sum_{b\le B}Y_b(n)\).

We use the classical two-term square-full counting estimate of [Bateman–Grosswald, §5](https://doi.org/10.1215/ijm/1255380836), with its exponentially decaying factor in the error; see also [Suryanarayana–Sita Rama Chandra Rao, equations (1.4)–(1.5)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/116/7190-11512_2006_Article_BF02388516.pdf#page=2). We only need the weaker version
\[
Q(t):=\#\{m\le t:m\ {\rm powerful}\}
  =C_0 t^{1/2}+C_1t^{1/3}
    +O(t^{1/6}e^{-c\sqrt{\log t}}),
\tag{5}
\]
where \(C_0=\zeta(3/2)/\zeta(3)=1+\sum_b p_b\), \(C_1=\zeta(2/3)/\zeta(2)\), and \(c>0\).

Put \(I=\{a,\ldots,a+L-1\}\subseteq[X,2X]\). The exact sum of \(h(n)\) on this range is
\[
Q((a+L)^2)-Q(a^2)-L.
\]
Indeed the difference of the two \(Q\)'s includes the \(L\) squares from \((a+1)^2\) through \((a+L)^2\), which are all absent from the open gaps. Equation (5) makes the sum equal to
\[
L\sum_b p_b+O(LX^{-1/3}+X^{1/3}e^{-c'\sqrt{\log X}}).
\]
The \(LX^{-1/3}\) term bounds the difference of the secondary terms by the mean value theorem. On the other hand, each \(b\le B\) contributes exactly \(\lfloor(a+L)p_b\rfloor-\lfloor ap_b\rfloor=Lp_b+O(1)\) to the sum of \(h_B\). The fraction \(E_B\) of points in \(I\) on which \(h\ne h_B\) is therefore at most
\[
\frac{1}{L}\sum_{n\in I}(h(n)-h_B(n))
 \ll B^{-1/2}+\frac{B}{L}+X^{-1/3}+e^{-c'\sqrt{\log X}}
\qquad(L\ge X^{1/3}).
\tag{6}
\]
The Bernoulli model has a corresponding discarded probability at most \(\sum_{b>B}p_b\ll B^{-1/2}\).

An elementary alternative for larger \(L\) is to split the counting of discarded pairs at \(D=X^{2/5}\), for \(B<D\). Summing over \(B<b\le D\) gives \(O(LB^{-1/2}+D)\). For \(b>D\), sum instead over \(a'\le (2X+1)/D^{3/2}\) in the representation \(a'^2b^3\). The interval of eligible \(b\)'s at a fixed \(a'\) has length \(O(LX^{-1/3}(a')^{-2/3})\) by differentiating \((x/a')^{2/3}\) for \(x\ge X\), with one further point allowed by rounding. This yields \(O(LD^{-1/2}+XD^{-3/2})\). Thus one may replace (6) by \(O(B^{-1/2}+X^{2/5}/L)\), without (5), and obtain (2) for \(L\ge X^{2/5+\eta}\) for any fixed \(\eta>0\).

For the almost-every-start assertion, the global upper bound
\[
\sum_{1\le n\le 3X} (h(n)-h_B(n))\ll X B^{-1/2}
\tag{6a}
\]
needs no asymptotic: for each \(b>B\) there are at most \((3X+1)p_b\) positive \(a'\) with \(a'b^{3/2}<3X+1\). Put \(\lambda_0=B^{-1/4}\). Call a starting index bad if some length \(L\le X\) has local average of \(h-h_B\) greater than \(\lambda_0\). Select the least bad starting index not yet covered, take one witnessing interval starting there, and repeat. The selected intervals are disjoint: the next start is later than every selected start and outside all selected intervals. They cover all bad starts and all lie in \([X,3X]\). Their total length is at most \(\lambda_0^{-1}\sum_{n\le3X}(h(n)-h_B(n))\); hence there are \(O(XB^{-1/4})\) bad starts. On every interval starting at a remaining index, \(E_B\le B^{-1/4}\), simultaneously for all lengths up to \(X\).

## 3. Uniform low-order rectangles

Let \(b_1,\ldots,b_m\le B\) be distinct squarefree integers above one. For a nonzero \(v\in\mathbb Z^m\), \(\|v\|_\infty\le T\), take \(u\) a nearest integer to \(\theta=\sum_i v_ip_{b_i}\), and put \(D=\prod b_i^2\). Then
\[
D(\theta-u)=D\left(\sum_i v_i\sqrt{b_i}/b_i^2-u\right)
\]
is a nonzero algebraic integer in \(\mathbb Q(\sqrt{b_1},\ldots,\sqrt{b_m})\). Nonvanishing follows by adjoining all prime radicals occurring in the \(b_i\): \(1,\sqrt{b_1},\ldots,\sqrt{b_m}\) are distinct basis monomials in that multiquadratic field. The smaller field in which the norm is taken has degree \(d\le2^m\). Each conjugate of \(\theta-u\) has absolute value at most \(2mT+1\), using \(|u|\le mT+1\) and \(p_{b_i}<1\). The norm has absolute value at least 1, so
\[
\|\theta\|\ge D^{-d}(2mT+1)^{1-d}.
\]
Summing a geometric progression, uniformly in the starting index \(a\), gives
\[
\left|\frac1L\sum_{n\in I}e^{2\pi i n\theta}\right|
\ll L^{-1}\bigl(B^{2m}(2mT+1)\bigr)^{2^m}
\tag{7}
\]
for every one of these nonzero frequency vectors.

Here are details to track the approximation constants as \(m\) varies. The nonnegative Fejér kernel of degree \(T\) on \(\mathbb R/\mathbb Z\) has integral 1 and mass \(O(T^{-1/2})\) outside \([-T^{-1/2},T^{-1/2}]\): this follows by integrating its pointwise bound \(O((T\|t\|^2)^{-1})\). Let \(\delta=T^{-1/2}\). For an arc \(J\), convolve its \(\delta\)-enlargement with the Fejér kernel and divide by \(1-\epsilon\), where \(\epsilon=O(\delta)<1/2\) bounds the mass outside that radius. The resulting polynomial \(U_J\) satisfies \(0\le\mathbf1_J\le U_J\le2\), and
\(\int U_J=|J|+O(\delta)\). The polynomial \(V_J=1-U_{J^c}\) is a lower bound, with \(\int(U_J-V_J)=O(\delta)\). Pointwise, writing \(U_i=U_{J_i}\), \(V_i=V_{J_i}\),
\[
\prod_i U_i-\sum_j (U_j-V_j)\prod_{i\ne j}U_i
  \le \prod_i\mathbf1_{J_i}\le \prod_i U_i .
\tag{8}
\]
The left inequality follows by telescoping the product difference and bounding every other indicator by its nonnegative upper polynomial. Integrals of both bounding polynomials differ from the product of the arc lengths by \(O(C^m\delta)\) for an absolute \(C\), by separation of the coordinates. Their total absolute Fourier coefficients are at most \((C(2T+1))^{O(m)}\): the one-variable coefficients are bounded by a constant, each frequency is at most \(T\), and there are only \(m+1\) terms. Apply (7) to the nonconstant frequencies in (8).

Specifically take
\[
B=\left\lfloor e^{10K\log(2K)}\right\rfloor,\qquad
T=\left\lfloor e^{100K^2\log(2K)}\right\rfloor.
\]
For \(1\le m\le K+1\), the loss in the exponential-sum bound, including all Fourier coefficients, has logarithm
\[
O\bigl(2^K K^2\log(2K)+K^3\log(2K)\bigr)=o(\log X)
\]
by (1). Thus, whenever \(L\ge X^\tau\) for a fixed \(\tau>0\), the joint expectation of the \(m\) indicators in (4) equals their product \(p_{b_1}\cdots p_{b_m}\) with uniform error
\[
O\!\left(C^m T^{-1/2}+X^{-\tau+o(1)}\right).
\tag{9}
\]
In particular this does not require a discrepancy estimate in dimension comparable to \(B\).

## 4. From truncated factorial moments to relative probabilities

Write \(\mu_m=\mathbb E\binom S m\), with \(\mu_0=1\). It is the \(m\)-th elementary symmetric function of the \(p_b\)'s. If \(\lambda=\sum_b p_b\), then \(\mu_m\le\lambda^m/m!\), and deleting all \(b>B\) changes \(\mu_m\) by at most \(\mu_{m-1}\sum_{b>B}p_b\ll B^{-1/2}\) for \(m\ge1\).

Average over the uniform choice of \(n\) in \(I\). Sum (9) over the at most \(B^m\) subsets of size \(m\), since \(\binom{h_B(n)}m\) counts the subsets of successful indicators. Uniformly for \(m\le K+1\), we obtain
\[
\mathbb E_I\binom{h_B(n)}m
  =\mu_m+O(E),\qquad
E=e^{-5K\log(2K)}+X^{-\tau+o(1)},
\tag{10}
\]
with \(\tau=1/3\) in the all-interval assertion or \(\tau=\eta\) in the almost-every-start assertion. Indeed \(B^{K+1}C^{K+1}T^{-1/2}\) decays faster than the first term of \(E\), and \(B^{K+1}=X^{o(1)}\). Floors do not change these estimates. By (6), \(E_B\ll E+e^{-c'\sqrt{\log X}}\) in the first regime; in the second, (6a) gives \(E_B\le B^{-1/4}\) away from the stated exceptional set. The estimate (10) is for the *truncated* moments, not a claim that rare large kernels may be neglected in the full unbounded moments.

The first \(k\) squarefree integers above one are \(O(k)\) in size, by elementary squarefree counting. Consequently, uniformly for \(1\le k\le K+1\) as \(K\to\infty\),
\[
\mu_k\ \ge\ \prod_{j=1}^k p_{b_j}
 \ \ge\ \exp\bigl(-\tfrac32 k\log(2k)-O(k)\bigr).
\tag{11}
\]
Here \(b_j\) denotes these squarefree integers in increasing order. Equations (1), (10) and (11) ensure \((K+2)(E+E_B)=o(\mu_k)\) uniformly for \(k\le K\).

For an integer \(w\ge0\) and \(k\ge1\), both indicators \(\mathbf1_{\{w=k\}}\) and \(\mathbf1_{\{w\ge k\}}\) lie between
\[
\binom wk-(k+1)\binom w{k+1}
 \quad\hbox{and}\quad \binom wk .
\tag{12}
\]
Below \(k\) the bounds vanish, at \(k\) each is 1, and above \(k\) the lower bound is \((1-(w-k))\binom wk\le0\). We show in §5 that
\[
\frac{(k+1)\mu_{k+1}}{\mu_k}=O(k^{-1/2}).
\tag{13}
\]
Use (12) on \(S\) and on \(h_B(n)\), then replace \(h_B\) by \(h\) in indicators at a frequency cost at most \(E_B\). This proves (2) along every sequence \(k\to\infty\) in the range \(k\le K\), with relative errors \(O(k^{-1/2})+o(1)\).

For completeness, the fixed levels, including \(k=0\), also hold uniformly over \(I\). For any sequence of admissible intervals, (10) gives convergence of every fixed factorial moment of \(h_B\) to \(\mu_m\). The first moment gives tightness. The next moment gives uniform integrability of each lower moment: for \(w\ge R>m\),
\[
\binom wm\le\frac{m+1}{R-m}\binom w{m+1}.
\]
Thus any subsequential weak limit on the nonnegative integers has all factorial moments \(\mu_m\). These moments determine the law, because the expansion of its probability generating function at \(1\) converges absolutely for \(0<z<1\), by \(\sum_m \mu_m |z-1|^m\le e^\lambda\). This determines the mass probabilities uniquely. The limit is \(S\); by the respective bounds for \(E_B\) the indicator laws of the full and truncated counts have total variation distance \(o(1)\). Every mass \(\mathbb P(S=k)\) is positive, since any fixed finite successful subset can occur with all other independent indicators zero, and \(\prod_b(1-p_b)>0\). This yields the required relative convergence at each fixed level. Combining bounded and unbounded \(k\) by subsequences proves its uniform form.

## 5. The limiting tail and the moment ratio

Put \(\rho=3/2\), \(d_0=6/\pi^2\), and
\[
C_\rho=d_0\frac{\pi}{\sin(\pi/\rho)}=\frac{4\sqrt3}{\pi}.
\]
The number of squarefree \(b\ge2\) up to \(y\) is \(d_0y+O(\sqrt y)\) for \(y\ge1\), by expanding the squarefree indicator \(\sum_{d^2\mid b}\mu(d)\) and summing the floors. The same bound is valid for \(0<y<1\) on setting the count to zero. For \(r>0\) define
\[
f(r)=\sum_b\log(1+rp_b),\qquad
q_b=\frac{rp_b}{1+rp_b},\quad
m(r)=\sum_bq_b,\quad V(r)=\sum_b q_b(1-q_b).
\]
With \(R=r^{1/\rho}\), partial summation gives, as \(R\to\infty\),
\[
f(r)=C_\rho R+O(\sqrt R),\quad
m(r)=\frac{C_\rho}{\rho}R+O(\sqrt R),\quad
V(r)=\frac{C_\rho}{\rho^2}R+O(\sqrt R).
\tag{14}
\]
To see all the errors, integrate the counting error against the derivative of each kernel in the variable \(y/R\), namely \(\log(1+t^{-\rho})\), \(q(t)=(1+t^\rho)^{-1}\), and \(q(t)(1-q(t))\). The integrals of \(t^{1/2}\) times the respective absolute derivatives converge at zero and infinity. Integration by parts has vanishing boundary terms with the count or its linear main term. The main integrals are \(\int_0^\infty q(t)\,dt=\pi/(\rho\sin(\pi/\rho))\), the integral of the first kernel is \(\rho\int q\), and the integral of the third is \(\rho^{-1}\int q\), using \(q(1-q)=-tq'(t)/\rho\).

Choose \(r=r_k\) so \(m(r)=k\); this exists uniquely since \(m\) is continuous, strictly increasing from zero, and unbounded by (14). Then \(R=\rho k/C_\rho+O(\sqrt k)\) and \(V(r)\sim k/\rho\). If \(S_r\) is a sum of independent Bernoulli variables with probabilities \(q_b\), expansion of \(\prod_b(1+rp_b z)\) gives the exact coefficient identity
\[
\mu_k=e^{f(r)}r^{-k}\mathbb P(S_r=k).
\tag{15}
\]
For clarity, the local estimate used here is elementary. The modulus of the characteristic function of \(S_r-k\) is at most \(\exp(-2V(r)\sin^2(t/2))\) on \([-\pi,\pi]\), by taking absolute values in each Bernoulli factor. For sufficiently small \(t\), the logarithm of the centered characteristic function is \(-V(r)t^2/2+O(k|t|^3)\). This follows from the Taylor expansion of \(\log(1+q(e^{it}-1))\), whose cubic error is \(O(q|t|^3)\) uniformly for \(q\in[0,1]\), and \(\sum q_b=k\). Fourier inversion, scaling \(t\) by \(V(r)^{-1/2}\), and the modulus bound as an integrable Gaussian dominator give \(\mathbb P(S_r=k)\sim(2\pi V(r))^{-1/2}\). All infinite products converge for each fixed \(r\) since \(\sum_bq_b<\infty\).

Take logs in (15) and use (14). The shift from \(R=\rho k/C_\rho\) by \(O(\sqrt k)\) costs at most \(O(\sqrt k)\), and the local mass contributes \(O(\log k)\). Thus
\[
\log\mu_k=-\rho k\log k+\rho(1+\log(C_\rho/\rho))\,k+O(\sqrt k).
\tag{16}
\]
To prove (13), the consecutive ratios \(\mu_{j+1}/\mu_j\) are nonincreasing, by Newton's inequalities on finite products and passage to the limit. For \(j_0=\lfloor k/2\rfloor\),
\[
\frac{\mu_{k+1}}{\mu_k}\le
 \left(\frac{\mu_k}{\mu_{j_0}}\right)^{1/(k-j_0)}
 =O(k^{-\rho}),
\]
by (16). This proves (13). Finally (12)–(13) make both limiting probabilities equal to \(\mu_k(1+O(k^{-1/2}))\) at large \(k\), which gives (3) and its stated variants.

**Verification scope.** The two structural inequalities were also checked by exact finite arithmetic on 27,300 core/window endpoint instances and 90,601 factorial-sandwich instances. These checks do not replace the uniform estimates or the limiting argument.
