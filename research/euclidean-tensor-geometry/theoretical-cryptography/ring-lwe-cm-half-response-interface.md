# A half-dimensional response interface without computing the relative maximal order

The canonical Ring-LWE torus is usually written using the codifferent of the maximal order. There are fields in which a simpler supplied order, or even the real half of its response chart, suffices to represent the full **forward distribution** to negligible error at the original noise widths. We give a computable sufficient condition over a totally real field with a negative rational quadratic extension. The condition smooths only one orthogonal family of directions; it does not assume that the entire error torus is near Haar. No test of external samples, unknown-label recovery, or replacement of a reduction oracle is involved.

## 1. Models and results

Let \(F\) be a supplied totally real number field of degree \(n\), with exact integral basis for \(A=\mathcal O_F\) and rational field arithmetic. Let \(D\ge1\) be a supplied **squarefree** positive integer, a promise, not something the algorithm must certify. Put
\[
   \tau=\sqrt{-D},\qquad K=F(\tau),\qquad
   O=A+\tau A,\qquad R=\mathcal O_K,\qquad
   B=\gcd(D,|\operatorname{disc} F|),\quad m_0=2B .
\]
No basis for \(R\), conductor of \(O\), relative ideal factorization or rational factorization of \(D\) is supplied or computed. Binary bit lengths are counted. Write \(J^\vee=\{x:\operatorname{Tr}(xJ)\subseteq\mathbb Z\}\) in the indicated field. The Euclidean metric on \(K_\mathbb R\) counts both conjugates; on \(F_\mathbb R\) use its ordinary trace metric. Both \(O\) and \(R\) are conjugation-stable, so their Euclidean duals equal their trace duals. The ambient orthogonal decomposition is
\[
             K_\mathbb R=V_+\perp V_-,\quad
             V_+=F_\mathbb R,\quad V_-=\tau F_\mathbb R,\quad
             \|a+\tau b\|_K^2=2(\|a\|_F^2+D\|b\|_F^2).                 \tag{1}
\]
Write \(\mathbb T_R=K_\mathbb R/R^\vee,\ \mathbb T_O=K_\mathbb R/O^\vee\), and \(\mathbb T_+=V_+/(\tfrac12 A^\vee)\). The projection to \(V_+\) is denoted by \(\pi_+\). It is the real-linear extension of \(\tfrac12\operatorname{Tr}_{K/F}\).

For a single response, take any stipulated signal \(c\in K_\mathbb R\) and continuous Gaussian error \(E\) of width-square matrix \(C\succ0\); its actual covariance is \(C/(2\pi)\). Let \(P_R(c)=\mathcal L(c+E\bmod R^\vee)\). In the arbitrary elliptical case assume only that the conditional imaginary width-square matrix, given the unwrapped real part, satisfies
\[
 C_{--}-C_{-+}C_{++}^{-1}C_{+-}\succeq s_-^2 I_{V_-}.
                                                                        \tag{2}
\]
No lower bound is required on the width of the real marginal. In particular (2) holds if \(C\succeq s_-^2 I\), or if the covariance respects (1) and each imaginary axis width is at least \(s_-\). Set
\[
   a_*=\frac{\pi s_-^2 D}{2 B^2},\qquad
   \epsilon_-=\min\!\left(1,\frac12\sum_{0\ne u\in A}
                                      e^{-a_*\|\sigma_F(u)\|^2}\right).
\]
The exact dual-lattice sum is a bound, not a quantity required as input. A certified elementary estimate is
\[
                         \epsilon_-\le e^{-a_* n/4}
                         \qquad (a_*\ge8).                              \tag{3}
\]

**Two computable positive lift comparisons.**

1. The exact real projection of \(P_R(c)\) is the law of \(\pi_+(c+E)\bmod \tfrac12 A^\vee\). Choose any representative of this lower-dimensional torus element. Add fresh uniform imaginary noise in a fundamental parallelepiped of the explicitly known lattice
   \[
                           \Lambda_-=\frac{\tau B}{D}A^\vee\ \subset V_- .
   \]
   Regard the result modulo \(R^\vee\). The output law is within TV \(\epsilon_-\) of \(P_R(c)\), uniformly over all stipulated \(c\). On a Haar input to the projected torus the lifted law is **exactly Haar** on \(\mathbb T_R\). The arithmetic takes place in the known quadratic \(F\)-coordinates, not in a computed basis of \(R^\vee\); the output is a representative in those coordinates with the specified target quotient understood.
2. Alternatively, project \(P_R(c)\) to \(\mathbb T_O\) by reduction. The result is exactly \(P_O(c)=\mathcal L(c+E\bmod O^\vee)\), without changing the error. For the reverse map, add \(z\) to any representative of the given element of \(\mathbb T_O\), where \(z\) is uniform on the explicit finite group \(O^\vee/m_0O^\vee\), represented using any known basis of \(O^\vee\). Read the result in \(\mathbb T_R\). This reverse lift gives Haar **exactly** on the uniform null, and approximates \(P_R(c)\) from \(P_O(c)\) within TV \(2\epsilon_-\). In particular computing the actual index, or identifying the kernel's representation in maximal-order coordinates, is unnecessary.

The hypotheses have a non-Haar regime. For example take a prime \(D\equiv3\bmod4\) coprime to \(\operatorname{disc}F\), with \(D\) larger than a sufficiently large multiple of \(n+P\), where \(P\ge1\) is an accuracy exponent. Then \(O\subsetneq R\) because \((1+\tau)/2\) is integral, and \(s_-^2=1/n\) suffices for \(\epsilon_-\le e^{-P}\). Yet when \(C=(1/n)I\), the Fourier coefficient of the full shifted noise at the real frequency \(1\in A\) has magnitude \(e^{-2\pi}\). The same coefficient remains on the real projection, so in either torus this **conditional shifted noise** is at TV at least \(e^{-2\pi}/2\) from Haar. This is a statement about the conditional law, not about an averaged decision advantage.

**Finite labels.** If a stipulated modulus \(q\ge2\) satisfies \(\gcd(q,m_0)=1\), then the above statements apply to the standard scaling \(c=a z/q\) of the dual Ring-LWE forward law, with public coefficient \(a\in R/qR\) and declared label \(z\in R^\vee/qR^\vee\). The coefficient and label groups can be represented exactly using \(O/qO\) and \(O^\vee/qO^\vee\), respectively, without factoring \(q\) or computing \(R\). The real response alone has dimension \(n\) rather than \(2n\), with the **same** finite labels and public coefficients. This is not scalar Ring-LWE over \(F\): the projected mean is the real part of the \(K\)-product, and the two finite label components have not been discarded. The maps act on the response representatives without using the latent \(z\); for the mathematical comparison it is held fixed or drawn independently of the error.

The same one-row guarantees can be used jointly for any specified number \(\ell\) of conditionally independent rows, with the publicly given finite labels and coefficients retained: at most \(\ell\epsilon_-\) and \(2\ell\epsilon_-\), respectively. Uniform null responses remain exactly uniform. A shared width parameter can be conditioned on, kept for analysis or averaged out; a failure mass for a uniform certificate on that parameter is charged once. For example, for the stated \(2^{-P}\) batch accuracy for either lift it suffices to check the rational inequality \(3s_-^2D/(2B^2)\ge 8+4(P+1+\lceil\log_2(\ell+1)\rceil)/n\), using \(\pi>3\). There is no generation of additional independent ring observations from fewer observations.

## 2. A computable upper lattice without relative maximal-order construction

For \(x=a+\tau b\in R\) with \(a,b\in F\), integrality of \(x,\bar x\) gives \(2a=x+\bar x\in A\) and \((x-\bar x)^2=-4Db^2\in A\). At a prime ideal \(\mathfrak p\) of \(A\) the latter means
\[
                  2v_{\mathfrak p}(2b)+v_{\mathfrak p}(D)\ge0.
\]
At a rational prime not dividing \(D\), this forces \(v_{\mathfrak p}(2b)\ge0\). At a prime dividing \(D\) but not \(\operatorname{disc}F\), squarefreeness and unramifiedness give \(v_{\mathfrak p}(D)=1\), again forcing \(v_{\mathfrak p}(2b)\ge0\) since it is an integer. At all remaining primes \(v_{\mathfrak p}(B)=v_{\mathfrak p}(D)\), hence \(v_{\mathfrak p}(2B b)\ge0\). The argument for \(b=0\) is immediate. Consequently,
\[
 O\subseteq R\subseteq L_{\rm up}:=\tfrac12 A\ \perp\ \frac{\tau}{2B}A
                      \subseteq m_0^{-1}O.                               \tag{4}
\]
Only the proof uses valuations; \(B\) is a simple rational gcd. By the trace pairing and the explicit basis of \(A\),
\[
        O^\vee=\tfrac12 A^\vee\ \perp\ \frac{\tau}{2D}A^\vee,\qquad
        L_{\rm up}^{\vee}=A^\vee\ \perp\ \frac{\tau B}{D}A^\vee .
\]
For either type of dual, the sign of the imaginary block does not affect the lattice. Thus \(L_{\rm up}^{\vee}\subseteq R^\vee\subseteq O^\vee\) and \(m_0O^\vee\subseteq R^\vee\). In particular the stated \(\Lambda_-\) lies in \(R^\vee\), and \(O^\vee/m_0O^\vee\) maps onto \(O^\vee/R^\vee\), with equal-size fibers. All claims use an explicit superlattice of the actual \(R\); we never assert that it equals \(R\) or that the relative order is monogenic.

The exact projected lattice is \(\pi_+(R^\vee)=\tfrac12 A^\vee\). One proof notes that \(A=R\cap V_+\) is a primitive additive sublattice of \(R\); a rational integer-valued functional on \(A\) extends to one on \(R\), by completing a basis of the primitive subgroup. The representing vector projects to the desired element of the Euclidean dual of \(A\) in \(V_+\), which is \(\tfrac12 A^\vee\) by (1). The reverse inclusion is direct from integral pairings. Equivalently, the character set of the quotient by the imaginary subgroup is exactly \(R\cap V_+=A\). The same calculation for \(O^\vee\) is immediate from its formula.

Finally the exponent of \(R/O\) divides \(m_0\) by (4). For \(\gcd(m_0,q)=1\), inclusions identify \(O/qO\) with \(R/qR\) and \(R^\vee/qR^\vee\) with \(O^\vee/qO^\vee\). Explicit inverse representatives use \(u m_0\equiv1\bmod q\) from the extended integer gcd: for an element of \(R\) in field coordinates, multiply by \(u m_0\) to get a representative in \(O\); for a label in \(O^\vee\) use the same scalar to obtain a representative in \(R^\vee\). These formulas concern algebraic labels stipulated in the forward law, not any unknown quantity inferred from responses. In the coarse torus the difference of the normalized products for the two prescribed label lifts is in \(O^\vee\). Their projected real products consequently differ by an element of \(\tfrac12 A^\vee\). Uniform ring public coefficients transfer exactly under the isomorphism. No factorization of \(q\) is necessary.

## 3. Imaginary smoothing does not pay the real theta mass

Conditional on the actual unwrapped \(V_+\) error, the \(V_-\) error has some mean and satisfies (2). The nonzero characters of \(V_-/\Lambda_-\) are \(\tau u/(2B)\) for \(u\in A\setminus\{0\}\), with squared norm \(D\|\sigma_F(u)\|^2/(2B^2)\) by (1). Poisson summation therefore bounds its wrapped density relative to Haar, uniformly in the conditional mean and the prescribed shift, by
\[
      \sup_y |p(y)-1|\ \le\ \sum_{u\ne0}e^{-a_*\|\sigma_F(u)\|^2}.
\]
It follows that replacing this imaginary coordinate by uniform Haar on \(V_-/\Lambda_-\), **while keeping the true unwrapped real coordinate**, costs at most \(\epsilon_-\) in joint TV. The replacement has independent imaginary Haar. Reduction to \(\mathbb T_R\) is a postprocessing because \(\Lambda_-\subseteq R^\vee\).

This intermediate law is exactly the lift in item 1. Indeed \(\ker(\pi_+:\mathbb T_R\to\mathbb T_+)\) is the image of \(V_-\): any element projecting to zero can first subtract an actual lattice vector with its given real projection, by \(\pi_+(R^\vee)=\tfrac12 A^\vee\). The known imaginary torus maps onto this subgroup and sends Haar to Haar. Consequently this intermediate conditional distribution depends on the real coordinate only through its torus projection. The result also proves that Haar on the full torus projects to Haar and that Haar on the base followed by the imaginary lift gives Haar on the full group, e.g. by Haar disintegration along a compact subgroup. No real theta factor, and no assumption that real density is flat, entered this comparison.

Likewise \(O^\vee/R^\vee\subseteq \ker\pi_+\), because their lattices have the same projected real lattice. The idealized intermediate law in item 1 is therefore invariant under its uniform finite translation. The map “project to \(\mathbb T_O\), then add the stipulated \(z\)” acts on a full-torus law by precisely this finite averaging, by (4); it does not need a target lattice normal form. By TV contraction and the triangle inequality it changes \(P_R(c)\) by at most \(2\epsilon_-\). On Haar it acts exactly as the identity. This proves both statistical assertions. The finite maps preserve their claims for a common batch of independent errors and public shifts by conditioning, product TV, and averaging.

For the explicit bound (3), every nonzero \(u\in A\) satisfies \(\|\sigma_F(u)\|^2\ge n|N(u)|^{2/n}\ge n\) by AM–GM. Distinct lattice points are separated by at least \(\sqrt n\), so by packing disjoint half-balls the ball of radius \(\sqrt n\,r\) contains at most \((1+2r)^n\) lattice points. Write \(\Theta_A(a)=\sum_u e^{-a\|\sigma_F(u)\|^2}\). Integrating this ball bound gives
\[
 \Theta_A(a)\le 2an\int_0^\infty r\,e^{-anr^2}(1+2r)^n\,dr
              \le 2(1+2/\sqrt{ae})^n .
\]
For the second inequality absorb half the Gaussian exponent into the power: \( (1+2r)e^{-a r^2/2}\le1+2/\sqrt{ae} \); integrate the remaining factor. Peel off half the heat term at the nonzero shortest norm to obtain
\[
 \Theta_A(a)-1\le e^{-an/2}\Theta_A(a/2)
             \le 2e^{-an/2}(1+2/\sqrt{(a/2)e})^n
             \le 2e^{-an/4}\quad (a\ge8).
\]
Here \(e\) is Euler's number, and the last inequality follows already from \(1+2/\sqrt{(a/2)e}<2\) for \(a\ge8\). This proves (3). The half-dimensional estimate is notably different from bounding the entire full-torus Fourier tail by a product of \(\Theta_A(a_*)-1\) and the potentially huge **real** theta factor.

## 4. Computational and prior-art boundary

Given the base multiplication data and integral basis, the trace matrix, discriminant and trace dual of \(A\), the real chart, and the finite \(O\)-basis data are all rational linear algebra of polynomial bit complexity. The coefficient operations modulo \(q\), finite lift and quotient representatives use those bases only. Sampling a uniform coefficient in \(\{0,\ldots,m_0-1\}\) is exact with expected polynomial bit time by binary rejection, or can be capped with negligible added error. The continuous lift uses a known \(n\)-coordinate parallelepiped law. Its standard real sampling and arithmetic description permits computing a representative to any given number of bits in polynomial time in the explicit input and desired precision (for bit-computable supplied real coordinates with their magnitude bounds). A finite rounded representative is not asserted to be TV close to an exact continuous law; the statistical assertion is on the ideal continuous torus, and any further *common* observation is covered by data processing. In particular an external interface explicitly demanding a basis or exact fundamental-domain normal form for \(R^\vee\) is not supplied by this result. Plain direct forward generation in raw field coordinates is also possible if its full noise and all means are already given. The saving here is returning the law from the simpler chart, or processing just the real response, without first constructing the relative maximal order.

[Peikert–Pepin, Theorems 4.4 and 4.7](https://web.eecs.umich.edu/~cpeikert/pubs/structured-lwe.pdf) already give the exact projection from maximal-order Ring-LWE to a coprime suborder with unchanged underlying error. They give an equivalence for a suitable **discrete** error, not the present broad-imaginary continuous comparison. The general structured LWE coordinate and tensor changes in their Theorems 4.8 and 4.10 are not new here. [On Algebraic Embedding for Unstructured Lattices, §3](https://eprint.iacr.org/2021/053.pdf) and the referenced Order-LWE precedents also study coprime-order changes and their worst-case hardness implications. We claim none of the forward projection, the finite coprime isomorphism as an abstract fact, or the Gaussian flatness principle as new. The new sufficient condition and lift proof use the explicit \(2\gcd(D,|\operatorname{disc}F|)\) bound and the one-block imaginary smoothing cutoff. They reconstruct the full **forward response law** from a smaller chart with the unchanged Gaussian width and joint error guarantee, without requiring a precomputed relative maximal-order basis.

For the initial error prior of [PRSD Definition 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) on such a CM field, each complex place has a common width on its real and imaginary coordinates, with squared width at least \(\alpha^2 f(n_K)^2/2\), where \(n_K=2n\). Hence (2) holds with that known floor, conditionally on the shared draw of all widths; the batch criterion can be checked without inspecting that draw. This observation concerns the specified initial forward law, not every query of their proof, their lattice stock, or their worst-case conclusion.

The result depends on a stated quadratic extension, the squarefree promise and the width certificate. It does not show automatic simplification for every cyclotomic field, every \(\mathcal O_K\), or narrower arbitrary noises. Nothing here supplies a decision oracle, replaces the quantum steps of the usual worst-case implications, increases the supply of independent samples, or solves the general Ring-LWE problem. The finite companion checker checks rational lattice, pairing and residue identities on synthetic small fields, not a practical protocol or noise-distinguishing routine.

## 5. Source-interface check: the actual independent additive Gaussian in PRSD 6.8

This is a use of the same certificate, not an enlargement of the field or noise family. In [PRSD Lemma 6.8 and its introductory proof comparison](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), the stated output width-square at each place is the sum of a parameter-dependent term and the common baseline \((r d_{\rm PRSD}/q)^2\), with the latter added as independent spherical continuous error. The cited predecessor explicitly writes the constructed response as the algebraic forward term plus fresh spherical Gaussian in [LPR Lemma 4.5 and the proof of Lemma 4.6](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf); PRSD replaces the analysis of the first term plus this Gaussian by the elliptical Gaussian convolution tool, not the use of fresh addition. Here \(d_{\rm PRSD}\) means the already supplied bound in that lemma, not the radicand \(D\) of the present field.

One can apply the response comparison **before** the Gaussian idealization in Lemma 6.8. Abstract its actual additive step as follows: there is any given joint law of public transcript \(U\) and noise-before-addition response representative \(Z\in K_\mathbb R\). A freshly drawn spherical \(G_w\) of known width \(w>0\) is independent of \((U,Z)\); the specified output is \((U,Z+G_w\bmod R^\vee)\). Condition on the whole \((U,Z)\) and on the real part of \(G_w\). If \(a_*=\pi w^2D/(2B^2)\) passes (3), replace the output by the known real marginal addition followed by the item 1 imaginary Haar lift. The TV bound is \(\epsilon_-\), uniformly over the stipulated law of \((U,Z)\); no premise on the law of \(Z\) or on its conditional correlations with \(U\) was used. The independent imaginary Gaussian was replaced, not estimated from any sample. For \(\ell\) outputs with fresh independent added errors the bound is \(\ell\epsilon_-\), retaining \(U\). If a separate procedure has at most \(Q\) such calls, a conditional hybrid costs at most \(Q\ell\epsilon_-\) under the same uniform bound; this is a statistical accounting rule, not a way to generate extra observations.

The computation can produce just the real part of the prescribed noiseless response. For two supplied \(F\)-coordinate pairs \(x=x_0+\tau x_1\) and \(y=y_0+\tau y_1\),
\[
                    \pi_+(xy)=x_0y_0-Dx_1y_1 .
\]
This uses two products in \(F\), compared to three for the usual full quadratic multiplication using Karatsuba's identity, and the additive step needs only \(n\) canonical real Gaussian coordinates rather than \(2n\). The full-representative lift, if needed, adds \(n\) uniform coordinates in the known imaginary parallelepiped; no speedup is claimed for external oracle evaluation or exact \(R^\vee\)-domain normalization.

In PRSD's actual §6.1, the prescribed value \(d_{\rm PRSD}= f(n_K)\alpha q/(\sqrt2\,r)\) gives \(w=r d_{\rm PRSD}/q=\alpha f(n_K)/\sqrt2\). This same positive floor is present in all the **legitimate calls** of the analytical family there, including those which draw a widened discrete Gaussian in one place. Thus testing a single public inequality certifies the above substitution in the response-preparation step of those calls, rather than only at the initial random prior. No assertion is made for fields, widths, or unbounded schedules outside the certificate. The underlying proof still requires its ideal Gaussian inputs, its original conditions surrounding the other steps, and its decision oracle. The replacement neither validates an otherwise invalid call nor removes the outer quantum part.
