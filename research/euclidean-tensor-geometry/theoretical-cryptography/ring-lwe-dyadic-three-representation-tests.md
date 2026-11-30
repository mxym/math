# Three representation and distribution tests on a dyadic cyclotomic model

We compare three proposed sources of mathematical simplification for Ring-LWE: nonlinear subfield invariants, CRT automorphism orbits, and formal low-degree constraints. The conclusions are about **given forward distributions and abstract representations**. They are not transformations of observed noisy samples, distinguishers, or search procedures. The principal new quantitative result here is the sharp order and constant for the best spherical Gaussian approximation to a forward relative norm, and an exact failure of the original random error prior to commute with relative averaging. The other two sections give exact ranks and multiplicities, which identify where a claimed dimension saving is only a change of coordinates.

## 1. Which problem and which distribution?

For a field \(K\) with integer ring \(R\), let \(R^\vee\) be the codifferent and \(\mathbb T_K=K_{\mathbb R}/R^\vee\). In the standard canonical dual definition a response with fixed \(s\in R^\vee/qR^\vee\) is distributed as
\[
 (a,as/q+e\bmod R^\vee),\qquad a\ \hbox{uniform in }R/qR,\quad e\sim\psi
\]
with \(a,e\) independent. In [Lyubashevsky–Peikert–Regev, Definitions 3.1–3.3](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf), search takes independent draws conditional on an arbitrary fixed \(s\) and a fixed error law \(\psi\) in the specified family, and asks for \(s\). Average decision instead compares two experiments: one common \(s\) and one common law \(\psi\) drawn from specified priors, followed by conditionally independent samples from that law; or independent uniform pairs on \(R/qR\times\mathbb T_K\). The parameters and priors are specified as families in the input degree. A sample count limit is a separate promise. Neither a decision advantage nor a single marginal law automatically supplies the search output. LPR §5's classical implications have their stated parameter and decision-oracle hypotheses; in the original theorem for the cyclotomic case they include a completely split prime modulus of polynomial size. The later [Peikert–Regev–Stephens-Davidowitz, Definitions 2.14–2.15 and Theorem 6.2](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) use a different shared-width prior, an explicit width/modulus condition and a quantum worst-case reduction to average decision, rather than dispensing with the decision oracle.

For the rest of this note the only random inputs studied are stipulated errors, independent Gaussian embeddings, or stipulated uniform finite coefficients. No observations \(as/q+e\) with unknown \(s,e\) are used. In particular, a result about unwrapped errors is not a comparison of the two wrapped experiments in the previous paragraph.

## 2. Trace, relative norm, and general invariant polynomials

Take a tower \(F=\mathbb Q(\zeta_{2^b})\subset K=\mathbb Q(\zeta_{2^a})\) with \(a>b\ge2\). Both fields are CM, and at a fixed complex place of \(F\), a positive half of the conjugately paired canonical embedding contains \(r=2^{a-b}\) complex coordinates. On a supplied isotropic continuous Gaussian rescale them to independent \(Z_1,\ldots,Z_r\) with density \(e^{-|z|^2}/\pi\) on \(\mathbb C\). The relative Galois group acts regularly by permutations on these coordinates. The normalized relative trace and relative norm, in this normalization, are
\[
 T=r^{-1/2}\sum_j Z_j,\qquad N=\prod_j Z_j.
\]
Trace is the unique complex-linear invariant up to scalar, and \(T\) has exactly the same standard Gaussian law. The unnormalized trace has norm \(\sqrt r\) as an operator; it kills all trace-zero directions. These are statements for a complex place at a time; a given spherical Gaussian supplies independent blocks at all the different complex places of \(F\).

The relative norm has \(\mathbb E|N|^{2k}=(k!)^r\), whereas a centered circular Gaussian with the same second moment has moments \(k!\). It is not a scale isometry: at fixed Euclidean norm of the input its modulus can be zero and is at most \((\sum |Z_i|^2/r)^{r/2}\), with equality at equal magnitudes. For any fixed \(r\),
\[
 \lim_{t\to\infty} t^{-2/r}\log\Pr(|N|>t)=-r.
\tag{1}
\]
Indeed if every \(|Z_i|^2>t^{2/r}\) the event holds and has probability \(e^{-r t^{2/r}}\). In the other direction the event implies \(\sum |Z_i|^2>r t^{2/r}\) by AM–GM; that sum is Gamma of shape \(r\) and rate one. The polynomial prefactor in its exponential tail does not affect (1).

### 2.1 Best centered spherical Gaussian approximation to the norm

Write \({\cal N}_{\mathbb C}(0,\lambda^2)\) for the law of \(\lambda Z_1\). As \(r\to\infty\), also along the powers of two,
\[
 1-\inf_{\lambda>0}
  \mathrm{TV}\!\left(\mathcal L(N),{\cal N}_{\mathbb C}(0,\lambda^2)\right)
 =\left(\frac{\sqrt3}{2\pi^{3/2}}+o(1)\right)\frac{\log r}{\sqrt r}.
\tag{2}
\]
In particular, arbitrarily retuning a scalar width does not even yield proximity bounded away from distance one.

Both laws have uniform angle independent of radius, so overlap \(1-\mathrm{TV}\) equals the overlap of their log-radius densities. Let \(X=\log|Z_1|=\frac12\log E\), with \(E\) rate-one exponential. Its density \(g(x)=2e^{2x}e^{-e^{2x}}\) has mean \(\mu\) and variance \(\nu^2=\pi^2/24\), via \(\mathbb E e^{tX}=\Gamma(1+t/2)\). The target log radius has density \(g(x-b)\) for \(b=\log\lambda\), whereas that of \(N\) has density \(g_r\) of \(r\) independent copies of \(X\) summed.

We use the uniform local central limit estimate
\[
 \sup_x\left|\nu\sqrt r\;g_r(r\mu+\nu\sqrt r\,x)
                  -\frac{e^{-x^2/2}}{\sqrt{2\pi}}\right|\longrightarrow0 .
\tag{3}
\]
Here is a direct justification. The centered and standardized one-step characteristic function \(\phi\) satisfies \(\phi(u)=1-u^2/2+o(u^2)\), is strictly less than one in modulus away from zero, and has \(|\phi(u)|=O(|u|^{-2})\) at infinity, by integrating the smooth density twice by parts (both derivatives are integrable). For \(t/\sqrt r\) small the powers \(\phi(t/\sqrt r)^r\) converge pointwise to \(e^{-t^2/2}\) and are bounded by \(e^{-c t^2}\). Where \(|t/\sqrt r|\ge\delta>0\), their integral is at most \(\sqrt r \rho^{r-1}\int|\phi|\) for some \(\rho<1\). Fourier inversion now gives (3) uniformly. Put \(c_0=(\nu\sqrt{2\pi})^{-1}\).

For the upper bound on overlap, use \(g_r\le(c_0+o(1))/\sqrt r\) everywhere and use the mass of \(g\) outside
\[
 I_r=\left[-\tfrac14\log r-\log\log r,\ \tfrac12\log\log r\right]
\]
to bound the integral outside its translate by \(b\). That mass is at most \(r^{-1/2}(\log r)^{-2}+r^{-1}\): use the exponential distribution of \(e^{2X}\). The interval length is \((1/4+o(1))\log r\), so the bound is uniform in \(b\). For the lower bound take \(b=r\mu\). On
\[
 J_r=\left[-\tfrac14\log r+C,\ 0\right]
\]
with fixed \(C\) sufficiently large, \(g(x)\ge(c_0+1)/\sqrt r\) for large \(r\) (it is increasing up to zero). Meanwhile \(g_r(r\mu+x)=(c_0+o(1))/\sqrt r\) uniformly on \(J_r\) by (3). Integrate on \(J_r\) and substitute \(c_0/4=\sqrt3/(2\pi^{3/2})\). This proves the sharp first term. Exact Rayleigh-product marginals are classical; see [Salo, El-Sallabi and Vainikainen (2006)](https://aaltodoc.aalto.fi/bitstreams/74e264cb-74a4-4a8f-8a64-4d964a83f31f/download). The claim in (2) compares with the *best* centered circular Gaussian in TV, not an expression for the known product density. It does not address arbitrary Gaussian means or covariances, additional redesign of the output, or torus wrapping.

### 2.2 Exactly which holomorphic invariants are independent of the trace?

Let \(P\) be any holomorphic polynomial in the \(Z_j\), and \(e=r^{-1/2}(1,\ldots,1)\). Write the orthogonal complex coordinates as \((T,W)\), with \(W\) the trace-zero residual. We have
\[
 \operatorname{Cov}(|T|^2,|P(Z)|^2)
   =\mathbb E|\partial_eP(Z)|^2.
\tag{4}
\]
To prove it, expand \(P=\sum_{k\ge0}T^k P_k(W)\). Angular orthogonality and \(\mathbb E|T|^{2k}=k!\) make the covariance \(\sum_{k\ge1} k\,k!\,\mathbb E|P_k(W)|^2\), which is also the right hand side. Thus \(P(Z)\) is independent of \(T\) if and only if \(P\) depends only on the trace-zero coordinates. The argument is valid for all holomorphic polynomials, including all polynomial Galois invariants; for a family, independence of the whole family from \(T\) has the same coordinatewise criterion. Invariant polynomials independent of \(T\) are precisely the invariant subalgebra on the trace-zero representation.

For the norm the right hand side of (4) is exactly \(1\): \(\partial_e N\) is the sum of the \(r\) products omitting one coordinate, each of squared \(L^2\)-norm one and mutually orthogonal, divided by \(\sqrt r\). Yet \(\mathbb E[T\overline N]=0\) for \(r>1\), by invariance of the law under common complex phase. This is a direct counterexample to inferring independence from raw cross covariance.

A nonaffine holomorphic polynomial \(P\) of degree \(d\ge2\) cannot have an exact Gaussian pushforward. The nonzero leading homogeneous part stays bounded away from zero on a neighborhood of a point of the unit sphere; in a bounded cone of radii between \(u\) and \(2u\) the image modulus is at least \(c u^d\) for large \(u\), and the Gaussian input probability is at least \(\exp(-C u^2)\). A nonconstant Gaussian probability at that image radius would be bounded by \(C'\exp(-c' u^{2d})\). This argument also excludes the nonaffine case for polynomial maps of real Gaussians with a nondegenerate input density. The polynomial hypothesis matters: for example, \(e^{i\|W\|^2}T\) is a nonpolynomial Galois invariant with exactly the same Gaussian marginal and with \(|e^{i\|W\|^2}T|=|T|\), hence not independent of \(T\).

### 2.3 The source promise that fails already for the linear trace

The fixed isotropic law in §2 is not the shared prior of the original decision statements. At a complex place the prior in [LPR Definition 3.5](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf) is a shifted and scaled Gamma random width-square of shape \(2\), and [PRSD Definition 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) has shape \(1\) at a complex place. The constant Gaussian normalization factors are irrelevant here. The width is sampled **once**, after which errors in the different rows of the experiment are independent conditional on that width. Complex places of the source prior have independent choices, with equal widths in a conjugate pair.

If \(r\) such independent source places lie above one complex place of \(F\), a normalized linear trace has conditional variance \(\frac1r\sum_{j=1}^r W_j\). For a source \(W_j=A+B\,G_j\) with \(G_j\) iid \(\mathrm{Gamma}(k,1)\), this is
\[
 A+(B/r)\,\mathrm{Gamma}(kr,1).
\tag{5}
\]
It equals the spherical target when the source widths are all the same *fixed deterministic width*. With the actual shape-\(k\) prior it is not of that same shape for \(r>1\), for any deterministic positive rescaling, at any target shifted scale. Even one centered unwrapped Gaussian marginal identifies the mixing law by evaluating its characteristic function on a real line: this gives the Laplace transform of its random variance at every nonnegative argument.

More generally, a sum of \(j\ge2\) independent positive-scaled shape-\(k\) Gamma variables cannot become any shifted positive-scaled shape-\(k\) Gamma through a deterministic positive scaling and addition of an arbitrary independent nonnegative random variance. Subtract the essential infimum on each side; for independent summands essential infima add. The residual added variance is nonnegative. Its Laplace transform is at most one, so the mixed sum has Laplace transform \(O(t^{-jk})\) as \(t\to\infty\), whereas the target unshifted transform is \(\Theta(t^{-k})\). This is an exact obstruction for that specific additive operation. It neither gives a lower bound on a wrapped TV distance nor rules out other prior-changing reductions. Also, changing a common random width to independent width choices in each row can preserve each marginal while changing the batch law: the covariance of the squared moduli of two centered rows at a shared place is \(\operatorname{Var}(W)\), and vanishes with independent fresh choices.

The [Peikert–Pepin relative trace reduction, Theorem 6.1 and Corollary 6.2](https://eprint.iacr.org/2019/878.pdf) explicitly maps the error law by trace and preserves total module rank. It does not claim that the random width prior in one field is mapped into the original shape in a different field. This distinction explains why the valid spherical calculation and (5) are compatible. See also the [separate relative trace frame result](https://github.com/mxym/math/blob/20cb50cef67a6427a569fc60f647d28e950743c7/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-cyclotomic-relative-trace-orthogonality.md), a condition for jointly independent **linear** coordinates of one fixed Gaussian, rather than any nonlinear or mixed-width result.

## 3. Automorphism-slot orbit counts are not sample counts

Let \(n=2^a\) with \(a\ge1\), \(A=\mathbb F_Q[X]/(X^n+1)\) with \(Q\) any odd prime power, \(G=(\mathbb Z/2n)^\times\), and \(H\le G\) any subgroup of order \(h\). Over a finite splitting field containing a primitive \(2n\)-th root \(\xi\), the CRT slots are \(\xi^j\) for \(j\in G\). The automorphism indexed by \(u\in H\) acts on them by \(j\mapsto uj\), up to permutation convention; hence there are \(b=n/h\) orbits, each of size \(h\). As a representation of \(H\) the slot space is the sum of \(b\) regular representations. This is not the signed coefficient shift of §4.

For any supplied vector \(x\), the rank of \(\{u x:u\in H\}\) over the splitting field is the number of characters \(\chi\) of \(H\) for which the \(\chi\)-projection of \(x\) is nonzero in at least one of the \(b\) copies. In the representation decomposition this projection is one vector in the multiplicity space, and its full orbit only multiplies it by scalars. Conversely the projection is a linear combination of the orbit vectors, by character averaging. The rank over \(\mathbb F_Q\) is the same when \(x\in A\), by field extension. To express the result without extending scalars, let \({\cal O}\) range over Frobenius orbits of the characters under \(\chi\mapsto\chi^Q\), and write \(f_{\cal O}=|{\cal O}|\). Indeed the semisimple commutative algebra \(\mathbb F_Q[H]\) has one field factor \(\mathbb F_{Q^{f_{\cal O}}}\) for each \({\cal O}\), by taking fixed points in the product of splitting-field character factors. Since each character had multiplicity \(b\), the corresponding base-field component is a \(b\)-dimensional vector over that field. The rank contribution of a nonzero component is \(f_{\cal O}\), not \(b f_{\cal O}\).

Consequently, for the illustrative **supplied uniform** coefficient vector in \(A\), the exact generating polynomial for rotation rank is
\[
 \mathbb E z^{\mathrm{rank}}
   =\prod_{\cal O}\left[Q^{-b f_{\cal O}}
             +(1-Q^{-b f_{\cal O}}) z^{f_{\cal O}}\right].
\tag{6}
\]
The component indicators are independent for this uniform input, because a direct-sum coordinate change is a bijection on the finite vector space. In the split case the rank is binomial with parameters \(h\) and \(1-Q^{-b}\). Nevertheless the **whole rotation vectors** are invertible deterministic images of the same \(x\). In the uniform case the joint entropy of any number of these complete vectors, and the mutual information of any two, are \(n\log Q\), not the entropy expected from independent copies. For a supplied independent canonical spherical real Gaussian, each full rotation preserves its marginal; two full rotations have a nonzero, invertible cross-covariance block since they are isometries of the same input. Neither calculation makes statistically independent samples out of full-rank rotations. Equation (6) is not a claim about structured error vectors, about selecting slots, or about the rank of the coefficient matrix of a scheme.

The CRT basis and automorphism compatibilities themselves are standard; compare [LPR, *A Toolkit for Ring-LWE Cryptography*, §5](https://eprint.iacr.org/2013/293.pdf). Equation (6) is the character-space rank calculation with actual rationality descent, not an operation on observations.

## 4. Formal polynomial ranks under a negacyclic symmetry

Let \(V\) be an \(n\)-dimensional coefficient coordinate space over a field of characteristic other than \(2\) (possibly extended to contain \(\xi\)). For formal scalar polynomials of degree at most \(D\), an invertible linear basis change gives an automorphism of this vector space, with inverse given by the inverse substitution. In particular \(\binom{n+D}{D}\), and the row-span rank of any list of formal polynomial constraints of degree at most \(D\), are unchanged by a CRT/NTT basis change taken over the proper splitting field. Extension of scalars itself preserves ranks of the original rows. This statement is about **formal polynomials**: scalar polynomial functions on a finite field and their quotient by vanishing relations constitute a different space.

There is an exact symmetry decomposition for the signed coefficient shift
\[
 C(x_0,\ldots,x_{n-1})=(-x_{n-1},x_0,\ldots,x_{n-2}).
\]
It is multiplication by \(X\) in the cyclic coefficient module, not the field automorphism in §3. We use the action \(P(x)\mapsto P(Cx)\). On the coordinate eigenforms choose weights \(1,3,\ldots,2n-1\) of \(\xi\). A degree-\(k\) monomial then has weight \(\sum_j(2j+1)\alpha_j\bmod 2n\). Let the dimension of the \(w\)-weight block be \(m_{k,w}\). It vanishes unless \(k\equiv w\bmod2\) because \(C^n=-I\). At all weights it has the integer formula
\[
 m_{k,w}
 =\frac{1}{2n}\left[
 (1+(-1)^{k-w})\binom{n+k-1}{k}
  +\sum_{\substack{2\le L\mid n\\L\mid k}}
       c_{2L}(k-w)\binom{n/L+k/L-1}{k/L}
 \right],
\tag{7}
\]
where \(c_{2L}(t)\) is \(L\) if \(2L\mid t\), \(-L\) if \(L\mid t\) but \(2L\nmid t\), and zero otherwise. Use the usual convention that every positive \(L\) divides \(0\). For \(k\) odd this is exactly \(\binom{n+k-1}{k}/n\) on the \(n\) odd weights; the invariant quadratic block has dimension \(n/2\).

For a direct proof, count monomials by the weight filter using the complex primitive \(2n\)-th root, whose multiplicities are the same combinatorial counts in any splitting field of odd characteristic. For the filter exponent \(s\), \(L=n/\gcd(n,s)\) is the order of \(\xi^{2s}\), so
\[
 \prod_{j=0}^{n-1}(1-\xi^{s(2j+1)}t)^{-1}
   =\bigl(1-(\xi^s t)^L\bigr)^{-n/L}.
\]
A degree-\(k\) coefficient vanishes unless \(L\mid k\); otherwise it is \(\xi^{sk}\binom{n/L+k/L-1}{k/L}\). The \(L=1\) terms \(s=0,n\) give the first term in (7). For \(L\ge2\) the exponents \(s=(n/L)u\) range over odd \(u\bmod 2L\), giving the stated Ramanujan sum. This is a specialization of standard character-weighted generating functions, not a novel general Molien formula; see [Stanley, *Invariants of Finite Groups and Their Applications to Combinatorics*, §2](https://sites.math.washington.edu/~billey/classes/reflection.groups/presentations/archive/stanley.1979.pdf).

If a row space is generated by specified polynomials \(P_i\) and all their shifts, its rank is the **sum** over \(w\) of the ranks of their \(w\)-weight projections. This follows by character projection and the direct-sum decomposition. For one nonzero homogeneous polynomial this rank is exactly the number of its nonzero weight components, at most \(n\) rather than the \(2n\) rows in a full orbit. For every degree \(k\ge1\) all \(n\) parity-matching weights are attained by some monomial: use \(k-1\) copies of a weight-one form and one form of the remaining odd weight. Thus choosing a polynomial with all its parity components nonzero attains rank \(n\); choosing only one monomial in the eigenbasis attains rank \(1\). Over a nonsplitting field the statement is interpreted after scalar extension and components descend in conjugate blocks. The symmetry can explain redundant **repeated rows** or help schedule block computations. Replacing the whole system by just its invariant block drops generally nonzero conditions and is not an equivalent reformulation. There is no assertion that a collection of low-degree formal constraints describes the standard stochastic error model.

## 5. What to pursue next

Of these three directions, the exact prior test in §2.3 most directly constrains an attempted theorem that preserves an existing oracle promise: a trace preserving fixed spherical noise does not preserve the original average-decision error prior. A possible next proof goal is a rigorous comparison of *specified joint forward prior laws*, rather than assuming rank reduction or guessing from marginals. §3 provides an independence check on proposed data reuse; full span is not fresh randomness. §4 explains when there is genuinely less formal row work (repeated shifts generated from few specified rows), but gives no generic rank reduction from changing coordinates. None of the three decreases the standard problem's dimension or replaces a decision/search oracle.

The finite verifier uses exact Gaussian polynomial moment algebra, small synthetic finite fields (including a nonsplit case), and finite monomial enumeration. It does not test observed samples or establish the limiting analysis in (2).
