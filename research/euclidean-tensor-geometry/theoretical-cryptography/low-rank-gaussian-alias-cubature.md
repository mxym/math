# A deterministic low-rank Gaussian partition transform with controlled aliasing

Consider independent discrete Gaussian variables on the integers, with arbitrary known centers and widths, followed by a known positive quadratic weight of bounded rank. We give a deterministic relative approximation using an exact Poisson alias identity; its numerical parameter is the coupling size measured in the input widths. The node count involves the scaled coupling variance proxy and the displacement from the known aggregate mean, with no additional factor from the number of input variables or their total bias. The rank-one obstruction from the earlier positive-precision work is recalled in a short normalized-ratio form. These are comparisons of specified forward weights. They do not recover an unknown point, implement a sampler, or give a conclusion about a cryptographic scheme.

## 1. Statement

Let \(d_i\in\mathbb Q_{>0}\) and \(c_i\in\mathbb Q\), and let \(X_i\) be independent with
\[
 \Pr[X_i=x]=
  \frac{\exp(-\pi d_i(x-c_i)^2)}
       {\sum_{z\in\mathbb Z}\exp(-\pi d_i(z-c_i)^2)} .
\]
Let \(U\in\mathbb Q^{r\times n}\) have columns \(u_i\), \(b\in\mathbb Q^r\) be given, and set
\[
 Y=\sum_i u_i(X_i-c_i),\qquad
 I=\mathbb E e^{-\pi\|Y-b\|^2},\qquad
 V=\sum_i \|u_i\|^2(1+d_i^{-1}),\qquad \mu=\mathbb E Y.
\tag{1}
\]
For fixed \(r\), given rational \(0<\epsilon<1/2\), a relative-\(\epsilon\) rational approximation to \(I\) is computable deterministically in time polynomial in the total input bit length, \(1+V+\|\mu-b\|^2\), and \(\log(1/\epsilon)\). Numerical dependence polynomial in \(V,\|\mu-b\|^2\), rather than their logarithms, is intended. There is no upper or lower numerical restriction on an individual \(d_i\), and no lower bound on a well-conditioned Gram spectrum. In particular the quadrature has at most
\[
 O_r\!\left((1+V)^{r/2}
     [\,V+\|\mu-b\|^2+\log(1/\epsilon)+1\,]^r\right)                 \tag{2}
\]
nodes. The scalar \(I\) is the ratio of the coupled to the uncoupled normalizing mass, so cancellation of a potentially very small uncoupled mass is built into the problem.

More generally, the quadrature applies to any specified independent real variables \(W_i\) replacing \(X_i-c_i\), given scales \(\sigma_i>0\) with a uniform bound \(\mathbb E\exp(\kappa (W_i/\sigma_i)^2)\le C_0\) for fixed absolute constants \(\kappa,C_0>0\), and a polynomial-bit method for evaluating their characteristic functions on the rational grid to the required absolute precision. One then uses \(V=\sum_i\|u_i\|^2\sigma_i^2\). The remaining sections verify these conditions for the discrete Gaussian, including the case of exponentially broad coordinates.

## 2. Moment bound and relative accuracy

With \(\sigma_i^2=1+d_i^{-1}\), for absolute constants \(\kappa>0,C_0\) one has
\[
 \mathbb E e^{\kappa (X_i-c_i)^2/\sigma_i^2}\le C_0
\tag{3}
\]
uniformly in the rational parameters. For \(0<d\le1\), the normalizer is bounded below by \(e^{-\pi}d^{-1/2}\), by counting integers within \(d^{-1/2}\) of the center. After inserting the extra factor in (3) the modified precision is still at least \((1-\kappa/\pi)d\), and the numerator is at most a constant times \(d^{-1/2}\) by summing a Gaussian over unit intervals. For \(d\ge1\), divide numerator and denominator by the weight of a closest integer, whose squared distance \(r_0^2\) is at most \(1/4\). The contribution from distance less than one is bounded by \(e^\kappa\) after normalization. At distance \(t\ge1\), \(t^2-r_0^2\ge3t^2/4\); choosing \(\kappa\le1/10\) bounds the remaining sum by an absolute Gaussian tail. This proves (3).

To exploit centering, write \(W_i=X_i-c_i\), and let \(W_i'\) be an independent copy. The symmetric difference \(D_i=W_i-W_i'\) satisfies
\(\mathbb E e^{\kappa D_i^2/(4\sigma_i^2)}\le C_0^2\), by the square bound and independence. Its even moments are at most \(C_0^2 k!(4\sigma_i^2/\kappa)^k\). Using \((2k)!\ge(k!)^2\) in the even exponential series gives \(\mathbb E e^{tD_i}\le 1+C_0^2(e^{4t^2\sigma_i^2/\kappa}-1)\le e^{4C_0^2 t^2\sigma_i^2/\kappa}\). Jensen over \(W_i'\) gives the same bound for \(\mathbb E e^{t(W_i-\mathbb E W_i)}\). Thus by independence each linear coordinate of \(Y-\mu\) is subgaussian with proxy at most \(C V\), and the sum of the coordinate variances is at most \(C V\), using the individual proxies \(C\sum_i u_{ji}^2\sigma_i^2\). For fixed \(r\), the coordinate union bound then gives
\[
 \Pr[\|Y-\mu\|\ge u]\le 2r e^{-c_r u^2/V}\quad(V>0,\ u>0).
\tag{4}
\]
If \(V=0\) then \(Y=\mu=0\). Jensen applied to \(e^{-\pi x}\) and the exact bias–variance decomposition supply a uniform relative-precision certificate:
\[
 I\ge \exp[-C(V+\|\mu-b\|^2)] .                                    \tag{5}
\]

## 3. A grid with a positive, exactly specified error

Let \(H\ge1\) be an integer and put \(t_k=k/H\) for \(k\in\mathbb Z^r\). The Gaussian periodization identity gives, for each real \(z\),
\[
 \frac{1}{H^r}\sum_{k\in\mathbb Z^r}
       e^{-\pi\|t_k\|^2}e^{2\pi i t_k\cdot z}
    =\sum_{\ell\in\mathbb Z^r}e^{-\pi\|z-H\ell\|^2}.
\tag{6}
\]
Take expectation at \(z=Y-b\). On the left the Gaussian weights are summable independent of \(z\); on the right all terms are positive. Hence the infinite quadrature equals \(I\) **plus** the alias sum
\(\sum_{\ell\ne0}\mathbb E e^{-\pi\|Y-(b+H\ell)\|^2}\).
The integrand values on the left factor as
\[
 e^{-\pi\|t_k\|^2}e^{-2\pi i t_k\cdot b}
       \prod_i \mathbb E e^{2\pi i (t_k\cdot u_i)(X_i-c_i)}.          \tag{7}
\]
This is a forward analytic factorization; its values can be complex, and we do not assume log-concavity.

For \(v=b-\mu+H\ell\) split on \(\|Y-\mu\|\ge\|v\|/2\). Equation (4) bounds the contribution by \(2r e^{-c_r\|v\|^2/(4V)}+e^{-\pi\|v\|^2/4}\), with the second term alone if \(Y=\mu\). Choose \(H\ge2\|b-\mu\|\) so that \(\|v\|\ge H\|\ell\|/2\) at every nonzero \(\ell\). Summing the Gaussian series bounds the aliases by
\[
 C_r \exp\big(-c'_r H^2/(1+V)\big)
\]
provided \(H^2/(1+V)\) exceeds an absolute constant. This uses the elementary one-dimensional estimate \(\sum_{k\ge1}e^{-s k^2}\le e^{-s}/(1-e^{-s})\), then a fixed \(r\)-fold product. Keeping only \(\|k\|_\infty\le HR\), at an integer \(R\ge1\), loses at most \(C_r e^{-c'R^2}\), since the real-grid characteristic functions have absolute value at most one and the discretized one-dimensional Gaussian tail is bounded by its integral and one endpoint. Both tail bounds are absolute errors.

A rational \(\tilde\mu\) with \(\|\tilde\mu-\mu\|\le1\) suffices to choose the grid; its computation is described below. Set \(B=V+2\|b-\tilde\mu\|^2+\lceil\log_2(1/\epsilon)\rceil+4\). This is bounded above and below, up to fixed positive factors, by \(V+\|b-\mu\|^2+\log(1/\epsilon)+1\). Choosing \(H,R\) proportional to \(\sqrt{(1+V)B},\sqrt B\), rounded upward to integers and with sufficiently large fixed \(r\)-dependent constants, makes both tail errors together at most \(\epsilon I/2\) by (5). The number of included nodes gives (2). Taking real parts after summation does not increase the error.

## 4. Evaluating each factor in bit time

At a grid node the one-dimensional argument \(v=t_k\cdot u_i\) is rational. We outline an absolute-\(2^{-p}\) evaluation of the corresponding characteristic function, with bit time polynomial in the encoded parameters, \(p\), and the grid bit length.

For \(d\ge1\), write the numerator and denominator after dividing by the weight of a closest integer \(z_0\). Every real exponential now has nonpositive exponent and the denominator is at least one. For \(|x-c|\) beyond \(T=O(\sqrt{p+1})\), the estimate from the \(d\ge1\) part of (3) makes the discarded numerator and denominator tails \(O(2^{-p})\), with a sufficiently large absolute constant in \(T\). There are \(O(\sqrt{p+1})\) retained integers. Exponent differences can be formed as exact rationals before multiplication by \(\pi\); very large negative exponents can be omitted with an absolute error certificate. The phase \(v(x-c)\) can be reduced modulo one by rational arithmetic.

For \(0<d\le1\), direct enumeration could be exponentially longer, but twisted Poisson summation gives, before division by the corresponding value at \(v=0\),
\[
 \sum_{x\in\mathbb Z} e^{-\pi d(x-c)^2}e^{2\pi i v(x-c)}
   =d^{-1/2}\sum_{j\in\mathbb Z}
            e^{-\pi (j-v)^2/d}e^{-2\pi i j c}.                      \tag{8}
\]
Cancel the common \(d^{-1/2}\) in the ratio. The new denominator has real value at least \(1-2\sum_{j\ge1}e^{-\pi j^2}>0.9\). Truncate to \(O(\sqrt{p+1})\) integers around \(v\) in the numerator and around zero in the denominator; the discarded tails are \(O(2^{-p})\) since \(d\le1\). The integer nearest to a possibly large rational \(v\) is computed with its bit representation, not by stepping through the intervening integers. Exact modular phase reduction and exponential truncation again suffice. Formula (8) holds for arbitrary real \(v,c\), so the phase of a nonintegral center is not dropped by reducing \(v\).

Standard high-precision elementary-function evaluations therefore need only polynomial time. For the mean estimate, let \(\phi_i(v)=\mathbb E e^{2\pi i vW_i}\), and for coordinate \(j\) approximate
\[
 (2\pi h)^{-1}\sum_i \operatorname{Im}\phi_i(h u_{ji})
\]
at a small positive dyadic \(h\). Because \(|\sin t-t|\le C t^2\) for all real \(t\) and \(\mathbb E W_i^2\le C\sigma_i^2\) by (3), the difference from \(\mu_j\) is at most \(C h\sum_i u_{ji}^2\sigma_i^2\le C h V\). A dyadic \(h\) comparable to \(1/[C_r(1+V)]\) with a large fixed \(C_r\) is sufficient. Evaluating each factor to absolute error \(O_r(h/(n+1))\), then doing the summed division at polynomial bit precision, gives \(\|\tilde\mu-\mu\|\le1\). There is no absolute-scale output problem: this coarse mean approximation uses \(\log(2+V)\) bits of relative scale beyond the input precision, while any large rational centering or grid phases are reduced exactly before evaluating trigonometric functions. The same argument proves the stated mean-dependent grid size for the extension to any factors with (3) and evaluable characteristic functions.

Taking
\[
 p=O_r\big(B+\log(n+1)+\log(\#\text{ nodes}+1)\big)
\]
with sufficiently large constants bounds numerical error by \(\epsilon I/2\). Indeed the true characteristic factors have modulus at most one and telescoping bounds product error by \(O(n\,2^{-p})\) if \(2^{-p}\le1/n\); the factor errors in (7), finitely many weighted nodes and final rounding are absorbed by the stated precision. All supplied rationals, coordinates \(k/H\), exponents before computing elementary functions and normalization arithmetic have bit lengths polynomial in the stated parameters. Combining with §3 proves the theorem. The number \(I\) itself is returned, not an unnormalized theta value with unbounded output scale.

## 5. The known rank-one obstruction in the normalized model

The companion numerical-range note already proves the rank-one obstruction with a fixed diagonal for unnormalized sums. Here is a shorter version that checks the normalization and conventions of (1); its novelty is not claimed. Given \(n\ge2\) positive integers \(a_i\) in binary, use \(c_i=1/2,\ d_i=n,\ b=0\) and the single row \(u_i=4n a_i\). A coordinate lies in \(\{0,1\}\) except with probability at most \(2e^{-2\pi n}\): after scaling by the mass of the two closest integers the outside sum is \(\sum_{j\ge1} e^{-\pi n j(j+1)}\). Conditioned on all these binary values, their distribution is uniform.

If some partition exists, a binary vector has \(Y=0\), and \(I\ge(3/4)2^{-n}\) by the bound on the outside mass. Otherwise all binary vectors have \(|Y|\ge2n\), since \(\sum_i a_i(X_i-1/2)\) is a nonzero integer or half-integer. Thus
\[
 I\le 2n e^{-2\pi n}+e^{-4\pi n^2}<2^{-n}/8.
\]
A relative-\(1/4\) approximation separates the two promises in polynomial bit time otherwise. No unknown vector is an input or output of the partition-ratio problem. This reduction only concerns a mathematical partition function; in particular it does not produce a cryptographic solver. It shows why a bound merely on the rank together with runtimes polynomial in the logarithms of all coefficient magnitudes is not sufficient for a general deterministic approximation theorem, unless \({\rm P}={\rm NP}\).

## Sources and scope

- The fixed repository note [A numerical-range frontier for low-rank shifted lattice theta evaluation](https://github.com/mxym/math/blob/153d8c289ae9d8b52c67a9bcbae3e8d17b1429c2/research/euclidean-tensor-geometry/theoretical-cryptography/low-rank-shifted-theta-frontier.md), Theorems 1–2, already establishes low-rank tractability by a finite mesh dynamic program with polynomial dependence on \(1/\epsilon\), upper entry bounds and a lower spectral bound, even for indefinite corrections. Its rank-one obstruction is stronger than §5 in fixing the diagonal. The new supplement is restricted to a positive penalty but has no numerical bounds on the separate precisions, uses only the intrinsic scaled coupling and centered displacement, and has polynomial dependence on \(\log(1/\epsilon)\) by a different algorithm.
- The Gaussian transform expressing a diagonal-plus-PSD penalty as an integral of one-dimensional Fourier series is classical. [Barvinok, Computing the Theta Series, Theorem 3.1 and Eq. (4.4)](https://www.theoryofcomputing.org/articles/v022a009/) treats a closely related transform for a scalar base precision and gives randomized relative approximation in a log-concavity spectral regime. Its Fourier factorization is not new here. The distinct claim is the deterministic rank-and-width-scaled cubature, with explicit positive alias error, no scalar or spectral-band restriction on the base, and bit-polylogarithmic accuracy.
- [Barvinok, Computing Gaussian and exponential integrals in \(\mathbb R^n\), §3](https://arxiv.org/abs/2606.23556) studies a related soft quadratic penalty on independent geometric coordinates using zero-free restrictions and interpolation; no zero-free claim is needed here. The hypotheses and algorithms address different regimes.
- The proof uses exact Poisson formulas and elementary majorants, not floating point evidence. A companion finite replay checks the shifted Fourier convention, exact tail majorants on rational scales, and small examples of the rank-one partition gap. No asymptotic statement about a particular deployment or general arbitrary-rank theta evaluation is made.
