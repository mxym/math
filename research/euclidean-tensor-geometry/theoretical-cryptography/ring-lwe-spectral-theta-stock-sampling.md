# High-accuracy lattice Gaussian stock under the spectral theta condition

A diagonal theta mixture can certify that a Gaussian partition function is tractable even when its precision has dense, full-rank correlations. This note gives a different output under that same certificate: **a sample from the discrete lattice Gaussian**, with total variation error \(2^{-P}\) in bit time polynomial in \(P\). The auxiliary density need only be log-concave, not strongly log-concave. The guarantee therefore does not pay the inverse of a gap from the spectral boundary, or the numerical size of any individual unary width.

All lattice coordinates, centers and metrics are stipulated in advance. In particular a centered Gaussian array of the kind used as an input in the classical stage of the Ring-LWE reduction can be generated for a supplied law meeting the certificate. This is not a method for finding an unknown center, for generating a hidden label from an observation, or for replacing a decision oracle or a quantum step.

## 1. Statement

Let \(Q\succ0\) be a rational \(N\times N\) matrix, \(c\in\mathbb Q^N\), and let \(D=\operatorname{diag}(d_i)\) be a supplied positive rational diagonal with \(Q\preceq D\). Write \(V=Q^{-1}-D^{-1}\succeq0\) and choose \(B\) with \(BB^{\mathsf T}=V/(2\pi)\); zero directions are allowed. Define
\[
 \begin{split}
 \phi_d(x)&=\sqrt d\sum_{m\in\mathbb Z}e^{-\pi d(m-x)^2}
                 =\sum_{j\in\mathbb Z}e^{-\pi j^2/d}e^{2\pi i jx},\\
 \kappa(d)&=8\pi^2\sum_{j\ge1}
       \frac{e^{-(2j-1)\pi/d}}{(1-e^{-(2j-1)\pi/d})^2},\qquad
 K=\operatorname{diag}(\kappa(d_i)).
 \end{split}                                                        \tag{1}
\]
The spectral promise is
\[
                            B^{\mathsf T}KB\preceq I .             \tag{2}
\]
**Theorem.** Under (2) there is a classical randomized bit algorithm, with worst-case time polynomial in \(N,P\) and the binary input length, producing a law within TV \(2^{-P}\) of
\[
                         \Pr[X=x]\ \propto\
                         e^{-\pi(x-c)^{\mathsf T}Q(x-c)},
                         \qquad x\in\mathbb Z^N.                   \tag{3}
\]
The same algorithm covers equality in (2). It neither needs a strict spectral slack nor needs to decide an exact transcendental comparison in (2). It assumes the indicated promise and the supplied diagonal. There is also a directly checkable rational sufficient test below.

For a specified lattice with rational basis coordinates and an explicit rational Gram or precision, (3) is the given Gaussian in those coordinates; a lattice basis chart is part of the input. The result permits a dense \(Q\) and a Gaussian auxiliary factor of arbitrary rank. It does not assert that every supplied lattice has a known basis or diagonal satisfying (2) at a desired width.

## 2. Exact positive mixture and global auxiliary bounds

Let \(G\) be standard Gaussian in \(\mathbb R^N\). Ordinary Gaussian convolution gives, for every real \(u\),
\[
 \mathbb E_G e^{-\pi(u-BG)^{\mathsf T}D(u-BG)}
   =\sqrt{\det Q/\det D}\ e^{-\pi u^{\mathsf T}Qu}.                 \tag{4}
\]
For example, the covariance \(V/(2\pi)\) of \(BG\) adds to \(D^{-1}/(2\pi)\) in this convolution; the resulting covariance is \(Q^{-1}/(2\pi)\). This proof covers singular \(V\) with no inverse of \(V\). Summing (4) over \(u=x-c\) gives
\[
                 Z_Q(c)=(\det Q)^{-1/2}
                         \mathbb E_G\prod_i\phi_{d_i}(c_i+B_iG),
                                                                         \tag{5}
\]
where \(B_i\) is row \(i\). Consequently (3) is obtained by drawing \(g\) with density proportional to the Gaussian density times \(\prod_i\phi_{d_i}(c_i+B_i g)\), then drawing independent one-dimensional discrete Gaussians with precisions \(d_i\) and stipulated centers \(c_i+B_i g\). This is exact; it does not replace the factors \(\phi_{d_i}\) by constants.

The identity and the following curvature criterion are the earlier theta-integral mechanism, included to identify exactly what promise is used. Jacobi's triple product gives a product of terms \(|1+r_j e^{2\pi i x}|^2\), \(r_j=e^{-(2j-1)\pi/d}\), times a positive \(x\)-independent factor. Hence
\[
              |(\log\phi_d)''(x)|\le\kappa(d),
                  \qquad (\log\phi_d)''(1/2)=\kappa(d).            \tag{6}
\]
The per-term formula is \(8\pi^2\operatorname{Re}[-r_j e^{2\pi ix}/(1+r_j e^{2\pi ix})^2]\). In particular (2) is exactly the **uniform-over-centers** log-concavity threshold of the mixing density. At all-half phases and \(g=0\) a direction violating (2) gives a negative direction of the negative log Hessian. Equivalently, putting \(s(a)=\operatorname{Var}[Z]\) for \(Z\in\mathbb Z+1/2\) of mass proportional to \(e^{-a Z^2/2}\), we have
\[
 \kappa(d)=(2\pi d)^2s(2\pi d)-2\pi d,\qquad
 (2)\ \Longleftrightarrow\
        2\pi(D-Q)\preceq\operatorname{diag}\big(1/s(2\pi d_i)\big). \tag{7}
\]
Indeed the nonzero spectra of \(B^{\mathsf T}KB\) and
\(K^{1/2}VK^{1/2}/(2\pi)\) agree. Then invert the positive diagonal
\(D^{-1}+2\pi K^{-1}\) and use
\((d^{-1}+2\pi/\kappa(d))^{-1}=d-1/(2\pi s(2\pi d))\).

The bit complexity at the convexity boundary uses a global **first** derivative bound in addition to (6):
\[
                     |(\log\phi_d)'(x)|^2\le 64\,\kappa(d)
                          \quad(d>0,\ x\in\mathbb R).              \tag{8}
\]
To check it for \(d\le1\), let \(r=e^{-\pi/d}\le1/16\). The Fourier series gives \(\phi_d\ge1-2r/(1-r)\) and \(|\phi_d'|\le4\pi r/(1-r)^2\); thus \(|(\log\phi_d)'|\le32r\), whereas \(\kappa(d)\ge8\pi^2r\). For \(d>1\), the logarithmic derivative is \(2\pi d(M(x)-x)\), where \(M(x)\) is the mean of the corresponding unary discrete Gaussian. Its derivative is \(2\pi d\) times a variance, so \(M\) is nondecreasing. It is integer-shift covariant and fixes integers and half-integers by reflection. Thus \(|M(x)-x|\le1/2\). Also \(r\ge e^{-\pi}>1/32\), and \(1-e^{-\pi/d}\le\pi/d\); the first term in (1) gives \(\kappa(d)\ge d^2/4\). Both estimates give (8).

Let
\[
 W(g)=\sum_i\{\log\phi_{d_i}(c_i+B_i g)-\log\phi_{d_i}(c_i)\},\qquad
 F_s(g)=\tfrac12\|g\|^2-sW(g),\quad0\le s\le1 .
\]
The latent law is \(\mu_1(dg)\propto e^{-F_1(g)}\,dg\). All \(\mu_s\) obey the following **uniform bounds with numerical constants**:
\[
   0\preceq\nabla^2F_s\preceq2I,\quad W(0)=0,\quad
   \|\nabla W\|\le8\sqrt N,\quad
   \mu_s(\|g\|>R)\le e^{C N-R^2/8}.                               \tag{9}
\]
The derivative bounds follow from (2),(6),(8); for example
\(\|B^{\mathsf T}K^{1/2}\|\le1\), and each squared component of the scaled gradient \(K^{-1/2}(\log\phi_{d_i})'_i\) is at most 64. Write \(Z_s=\mathbb E_G e^{sW(G)}\). Jensen gives \(Z_s\ge e^{-8N}\), and \(|W(g)|\le8\sqrt N\|g\|\) together with \(Lr\le r^2/8+2L^2\) gives \(Z_s\le e^{C N}\) and the tail in (9). In particular \(\mathbb E_{\mu_s}\|g\|^2=O(N)\), integrating the tail beyond a sufficiently large constant times \(\sqrt N\). The starting law \(N(0,I/4)\) has likelihood ratio at most \(e^{C'N}\) to each \(\mu_s\): apart from \(2^N Z_s\), the ratio is bounded by the supremum of \(\exp(-3\|g\|^2/2+8\sqrt N\|g\|)\). None of these estimates involves an inverse lower Hessian bound.

### A rational check when an explicit sufficient certificate is preferred

Use \(L_0=40+\lceil\log_2(2+\operatorname{tr}V)\rceil\). Take
\[
 \overline\kappa(d)=
 \begin{cases}
 256\,2^{-\min\{L_0,\lfloor4/d\rfloor\}},&d\le1,\\
 256\,d^2,&d>1.
 \end{cases}
\]
Then \(\kappa(d)\le\overline\kappa(d)\). If \(d\le1\), bound the sum in (1) by \(8\pi^2r/[(1-r)^2(1-r^2)]\le256r\) and use \(\pi>4\log2\). If \(d>1\), the saturated formula (6) and the variance identity in (7) apply. For \(|x|\le1/2\), dividing the real-space sum by its nearest term gives
\[
 \mathbb E(Z-x)^2\le
       \tfrac14+2\sum_{j\ge1}(j+\tfrac12)^2e^{-\pi(j^2-j)}<5 .
\]
The last inequality follows by bounding the tail \(j\ge2\) by the corresponding \(16^{-j}\) sum. This bounds the curvature by \(256 d^2\). The cut at \(L_0\) makes each envelope a rational of polynomial bit length even if \(1/d\) is numerically huge. Thus
\[
               V\preceq3\operatorname{diag}(\overline\kappa(d_i)^{-1})
                                                                         \tag{10}
\]
is a sufficient rational PSD test since \(3<2\pi\). The theorem is under (2), not under this more conservative test.

## 3. Continuous mixing with no inverse boundary gap

For any fixed \(s\) run the proximal Markov chain targeting \(\mu_s\): from \(g\), draw \(y=g+\sqrt h\,Z\) with \(Z\) standard normal, then draw \(x\) with conditional density proportional to
\[
                         \exp[-F_s(x)-\|x-y\|^2/(2h)].             \tag{11}
\]
The chain is reversible; the two conditionals belong to the joint density \(\mu_s(dg)N(g,hI)(dy)\).

The classical log-concave isoperimetric bound in [Bobkov, Theorem 1.2 and (1.8)](https://www-users.cse.umn.edu/~bobko001/papers/1999_AOP_Isop.pdf) gives Poincaré constant \(C_{\rm P}=O(N)\) from the second moment in (9). The Poincaré proximal convergence theorem of [Chen–Chewi–Salim–Wibisono, Theorem 4](https://proceedings.mlr.press/v178/chen22c/chen22c.pdf) gives
\[
       \chi^2(\mu_{\rm start}K_h^T\|\mu_s)
                 \le\frac{\chi^2(\mu_{\rm start}\|\mu_s)}
                              {(1+h/C_{\rm P})^{2T}} .            \tag{12}
\]
For clarity a slightly weaker, sufficient form follows just from variance: the marginal law of \(y\) has Poincaré constant at most \(C_{\rm P}+h\) by tensorization and addition. For any bounded \(f\), differentiation under (11) gives
\(\nabla_y\mathbb E[f(x)|y]=h^{-1}\operatorname{Cov}(f(x),x|y)\).
The conditional density in (11) is \(1/h\)-strongly log-concave, so Brascamp–Lieb gives \(\operatorname{Cov}(x|y)\preceq hI\). Cauchy–Schwarz then bounds the squared gradient by \(\operatorname{Var}(f(x)|y)/h\). Applying the marginal Poincaré inequality and total variance shows that
\[
                    \operatorname{Var}_{\mu_s} f
               \le (C_{\rm P}/h+2)\,\mathbb E_y\operatorname{Var}(f(x)|y).
\]
The form on the right without its scalar factor is the Dirichlet form of the conditional-update kernel. The kernel is positive as an operator, since its bilinear form on \(f,f\) is \(\mathbb E_y(\mathbb E[f|y])^2\). Hence the displayed gap and the exponential warm-start bound give TV \(O(2^{-P})\) in \(T=O((1+N/h)(N+P+1))\) ideal steps. No assumption stronger than ordinary log-concavity of the auxiliary law is used.

There is an elementary implementing rejection step for (11). Propose \(x\sim N(y-h\nabla F_s(y),hI)\). Accept with probability
\[
            \exp[-F_s(x)+F_s(y)+\nabla F_s(y)\cdot(x-y)].           \tag{13}
\]
Convexity makes this a valid probability, and the upper Hessian bound of two and Jensen make its expectation at least
\(\exp[-Nh-h^2\|\nabla F_s(y)\|^2]\). For bounded centers
\(\|y\|\le R+1\) take \(h=1/[100(1+N+(R+1)^2)]\) so this expectation is bounded below by a numerical constant. This construction uses only values and first derivatives of the given univariate theta factors.

## 4. Bit implementation and reduction to integer samples

Here are explicit accuracy details to distinguish the result from counting with polynomial cost in \(1/\mathrm{TV}\).

* Find a rational LDL factorization of \(V\) by exact Gaussian elimination. Zero pivots for a PSD matrix need no inverse; their residual row and column are zero. The square roots of nonnegative rational diagonal entries and \(1/\sqrt{2\pi}\) give a factor \(B\) that can be evaluated to any absolute precision at polynomial bit cost. Every matrix entry and rational intermediate has polynomial integer-bit length by determinant bounds. Values of \(\log\phi_d(z)\) and its first derivative have bit-polynomial oracles on rational \(d>0,z\): for \(d\le1\) use the normally convergent Fourier series with \(\phi_d\) uniformly bounded below. For \(d>1\) reduce \(z\) to a nearest representative modulo one, extract the closest real Gaussian exponential, and sum the remaining normalized terms and their first moments. In this second form the normalizer is at least one and the remainders decay at least as \(e^{-\pi(j^2-|j|)}\); multiplying by \(d\) costs at most its integer-bit length as additional accuracy. The large extracted log term is explicitly kept. Signed first moments are computed to absolute, not relative, accuracy. These procedures yield uniform polynomial-bit oracles for \(F_s,\nabla F_s\) in any ball of polynomial radius. In particular, a large \(\|B\|\) only raises the required number of guard bits by \(O(\log(2+\|B\|))\).
* Use \(R=C_1(N+P+1)\) with a universal sufficiently large constant, and the step \(h\) above. In stationarity both \(g\) and \(y=g+\sqrt h Z\) have tails \(e^{O(N)-cR^2}\), by (9) and Gaussian concentration. The exponential warm ratio is preserved by the chain and by its conditional \(y\) kernel. Over the polynomial \(T\) steps, the probability that any ideal \(\|y\|\) exceeds \(R/2\) is thus less than \(2^{-P-10}\). On this event's complement cap each rejection loop at \(C_2(P+\log(2+T))\) trials; a union bound gives failure at most \(2^{-P-10}\). The corresponding Gaussian draws in those finitely many trials also lie in a ball of radius \(O(R)\) except on probability \(2^{-P-10}\), by the Gaussian tail and the bound on the proposal center. Use an outer cap (say \(4R\)) with strict slack relative to those useful bounds. Enlarging the universal constants if needed leaves the total bit time polynomial.
* Compare this capped benchmark to the dyadic implementation on the same uniforms. A standard normal draw can be coupled with a rational normal quantile evaluated from a finite uniform bit string. On the central uniform interval with tail probability \(2^{-P-O(\log(NT))}\) the quantile is \(O(\sqrt{P+\log(NT)})\), and the derivative of the inverse CDF is at most \(2^{O(P+\log(NT))}\). Truncation and bisection using the scalar Gaussian CDF therefore couple the draws within any required \(2^{-b}\) using polynomially many bits in \(b,P,\log(NT)\). The proposal mean \(y-h\nabla F_s(y)\) is 1-Lipschitz, by its Jacobian and \(0\preceq\nabla^2F_s\preceq2I\). Hence while the accept/reject decisions agree, state errors accumulate at most linearly in the number of steps. On the capped balls the exponent in (13) is Lipschitz in the two arguments with constant \(O(R+\sqrt N+1)\), using the Hessian and gradient bounds in (9). The same Lipschitz control applies to the acceptance probability after clamping the analytically valid exponent to its range. An independent uniform crosses the acceptance threshold on at most an interval of the size of the accumulated error, plus the rounding error in the uniform. A union bound over all capped trials permits any requested overall failure \(2^{-P-10}\), and final coupling distance \(2^{-b}\), by increasing internal precision by only \(\operatorname{poly}(N,P,b,\text{input bits})\). Capping failures can output a fixed value. This argument does **not** assert TV closeness of a finite-bit point distribution to a continuous law; it couples them in Euclidean distance aside from small probability.
* Apply the exact product conditional from (4) to the analytical latent sample. Each factor is a one-dimensional lattice Gaussian at a specified center, not an oracle for (3). For \(d>1\), after extracting the nearest term one can truncate at integer distance \(O(P+\log(N+1)+1)\) with an exponentially small tail and sample the finite weights. For \(d\le1\), use the [fair-bit geometric proposal in §2](https://github.com/mxym/math/blob/f7786655ec091a62cfdda143a2545a07f7d08d05/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-known-gaussian-bounded-residual-sampling.md) around the nearest integer \(j\): its masses are proportional to \(u^{|z-j|}\) with \(1-u\) a dyadic comparable to and at most \(\sqrt d/8\). Completing the square using \((z-\xi)^2\ge(z-j)^2/2-1/4\) and \(-\log u\le2(1-u)\) gives \(e^{-\pi d(z-\xi)^2}\le3u^{|z-j|}\). The envelope normalizer is \(O(1/\sqrt d)\); Poisson summation gives an actual normalizer bounded below by a constant times \(1/\sqrt d\). Thus rejection accepts with constant probability, and geometric loops and Bernoulli comparisons admit polynomial caps at any requested exponentially small error. Changing a unary center by \(u\) changes its law in TV by at most \(C(1+d)|u|\): differentiating the probabilities gives derivative TV norm bounded by \(\pi d\sqrt{\operatorname{Var}(Z)}\). For \(d>1\) use the second moment bound of §2; for \(d\le1\) use the identity \(4\pi^2d^2\operatorname{Var}(Z)=2\pi d+(\log\phi_d)''\) and the uniform curvature bound. The difference between the exact and approximate continuous latent values therefore costs at most \(C\sum_i(1+d_i)\|B_i\|\,2^{-b}\) in the **integer output**. Evaluate the approximate unary centers by rational intervals with the same Lipschitz guard, rather than requiring an exact irrational input. The logarithm of this coefficient is polynomial in the input bits, so choose \(b\) accordingly. Sum the scalar sampling error over the \(N\) factors. Running with a fixed additional precision margin absorbs all the listed \(O(2^{-P})\) terms into \(2^{-P}\). This proves the theorem.

## 5. Fixed forward densities and the Gaussian stock boundary

There is a corresponding randomized relative computation for (5), already known in related spectral regimes; the high-accuracy sampler here supplies a direct bit implementation of the needed latent draws. For a short derivation, for accuracy \(\varepsilon\) and failure \(\delta\), take \(R=O(\sqrt{N+\log(N/(\varepsilon\delta))+1})\) sufficiently large to make all the tails in (9) polynomially smaller than \(\varepsilon/N\). Use the continuously clipped \(W_R\) at thresholds \(\pm8\sqrt N R\) and a tilt mesh with \(J=1+\lceil8\sqrt N R\rceil\) equal steps. The observable \(e^{W_R/J}\) lies between \(e^{-1}\) and \(e\) and is Lipschitz. For each \(s=j/J\), the part of the true ratio \(\mathbb E_{\mu_s}e^{W/J}=Z_{s+1/J}/Z_s\) inside the ball is exactly the true ratio times \(\mu_{s+1/J}(\|g\|\le R)\). Outside, the bias of the clipped contribution is at most \(e\,\mu_s(\|g\|>R)\). Thus replacing by the clipped expectation incurs \(O(\varepsilon/J)\) relative error with a large enough numerical multiplier in \(R\). Each bounded mean can be estimated to \(O(\varepsilon/J)\) by independent draws and Hoeffding's inequality. The dyadic latent coupling above applies to this Lipschitz expectation, with accuracy and exceptional probability polynomially smaller than \(\varepsilon/J\). Telescoping gives \(\log Z_Q(c)\) to additive \(\varepsilon\) with failure at most \(\delta\), in bit time polynomial in the input, \(1/\varepsilon\) and \(\log(1/\delta)\). This is **not** polynomial in \(P\) for \(P\)-bit partition evaluation; that stronger precision dependence pertains only to **sampling**.

For a supplied fixed public design, the known noiseless uniform grid image is \(C\le(\mathbb Z/q)^N\). With rational heat matrix \(\pi H\succ0\) in coefficient coordinates, its forward density at any specified rational \(y\) is, up to an explicit determinant factor, (5) on the lifted lattice \(\Lambda=q^{-1}(q\mathbb Z^N+\widetilde C)\). In a supplied rational basis \(L\) the parameters are \(Q=L^{\mathsf T}H^{-1}L\) and \(c=L^{-1}y\), by real-space Poisson periodization. Hermite normal form can compute a basis but does not guarantee (2). This is a fixed-design forward **evaluation** statement; the integer sampling result is a subroutine for separately stipulated lattice Gaussian laws, not a posterior computation based on an observation.

For a nonconstant fixed-design family showing the criterion is not merely a product chart, consider a dyadic two-row array \((1,a)\) over an arbitrary abstract binary modulus \(q\). Let \(M\) be the integer negacyclic multiplication by the specified integer lift of \(a\), and assume \(\|M\|\le K_0\) for a fixed \(K_0\). A basis of the image lift is
\[
             L=\begin{pmatrix} I/q&0\\M/q&I\end{pmatrix}.
\]
With heat matrix \(\pi I/\eta\) for a sufficiently small fixed rational \(\eta>0\), take \(\beta=(1+K_0)^2\), rounded up rational if necessary, and \(D=\eta\beta\operatorname{diag}(q^{-2}I,I)\). Both the upper bound \(Q\preceq D\) and \(V\preceq Q^{-1}\preceq(\beta/\eta)\operatorname{diag}(q^2 I,I)\) follow by factoring \(L\) and bounding the shear and its inverse by \(1+K_0\). Ignoring the tiny cap term in (10), the certificate is bounded in operator norm by
\[
                 (512\beta/\eta)\,2^{-4/(\eta\beta)} .
\]
Here \(u\,2^{-4u/(\eta\beta)}\) is decreasing for \(u\ge1\) when \(\eta\beta\le1\); the cap term costs at most \(256\,2^{-L_0}\|V\|\le2^{-32}\). Thus (10) holds for all bit sizes of \(q\) at the same heat. For a specified nonzero \(a\) of bounded integer support and weights, short integer dual vectors \((-M^{\mathsf T}e_j,e_j)\) can be chosen on \(\Omega(N)\) disjoint supports by greedy selection (each support conflicts with only a bounded number of the others). At \(y=0\) summing independent signed combinations of these vectors lower-bounds the density by \(\exp(\Omega(N))\) at fixed heat. So the forward evaluation is not just evaluation of a density uniformly close to Haar. This example is not offered as an improvement in every other algorithmic parameter or as evidence for a typical uniform public design.

The **sampling** theorem is independent of bounded degree: for example, at \(D=\tfrac12 I\), any rational \(Q\) with \(\tfrac14 I\preceq Q\preceq\tfrac12 I\) satisfies (10), since \(V\preceq2I\) and the dyadic curvature envelope is at most one. This includes dense full-rank deviations, with absolute row sums growing as \(\sqrt N\), by using a fixed-size coefficient times a normalized symmetric Sylvester Hadamard matrix. More generally the spectral test acts after whitening; the numerical condition number of the original \(Q\) is not a time parameter.

For the [PRSD reduction, Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), a supplied lattice stock law with a certificate (2) can therefore be generated classically, at arbitrarily high requested sampling precision. For any specified list of such stock laws, independent runs and a union bound give their joint accuracy, assigning extra precision logarithmic in the list length. This does not prove the required certificate for every ideal or width in that reduction, does not replace the decision oracle, and leaves the outer quantum Lemma 6.7 untouched.

## 6. Source and reproduction boundary

The exact spectral theta condition and relative **counting** precedents are [diagonal theta curvature](https://github.com/mxym/math/blob/f7786655ec091a62cfdda143a2545a07f7d08d05/research/euclidean-tensor-geometry/theoretical-cryptography/diagonal-theta-curvature.md) and [spectral Gaussian volume approximation](https://github.com/mxym/math/blob/f7786655ec091a62cfdda143a2545a07f7d08d05/research/euclidean-tensor-geometry/theoretical-cryptography/spectral-gaussian-volume-approximation.md); compare also the latter's diagonal-recognition companion. We do not claim (2) or theta convexity as new. The added output is **discrete sampling to \(2^{-P}\)**, including the no-slack boundary, through a bit-accurate coupling of the auxiliary chain and the scalar conditional. The auxiliary chain itself is the [Lee–Shen–Tian proximal chain](https://proceedings.mlr.press/v134/lee21a.html), not a new general MCMC kernel. Spectral auxiliary mixtures for Ising samplers have established precedents, e.g. [Koehler–Lee–Risteski](https://proceedings.mlr.press/v178/koehler22a.html); the unbounded scalar widths and the theta first-derivative estimate are the specific guarantees used here.

The companion checker only checks small exact covariance identities and conservative certificate fixtures; it does not implement the sampler, estimate its mixing experimentally, or evaluate any scheme.
