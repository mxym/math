# A smaller evaluation grid for a given Gaussian log-width acceptance curve

[PRSD, Lemma 6.6, §6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) controls a bounded response probability as a function of its one-place log-width change, using a Lipschitz estimate from the Gaussian output comparison. For a **fixed and fully given forward experiment**, the whole curve can instead be represented uniformly from many fewer evaluations than a Lipschitz mesh would require. This uses analyticity of the Gaussian **density**, not of the supplied response rule. It works also when the available evaluation points must belong to a fixed fine mesh.

This note studies a mathematical curve of acceptance probabilities of an already specified score on given Gaussian laws. It does not evaluate unknown center queries, suggest a procedure to infer any label or key, or replace the original decision oracle. Its lower bound is for polynomial representations of that forward curve, not for arbitrary algorithms or Ring-LWE.

## 1. Model, exact sensitivity, and analytic continuation

Let \(V\) collect any supplied baseline random variables. Independently let \(Z\sim N(0,I_k)\). Given a measurable \(\Psi\) and a stipulated measurable score \(F\in[0,1]\), define
\[
             p(t)=\mathbb E F\big(\Psi(V,e^t Z)\big),\qquad t\in\mathbb R.
                                                                    \tag{1}
\]
All dependence on \(t\) in the law must enter through the displayed scaling. The map \(\Psi\) can add other independent noise, apply a known linear map depending on \(V\), shift through prescribed means, wrap on a torus, quantize on a fixed grid, or discard any coordinates. Thus it includes a Gaussian width-square path \(C_0+e^{2t}BB^{\mathsf T}\) with known positive floor, keeping fixed other quantities. Conditioning on all fixed background data, changing one place of real dimension \(d\in\{1,2\}\) across \(\ell\) rows gives \(k=d\ell\); the coefficient \(B\) may vanish. Any latent background included in \(V\) keeps its own declared sharing law. No smoothness assumption on the response \(F\) or on quantization boundaries is needed.

Let \(f(x)=\mathbb E_V F(\Psi(V,x))\). Then \(p(t)=\int f(x)g_t(x)\,dx\) for \(g_t(x)=(2\pi)^{-k/2}e^{-kt}\exp(-e^{-2t}\|x\|^2/2)\). Differentiation on any bounded real interval is allowed by the Gaussian envelope. If \(U\sim\chi_k^2\) has density \(p_k\), the score \(U-k\) is centered, so
\[
 |p'(t)|\le\tfrac12\mathbb E|U-k|=2k\,p_k(k)\le\sqrt{k/2}.           \tag{2}
\]
For the middle identity integrate \((x-k)p_k(x)=-2(xp_k(x))'\) over \(x\ge k\); the last bound is Cauchy–Schwarz. The first bound is sharp at any given \(t\) by taking \(f(x)\) to be the indicator of \(e^{-2t}\|x\|^2>k\). It improves the dimension dependence of a coordinatewise union bound, without assuming the score is radial.

For \(|\operatorname{Im}z|<\pi/4\), extend \(g_z\) by its displayed exponential formula, with no determinant branch issue:
\[
       \|g_{u+iv}\|_{L^1(\mathbb R^k)}=(\cos(2v))^{-k/2}.             \tag{3}
\]
This follows by taking absolute values and doing the real Gaussian integral. On any compact substrip one has an integrable envelope for \(g_z\) and its derivatives, so \(p(z)\) is analytic. For \(|v|\le1/8\) a universal bound \(-\log\cos(2v)\le C v^2\) gives \(|p(u+iv)|\le e^{Ck v^2}\), uniformly in real \(u\) and the choice of \(F,\Psi,V\).

## 2. A stable polynomial-size representation from few evaluations

Let \(P\ge3\) and target error \(e^{-P}\), and let the interval of interest have length \(T>0\). There is a classical deterministic construction from approximate values of \(p(t)\) that uses at most
\[
                         O\big(P+T(\sqrt{kP}+P)\big)                \tag{4}
\]
distinct evaluation points and gives a piecewise polynomial with uniform absolute error \(e^{-P}\). The sum of its degrees plus its number of pieces has the same bound. Each value need only be known to error a universal constant times \(e^{-P}\), not \(e^{-P}\) divided by the number of nodes.

Here are details including the mesh and stability. Put \(a=\min(1/8,\sqrt{P/k}/8)\); a rational value within a constant factor below this is equally suitable. Partition into pieces of length at most \(2a\), with lengths comparable to \(\min(T,a)\). For each piece write \(t=c+h\cos\theta\) with half-length \(h\le a\) and define its even \(2\pi\)-periodic function \(A(\theta)=p(c+h\cos\theta)\). A fixed complex angle strip, for example \(|\operatorname{Im}\theta|\le1/2\), maps into \(|\operatorname{Im}t|\le a\). By (3) its sup norm there is at most \(e^{C_1P}\). Contour translation bounds its Fourier coefficients by \(e^{C_1P-|j|/2}\). Thus the degree-\(N\) Fourier truncation of \(A\), with \(N=\lceil C_2(P+1)\rceil\) for an absolute sufficiently large \(C_2\), has real uniform error at most \(e^{-P}/1000\). Being even, it is an algebraic polynomial in \(\cos\theta\); its coefficients in the cosine basis are bounded by 2, since the original real function is in \([0,1]\). Only \(O(1+T/a)\) pieces are needed, giving (4).

A useful stability certificate, not requiring an exact Fourier integral, is as follows. For an integer \(m\) let \(K_m\) be the Fejér polynomial with coefficients \((1-|j|/m)_+\), and put \(J_N=2K_{2N}-K_N\), the usual de la Vallée Poussin filter. Its Fourier coefficients equal 1 on \(|j|\le N\) and vanish on \(|j|\ge2N\). Take \(M>3N\) equally spaced angles \(\theta_i\). Sampling on these points and convolving with \(J_N\) using the factor \(1/M\) reproduces every trigonometric polynomial of degree at most \(N\); no alias from the product of the two Fourier cutoffs can survive this average. Each Fejér polynomial is nonnegative, and its discrete average over those points is 1 at every translate. Therefore the reconstruction operator has sup norm at most 3 from the sample sup norm. In particular
\[
                        \|Q\|_\infty\le3\max_i |Q(\theta_i)|
                  \quad(\deg Q\le N).                              \tag{5}
\]

More generally perturb each angle by at most \(1/(6N)\). The Bernstein inequality \(\|Q'\|_\infty\le N\|Q\|_\infty\) for trigonometric polynomials and (5) then imply \(\|Q\|_\infty\le6\max_i|Q(\theta_i')|\). To use this with a *fixed mesh in \(t\)*, choose pieces whose endpoints lie on that mesh, with the same length bounds up to constants, and round each prescribed evaluation point \(t_i\) to a mesh point in the piece. For a uniform mesh of spacing \(\Delta\), the \(t\)-error is at most \(\Delta\). The inverse cosine on \([-1,1]\) is \(1/2\)-Hölder, so the wrapped angle errors (using the matching branches) are \(O(\sqrt{\Delta/h})\). For example on \([0,\pi]\) one uses \(|\cos x-\cos y|\ge 2(|x-y|/\pi)^2\). Thus the same stability works for
\[
                         \Delta\le c\,\min(T,a)/N^2                \tag{6}
\]
with a small enough absolute \(c\), when the total interval's endpoints are available on the mesh. One can partition by grouping consecutive mesh intervals and merging a final short group (shrinking the initial group scale by a constant, if necessary, preserves \(h\le a\)). In contrast to a direct nearest-node Lipschitz error argument, (6) asks for only a **polynomial** resolution in \(P\), not an \(e^{-P}\)-fine log mesh. The construction need not evaluate at off-mesh widths. A coarser given mesh is not asserted to suffice.

For an explicit bit algorithm use a degree-\(N\) polynomial in the normalized variable \(x=(t-c)/h\), with Chebyshev coefficients bounded in absolute value by 2. Find any polynomial whose sampled values are within \(e^{-P}/200\) of the stipulated approximate data; slightly smaller rational budget constants may be used. This is feasible by the Fourier truncation when the data errors are at most \(e^{-P}/1000\). By the stability inequality, any feasible polynomial is uniformly within \(O(e^{-P}/100)\) of that truncation and therefore within \(e^{-P}\) of the actual curve. The feasibility problem is linear. For the source mesh \(t=j\log(1+\zeta)\) normalized to a piece with integer mesh endpoints, \(x\) at every chosen mesh value is exactly rational (the log cancels), so the coefficient matrix is evaluable by the Chebyshev recurrence in polynomial bit time. To select mesh indices no exact comparison of a transcendental cosine with a boundary is required: approximate the ideal angular grid to a small fixed fraction of a mesh step and round with one additional step of guard, or retain a neighboring index when the comparison is undecidable at that precision. The perturbation constant in (6) absorbs it. For unrestricted point queries one may use nearby rational \(x\) instead, by the same angular stability, and ask for the corresponding known width. The scaling factors are assumed given or bit-computable. These algorithms use polynomial time in the output representation length, \(P\), and the input bits, conditional on receiving the approximate point values.

The analytic Fourier argument and the filter are classical approximation tools. The conclusion (4) uses their strip height adapted to the accuracy, and (6) uses stability rather than incurring a pointwise interpolation penalty for changing mesh locations.

## 3. Sharpness for polynomial-size representations

The degree scale in (4) cannot in general be replaced by one substantially smaller in \(T\) or \(k,P\) within piecewise-polynomial representations. This statement concerns an explicit **unwrapped, fully given Gaussian score** in (1). Use \(\Psi(V,x)=x\) and \(f(x)=\frac12(1+\cos(\omega\log\|x\|-\varphi))\), with arbitrary value at 0. For \(R=\|Z\|\),
\[
 p(t)=\tfrac12+\tfrac12\operatorname{Re}\!\left[
                e^{i(\omega t-\varphi)}\,\mathbb E R^{i\omega}\right],
 \qquad
 \mathbb E R^{i\omega}=2^{i\omega/2}
                        \frac{\Gamma((k+i\omega)/2)}{\Gamma(k/2)}.  \tag{7}
\]
The second equality is the gamma integral for \(R^2\). An elementary uniform bound for the negative logarithm of the modulus in (7) is \(C\min(\omega^2/k,|\omega|)\). Indeed [Euler's product](https://dlmf.nist.gov/5.8) gives
\[
 -\log|\Gamma(b+iy)/\Gamma(b)|
       =\tfrac12\sum_{j\ge0}\log(1+y^2/(b+j)^2),\qquad b=k/2.
\]
The inequality \(\log(1+u)\le u\) and the integral comparison for the inverse squares give \(C y^2/b\) for \(b\ge1/2\). A bound by \(C|y|\) follows by separating the zeroth term and comparing the rest with the integral over \([0,\infty)\) of \(\log(1+y^2/x^2)\), which equals \(\pi|y|\) (integrate by parts); the zeroth term contributes at most \(2\log(1+2|y|)\) before the factor \(1/2\).

Choose \(\omega=c_0(\sqrt{kP}+P)\) with a sufficiently small absolute \(c_0>0\). If \(P\le k\), the quadratic bound suffices, and otherwise the linear bound suffices, to make the negative log at most \(P/4\). Thus oscillation amplitude in (7) is at least \(\frac12e^{-P/4}>e^{-P}\). On an interval of length \(T\) there are \(\Omega(T(\sqrt{kP}+P))-O(1)\) alternating extrema. On any one polynomial piece approximating to error \(e^{-P}\), successive extrema assigned to the piece force a zero of the polynomial minus \(1/2\) strictly between them, since its signs alternate. The count of extrema is therefore at most the sum of the degrees plus the number of pieces, choosing a side for an extremum precisely on a piece boundary. This proves the claimed matching lower scale when \(T(\sqrt{kP}+P)\) is large. There is no lower bound here on noisy point-query complexity of arbitrary representations, no optimality claim on the additive \(P\) term of (4) for very short intervals, and no assertion that the oscillatory example is a response rule used in an existing reduction.

## 4. The actual interface and its limits

For a fixed fully specified one-place forward comparison in PRSD §6.1, conditional Gaussian padding gives a width-square parameter of the form \(B+Ae^{2t}\) for that place and keeps other widths fixed. To use (1), the \(B\) part and the known or stipulated \(A\) factor are independent of the fresh scaled Gaussian; formally, given them one can express the place calculation as a sum of a fixed-width Gaussian and an independent scaled Gaussian. One gets (2) with \(k=d\ell\) and the point-evaluation compression (4) for a **fixed given curve**. If the actual supplied forward simulation has a uniformly known TV error, its acceptance-probability error can be included in the allowed point errors. The same holds on a fixed finite transcript grid; composing the score with binning in \(\Psi\) makes no analytic assumption on how it treats cell boundaries.

If only sampled responses are available, one can obtain the needed point values with independent whole-batch repetitions. Ordinary concentration costs \(O(e^{2P}\log(Q/\delta))\) returned bits per node for \(Q\) nodes and joint failure bound \(\delta\), provided any sampler bias is within the stated budget. The result reduces the distinct width evaluations needed to certify this entire declared curve. It does not prove this stochastic cost disappears, or that a proof making different forward queries can simply reuse the same curve at different settings. It does not reduce the original source's global choice of \(\kappa\), which serves other purposes, or synthesize a response oracle. No Gaussian-stock, QFT/quantum, or general decision/search step is discharged.

The companion verifier checks finite exact identities for the Gaussian score constants, the no-alias filter, normalized mesh coordinates, and alternating sign count. The analytic argument is independent of these examples.
