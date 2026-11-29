# Exact finite-quotient Gaussian discretization with a linear squared-width overhead

This note concerns the forward representation of a **specified common spherical noise law**, not inference from observations. In a finite quotient, subtraction of the periodic alias can be shared by all output residues. This gives an exact Gaussian discretization without asking for an unwrapped rounding rule. On an orthogonal lattice it is a classical bit-polynomial subroutine; even arbitrary kernels need a squared-width overhead of the same order in the broad-input regime. Neither direction gives a search or decision algorithm for Ring-LWE.

## 1. The finite-quotient interface

Let \(A\subseteq\Lambda\subset\mathbb R^d\) be supplied full lattices, \(N=[\Lambda:A]\), and \(V=\det\Lambda\). For \(u>0\) write
\[
 g_u(x)=u^{-d}e^{-\pi\|x\|^2/u^2},\qquad
 G^B_u(x)=\sum_{a\in B}g_u(x-a),\qquad
 \Theta_u=\sum_{\nu\in\Lambda^*}e^{-\pi u^2\|\nu\|^2}=V G_u^\Lambda(0).
\]
Here \(G_u^A\) is a density with respect to Lebesgue measure on a fundamental domain, not Haar probability density. For every \(c\in\Lambda/A\), the input family is \(c+g_s\bmod A\); the target is \(c+D_{\Lambda,t}\bmod A\), with mass proportional to \(e^{-\pi\|z\|^2/t^2}\) on \(\Lambda\) before wrapping. There is one common kernel, not one kernel per family member. Also require the kernel to map Haar on \(\mathbb R^d/A\) to uniform on \(\Lambda/A\).

Put \(D=t^2-s^2>0\). The formula
\[
 K(j\mid x)=\frac1N+\frac{V}{\Theta_t}
   \left(G_{\sqrt D}^{A}(x-j)-\frac1N G_{\sqrt D}^{\Lambda}(x)\right),
 \qquad j\in\Lambda/A                                             \tag{1}
\]
is such a kernel whenever its entries are nonnegative. One sufficient geometric condition is
\[
 \det(A)\,D^{-d/2} e^{-\pi\mu(A)^2/D}
 \ \ge\ \sum_{\nu\in\Lambda^*\setminus\{0\}}e^{-\pi D\|\nu\|^2},   \tag{2}
\]
where \(\mu(A)=\sup_x\operatorname{dist}(x,A)\).

**Proof.** The translates indexed by \(\Lambda/A\) tile the wrapped sum, giving \(\sum_jG_{\sqrt D}^A(x-j)=G_{\sqrt D}^\Lambda(x)\), so (1) sums to one at each \(x\). The nearest point gives the lower bound on each \(G_{\sqrt D}^A\), and Poisson summation gives \(VG_{\sqrt D}^\Lambda(x)-1\le\Theta_{\sqrt D}-1\), so (2) is sufficient because \(\Theta_t\ge1\). Against the input density \(G_s^A(x-c)\), Gaussian convolution on the supplied torus gives
\[
 \mathbb E\,G_{\sqrt D}^A(x-j)=G_t^A(c-j),\qquad
 \mathbb E\,G_{\sqrt D}^\Lambda(x)=G_t^\Lambda(c)=\Theta_t/V.
\]
For the second equation, periodize the first over \(\Lambda/A\), using \(c\in\Lambda/A\). Thus the output at \(j\) is exactly \(VG_t^A(c-j)/\Theta_t\), the wrapped discrete Gaussian. Under Haar both terms inside the parentheses in (1) have integral mean \(1/\det A\); the output is exactly uniform. The formula is translation covariant on the quotient. Independent applications give the exact independent conditional row law, and hence also any mixture over the originally specified centers. This proof does not need an output correction depending on the center.

For \(A=q\Lambda\) with **fixed** \(\Lambda\), condition (2) holds for all sufficiently large \(q\) at \(D=c_\Lambda q\) for any \(c_\Lambda>\mu(\Lambda)/\lambda_1(\Lambda^*)\). In fact the right side is \(O_\Lambda(e^{-\pi D\lambda_1(\Lambda^*)^2})\) for \(D\ge1\) (factor out the shortest exponent from the convergent sum at \(D=1\)); the left side has exponent \(-\pi q\mu(\Lambda)^2/c_\Lambda\) and a factor of order \(q^{d/2}\). This observation does not give a uniform bound or efficient evaluation over general bases in increasing dimension.

## 2. Orthogonal geometry: a uniform linear upper bound

On \(\mathbb R/q\mathbb Z\), \(\Lambda=\mathbb Z\), every integer \(q\ge2\), and every \(s>0\), (1) works if \(D\ge q/2\). To prove this, the minimum of \(G_{\sqrt D}^{q\mathbb Z}\) is at \(x=q/2\). Indeed, the Jacobi triple product for its Fourier expansion has positive factors, each of the form \(1+2a\cos(2\pi x/q)+a^2\), \(0<a<1\), and a positive factor independent of \(x\). Each factor is increasing in the cosine, so the minimum is at cosine \(-1\). Retaining the two nearest Gaussian terms at \(q/2\) gives
\[
 qG_{\sqrt D}^{q\mathbb Z}(x)\ge 2qD^{-1/2}e^{-\pi q^2/(4D)},\qquad
 G_{\sqrt D}^{\mathbb Z}(x)-1\le
       2e^{-\pi D}/(1-e^{-3\pi D}).
\]
The second inequality uses \(k^2\ge1+3(k-1)\) for \(k\ge1\). At \(D=q/2\) the exponential terms match and \(q/\sqrt{D}=\sqrt{2q}\ge2>1/(1-e^{-3\pi D})\). The ratio without the geometric denominator on the right has logarithmic derivative \(-1/(2D)+\pi(1+q^2/(4D^2))>0\) for \(D\ge q/2\); the denominator correction is decreasing. Hence every probability in (1) is nonnegative at all these widths. This establishes the bound for even and odd \(q\), without factoring \(q\).

For a rectangular \(\Lambda\) with supplied orthogonal axis steps \(h_i\), apply the scalar formula to each axis in units of \(h_i\); the squared overhead in those units is \(D/h_i^2\). The product works for a spherical target if \(D\ge(q/2)\max_i h_i^2\). More generally one can prescribe separate \(D_i\ge qh_i^2/2\) in the orthogonal axes for a supplied diagonal input. Pointwise nonnegativity of the single multivariate formula (1) is **not** deduced from separate scalar tests: the product is the simultaneous kernel in this claim.

### Finite precision without enumerating residues

In a unit scalar axis put \(Z(x)=G_{\sqrt D}^{\mathbb Z}(x)\) and \(v_j=G_{\sqrt D}^{q\mathbb Z}(x-j)\). Sample from the positive proposal of unnormalized masses \(B_j=v_j/\Theta_t+1/q\). This is a mixture of the known-center scalar discrete Gaussian on \(\mathbb Z\), reduced modulo \(q\), and an exact uniform residue. Its discrete Gaussian component has mass \(v_j/Z(x)\). Accept with probability \(K(j\mid x)/B_j\). Here \(0\le K(j\mid x)\le B_j\), \(\sum_j B_j=1+Z(x)/\Theta_t<3\) for \(D\ge q/2\ge1\), and the exact accept probability is its reciprocal. No test over all \(q\) residues is used.

A finite implementation approximates the exact formula. With squared widths and the represented input point given in binary, all accuracy here can be absolute. The terms \(Z(x),\Theta_t\) can be evaluated by Poisson sums with width squared at least 1. For \(v_j\), a period \(q\) real-space sum centered around the nearest periodic representative has tail after \(O(p+1)\) terms bounded by \(2^{-p}\) with a universal choice of multiplier when \(D\le q^2\). This follows from distances at least \(q(k-1/2)\); \(D^{-1/2}\le1\). For \(D>q^2\) the Fourier sum with factor \(1/q\) and width squared \(D/q^2>1\) gives the same uniform bound. The reciprocal \(\Theta_t^{-1}\) is bounded and \(B_j\ge1/q\), while \(K(j\mid x)\le B_j\): errors \(O(\delta/q)\) in masses suffice for \(O(\delta)\) error in the accept probability after clamping to \([0,1]\). Exponential/cosine and these finite sums need only polynomially many bits in \(p,\log q\) and in the input representation lengths. Large negative exponents can be truncated below the required tolerance, not represented by exponentially long denominators.

One can implement the scalar proposal without a Gaussian black box. Truncate the known-center integer Gaussian to \(|k-x|\le L\) with \(L\) a rounded-up rational multiple of \(\sqrt{D}\sqrt{p+1}\), then use uniform integral proposals in this interval with acceptance \(e^{-\pi(k-x)^2/D}\). For \(D\ge1\) the unnormalized Gaussian mass is bounded below by a positive constant times \(\sqrt D\) (e.g. keep the integers at distance at most \(2\sqrt D\)); the discarded normalized tail is \(O(e^{-cL^2/D})\) by integral comparison. The interval cardinality is \(O(\sqrt D\sqrt{p+1})\); its integers have polynomial bit length even for very large \(D\). Each proposal therefore has acceptance bounded below by \(c'/\sqrt{p+1}\). Uniform sampling in an interval of binary-encoded size uses rejection from a power of two with constant acceptance. The final outer acceptance is bounded below by \(1/3\) in the exact model. Truncate all loop counts at a polynomial in \(p+1\), with a sufficiently large multiplier, and use sufficiently many extra probability bits to union-bound the disagreement over these loops.

Stability in the input coordinate follows from
\[
 \sum_{j\bmod q}|\partial_x v_j|
   \le\sum_{k\in\mathbb Z}|g_{\sqrt D}'(x-k)|
   \le C/\sqrt D .
\]
For the second inequality use \(|g_{\sqrt D}'(u)|\le C'D^{-1}e^{-\pi u^2/(2D)}\) and bound the Gaussian sum by \(C''\sqrt D\) by interval/integral comparison; the same estimate bounds \(|Z'(x)|\). Thus the output TV changes by \(O(\operatorname{dist}(x,x')/\sqrt D)\) per scalar row. This is a conditional approximation for a discretized input promised at that precision, not a request to compute unavailable infinite digits. Taking \(p=P+O(\log(d\ell+1))\) with guard bits in \(q\) and input accuracy, and coupling each step, gives a classical algorithm with error at most \(2^{-P}\) on any \(\ell\)-row product, in time polynomial in \(P,d,\ell,\log q\) and the encoded precision/width/basis lengths. The exact statement concerns the mathematical kernel; the finite algorithm has that explicit approximation guarantee.

## 3. A lower bound against all quotient kernels

For \(q\ge8,\ s^2\ge4q,\ t^2\ge s^2\), any common Borel kernel between the entire scalar families in §1 must satisfy
\[
               t^2-s^2>\frac{\lfloor q/4\rfloor}{10\pi}
                            \ \ge\ \frac{q}{80\pi}.             \tag{3}
\]
For this converse no separate Haar-to-uniform hypothesis is needed, and there is no running-time assumption. In the limit \(q\to\infty,\ s^2/q\to\infty\) one additionally has
\[
       \liminf \frac{t^2-s^2}{q}\ \ge\ \frac{W(e^{-1})}{2\pi},
                                                                    \tag{4}
\]
where \(W(e^{-1})>0\) solves \(w e^w=e^{-1}\). The proof does not identify the optimal coefficient.

Average any candidate under simultaneous cyclic shifts and reflection of source and target. This preserves both families and yields an equivariant kernel with even \(p(x)=K(0\mid x)\), whose translates \(p(x-j)\) sum to 1 pointwise. It follows that \(p\,dx\) is a probability on the period \(q\), and that its mode at \(q\) vanishes. Write \(\hat p_k=\int_0^q p(x)e^{-2\pi i kx/q}\,dx\); always \(|\hat p_k|\le1\). Fourier summation of the target law on the finite group gives, at every \(k\bmod q\),
\[
 \sum_{a\in\mathbb Z}e^{-\pi s^2(k/q+a)^2}\hat p_{k+aq}
   =\Theta_t^{-1}\sum_{a\in\mathbb Z}e^{-\pi t^2(k/q+a)^2}.       \tag{5}
\]
Indeed the left side is the finite Fourier transform of the samples of the convolution \(p*G_s^{q\mathbb Z}\) at integral points, with the factor \(1/q\) in Fourier inversion canceled by the finite sum. Even if the kernel is only measurable, Gaussian smoothing makes the convolution series absolutely convergent. The target is the same convolution sampling formula with the heat factors of \(t\) and normalization \(\Theta_t\).

Let \(L=\lfloor q/4\rfloor\). Divide (5) by the term with \(a=0\). For \(|k|\le L\), all other exponents differ by \((k/q+a)^2-(k/q)^2\ge |a|/2\). Each of the two alias sums is bounded by \(2e^{-\pi s^2/2}/(1-e^{-\pi s^2/2})\); the normalization loss is at most \(3e^{-\pi t^2}\). Because \(t\ge s\) and \(s^2\ge1\),
\[
      |\hat p_k-e^{-\pi D(k/q)^2}|\le 10 e^{-\pi s^2/2}.         \tag{6}
\]
The comparison law \(\nu\) with the coefficients \(e^{-\pi D(k/q)^2}\) is the wrapped continuous Gaussian of width \(\sqrt D\), or a point mass at zero if \(D=0\). Its mode at \(q\) is \(e^{-\pi D}\).

To bound whether a nonnegative probability with the low modes in (6) can erase that mode, write \(\theta=2\pi x/q\), \(u=1-\cos\theta\). The Chebyshev polynomial \(T_q\) satisfies \(\cos(q\theta)=T_q(1-u)\). Let \(a_j=T_q^{(j)}(1)/j!\). The Taylor polynomial \(F\) of degree \(L-1\) in \(u\) satisfies
\[
 |T_q(1-u)-F(u)|\le a_L u^L,\qquad
 a_j\le (2q^2)^j/(2j)! .                                        \tag{7}
\]
To check the maximum derivative at 1, \(T_m'=m U_{m-1}\) and \(U_{m-1}\) is a nonnegative sum of \(T_{|k|}\) for \(k=-(m-1),-(m-3),\ldots,m-1\), by the geometric sum for the sines. Iterate, using \(|T_k(x)|\le1\) on \([-1,1]\). The coefficients at 1 follow from the Chebyshev differential equation:
\(T_q^{(j+1)}(1)=(q^2-j^2)T_q^{(j)}(1)/(2j+1)\).

The Fourier coefficient \(\ell^1\) norm of \(u\) is 2. Hence the sum of those norms of \(F\) and \(a_Lu^L\) is at most \(\sum_{j\le L}(2q)^{2j}/(2j)!\le e^{2q}\). All these frequencies are at most \(L\). For the wrapped Gaussian law, bound \(u(x)\le2\pi^2 x^2/q^2\) before wrapping a real draw, and use
\(\mathbb E x^{2L}=((2L)!/L!)(D/(4\pi))^L\). It follows that \(a_L\mathbb E_\nu u^L\le(\pi D)^L/L!\). Bounding the remainder on the two positive probabilities in (7) and using (6) for \(F\) and \(u^L\) yields
\[
                e^{-\pi D}\le
          2(\pi D)^L/L!+10e^{-\pi s^2/2+2q}.                    \tag{8}
\]
If \(\pi D\le L/10\) and \(q\ge8\), multiplying by \(e^{\pi D}\) makes the first term at most \(2(e^{1.1}/10)^L<1/5\), by \(L!\ge(L/e)^L\), and the second term less than \(1/10\) since \(s^2\ge4q\) and \(L\le q/4\). This contradicts (8).

For (4), replace \(L\) by \(\lfloor\gamma q\rfloor\) for any \(0<\gamma<1/2\). The alias gap is at least \((1-2\gamma)|a|\), giving the last term in (8) as \(O(e^{-\pi s^2(1-2\gamma)+2q})\). If \(\pi D\le wL\) for a fixed \(w<W(e^{-1})\), the first scaled term is \(\le2(we^{w+1})^L=o(1)\); the scaled last term tends to zero by \(s^2/q\to\infty\). Taking \(w\) and \(\gamma\) up to their stated limits proves (4).

These obstructions tensorize for a common kernel between the full Cartesian families on a rectangular lattice. Hold every center but one fixed, supply the other source coordinates independently from their fixed laws, run the candidate kernel and discard all but the chosen output coordinate. The resulting scalar kernel satisfies the hypotheses above in units of that axis. This is not a bound on a transformation which also changes the public design or need not work for the full location family, or on approximate simulation in absolute TV (which can be much easier at very broad widths).

## 4. Where this enters Ring-LWE, and where it does not

The continuous response torus in [Peikert–Regev–Stephens-Davidowitz](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), Definitions 2.14–2.15, is \(K_\mathbb R/R^\vee\), and its grid translates lie in \((1/q)R^\vee/R^\vee\). Formula (1) applies to that fixed finite-grid representation with \(\Lambda=(1/q)R^\vee\) and \(A=R^\vee\). The given coefficient, center label and public grid are unchanged. For a \(2\)-power cyclotomic field of degree \(n\), the codifferent is \(R/n\) up to a unit and the canonical power basis is orthogonal with squared length \(n\) (both conjugate embeddings counted). Thus \(\Lambda\) has squared step \(1/(q^2 n)\). With a declared spherical input width \(s_{\rm can}\), an exact wrapped discrete Gaussian is reached at
\[
                   t_{\rm can}^2=s_{\rm can}^2+\frac1{2qn}.
\]
For the full orthogonal location family, (3) gives the matching order \(1/(qn)\) when \(s_{\rm can}^2\ge 4/(qn)\). In particular the overhead ratio vanishes if \(qn s_{\rm can}^2\to\infty\). The transformation leaves an independent uniform response uniform; conclusions about mixtures or repetitions do not require knowing an individual center. No arithmetic of a hidden parameter is performed. General cyclotomic or arbitrary ideal bases are not asserted to satisfy the cube bound or the polynomial implementation.

[A Toolkit for Ring-LWE Cryptography](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf), §2.4.2, already formalizes equivariant discretization and employs rounded/subgaussian noise; it also notes Gaussian-like discretization by more sophisticated methods. [Peikert, An Efficient and Parallel Gaussian Sampler for Lattices](https://sites.cc.gatech.edu/fac/cpeikert/pubs/pargauss.pdf), Theorem 3.1 and §4.1, gives unwrapped randomized rounding with smoothing-controlled Gaussian approximation. Those are not equated with the exact finite-quotient law here. The finite correction in (1) is directly analogous to the starting Gaussian columns in the repository's [finite-center Gaussian comparison](https://github.com/mxym/math/blob/431328bbd103d26a4212b8cc8be1961e8ddf1ef3/research/euclidean-tensor-geometry/theoretical-cryptography/finite-center-gaussian-comparison.md), but the latter receives an unwrapped real input at a supplied finite list of centers, has additional normalization modes, and gives a sufficient gap without the present quotient sharp-order converse or bit algorithm. The repository's discrete-residue-to-continuous-circle comparison changes the representation in the **opposite** direction. Our unwrapped \(4/3\) results constrain an entirely different output law over the whole infinite lattice (and all centers); at finite \(q\) the observation and target here are both already wrapped.

The new statements are exact quotient positivity construction, proof of optimal *order* in the broad scalar/full orthogonal finite-grid regime, and classical realization for the supplied orthogonal representation. We do not claim an improvement over earlier **approximate** discretizations, pointwise small unwrapped rounding displacement, a change to correctness guarantees, or removal of PRSD's outer quantum step. This is a known-noise model representation interface, not a result on general Ring-LWE hardness, decision, search or any scheme. The companion checks only mathematical identities and generated small periodized sums.
